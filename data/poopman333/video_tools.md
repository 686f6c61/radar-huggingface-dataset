# PoopMan333/Video_Tools

## Resumen

Pocket Tools no es un modelo de inteligencia artificial, sino una coleccion de tres utilidades de edicion multimedia autocontenidas, cada una distribuida como un unico archivo HTML. El repositorio, publicado por el usuario PoopMan333 bajo el identificador `PoopMan333/Video_Tools`, agrupa un recortador de video, un combinador de clips y un editor de imagenes por lotes. No incluye pesos, arquitectura neuronal ni pipeline de inferencia, por lo que no debe evaluarse como un modelo generativo.

La propuesta de valor es la ejecucion integramente local en el navegador: el usuario descarga un archivo, lo abre con doble clic y arrastra sus medios a la pagina. No hay instalacion, subida a servidores ni cuenta de usuario, de modo que el material no abandona la maquina. Esta orientacion encaja con flujos de trabajo donde la privacidad del contenido es un requisito y con entornos sin permisos de administracion para instalar software.

El repositorio tiene un tamano de 0,0 GB, 33 likes y cero descargas en el momento de la consulta, y no declara licencia, idiomas ni pipeline. Su relevancia es practica y acotada: cubre tareas de recorte, conversion y anotacion que habitualmente requieren herramientas de escritorio o servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; aplicaciones web monofichero en HTML y JavaScript que usan APIs del navegador (decodificacion y codificacion de medios) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible en la model card |
| Licencia | No disponible |
| Formato de pesos | No disponible; se distribuyen archivos `.html` (`Pocket_Video_Trimmer_vX.X.html`, `Pocket_Video_Combiner_vX.X.html`, `Pocket_Image_Editor_vX.X.html` y `Pocket_Auto_Splitter_(beta)_vX.X.html`) |

## Arquitectura y entrenamiento

No existe entrenamiento ni red neuronal. Cada herramienta es una pagina HTML autocontenida que delega el procesamiento en las capacidades del navegador: decodificacion de video, captura de fotogramas desde canvas y codificacion a MP4 (H.264 + AAC) con WebM como alternativa. La exportacion se ejecuta en tiempo real, de forma que un clip de 30 segundos tarda aproximadamente 30 segundos, y el resultado se recodifica, por lo que no es identico bit a bit al original.

Entre las innovaciones tecnicas documentadas destacan dos modos de control de fotogramas. El modo de tasa fija entrega fotogramas al codificador con un reloj estable y corrige la cuenta sobre la marcha para evitar deriva en maquinas cargadas. El modo compatible con H3 redondea el total a 17n + 5 fotogramas (5, 22, 39, 56, 73...) tomando los fotogramas extra de video real posterior al punto de salida y descendiendo al siguiente conteo valido si no hay material suficiente, en lugar de inventar fotogramas. El trabajo en segundo plano mantiene storyboards y GIF activos al cambiar de pestana, aunque la exportacion de video se pausa porque el navegador deja de decodificar en pestanas ocultas.

## Capacidades

- Recorte de video con linea de tiempo tipo filmstrip, manejadores de entrada y salida, avance fotograma a fotograma y entrada de tiempos exactos.
- Recorte multiple: encolado de varios cortes de un mismo video y exportacion conjunta a una carpeta elegida.
- Recorte de encuadre (crop) con caja arrastrable y presets 16:9, 9:16, 1:1, 4:5, 2:3, 21:9 o personalizado.
- Redimensionado por porcentaje o pixeles exactos y cambio de tasa de fotogramas.
- Compresion mediante un unico control deslizante con estimacion de tamano en vivo.
- Extraccion de audio de la seleccion como WAV sin exportar video.
- Captura de fotograma como PNG, generacion de GIF animado a 256 colores por fotograma con dithering y creacion de storyboards automaticos (hasta 10 x 10) o manuales (hasta 25 fotogramas) con numeracion opcional de celdas.
- Union de clips en un unico archivo continuo, comparacion lado a lado de dos videos en el mismo encuadre y grabado de notas de texto sobre el clip.
- Conversion por lotes de imagenes: lectura de HEIC/HEIF, WebP, JFIF, AVIF, PNG, JPEG, GIF, BMP y TIFF; escritura en PNG, JPEG, WebP, AVIF o GIF (AVIF sujeto al soporte del navegador).
- No incluye tool calling, razonamiento multi-paso, modo thinking, vision por IA ni capacidades multilingues en el sentido de un modelo de lenguaje.

## Casos de uso

- Edicion rapida de clips para redes sociales: el recortador permite cortar, reencuadrar a 9:16 y ajustar resolucion y tasa de fotogramas en una sola sesion, sin instalar editor alguno.
- Preparacion de material para modelos de video: el conteo compatible con H3 (17n + 5 fotogramas) facilita generar clips con el numero de fotogramas que esperan ciertos pipelines de generacion y edicion de video.
- Documentacion de experimentos: el combinador permite poner original y recodificacion lado a lado y quemar una nota con los ajustes usados, de modo que la comparacion sobrevive a la comparticion o resubida.
- Creacion de storyboards para preproduccion o revision: la rejilla automatica o manual con celdas numeradas sirve para referirse a fotogramas concretos en reuniones y revisiones.
- Conversion masiva de imagenes en entornos restringidos: un equipo sin permisos de instalacion puede procesar lotes de HEIC, WebP o AVIF a PNG o JPEG desde el navegador.
- Tratamiento de material sensible: al no subirse nada a un servidor, resulta adecuado para clips medicos, legales o internos que no pueden pasar por servicios en la nube.
- Extraccion de audio para transcripcion o archivo: la salida WAV de la seleccion alimenta herramientas de subtitulado o archivo sin exportar el video completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento declarados son cualitativos: la exportacion de video se ejecuta en tiempo real (un clip de 30 segundos tarda unos 30 segundos) y los GIF crecen rapidamente, por lo que se recomienda un ancho menor y 10-15 fps.

## Requisitos de hardware

- No requiere GPU ni VRAM; el procesamiento lo realiza la CPU del equipo a traves del navegador.
- Requisitos funcionales: un navegador moderno con soporte de decodificacion de video y canvas; la salida AVIF depende del navegador (Chrome y Edge la soportan, Safari y Firefox pueden no hacerlo).
- Cabe en cualquier equipo de consumo, incluidos portatiles modestos, siempre que el navegador pueda decodificar el formato de origen.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; la distribucion es un archivo HTML abierto localmente con doble clic.
- Latencia y throughput: exportacion en tiempo real para video; el trabajo en segundo plano continua para storyboards y GIF, pero se pausa para exportacion de video en pestanas ocultas.

## Comparativa con modelos similares

| Herramienta | Tipo | Procesamiento | Instalacion | Privacidad | Licencia |
|---|---|---|---|---|---|
| Pocket Tools (este repositorio) | Suite de edicion en HTML monofichero | Local, en el navegador | Ninguna | El medio no sale del equipo | No disponible |
| FFmpeg | Suite de linea de comandos | Local | Requiere instalacion | Local | Licencia libre (LGPL/GPL segun build) |
| Editores de video de escritorio | Aplicaciones nativas | Local | Requiere instalacion | Local | Comercial o libre |
| Servicios de edicion en linea | Aplicaciones web | Servidor del proveedor | Ninguna | El medio se sube al proveedor | Terminos de servicio |

La comparativa con modelos de IA no procede: no existe un modelo de parametros con el que contrastarlo. Frente a FFmpeg, Pocket Tools sacrifica automatizacion y control fino a cambio de interfaz grafica sin instalacion; frente a servicios en linea, gana en privacidad y pierde en colaboracion y potencia de servidor.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo, imagenes ni video; cualquier evaluacion como modelo de lenguaje o multimodal carece de sentido.
- La licencia no esta declarada, por lo que el uso comercial queda en una situacion juridica incierta hasta que el autor la explicite.
- La exportacion se ejecuta en tiempo real y recodifica, con perdida de calidad respecto al original; el control de compresion regula ese compromiso.
- El conteo de fotogramas es aproximado: la model card advierte que el navegador realiza la codificacion real, por lo que conviene verificar una salida antes de confiar en un lote completo.
- Compatibilidad de entrada limitada: funciona con MP4/H.264, MOV, WebM y la mayoria de MKV, pero no con AVI ni codecs exoticos.
- La exportacion de video se detiene en pestanas ocultas; solo storyboards y GIF continuan en segundo plano.
- La salida AVIF depende del navegador y puede no estar disponible en Safari y Firefox.
- El repositorio muestra cero descargas y no declara idiomas ni pipeline, lo que limita la evidencia de uso y mantenimiento por terceros.
- Al ejecutarse en el navegador, el rendimiento depende del equipo del usuario y de la carga del sistema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PoopMan333/Video_Tools
- Captura de la interfaz del recortador: https://huggingface.co/PoopMan333/Video_Tools/resolve/main/images/screenshot%201.PNG
- Captura de ajustes de FPS, recorte y redimensionado: https://huggingface.co/PoopMan333/Video_Tools/resolve/main/images/screenshot%202.PNG
- Captura de anadido manual de fotogramas clave: https://huggingface.co/PoopMan333/Video_Tools/resolve/main/images/screenshot%203.PNG
- Ejemplo de storyboard 3x3: https://huggingface.co/PoopMan333/Video_Tools/resolve/main/images/storyboard%20output%20example.png
