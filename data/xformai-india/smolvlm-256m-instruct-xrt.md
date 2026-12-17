# XformAI-india/SmolVLM-256M-Instruct-xrt

## Resumen

SmolVLM-256M-Instruct-xrt es una conversion del modelo multimodal SmolVLM-256M-Instruct de HuggingFaceTB al formato `.xrt`, el runtime de inferencia on-device de XformAI. El paquete resultante empaqueta en un unico fichero el modelo de lenguaje, el codificador de imagen y el tokenizador, con el objetivo de ejecutar tareas de vision-lenguaje directamente en dispositivos moviles sin necesidad de infraestructura en la nube.

El modelo base es un VLM de 256 millones de parametros que acepta texto e imagenes como entrada y genera texto. La conversion realizada por XformAI-india no reentrena los pesos: parte del checkpoint publicado en Hugging Face y unicamente varia el numero de bits por peso entre los distintos ficheros (de 16 a 3 bits). Se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 1,6 GB en total.

Su relevancia actual radica en que demuestra que un VLM de este tamano puede ejecutarse en un telefono de gama media (MediaTek Dimensity 1200) a velocidades de 75 a 156 tokens/s en CPU, con ficheros que van de 186 MB a 515 MB, lo que abre la puerta a aplicaciones de vision por computador en el dispositivo con requisitos de memoria muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: SmolVLM-256M-Instruct, VLM) |
| Parametros totales | 256M (segun nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (formato .xrt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .xrt (single-file pack: LM + encoder de imagen + tokenizador) |

## Arquitectura y entrenamiento

No se proporcionan detalles sobre la arquitectura interna del modelo base en la informacion disponible. Por el nombre y la naturaleza del modelo (SmolVLM-256M-Instruct), se trata de un modelo vision-lenguaje que procesa texto e imagenes y genera texto, pero no se especifica si usa transformer, atencion lineal u otra variante. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

En cuanto a la conversion, XformAI-india indica que los pesos son los de Hugging Face, convertidos directamente desde el checkpoint publicado, sin reentrenamiento. La unica diferencia entre los ficheros es el numero de bits por peso. El pack de 16 bits elige el mismo token que la libreria `transformers` en las 31 posiciones probadas sobre tres tamanos de imagen. La cuantizacion a 3 bits se redondea con calibracion y es la mas debil de las seis variantes en respuestas largas. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto a partir de imagenes y texto (image captioning, VQA basico).
- Descripcion de imagenes: el ejemplo de la model card muestra respuestas como "A red apple sits on a wooden table." o "In this image we can see an apple on the wooden surface."
- Procesamiento de imagenes de 512x512 (lectura en aproximadamente 1,2 s en el telefono de referencia; 2,7 s en 16 bits).
- Ejecucion on-device en CPU de telefono (MediaTek Dimensity 1200, cuatro hilos) y tambien en GPU del telefono, aunque esta no resulta mas rapida para un modelo de este tamano.
- Chat mediante CLI (`xrt ... chat`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio ni capacidades multilingues especificas.

## Casos de uso

- Descripcion automatica de imagenes en aplicaciones moviles: el modelo puede generar una frase descriptiva de una foto capturada por el usuario directamente en el telefono, sin enviar la imagen a un servidor, gracias a ficheros de 186-515 MB y velocidades de 75-156 tokens/s en CPU.
- Accesibilidad para personas con discapacidad visual: integrado en una app de camara, el modelo puede narrar en voz alta lo que aparece en la escena (por ejemplo, "A red apple sits on a wooden table.") con latencia de lectura de imagen de aproximadamente 1,2 s.
- Clasificacion y etiquetado de fotos en galerias locales: procesar lotes de imagenes en el dispositivo para generar titulos o etiquetas sin coste de API ni conexion a internet.
- Asistente de inventario o comercio minorista: fotografiar un producto y obtener una descripcion textual para rellenar fichas de catalogo, usando el pack q8 (261 MB) como compromiso entre calidad y tamano.
- Verificacion visual en campo: tecnicos que fotografian equipos o instalaciones y reciben una descripcion textual inmediata en un dispositivo sin conectividad, aprovechando la ejecucion 100% local.
- Prototipado de pipelines VLM en entornos con recursos limitados: investigadores que necesitan evaluar un VLM de 256M en hardware de bajo consumo antes de escalar a modelos mayores, con la ventaja de que el pack q16 reproduce las decisiones de `transformers` en las pruebas realizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de velocidad y calidad cualitativa:

| Fichero | Bits/peso | Tamano | Velocidad en telefono (tokens/s) | Respuesta a foto de manzana |
|---|---|---|---|---|
| q16 | 16 | 515 MB | 75 | "In this image we can see an apple on the wooden surface." |
| q8 | 8 | 261 MB | 156 | La misma respuesta que q16 |
| q6 | 6 | 240 MB | 156 | "In this image we can see an apple." |
| q5 | 5 | 219 MB | 155 | "In this image we can see an apple." |
| q4 | 4 | 199 MB | 133-156 | "A red apple sits on a wooden table." |
| q3 | 3 | 186 MB | 139 | "A red apple is on a wooden surface." (la mas debil en respuestas largas) |

Mediciones realizadas en un MediaTek Dimensity 1200, cuatro hilos, en CPU. La lectura de una imagen de 512x512 tarda aproximadamente 1,2 s (2,7 s en el pack de 16 bits).

## Requisitos de hardware

- VRAM/memoria: entre 186 MB (q3) y 515 MB (q16) para los pesos; el pack q8 ocupa 261 MB y el q4 199 MB.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo esta orientado a ejecucion en CPU de telefono (MediaTek Dimensity 1200 como referencia) y tambien funciona en la GPU del telefono, aunque no es mas rapida para este tamano.
- Cabe en cualquier GPU consumer actual (RTX 4090, etc.) con enorme margen, aunque el runtime `.xrt` esta pensado para on-device.
- Opciones de despliegue: runtime XRT de XformAI mediante CLI (`xrt <fichero>.xrt chat ...`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 75 tokens/s en q16 y 133-156 tokens/s en q4-q8 sobre Dimensity 1200; lectura de imagen 512x512 en ~1,2 s (2,7 s en q16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| SmolVLM-256M-Instruct-xrt (este) | 256M | no disponible | Apache 2.0 | .xrt, runtime XRT on-device | Cuantizado de 16 a 3 bits, optimizado para movil |
| SmolVLM-256M-Instruct (base, HuggingFaceTB) | 256M | no disponible | Apache 2.0 | safetensors, `transformers` | Checkpoint original sin cuantizar |
| Otros VLM de ~250M-500M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alulcinacion: no se reporta evaluacion cuantitativa; el modelo base es de 256M de parametros, por lo que cabe esperar limitaciones en tareas de razonamiento complejo.
- La cuantizacion a 3 bits (q3) es la variante mas debil en respuestas largas, segun el propio autor.
- No se documentan idiomas soportados; las respuestas de ejemplo estan en ingles.
- La longitud de contexto no esta disponible.
- El formato `.xrt` es propietario del runtime XRT de XformAI, por lo que el modelo no es directamente portable a otros motores de inferencia sin reconversion.
- El modelo base y la conversion se distribuyen bajo Apache 2.0, lo que permite uso comercial, pero conviene verificar los terminos del runtime XRT por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La ejecucion en la GPU del telefono no aporta ventaja de velocidad para este tamano de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XformAI-india/SmolVLM-256M-Instruct-xrt
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
