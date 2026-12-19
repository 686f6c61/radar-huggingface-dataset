# shafire/SpectraMind-v2

## Resumen

SpectraMind v2 es un ajuste fino (fine-tune) del modelo Qwen4 35B-A3B de Qwen, desarrollado por Shafaet Brady Hussain (usuario shafire) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, orientado a investigacion local en matematicas cuanticas, respuestas concisas y verificacion de evidencias. El modelo se distribuye como un unico archivo GGUF de 30,13 GB para su uso con llama.cpp.

El ajuste se realizo mediante LoRA sobre los pesos base de Qwen4 35B-A3B y se empaqueto junto con una plantilla de chat personalizada (research-template.jinja) que incorpora notas condicionales e instrucciones por defecto. El autor lo presenta como un LLM de investigacion para uso local, con enfasis en calculos de mecanica cuantica, extraccion exacta de datos y comprobacion de resultados fuera del modelo mediante calculadoras Python opcionales.

Su relevancia actual radica en que demuestra un flujo de trabajo de ajuste fino eficiente (LoRA) sobre un modelo MoE grande, empaquetado para inferencia local en hardware de consumo (probado en una RTX 3050 de 8 GB con 32 GB de RAM del sistema), con evaluaciones pareadas publicadas en Zenodo y artefactos reproducibles en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, basada en Qwen4 35B-A3B |
| Parametros totales | 35.000 millones (nombre del modelo base); el Hub reporta 56.376.690.560 valores almacenados en el GGUF (incluye embeddings y bloque extra de prediccion) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 4.096 tokens probados; contextos mayores en metadatos sin verificar |
| Tipos de cuantizacion | GGUF UD-IQ3_S (unica cuantizacion publicada, 30,13 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), un unico archivo con pesos y tokenizer embebidos |

## Arquitectura y entrenamiento

SpectraMind v2 se basa en Qwen4 35B-A3B, un modelo MoE con unos 35.000 millones de parametros totales de los que aproximadamente 3.000 millones estan activos por token. El desglose reportado en la model card indica que 35,04B de valores residen fuera del gran embedding de n-gramas y del bloque extra de prediccion, 20,48B corresponden al embedding y 0,86B al bloque 40, sumando 56.376.690.560 valores almacenados en total (coincidente con el GGUF de Unsloth del mismo modelo base). El ajuste fino se realizo mediante LoRA sobre los pesos originales y se empaqueto en un unico GGUF con cuantizacion UD-IQ3_S de 30.130.816.192 bytes.

La innovacion principal no reside en la arquitectura sino en el procedimiento de ajuste y evaluacion: el autor publica una evaluacion pareada en Zenodo que separa el efecto de la plantilla de chat (research-template.jinja, unos 16 KB) del efecto del ajuste LoRA, comparando pesos originales con y sin plantilla frente a los pesos ajustados. La plantilla incorpora notas condicionales e instrucciones por defecto que se pierden si el cliente la sustituye. El modelo requiere una build de llama.cpp con soporte `qwen4exp` y el template Jinja activado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; el autor indica que los archivos de entrenamiento y desarrollo se mantienen separados y son accesibles bajo solicitud de colaboracion.

## Capacidades

- Generacion de texto en ingles con respuestas concisas y orientadas a investigacion.
- Razonamiento matematico aplicado a mecanica cuantica y calculos cientificos (el autor cita ejemplos de comparacion de triples QKE y curvas de respuesta).
- Extraccion exacta de datos (24/24 en la prueba de extraccion reportada).
- Verificacion de evidencias y comprobacion de calculos fuera del modelo mediante calculadoras Python opcionales (Windows Research Lab con seis calculadoras y cifrado de doble clave para cuadernos guardados).
- Modo de razonamiento configurable: la opcion `--reasoning-effort` permite valores `off` o `high` en clientes compatibles; la model card menciona etiquetas think para el razonamiento extendido.
- Uso como servidor local compatible con la API de endpoints (`llama-server` con `--jinja`, `--parallel 1`, `--fit on`).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Investigacion en mecanica cuantica: el modelo responde preguntas sobre triples QKE, productos eta-Q y theta-Q, y curvas de respuesta, con respuestas concisas y verificables; es adecuado porque el ajuste se centro especificamente en matematicas cuanticas y el autor publica ejemplos de evaluacion reproducibles.
- Extraccion estructurada de datos cientificos: la prueba de extraccion exacta (24/24) lo hace util para convertir fragmentos de articulos o notas en campos estructurados; la plantilla embebida impone el formato de salida.
- Verificacion de calculos en cuadernos de investigacion: el Windows Research Lab opcional incluye seis calculadoras Python y cifrado de doble clave, de modo que el modelo actua como asistente mientras los calculos se comprueban fuera del modelo, reduciendo el riesgo de alucinacion numerica.
- Despliegue local en estaciones de trabajo con GPU de consumo: el GGUF de 30,13 GB se probo en una RTX 3050 de 8 GB con 32 GB de RAM del sistema usando llama.cpp (build Vulkan b12969), lo que permite investigacion offline sin servicios en la nube (`--offline`).
- Evaluacion comparativa de plantillas y ajustes: los artefactos de evaluacion pareada en GitHub y Zenodo permiten reproducir el analisis que separa el efecto de la plantilla del efecto del LoRA, util para investigadores que quieran validar metodologias de fine-tuning.
- Servidor local para clientes de chat: `llama-server` expone un endpoint en `http://127.0.0.1:8080` con credencial de sesion local aleatoria en el cuaderno opcional, adecuado para prototipos de asistente de investigacion en maquinas de confianza.
- Comparacion de versiones del modelo: el autor publica SpectraMind Q como continuacion de estos pesos (29/48 frente a 23/48 de v2 en un conjunto nuevo), lo que permite usar ambos para estudios de ablacion.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion propia del autor (no de benchmarks estandar como MMLU o HumanEval):

| Prueba | SpectraMind v2 | Qwen4 original | Qwen4 con plantilla de notas |
|---|---|---|---|
| Primer conjunto (41 preguntas) | 40/41 | 29/41 | 35/41 |
| Conjunto nuevo (39 preguntas) | 30/39 | 28/39 | 34/39 |
| Extraccion exacta (24 casos) | 24/24 | 16/24 | 14/24 |

El autor indica que el primer conjunto informo el desarrollo de la plantilla y que el conjunto nuevo prueba tareas relacionadas con redaccion distinta. En el conjunto nuevo, el mejor resultado lo obtuvo el modelo con pesos originales y la plantilla de referencia (34/39). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 30,13 GB; con cuantizacion IQ3_S y offloading parcial, el uso de memoria depende de la longitud de contexto y del reparto entre GPU y RAM del sistema.
- GPU recomendadas: no se especifican GPU de datacenter; el autor probo una RTX 3050 de 8 GB con 32 GB de RAM del sistema (build Vulkan b12969 de llama.cpp).
- Cabe en GPU de consumo: si, mediante offloading parcial con `--fit on --fit-target 1024` en llama.cpp; no cabe completo en una GPU de 8 GB.
- Opciones de despliegue: llama.cpp (build con soporte `qwen4exp` y Jinja), `llama-server` como servidor local; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El contexto maximo configurado en las pruebas fue de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectraMind v2 | 35B totales / ~3B activos (MoE) | 4.096 probados | 40/41 y 30/39 en evaluacion propia | Apache 2.0 | GGUF en Hugging Face |
| Qwen4 35B-A3B (base) | 35B totales / ~3B activos (MoE) | no disponible | 29/41 y 28/39 en la misma evaluacion | Apache 2.0 | Hugging Face |
| Qwen4 35B-A3B con plantilla de notas | 35B totales / ~3B activos (MoE) | no disponible | 35/41 y 34/39 en la misma evaluacion | Apache 2.0 | Plantilla + pesos base |
| SpectraMind Q | no disponible | no disponible | 29/48 en conjunto nuevo (v2: 23/48) | no disponible | Hugging Face |

La comparativa se limita al ecosistema del propio autor y al modelo base; no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el autor recomienda explicitamente comprobar los calculos fuera del modelo; el Windows Research Lab con calculadoras Python existe precisamente para mitigar este riesgo.
- Limitaciones de contexto e idioma: solo ingles; el contexto probado es de 4.096 tokens y los contextos mayores que aparecen en metadatos no estan verificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los archivos de entrenamiento y desarrollo se mantienen separados y solo se comparten bajo solicitud de colaboracion.
- Caveats para produccion: requiere una build de llama.cpp con soporte `qwen4exp` y la plantilla Jinja activada; un cliente que sustituya la plantilla pierde las notas condicionales y las instrucciones por defecto. El servidor local debe usarse en maquinas de confianza (`--offline`, credencial de sesion local aleatoria en el cuaderno opcional).
- El recuento de parametros del Hub (56,4B) no debe interpretarse como tamano del modelo base (35B-A3B), sino como valores almacenados en el GGUF incluyendo embeddings y bloque extra.
- Las evaluaciones son propias del autor y de conjuntos pequenos (39-41 preguntas), sin benchmarks estandar publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/SpectraMind-v2
- Descarga directa del GGUF: https://huggingface.co/shafire/SpectraMind-v2/resolve/main/SpectraMind-v2-UD-IQ3_S.gguf?download=true
- Plantilla de chat: https://huggingface.co/shafire/SpectraMind-v2/resolve/main/research-template.jinja?download=true
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo continuacion SpectraMind Q: https://huggingface.co/shafire/SpectraMind-Q
- Archivo de investigacion en GitHub: https://github.com/ResearchForumOnline/research
- Artefactos de evaluacion pareada: https://github.com/ResearchForumOnline/research/tree/main/artifacts/spectramind-v2-paired-evaluation-1.0
- Evaluacion pareada en Zenodo: https://doi.org/10.5281/zenodo.25254443
- Comparativa de cuatro vias en Zenodo: https://doi.org/10.5281/zenodo.25257241
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper citado en tags: arxiv:2503.19444
