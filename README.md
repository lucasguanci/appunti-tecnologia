Everything is in place. Here's a summary of what changed and why:             
                                                                           
** static/css/custom.css (new)                                                   
Contains only @media print rules. Hugo copies this to public/css/ on the next
build, and the theme's <link> tag already points to it. Browser Ctrl+P will   
now hide the sidebar, nav, footer and use print-appropriate font sizes      
automatically.                                                                
                                                                              
** static/css/print.css (new)                                                    
The same rules without the @media print wrapper — this is what Prince uses as 
an override stylesheet. Kept in static/ alongside custom.css so both live in  
the same place.                                                               
                                                                              
** html2pdf.py (rewritten)                                                       
- Accepts the post slug as a command-line argument: ./html2pdf.py rsu         
- Spins up a temporary http.server on a random free port, serving public/     
- Prince fetches http://localhost:{port}/post/{slug}/ — all assets (/img/,  
/css/) resolve naturally via HTTP, no path rewriting needed                   
- Passes print.css as an additional stylesheet with -s                        
- No CSS file swapping, no file copying, no .bak files                        
                                                                              
You can delete public/css/custom.css.old once you've done a hugo build (it'll 
be gone from public/ since it was never in static/ to begin with).