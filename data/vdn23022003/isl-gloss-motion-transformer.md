# vdn23022003/ISL-Gloss-Motion-Transformer

## Resumen

ISL-Gloss-Motion-Transformer es una preview de investigacion de vdn23022003 que convierte frases en ingles en movimiento esqueletico de lengua de signos india (ISL). El sistema combina un encoder de frases, un decoder de movimiento por palabras, modulos de timing, transiciones, refinamiento de manos y suavizado de movimiento, y una prediccion de landmarks faciales. Se distribuye como checkpoint de PyTorch acompanado de scripts de inferencia y una interfaz web para comparar dos ordenes de glosa.

El proyecto no es un modelo de traduccion cerrado: usa Stanza para analizar el ingles y un conjunto de reglas para proponer una glosa candidata, mientras que ambos ordenes evaluados comparten los mismos pesos de movimiento. Incluye vocabulario general, banca, salud y ferrocarriles. La comparacion se genera a 2560x1440, 30 fps y velocidad 0,65x, con MP4 y JSON comprimido de landmarks para cada lado.

Es relevante como base de investigacion para generacion de movimiento signado a partir de texto, pero no como interprete de produccion: el propio autor advierte de que la calidad del signo, el timing y las expresiones faciales requieren revision por usuarios fluentes en ISL y no se declara precision de traduccion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de movimiento esqueletico con encoder de frases, decoder de movimiento por palabras, timing, transiciones, refinamiento de manos, suavizado y prediccion de landmarks faciales |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | checkpoint de PyTorch; salida en MP4 y JSON lines comprimido con gzip |

## Arquitectura y entrenamiento

El modelo se presenta como un sistema de generacion de movimiento compuesto por varias etapas: un encoder de frases, un decoder de movimiento por palabras, modulos de timing y transiciones, refinamiento de manos, suavizado del movimiento y prediccion de landmarks faciales. Los dos ordenes de comparacion utilizan los mismos pesos de movimiento. El analisis linguistico del ingles se apoya en Stanza y en reglas que proponen una glosa candidata.

La model card no detalla el numero de parametros, los datos de entrenamiento, el volumen de tokens, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. Tampoco se describe una innovacion de inferencia como decodificacion especulativa o attention lineal. El autor indica que el proyecto referencia materiales de ISLRTC y GloSL-ISL, pero que los videos fuente, la galeria de verificacion y los pesos linguisticos de terceros estan excluidos de esta exportacion.

## Capacidades

- Generacion de movimiento esqueletico de lengua de signos india a partir de una frase en ingles.
- Encoder de frases y decoder de movimiento por palabras con modulos de timing y transiciones.
- Refinamiento de manos y suavizado de movimiento.
- Prediccion de landmarks faciales.
- Analisis del ingles con Stanza y propuesta de glosa mediante reglas.
- Comparacion de dos ordenes de glosa con lineas de tiempo independientes, MP4 y JSON lines comprimido con gzip.
- Interfaz web para visualizar la comparacion y descargar ambos ficheros de landmarks.
- Cobertura declarada de vocabulario general, banca, salud, ferrocarriles y gramatica.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Investigacion en generacion de movimiento signado: el checkpoint permite generar secuencias esqueleticas desde frases cortas y comparar dos ordenes de glosa con los mismos pesos de movimiento, util para estudiar timing y transiciones.
- Prototipado de interfaces de accesibilidad: la interfaz web y los ficheros de landmarks permiten revisar visualmente una frase y sus dos ordenes de glosa antes de integrar el flujo en una aplicacion.
- Evaluacion cualitativa con usuarios fluentes en ISL: la salida en MP4 a 30 fps y 0,65x facilita que signantes revisen calidad de signo, timing y expresiones faciales.
- Analisis linguistico asistido: Stanza y las reglas de glosa permiten examiner como se segmenta una frase inglesa en terminos conocidos y como se asignan tokens de movimiento, con un limite declarado de 40 motion tokens.
- Generacion de datasets sinteticos de landmarks: el JSON lines comprimido con gzip y los landmarks faciales permiten alimentar pipelines de investigacion que necesiten secuencias esqueleticas anotadas.
- Demostracion academica de traduccion ingles-ISL: el proyecto sirve para ensenar el pipeline completo, desde el analisis con Stanza hasta el refinamiento de manos y el suavizado, sin presentarlo como interprete fiable.
- Estudio de terminologia sectorial: la cobertura declarada de banca, salud y ferrocarriles permite probar frases de esos dominios dentro del limite de una frase corta y vocabulario conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card no indica numero de parametros ni requisitos de memoria.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: ejecucion local con Python 3.11 o superior en un entorno virtual, instalacion de `requirements.txt`, `inference.py` para inferencia por linea de comandos y `app.py` para la interfaz web; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Dependencias y recursos: el primer uso descarga recursos de Stanza para ingles; para uso offline se debe definir `ISL_STANZA_DIR` con una carpeta preparada que contenga `resources.json` y `en`. El repositorio ocupa 0,0 GB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de traduccion a lengua de signos ni de generacion de movimiento esqueletico.

## Limitaciones y advertencias

- Uso previsto restringido a una frase corta con terminos conocidos en ambos ordenes y un maximo de 40 motion tokens.
- Los terminos desconocidos o las construcciones no soportadas pueden impedir la comparacion.
- Los dos ordenes de glosa pueden coincidir.
- Las reglas del ingles solo producen una glosa candidata.
- La calidad del signo, el timing y las expresiones faciales requieren revision por usuarios fluentes en ISL.
- No se declara precision de traduccion independiente.
- No debe usarse como interprete para decisiones criticas.
- La galeria de verificacion no esta incluida en esta exportacion.
- Los videos fuente, la galeria y los pesos linguisticos de terceros estan excluidos.
- El autor recomienda mantener en privado la revision de derechos de redistribucion de datos de entrenamiento, modelo y codigo.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- El idioma declarado es ingles; no se documenta soporte multilingue.
- La salida se guarda en un directorio temporal y debe copiarse para conservarla.

## Enlaces

- Hugging Face: https://huggingface.co/vdn23022003/ISL-Gloss-Motion-Transformer
- Paper: no disponible
- Blog: no disponible
- Repositorio de codigo adicional: no disponible
- Demo: no disponible
- Referencias citadas en la model card: materiales de ISLRTC y GloSL-ISL, sin enlaces proporcionados
