# Xylolabs/clef-2-GGUF

## Resumen

Clef-2 es un modelo multimodal de decisión desarrollado por Cloudflare y redistribuido en formato GGUF por Xylolabs. A diferencia de un LLM generativo convencional, Clef-2 no produce texto libre: recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en una sola pasada hacia delante, probabilidades sobre las opciones permitidas para cada pregunta. El modelo base es `Cloudflare/clef-2`, con licencia Apache-2.0.

La arquitectura combina el backbone `Qwen/Qwen4-35B-A3B` en BF16 (incluido su codificador de visión) con una cabeza de esquema conjunta que lee los estados ocultos finales del backbone y puntúa de forma conjunta todas las preguntas del esquema. Los pesos totales del repositorio ascienden a 55.518.065.792 parámetros. El repositorio GGUF ocupa 216,5 GB e incluye cuantizaciones desde IQ4_XS hasta Q8_0 con tablas n-gram para decodificación especulativa.

Su relevancia radica en que sustituye la generación de texto libre y el posterior parseo de salida por una clasificación estructurada y determinista, con soporte de contexto hasta 256K en Q8_0 y una ventana de 32K en cuantizaciones de 24-32 GB. Es una pieza pensada para pipelines de decisión, extracción y enrutado donde la salida debe ser una opción de un conjunto cerrado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer híbrido tipo MoE (Qwen/Qwen4-35B-A3B) con codificador de visión, más cabeza transformadora de esquema conjunta (joint schema head) |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K en Q4_K_M y Q6_K; 256K en Q8_0 |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector de visión mmproj-clef-2-Q8_0.gguf |
| Idiomas soportados | no disponible (la suite de evaluación cubre inglés, chino y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de cuantización) y safetensors (modelo base upstream) |

## Arquitectura y entrenamiento

El backbone es `Qwen/Qwen4-35B-A3B` en BF16, que incluye su codificador de visión y el procesador Qwen4 para imágenes y vídeo (`processing_qwen4.py`, `preprocessor_config.json`, `video_preprocessor_config.json`). Sobre él se sitúa una cabeza de esquema conjunta (`joint_head.safetensors`) que consume los estados ocultos finales de cada token y los embeddings de salida del backbone. Por cada opción permitida de cada pregunta se emite un logit; aplicando softmax por pregunta se obtienen las probabilidades. La cabeza, el proyector de visión y el tokenizador nativo Qwen4 se distribuyen como archivos separados del archivo GGUF.

El flujo de uso upstream pasa por `joint_schema_model.py`, que expone `encode_record`, `collate_records`, `load_release_model` y `systemone`, además de batching y codificación de registros. La inferencia se ejecuta con `torch.inference_mode()` y la capa `systemone` acepta peticiones `POST /v1/systemone` compatibles con la API Jev/SystemOne. En llama.cpp se emplean las tablas n-gram (entre 11,5 y 21,8 GB por archivo) para decodificación y se leen desde disco en lugar de mantenerse en memoria. No se publican detalles sobre la composición del dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Clasificación estructurada de estados: devuelve probabilidades por opción para esquemas de preguntas tipadas mediante un único forward pass.
- Soporte de entradas multimodales: texto, JSON, imágenes y vídeo, con procesador Qwen4 para imagen y vídeo.
- Preguntas de tipo `choice` con criterios por opción y preguntas booleanas de tipo `noul`.
- Puntuación conjunta de todas las preguntas del esquema: la cabeza puntúa las opciones de forma condicionada entre preguntas.
- Sin generación de texto libre ni parseo de salida: la salida es siempre un logit por opción permitida.
- Interfaz `systemone` compatible con peticiones Jev/SystemOne.
- Integración con llama.cpp mediante `llama-server` y descarga directa por `-hf`, incluyendo el proyector de visión.
- Endpoints compatibles según las etiquetas del repositorio.
- Modo conversacional declarado en las etiquetas del Hub.

## Casos de uso

- Validación y clasificación de facturas o documentos estructurados: se pasa el JSON del documento como estado y un esquema de preguntas (estado de pago, importe superior a un umbral, moneda) para obtener probabilidades por opción sin parsear texto libre.
- Enrutado de solicitudes en pipelines de atención al cliente: dado el mensaje y metadatos del usuario, clasificar intención, urgencia y departamento con un esquema tipado y umbrales sobre las probabilidades.
- Moderación y etiquetado de contenido multimodal: clasificar imágenes, vídeo o combinaciones de imagen y texto según un esquema cerrado de categorías, aprovechando el codificador de visión y la salida probabilística.
- Extracción de campos con preguntas booleanas: usar preguntas `noul` para comprobar condiciones sobre estado JSON o texto e integrar los resultados en reglas de negocio.
- Sistemas de decisión con auditoría: al no existir generación de texto, cada salida queda acotada a un conjunto cerrado de opciones, lo que facilita registrar y revisar las decisiones con su probabilidad asociada.
- Clasificación de documentos largos con Q8_0 y contexto de 256K: analizar expedientes extensos o transcripciones completas con múltiples preguntas conjuntas sobre un mismo estado.
- Integración en servicios locales con llama.cpp: desplegar `llama-server -hf Xylolabs/clef-2-GGUF:Q4_K_M -c 32768` como servicio de decisión en una máquina con 24 GB de VRAM.

## Benchmarks y rendimiento

### Divergencia KL y fidelidad de decisión respecto al BF16

La suite de texto y JSON cubre 75 registros en inglés, chino y coreano, más 81 decisiones evaluadas.

| Cuantizacion | GB | Wiki KL | Chat KL | Held KL | Mean KL | Decision KL | Misma opcion top | Diferencia de prob. media | Decisiones correctas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 59.078 | 0.043894 | 0.064434 | 0.044541 | 0.050956 | 0.004893 | 98.77% | 0.006080 | 79/81 |
| Xylolabs Q6_K | 50.821 | 0.056144 | 0.082000 | 0.057095 | 0.065080 | 0.006265 | 97.53% | 0.006328 | 79/81 |
| Xylolabs Q5_K_M | 40.152 | 0.066887 | 0.086345 | 0.068001 | 0.073744 | 0.007662 | 97.53% | 0.007047 | 78/81 |
| Xylolabs Q4_K_M | 32.898 | 0.085686 | 0.091158 | 0.088593 | 0.088479 | 0.015594 | 95.06% | 0.008053 | 77/81 |
| Xylolabs IQ4_XS | 31.462 | 0.097960 | 0.109181 | 0.100478 | 0.102540 | 0.015826 | 96.30% | 0.007219 | 77/81 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- 24 GB de memoria: Q4_K_M (32,9 GB) con contexto de 32K.
- 32 GB de memoria: Q6_K (50,8 GB) con contexto de 32K.
- 48 GB o más: Q8_0 (59,1 GB) con contexto de 256K.
- Los tamaños anteriores incluyen caché KV, proyector de imagen y 1 GB de buffers; excluyen la tabla n-gram (11,5-21,8 GB por archivo), que llama.cpp lee desde disco.
- No se especifican modelos de GPU concretos (A100, H100, RTX 4090) en la información disponible.
- El tamaño de los archivos (32,9-59,1 GB) implica que las cuantizaciones no caben en GPUs de consumo de 16-24 GB sin offload; el repositorio no detalla opciones de despliegue parcial.
- Despliegue: llama.cpp (b13681 o superior) mediante `llama-server -hf Xylolabs/clef-2-GGUF:Q4_K_M -c 32768`, con descarga automática de `mmproj-clef-2-Q8_0.gguf`. El soporte de SGLang figura como próximamente.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 GGUF (Xylolabs) | 55.518.065.792 (backbone Qwen4-35B-A3B) | 32K (Q4_K_M/Q6_K), 256K (Q8_0) | Logits por opcion de esquema | Apache-2.0 | GGUF en Hugging Face |
| Clef (Cloudflare) | no disponible | no disponible | Logits por opcion de esquema | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Texto libre | no disponible | Hugging Face |
| Cloudflare/clef-2 (BF16) | 55.518.065.792 | no disponible | Logits por opcion de esquema | Apache-2.0 | safetensors en Hugging Face |

No hay datos de rendimiento publicados para comparar Clef-2 frente a alternativas de la misma categoría de modelo de decisión.

## Limitaciones y advertencias

- No genera texto libre: solo devuelve probabilidades sobre opciones de un esquema cerrado; no sirve para tareas de generación abierta ni para extracción de texto no predefinido.
- Los sesgos del modelo no están documentados en la información disponible.
- Riesgo de alucinación no evaluado de forma explícita; al ser clasificación probabilística, el riesgo se traslada a opciones incorrectas con alta probabilidad.
- Idiomas soportados no declarados; la suite de evaluación solo cubre inglés, chino y coreano.
- El repositorio GGUF no incluye la cabeza de decisión BF16 original ni los proyectores de visión: ambos son archivos separados y hay que usar el tokenizador upstream fijado y el runtime Python incluido (`joint_schema_model.py`).
- Requiere llama.cpp b13681 o superior; la integración con SGLang no está disponible todavía.
- Las cuantizaciones Q4_K_M e IQ4_XS degradan la fidelidad (mean KL ~0,09-0,10 y 95,06-96,30% de coincidencia en la opción top) frente a Q8_0 (mean KL 0,05 y 98,77%).
- El repositorio ocupa 216,5 GB, por lo que conviene descargar solo el archivo de cuantización necesario.
- Los requisitos de memoria indicados excluyen la tabla n-gram, que se lee desde disco y puede afectar a la latencia.
- Licencia Apache-2.0 en el base model y en el repositorio GGUF; no se indican restricciones adicionales para uso comercial en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Revisión upstream referenciada: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Modelo Clef original: https://huggingface.co/Cloudflare/clef
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-gguf/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-2-GGUF/blob/main/BENCHMARKS.md
- Gráfica de KL medio: https://huggingface.co/Xylolabs/clef-2-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/Xylolabs/clef-2-GGUF/resolve/main/accuracy-top1-dark.png
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
