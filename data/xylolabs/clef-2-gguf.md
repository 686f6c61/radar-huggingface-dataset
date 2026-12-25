# Xylolabs/clef-2-GGUF

## Resumen

Clef-2 es un modelo de decision multimodal desarrollado por Cloudflare sobre una columna vertebral Qwen4-35B-A3B en BF16, que incluye su codificador de vision. En lugar de generar texto libre, recibe un estado (texto, JSON, imagenes o video) junto con un esquema de preguntas tipadas y devuelve, en una sola pasada hacia delante, probabilidades para todas las opciones permitidas de cada pregunta mediante una cabeza de esquema conjunta que puntua todas las preguntas de forma simultanea.

La relevancia actual reside en que elimina por completo el parseo de salidas y la generacion libre en tareas de decision estructurada: una softmax por pregunta sobre los logits de las opciones permitidas produce probabilidades calibradas y decisiones verificables. La variante publicada por Xylolabs en este repositorio es una cuantizacion GGUF para ejecucion en llama.cpp con pesos derivados del lanzamiento oficial de Cloudflare, pensada para despliegue local y en servidores con memoria limitada.

Este repositorio, `Xylolabs/clef-2-GGUF`, cuenta con 55.518.065.792 parametros segun los metadatos del Hub, un tamano de repositorio de 216,5 GB, esta etiquetado como `image-text-to-text` con soporte conversacional y endpoints compatibles, y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con columna vertebral Qwen4-35B-A3B (MoE) mas cabeza de esquema conjunta (joint schema head) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la guia de `llama-server` usa `-c 32768`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (imatrix) |
| Idiomas soportados | no disponible (la suite de evaluacion cubre ingles, chino y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors BF16); el proyector de vision se distribuye aparte como `mmproj-clef-2-Q8_0.gguf` |

## Arquitectura y entrenamiento

Clef-2 se compone de dos piezas. La columna vertebral es Qwen4-35B-A3B en BF16, incluido su codificador de vision, integrada con el tokenizer y el procesador nativos de Qwen4 para imagenes y video. Sobre ella se situa una cabeza de esquema conjunta (`joint_head.safetensors`, acompanada de `joint_head_config.json`): un transformer que lee los estados ocultos finales de todos los tokens y los embeddings de salida de la columna vertebral, y puntua de forma conjunta las opciones de todas las preguntas del esquema. La salida es un logit por opcion permitida; aplicando una softmax por pregunta se obtienen probabilidades. No hay generacion libre ni parseo de texto.

La cuantizacion de Xylolabs se ha realizado con imatrix a partir de los pesos del lanzamiento de Cloudflare (revision `0fe0dd34811ce7402715d7f37ea48ae3147394df`). Los proyectores de vision y la cabeza de decision original en BF16 se mantienen como ficheros separados, y el runtime Python incluido (`joint_schema_model.py`) se encarga de la codificacion de registros, el batching, `load_release_model` y la interfaz `systemone`. El numero de tokens de entrenamiento, la composicion del dataset y si se empleo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Decision estructurada multimodal: acepta un estado en texto, JSON, imagenes o video y devuelve probabilidades sobre las opciones permitidas de cada pregunta tipada.
- Tipos de pregunta soportados: `choice` (devuelve opcion seleccionada, confianza y probabilidades por opcion), `score` (puntuacion esperada, confianza, leyenda y probabilidades por nivel) y `noul` (probabilidad de verdadero).
- Puntuacion conjunta de multiples preguntas en una sola pasada hacia delante, sin generacion de texto ni parseo de salida.
- Interfaz de API Jev/SystemOne: `systemone` acepta un cuerpo `POST /v1/systemone` y devuelve `model`, `answers` indexadas por ID de pregunta y `usage`.
- Soporte de vision (imagenes) y video a traves del procesador Qwen4 y del proyector `mmproj-clef-2-Q8_0.gguf`.
- Ejecucion en llama.cpp con `llama-server`, con endpoints compatibles.
- Capacidades multilingues: la suite de decision en texto y JSON cubre 75 registros en ingles, chino y coreano.
- No soporta tool calling, agentes ni razonamiento multi-paso segun la informacion disponible.

## Casos de uso

- Validacion de facturas y documentos administrativos: se pasa la factura como JSON o imagen y un esquema con preguntas `choice` y `noul` ("estado", "importe supera 1000 USD"); la salida son probabilidades calibradas por opcion, lo que permite fijar umbrales de confianza y derivar revision humana.
- Moderacion y triaje de contenido multimedia: clasificar imagenes o videos mediante preguntas tipadas con opciones cerradas, sin riesgo de salidas malformadas, al puntuar todas las preguntas en una unica pasada.
- Enrutamiento de tickets en soporte: mapear un estado JSON con metadatos del ticket a categorias y prioridades con probabilidades por opcion, integrable en un sistema de colas por umbral de confianza.
- Extraccion de decisiones en pipelines RPA: sustituir reglas o prompts con parseo por un esquema tipado (`choice`, `score`, `noul`) cuya salida es directamente consumible, reduciendo fallos de formato.
- Control de calidad en inspeccion visual industrial: alimentar imagenes de producto con preguntas de niveles (`score`) para obtener puntuacion esperada y probabilidades por nivel, desplegando en local con llama.cpp en GPUs de memoria media.
- Evaluacion de estados de formularios o registros estructurados: comprobar coherencia entre campos JSON y criterios definidos por varias preguntas evaluadas conjuntamente, aprovechando que la cabeza comparte contexto entre preguntas.
- Analisis de video en borde o entornos aislados: al estar en GGUF y ejecutarse en llama.cpp, permite clasificacion con video o imagenes sin depender de servicios en la nube.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs corresponden a una suite de decision en texto y JSON de 75 registros en ingles, chino y coreano, con divergencia KL frente a la referencia y acierto de decision:

| Cuantizacion | GB | Wiki KL | Chat KL | Held KL | Mean KL | Decision KL | Misma opcion top | Brecha media de prob. | Decisiones correctas |
|---|---|---|---|---|---|---|---|---|---|
| Xylolabs Q8_0 | 59,078 | 0,043894 | 0,064434 | 0,044541 | 0,050956 | 0,004893 | 98,77% | 0,006080 | 79/81 |
| Xylolabs Q6_K | 50,821 | 0,056144 | 0,082000 | 0,057095 | 0,065080 | 0,006265 | 97,53% | 0,006328 | 79/81 |
| Xylolabs Q5_K_M | 40,152 | 0,066887 | 0,086345 | 0,068001 | 0,073744 | 0,007662 | 97,53% | 0,007047 | 78/81 |
| Xylolabs Q4_K_M | 32,898 | 0,085686 | 0,091158 | 0,088593 | 0,088479 | 0,015594 | 95,06% | 0,008053 | 77/81 |
| Xylolabs IQ4_XS | 31,462 | 0,097960 | 0,109181 | 0,100478 | 0,102540 | 0,015826 | 96,30% | 0,007219 | 77/81 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generalistas. Las condiciones de medida y la comparativa de tamanos se remiten a `BENCHMARKS.md` en el propio repositorio.

## Requisitos de hardware

- VRAM estimada segun el tamano del fichero de pesos de cada cuantizacion: aproximadamente 31,5 GB (IQ4_XS), 32,9 GB (Q4_K_M), 40,2 GB (Q5_K_M), 50,8 GB (Q6_K) y 59,1 GB (Q8_0), mas el proyector de vision `mmproj-clef-2-Q8_0.gguf` y la memoria de contexto (la guia usa `-c 32768`).
- Ninguna de las cuantizaciones disponibles cabe en GPU de consumo tipo RTX 4090 (24 GB) sin descarga parcial a CPU; serian necesarios 31 GB o mas de VRAM dedicada para la variante menor.
- GPU de datacenter recomendadas: A100 80 GB u H100 80 GB para Q8_0 y Q6_K con margen de contexto; A100 40 GB o similares en el limite para Q4_K_M e IQ4_XS.
- Opciones de despliegue: llama.cpp (`llama-server -hf Xylolabs/clef-2-GGUF:Q4_K_M -c 32768`, con llama.cpp b13681 o posterior), descarga automatica del proyector de vision con `-hf`, y el runtime Python `joint_schema_model` con `load_release_model(path, device="cuda", offload_ngram_to_cpu=True)` para ejecucion directa. SGLang figura como "proximamente".
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Naturaleza de la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 (Cloudflare, base) | 55.518.065.792 segun metadatos del Hub | no disponible | Decision multimodal con esquema tipado | Apache-2.0 | Hugging Face (`Cloudflare/clef-2`), BF16 en safetensors |
| Clef-2 GGUF (este repositorio) | 55.518.065.792 | no disponible | Decision multimodal con esquema tipado | Apache-2.0 | Hugging Face (`Xylolabs/clef-2-GGUF`), GGUF Q8_0 a IQ4_XS |
| Clef (Cloudflare) | no disponible | no disponible | Decision multimodal con esquema tipado; mismas interfaces Python y Jev/SystemOne | no disponible | Hugging Face (`Cloudflare/clef`) |

No se dispone de modelos comparables de la misma categoria y tamano con datos verificables en la informacion proporcionada; los dos alcances citados comparten arquitectura e interfaz y difieren en formato de pesos y cuantizacion.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni respuestas fuera de las opciones permitidas del esquema; las aplicaciones que requieran generacion conversacional no son compatibles.
- La calibracion y la fidelidad de las probabilidades dependen de la cuantizacion: la divergencia KL media pasa de 0,051 en Q8_0 a 0,103 en IQ4_XS, y el acierto de decision baja de 79/81 a 77/81.
- El repo publica solo la columna vertebral en GGUF; los proyectores de vision y la cabeza de decision original en BF16 son ficheros separados y deben gestionarse aparte.
- Requiere el tokenizer fijado al lanzamiento original y el runtime Python incluido (`joint_schema_model.py`); no se garantiza compatibilidad con otras tuberias de inferencia o con otras versiones del tokenizer.
- Idiomas soportados no declarados: la evidencia empirica se limita a ingles, chino y coreano en la suite de 75 registros; el rendimiento en castellano no esta verificado.
- Requisitos de memoria elevados para uso en GPU de consumo: incluso la cuantizacion menor ronda 31 GB.
- Sesgos conocidos y riesgo de alucinacion: no se documentan sesgos en la informacion proporcionada; el riesgo de alucinacion se traslada al de calibracion, esto es, la cabeza puede asignar probabilidad alta a una opcion errónea cuando el estado de entrada es ambiguo, por lo que conviene fijar umbrales de confianza.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben cumplirse las condiciones de las licencias de los componentes subyacentes (columna vertebral Qwen4-35B-A3B y tokenizer de Qwen4) que no se detallan en la informacion proporcionada.
- La integracion con SGLang no esta disponible ("coming soon"), lo que limita las opciones de servido de alto rendimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Revision de pesos empleada: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Clef (version anterior): https://huggingface.co/Cloudflare/clef
- Columna vertebral: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks: `BENCHMARKS.md` en el repositorio
- Imagenes de resultados: https://huggingface.co/Xylolabs/clef-2-GGUF/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/Xylolabs/clef-2-GGUF/resolve/main/accuracy-top1-dark.png
