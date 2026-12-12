# rkv1990/Unlimited-SVG

## Resumen

Unlimited SVG Works es un modelo multimodal especializado en vectorizacion de imagenes: recibe una imagen raster y genera un SVG editable como texto. Lo desarrolla rkv1990 (repositorio del proyecto en GitHub bajo el usuario rajiv-cse-iitb) y se distribuye en Hugging Face con licencia MIT. El modelo resuelve un problema concreto: convertir diagramas, capturas de pantalla, graficos, ilustraciones y planos CAD en vectores editables, algo que las herramientas tradicionales de trazado automatico hacen con calidad limitada en contenido con texto fino o trazos delgados.

La arquitectura se construye sobre DeepSeek-OCR: un codificador visual (DeepEncoder) que comprime una imagen de 2048 x 2048 en 1024 tokens de vision, preservando texto pequeno, trazos finos y coordenadas espaciales, y un decodificador de mezcla de expertos (MoE) que activa aproximadamente 0,5 mil millones de parametros por token. El modelo completo tiene 2.934.734.080 parametros (unos 2,93 mil millones) y un tamano de repositorio de 5,6 GB.

Su relevancia practica esta en que la salida SVG es texto y puede alcanzar decenas de miles de tokens en imagenes complejas, lo que hace necesario un decodificador eficiente en generacion larga. El modelo se puede desplegar localmente tanto con Transformers como con vLLM, y el repositorio incluye ademas una interfaz web local con soporte de CPU y pesos GGUF mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificador visual DeepEncoder (base DeepSeek-OCR) y decodificador de mezcla de expertos (MoE) |
| Parametros totales | 2.934.734.080 (aproximadamente 2,93 mil millones) |
| Parametros activos | Aproximadamente 0,5 mil millones por token (decodificador MoE) |
| Longitud de contexto | No disponible (la generacion de ejemplo usa max_new_tokens=30000; el contexto del modelo no se especifica) |
| Tipos de cuantizacion | GGUF (soportado via llama.cpp con llama-mtmd-cli); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers y vLLM) y GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-OCR y conserva su diseno de dos componentes. El codificador visual DeepEncoder procesa una imagen de 2048 x 2048 y la comprime en 1024 tokens de vision, con el objetivo explicito de preservar detalles finos como texto pequeno, trazos delgados y coordenadas espaciales, algo critico para reconstruir geometria en SVG. El decodificador es de tipo mezcla de expertos y activa aproximadamente 0,5 mil millones de parametros por token, lo que reduce el coste computacional por token generado y hace viable una generacion de decenas de miles de tokens en hardware local.

El preprocesado recomendado es un lienzo cuadrado de 2048 x 2048: se redimensiona el lado largo a 2048 pixeles manteniendo la relacion de aspecto y se centra la imagen sobre un fondo gris, sin mosaico (tiling). Los pixeles transparentes deben componerse sobre blanco antes de la inferencia para evitar que se vuelvan negros. La decodificacion por defecto en los ejemplos de Transformers y vLLM es greedy; para CAD, diagramas y graficos se recomienda temperatura baja (0 a 0,3) para mantener consistencia exacta del detalle, mientras que para escenas naturales y fotos una temperatura de 0,5 a 0,8 reduce bucles repetitivos y favorece trazos mas variados. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Conversion de imagen a SVG editable: genera codigo SVG como texto a partir de una imagen raster de entrada.
- Vectorizacion de contenido tecnico: orientado a diagramas, ilustraciones, capturas de pantalla, graficos y planos CAD.
- Preservacion de detalle fino: el codificador esta disenado para retener texto pequeno, trazos delgados y coordenadas espaciales.
- Generacion de secuencias largas: la salida SVG puede alcanzar decenas de miles de tokens en imagenes complejas, con ejemplos que fijan max_new_tokens en 30000.
- Validacion de XML: el ejemplo de inferencia valida el XML generado antes de escribir el fichero output.svg.
- Control de decodificacion por temperatura: permite ajustar el equilibrio entre fidelidad exacta (temperatura baja) y variedad de trazos (temperatura alta).
- Soporte de multiples tamanos de lienzo: la interfaz web admite lienzos de 512, 640, 1024 y 2048 pixeles.
- Despliegue multimodal: soporte de Transformers, vLLM y llama.cpp (GGUF) con llama-mtmd-cli.
- Capacidades multilingues: no disponibles.
- Tool calling, function calling y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Digitalizacion de planos CAD: el modelo convierte imagenes de planos en SVG editable con temperatura baja (0 a 0,3) para mantener la consistencia exacta de cotas, lineas y simbolos, lo que permite despues editar la geometria en herramientas vectoriales.
- Conversion de diagramas tecnicos a formato editable: diagramas de flujo, esquemas de red o arquitecturas de software se transforman en SVG que se puede retocar en Inkscape o Illustrator, aprovechando la preservacion de texto pequeno del codificador.
- Vectorizacion de graficos y charts para publicacion: capturas de graficos estadisticos se convierten en vectores escalables aptos para informes y articulos, evitando la perdida de calidad del raster al imprimir.
- Reconstruccion de capturas de interfaz: capturas de pantalla de aplicaciones se transforman en SVG para documentacion tecnica o para reconstruir mockups editables, con la ventana de 2048 x 2048 y sin mosaico como preprocesado recomendado.
- Ilustraciones y arte vectorial: para escenas naturales o fotos se puede subir la temperatura a 0,5-0,8 para reducir bucles repetitivos y obtener trazos mas variados, util en flujos creativos que parten de una imagen de referencia.
- Servicio local de vectorizacion con interfaz web: el repositorio incluye un servidor FastAPI (uvicorn web_app:app) que permite subir imagenes y descargar el SVG generado, con despliegue en CPU y pesos GGUF mediante llama.cpp, adecuado para entornos sin GPU.
- Procesamiento por lotes con vLLM: el script infer_vllm.py permite servir el modelo con --trust-remote-code y procesar varias imagenes en un pipeline de conversion, con limite de 30000 tokens por generacion.
- Integracion en pipelines de documentacion: la salida SVG es texto, por lo que se puede versionar en Git y validar el XML de forma automatica antes de publicarlo, encajando en flujos de CI que comprueben la integridad del SVG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 2,93 mil millones de parametros totales y unos 0,5 mil millones activos por token, los pesos en safetensors ocupan aproximadamente 5,6 GB en el repositorio; en fp16 el modelo completo ronda los 5,9 GB, y las versiones GGUF cuantizadas reducen esa cifra de forma significativa.
- GPU recomendadas: no se especifican en la model card. Por tamano, una GPU con 8-16 GB de VRAM deberia poder alojar el modelo en fp16 o cuantizado; para el procesado de lienzos de 2048 x 2048 y generaciones de hasta 30000 tokens conviene disponer de margen adicional de memoria.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion GGUF; la model card no confirma modelos concretos.
- Opciones de despliegue: Transformers (torch 2.6.0, transformers 4.46.3, tokenizers 0.20.3), vLLM con --trust-remote-code, llama.cpp mediante llama-mtmd-cli para GGUF, y una interfaz web local con FastAPI y uvicorn que puede ejecutarse en CPU.
- Latencia y throughput: no disponibles. La model card advierte que las imagenes complejas pueden requerir generaciones largas y que un presupuesto de tokens insuficiente produce SVG incompletos.
- Memoria RAM: la interfaz web en CPU requiere RAM suficiente para el formato de modelo y el tamano de lienzo elegidos; un lienzo de 512 pixeles consume bastante menos memoria que los mayores.
- Entorno: x86-64 Linux, Python 3.12 y uv para la instalacion de dependencias fijadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. Como referencia estructural, el modelo se construye sobre DeepSeek-OCR, del que hereda el codificador DeepEncoder y el esquema de compresion de imagen a tokens de vision; sin embargo, no se aportan cifras comparativas de rendimiento frente a ese u otros modelos de vectorizacion.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Unlimited SVG | 2,93 mil millones (0,5 mil millones activos) | No disponible | MIT | Imagen a SVG sobre DeepSeek-OCR |
| DeepSeek-OCR | No disponible en la informacion | No disponible | No disponible en la informacion | OCR y compresion visual |
| Alternativas de vectorizacion | No disponible | No disponible | No disponible | Trazado raster a vector |

## Limitaciones y advertencias

- La calidad de salida depende de la imagen de entrada, el tamano de lienzo, la memoria disponible y los ajustes de decodificacion; no hay garantia de resultados completos.
- Las imagenes complejas pueden requerir generaciones muy largas; con un presupuesto de tokens insuficiente el modelo puede producir un SVG incompleto.
- Es obligatorio validar el SVG generado antes de usarlo en produccion; el ejemplo de inferencia incluye validacion de XML por este motivo.
- El preprocesado es estricto: hay que redimensionar el lado largo a 2048 pixeles, centrar sobre fondo gris sin mosaico y componer la transparencia sobre blanco para evitar que los pixeles transparentes se vuelvan negros.
- En contenido que exige exactitud (CAD, diagramas, graficos) hay que mantener temperatura baja (0 a 0,3); temperaturas altas pueden introducir variaciones no deseadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion; la generacion es texto SVG y puede contener elementos incorrectos o incompletos.
- Idiomas soportados: no disponibles.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones de los componentes base (DeepSeek-OCR) de los que deriva el modelo.
- La interfaz web se enlaza por defecto solo a localhost; exponerla en red requiere --host 0.0.0.0 y controles de firewall y acceso.
- Los ficheros subidos y los trabajos generados se almacenan en un directorio temporal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rkv1990/Unlimited-SVG
- Repositorio del proyecto en GitHub: https://github.com/rajiv-cse-iitb/Unlimited-SVG
- Ejemplo de inferencia con Transformers: https://github.com/rajiv-cse-iitb/Unlimited-SVG/blob/main/infer_hf.py
- Ejemplo de inferencia con vLLM: https://github.com/rajiv-cse-iitb/Unlimited-SVG/blob/main/infer_vllm.py
- Interfaz web local: http://127.0.0.1:8000 (servida localmente con uvicorn web_app:app)
