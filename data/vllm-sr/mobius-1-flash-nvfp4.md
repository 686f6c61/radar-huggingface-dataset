# vllm-sr/mobius-1-flash-NVFP4

## Resumen

MOBIUS-1 Flash NVFP4 es la variante cuantizada en FP4 de 4 bits de MOBIUS-1 Flash, un "modelo de decisión" multimodal desarrollado por vllm-sr bajo arquitectura loop-transformer (tres bucles de cuatro capas que se ejecutan dos veces compartiendo pesos). No genera texto libre: responde preguntas tipadas sobre un estado de entrada (texto, imagen, vídeo o PDF) y devuelve, además de la respuesta, una probabilidad de confianza calibrada.

El paquete pesa 6,4 GiB para pesos de lenguaje y visión, y está diseñado para ejecutarse exclusivamente en GPUs NVIDIA Blackwell mediante el runtime de modelos de vLLM Semantic Router, con soporte de extensión para clasificación zero-shot, extracción de información, token classification, detección de objetos y seguimiento. Su relevancia actual radica en que combina un modelo de decisión estructurado con cuantización NVFP4 nativa de Blackwell, logrando velocidades de 1,2 a 2,8 veces superiores a INT4 y de 1,2 a 1,8 veces a BF16 en las mediciones del autor sobre una DGX Spark (GB10), con una pérdida de precisión mínima (82,32 % frente a 82,42 % en BF16 sobre 14.031 preguntas de texto).

La licencia es Apache 2.0, pero el uso práctico está condicionado: el código de Transformers en el repositorio no lee NVFP4 y lo rechaza, por lo que el despliegue requiere vllm-srun y dependencias específicas (torch 2.14.1, triton 3.8.0, fla-core 0.5.2).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop-transformer: tres bucles de cuatro capas ejecutados dos veces con los mismos pesos; rama por pregunta y seis extensiones sobre el núcleo congelado |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido peticiones de hasta 25.000 tokens, pero no se declara longitud máxima) |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits con GPTQ en 200 proyecciones; formato compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantización compressed-tensors / NVFP4) |
| Tamaño de pesos | 6,4 GiB (lenguaje y visión) |
| Memoria en carga | 7,3 GiB con módulos de visión y las seis extensiones; pico de 12,4 GiB con 256 preguntas de 2.000 tokens |
| Pipeline declarado | zero-shot-classification |
| Requisito de hardware | GPU NVIDIA Blackwell (medido en DGX Spark / GB10) |
| Runtime | vLLM Semantic Router (vllm-srun); Transformers estándar no lee NVFP4 |

## Arquitectura y entrenamiento

La arquitectura es un loop-transformer: tres bucles de cuatro capas que se ejecutan dos veces reutilizando los mismos pesos, con una única lectura del estado y una rama dedicada por pregunta. Sobre el núcleo congelado se montan seis extensiones que cubren tipos de pregunta adicionales (Span, Extract, Verify, Relation, Box y Track). Las entradas admiten texto, imagen, vídeo y PDF, y la salida es estructurada: tipo de pregunta, respuesta y confianza (por ejemplo, `choice` con `probabilities`, o `noul` como probabilidad de "sí" en preguntas binarias).

La cuantización se aplica a los pesos y a las entradas de 200 proyecciones del modelo de lenguaje, redondeadas con GPTQ sobre 512 peticiones de texto (el detalle de la composición del dataset queda truncado en la información disponible). No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Los resultados de paridad se midieron sobre el conjunto de test de tasksource (14.031 preguntas de decisión tipadas) y sobre Decision Bench (1.071 preguntas, 122 con imagen).

## Capacidades

- Modelo de decisión con preguntas tipadas: elección múltiple (`choice`), sí/no (`noul`), puntuación (`score`), extracción (`extract`), span, verificación, relación, caja delimitadora (`box`) y seguimiento (`track`).
- Devuelve confianza calibrada además de la respuesta (probabilidades para `choice`, probabilidad de "sí" para `noul`).
- Multimodal de entrada: texto, imagen, vídeo y PDF por la misma llamada.
- Clasificación zero-shot mediante criterios declarados en la propia petición.
- Extracción de información estructurada (campos de formularios, valores en informes financieros).
- Token classification y span extraction sobre texto, incluidos datos personales.
- Detección de objetos (`box`) y seguimiento (`track`) sobre imagen y vídeo.
- Estado del sistema: el runtime informa de memoria cargada y picos por número de preguntas.
- Capacidades no mencionadas en la información disponible: generación libre de texto, tool calling, razonamiento multi-paso, modo thinking, audio.

## Casos de uso

- Enrutado de peticiones en atención al cliente: la petición `team` con criterios `returns` / `billing` devuelve Choice con probabilidades (en el ejemplo del autor, 0,994 frente a 0,006), lo que permite enrutar tickets con un umbral de confianza explícito en lugar de heurísticas por palabras clave.
- Clasificación multimodal de tickets con captura: las preguntas aceptan imagen (Decision Bench incluye 122 preguntas con imagen), de modo que un ticket con foto de producto dañado se clasifica en la misma llamada sin pipeline OCR separado.
- Extracción de campos en informes financieros: la extensión Extract obtiene 134 de 141 valores correctos en 87 fragmentos de informes reales (136 en BF16), útil para poblar tablas estructuradas desde PDF.
- Verificación de contratos y documentos: las extensiones Verify y Relation admiten preguntas sobre coherencia entre cláusulas y relaciones entre entidades mencionadas, con pérdida inferior a 0,005 respecto a BF16 en las mediciones del autor.
- Redacción de datos personales: la extensión Span alcanza F1 de 0,751 en nombres (0,763 en BF16), apta para marcar entidades antes de almacenar o exportar texto.
- Detección y seguimiento de objetos en vídeo: Box y Track cubren tareas de visión con pérdida menor de 0,005 frente a BF16, aplicables a monitorización con vídeo.
- Asistentes de formularios y questionnaires: con 256 preguntas sobre 2.000 tokens en 7.749 ms y 12,4 GiB de pico, encaja en un proceso único sobre una GPU Blackwell para evaluaciones masivas por lotes.

## Benchmarks y rendimiento

Resultados del autor sobre una DGX Spark (GB10) mediante vLLM Semantic Router, frente a los paquetes publicados de BF16 e INT4:

| Metrica | NVFP4 | INT4 | BF16 |
|---|---:|---:|---:|
| Decision Bench (1.071 preguntas, 122 con imagen) | 990 / 1.071 (92,4 %) | no medido | 996 / 1.071 (93,0 %) |
| Precisión en 14.031 preguntas de texto (tasksource, test) | 82,32 % | 82,35 % | 82,42 % |
| Misma respuesta que BF16 | 96,27 % | 97,26 % | no aplica |
| Decision Bench según el equipo MOBIUS (valores publicados) | no disponible para NVFP4 | 988 | 997 (FP8: 994) |

Mediana en milisegundos, una petición a la vez:

| Peticion | NVFP4 | INT4 | FP8 | BF16 |
|---|---:|---:|---:|---:|
| 1 pregunta, 300 tokens | 112 | 319 | 210 | 205 |
| 1 pregunta, 2.000 tokens | 696 | 1.118 | 1.205 | 1.022 |
| 8 preguntas, 2.000 tokens | 926 | 1.450 | 1.599 | 1.357 |
| 64 preguntas, 2.000 tokens | 2.660 | 3.706 | 4.393 | 3.635 |
| 256 preguntas, 2.000 tokens | 7.749 | 9.852 | 11.845 | 9.682 |
| 1 pregunta, 6.000 tokens | 2.002 | 2.940 | 3.435 | 2.928 |
| 1 pregunta, 25.000 tokens | 10.381 | 12.781 | 15.471 | 12.664 |

Resultados de extensiones sobre conjuntos de desarrollo distintos a los del card principal (no comparables con las cifras anteriores): Span en datos personales 0,820 frente a 0,828 en BF16; Extract 134 de 141 valores en 87 fragmentos; Verify, Relation, Box y Track pierden menos de 0,005. Span en nombres pierde 1,2 puntos (F1 0,751 frente a 0,763).

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria para la cuantización NVFP4; el autor midió todo sobre una DGX Spark (GB10).
- Memoria: 6,4 GiB de pesos, 7,3 GiB cargados con módulos de visión y las seis extensiones, y 12,4 GiB de pico con 256 preguntas de 2.000 tokens.
- No cabe en GPUs consumer no Blackwell: no hay mediciones en ninguna GPU distinta de GB10.
- Despliegue: vllm-srun del repositorio vllm-project/semantic-router con `pip install "./src/model-runtime[multimodal]"`, torch 2.14.1 (build CUDA de la GPU), triton 3.8.0 y fla-core 0.5.2. Transformers estándar rechaza los pesos NVFP4; no hay indicios de soporte para llama.cpp, Ollama ni TGI.
- Latencia: mediana de 112 ms (1 pregunta, 300 tokens) a 7.749 ms (256 preguntas, 2.000 tokens) en GB10. El orden entre cuantizaciones puede variar en otras GPUs.
- Throughput: el autor reporta de 1,2 a 2,8 veces la velocidad de INT4 y de 1,2 a 1,8 veces la de BF16 en cada petición medida.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOBIUS-1 Flash NVFP4 | no disponible | no disponible | 92,4 % Decision Bench; 82,32 % en tasksource | apache-2.0 | 6,4 GiB, solo Blackwell |
| MOBIUS-1 Flash INT4 | no disponible | no disponible | 82,35 % en tasksource; 97,26 % de acuerdo con BF16 | apache-2.0 | paquete INT4, 7,7 GiB / 12,8 GiB pico |
| MOBIUS-1 Flash FP8 | no disponible | no disponible | 994 / 1.071 Decision Bench (equipo MOBIUS) | apache-2.0 | paquete FP8 |
| MOBIUS-1 Flash BF16 | no disponible | no disponible | 93,0 % Decision Bench; 82,42 % en tasksource | apache-2.0 | paquete BF16 |

No se han proporcionado modelos de otras familias comparables en la información disponible.

## Limitaciones y advertencias

- No es un modelo generativo: solo responde preguntas tipadas; no genera texto libre.
- El código de Transformers incluido no lee NVFP4 y lo rechaza; sin vllm-srun no es utilizable.
- Restringido a GPUs NVIDIA Blackwell; no hay mediciones en otras GPUs.
- No medido aún: Choice, Yes/No y Score sobre vídeos y PDF; ninguna otra GPU aparte de GB10.
- Span en nombres pierde 1,2 puntos de F1 frente a BF16 (0,751 frente a 0,763); INT4 no pierde nada ahí.
- Las puntuaciones de extensiones provienen de conjuntos de desarrollo distintos a los del card principal y no son comparables con él.
- El 96,27 % de acuerdo con BF16 implica que algo menos del 4 % de las respuestas difiere, con utilidad aun así muy alta en el conjunto de paridad.
- La confianza depende de la calibración del paquete; no se declara procedimiento de recalibración.
- Idiomas soportados e idiomas de entrenamiento: no disponible.
- Sesgos conocidos y riesgo de alucinación: no disponibles (el modelo no genera contenido abierto). Riesgo principal en producción asociado a la clasificación errónea con baja confianza.
- Licencia Apache 2.0 sin restricción comercial evidente, pero sujeta a las dependencias de terceros (torch, triton, fla-core) y a la disponibilidad de hardware Blackwell.
- El recuento de parámetros no está verificado; no debe inferirse tamaño ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/vllm-sr/mobius-1-flash-NVFP4
- Modelo base BF16: https://huggingface.co/vllm-sr/mobius-1-flash
- Variante FP8: https://huggingface.co/vllm-sr/mobius-1-flash-FP8
- Variante INT4: https://huggingface.co/vllm-sr/mobius-1-flash-INT4
- Demo: https://huggingface.co/spaces/vllm-sr/mobius-1-flash
- Colección MOBIUS: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- Repositorio del runtime: https://github.com/vllm-project/semantic-router
- Documentación: https://vllm-sr.ai/docs/model-runtime/supported-models/mobius/mobius-1-flash
- Decision Bench: https://decisionbench.ai
- Dataset de evaluación: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- Fichero de paridad: https://huggingface.co/vllm-sr/mobius-1-flash-NVFP4/blob/main/PARITY.json
