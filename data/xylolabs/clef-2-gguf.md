# Xylolabs/clef-2-GGUF

## Resumen

Clef-2 es un modelo multimodal de decisión desarrollado por Cloudflare, distribuido en formato GGUF por Xylolabs. A diferencia de un LLM generativo convencional, Clef-2 recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, probabilidades sobre las opciones permitidas para cada pregunta. No genera texto libre ni requiere parseo de la salida.

El backbone es Qwen/Qwen4-35B-A3B en BF16, con su codificador de visión, sobre el que se añade una cabeza de esquema conjunta (joint schema head) que lee los estados ocultos finales del backbone y puntúa las opciones de todas las preguntas de forma conjunta. El total de parámetros del repositorio es de 55.518.065.792 (aproximadamente 55,5 mil millones), y el tamaño del repositorio GGUF es de 216,5 GB.

Su relevancia actual radica en que cubre un nicho distinto al de los modelos conversacionales: clasificación estructurada, enrutado y toma de decisiones con salida probabilística calibrada y sin parseo frágil. La licencia Apache-2.0 y la disponibilidad en GGUF para llama.cpp facilitan su despliegue en entornos de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone transformer multimodal (Qwen/Qwen4-35B-A3B) con codificador de visión + cabeza de esquema conjunta (joint schema head) |
| Parámetros totales | 55.518.065.792 (según metadatos del Hub) |
| Parámetros activos | No disponible (el backbone base es Qwen4-35B-A3B, pero no se detalla el número de parámetros activos en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (GGUF, con imatrix) |
| Idiomas soportados | No disponible en metadatos; la suite de evaluación de decisiones cubre inglés, chino y coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base usa safetensors |

## Arquitectura y entrenamiento

Clef-2 se construye sobre el backbone Qwen/Qwen4-35B-A3B en BF16, incluyendo su codificador de visión. Sobre ese backbone se añade una cabeza transformer de esquema conjunto que consume los estados ocultos finales de cada token y los embeddings de salida del backbone, y produce un logit por cada opción permitida de cada pregunta. Aplicando un softmax por pregunta se obtienen las probabilidades. La cabeza se distribuye como archivo separado (`joint_head.safetensors`) junto con los proyectores de visión.

El modelo no está pensado para generación de texto libre: recibe un estado y un esquema de preguntas tipadas (`choice`, `score`, `noul`) y devuelve decisiones. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización GGUF se ha realizado con imatrix y se publican métricas de divergencia KL por cuantización frente al modelo de referencia, lo que permite evaluar la pérdida de fidelidad de cada nivel de compresión.

## Capacidades

- Toma de decisiones estructurada: devuelve probabilidades sobre opciones permitidas para preguntas tipadas (`choice`, `score`, `noul`), sin generación de texto libre ni parseo posterior.
- Entrada multimodal: acepta texto, JSON, imágenes y vídeo como estado de entrada.
- Evaluación conjunta de múltiples preguntas en un único forward pass, con una cabeza que puntúa todas las opciones de forma coordinada.
- Interfaz Jev/SystemOne (`POST /v1/systemone`) con respuestas que incluyen opción seleccionada, confianza y probabilidades por opción, o puntuación esperada y probabilidades por nivel según el tipo de pregunta.
- Soporte de tokenizador nativo Qwen4 y procesador para imágenes y vídeo.
- Capacidades multilingües limitadas a lo indicado: la suite de evaluación de decisiones cubre inglés, chino y coreano; no se detallan más idiomas.
- No dispone de modo de razonamiento libre, tool calling ni generación de código, al no ser un modelo generativo.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del mensaje y un esquema con preguntas de tipo `choice` (departamento) y `score` (urgencia), y devuelve directamente la probabilidad de cada opción, lo que elimina el parseo de salidas generadas y reduce errores en producción.
- Clasificación de documentos financieros: con estado en JSON (por ejemplo, una factura con proveedor, importe y estado) y preguntas tipadas, el modelo devuelve la probabilidad de cada categoría y de condiciones booleanas (`noul`), útil para validación automática de facturas.
- Moderación y triaje de contenido multimodal: al aceptar imágenes y vídeo, puede evaluar contenido visual junto con texto y devolver probabilidades por categoría de riesgo en un solo paso.
- Extracción de decisiones sobre formularios escaneados: combinando el codificador de visión con preguntas tipadas, se obtienen probabilidades de campos y validaciones sin necesidad de OCR seguido de un LLM generativo.
- Sistemas de recomendación con criterios estructurados: el modelo puntúa opciones discretas (por ejemplo, nivel de prioridad o categoría) con probabilidades calibradas, adecuadas para umbrales configurables.
- Automatización de flujos de decisión en agentes: la interfaz SystemOne permite integrar el modelo como componente de decisión dentro de pipelines más amplios, devolviendo confianza y probabilidades por opción para aplicar políticas de escalado.
- Evaluación de vídeo para control de calidad: el procesador de vídeo incluido permite analizar clips y responder preguntas tipadas sobre presencia de defectos o cumplimiento de criterios.

## Benchmarks y rendimiento

La model card publica métricas de divergencia KL y de acuerdo de decisiones por cuantización frente al modelo de referencia, evaluadas sobre una suite de 75 registros en inglés, chino y coreano:

| Cuantización | GB | Wiki KL | Chat KL | Held KL | Mean KL | Decision KL | Same top option | Mean prob gap | Correct decisions |
|---|---|---|---|---|---|---|---|---|---|
| Xylolabs Q8_0 | 59,078 | 0,043894 | 0,064434 | 0,044541 | 0,050956 | 0,004893 | 98,77% | 0,006080 | 79/81 |
| Xylolabs Q6_K | 50,821 | 0,056144 | 0,082000 | 0,057095 | 0,065080 | 0,006265 | 97,53% | 0,006328 | 79/81 |
| Xylolabs Q5_K_M | 40,152 | 0,066887 | 0,086345 | 0,068001 | 0,073744 | 0,007662 | 97,53% | 0,007047 | 78/81 |
| Xylolabs Q4_K_M | 32,898 | 0,085686 | 0,091158 | 0,088593 | 0,088479 | 0,015594 | 95,06% | 0,008053 | 77/81 |
| Xylolabs IQ4_XS | 31,462 | 0,097960 | 0,109181 | 0,100478 | 0,102540 | 0,015826 | 96,30% | 0,007219 | 77/81 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 31,5 GB (IQ4_XS) y 59,1 GB (Q8_0) solo para los pesos cuantizados; hay que añadir la memoria del contexto, los proyectores de visión y la cabeza de esquema, que se distribuyen como archivos separados.
- GPU recomendadas: para Q8_0 y Q6_K se requiere al menos una GPU con 80 GB (A100 80GB, H100); para Q4_K_M e IQ4_XS, una GPU de 48 GB (A6000, L40S) o configuraciones multi-GPU de 24 GB.
- En GPU de consumo (RTX 4090 de 24 GB) no cabe en una sola tarjeta con estas cuantizaciones; requeriría reparto entre varias GPU o descarga parcial a CPU, con la penalización de latencia correspondiente.
- Opciones de despliegue: llama.cpp (el backbone corre en llama.cpp según la model card), con el runtime Python de esquema incluido; SGLang aparece como "próximamente". El modelo base puede cargarse con `load_release_model` en PyTorch/CUDA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 (Cloudflare) | 55,5B (total) | No disponible | Decisión multimodal con esquema tipado | Apache-2.0 | Hugging Face, GGUF vía Xylolabs |
| Clef (Cloudflare) | No disponible | No disponible | Decisión multimodal con esquema tipado | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | No disponible (backbone base) | No disponible | LLM multimodal generativo | No disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a tipo de tarea, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni código; cualquier caso de uso que requiera generación debe combinarse con otro modelo.
- La cabeza de decisión y los proyectores de visión son archivos separados del backbone; un despliegue incompleto o con versiones desalineadas puede producir resultados incorrectos.
- La evaluación publicada se limita a 75 registros en inglés, chino y coreano; el comportamiento en otros idiomas o dominios no está validado.
- Riesgo de alucinación en el sentido de decisiones erróneas con alta confianza: la calibración de probabilidades debe validarse en el dominio concreto antes de usarla en producción.
- La cuantización IQ4_XS y Q4_K_M muestran un aumento notable de la divergencia KL en la cabeza de decisión (0,0156 frente a 0,0049 en Q8_0), lo que puede afectar a decisiones sensibles.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias del backbone base (Qwen4-35B-A3B) y de los archivos auxiliares.
- SGLang no está disponible todavía; el despliegue en producción depende de llama.cpp y del runtime Python incluido.
- No se especifican sesgos conocidos ni límites de contexto en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Revisión concreta del modelo base: https://huggingface.co/Cloudflare/clef-2/tree/0fe0dd34811ce7402715d7f37ea48ae3147394df
- Modelo Clef (versión anterior): https://huggingface.co/Cloudflare/clef
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
