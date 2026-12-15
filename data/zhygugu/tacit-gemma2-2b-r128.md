# zhyGuGu/Tacit-Gemma2-2B-r128

## Resumen

Tacit-Gemma2-2B-r128 es un conjunto de pesos de adaptador desarrollados por Zhiyuan Gu y colaboradores (Xiaohongshu y Georgia Institute of Technology) para el modelo base `google/gemma-2-2b-it`. Implementa el método Tacit, descrito en el artículo "Tacit: Learning to Learn from a Poor Gradient for Forward-Only Document Internalization", que permite compilar documentos largos en un estado de adaptador de 15,3 MB mediante pasadas hacia delante sin retropropagación, de modo que el modelo pueda responder preguntas sobre el documento sin retenerlo ni mantener su caché KV.

El adaptador tiene rango r=128 y K=4 pasadas internas con blanqueado, y se distribuye como pesos BF16 de un escritor compartido (`TacitWriter`) de 322,6 MB. El modelo base permanece congelado y se carga por separado desde Hugging Face. La propuesta es relevante porque ofrece una alternativa de internalización de documentos a coste de memoria acotado (hasta 60K tokens con 7,8 GiB de pico en H800) frente a enfoques basados en contexto largo o ajuste fino clásico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 128 sobre `google/gemma-2-2b-it` (transformer decoder-only congelado) con escritor Tacit de K=4 pasadas internas |
| Parametros totales | No disponible (el recuento no está verificado; el repo ocupa 0,3 GB y los pesos del escritor suman 322,6 MB en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el estado por documento es constante hasta 60K+ tokens según la model card |
| Tipos de cuantizacion | No disponible; los pesos se publican en BF16 |
| Idiomas soportados | No disponible (heredados del modelo base `google/gemma-2-2b-it`) |
| Licencia | MIT para el adaptador; el uso del modelo base queda sujeto a los Gemma Terms of Use |
| Formato de pesos | safetensors (`model.safetensors`) y `tacit_config.json` (formato `tacit_writer_v1`) |

## Arquitectura y entrenamiento

El adaptador se apoya en un modelo anfitrión congelado (`google/gemma-2-2b-it`) y añade un escritor Tacit que produce, para cada documento, un estado de adaptador B de 15,3 MB en BF16 con tamaño constante hasta más de 60K tokens. La compilación se realiza en modo forward-only con K=4 pasadas internas y rango r=128, sin retropropagación durante la ingesta del documento. El método se enmarca en meta-aprendizaje y test-time training: el escritor aprende a aprender a partir de un gradiente pobre para internalizar el contenido documental en el adaptador.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La innovación técnica destacable es la compilación forward-only con estado por documento de tamaño fijo, que evita conservar el documento o su caché KV en el momento de la consulta.

## Capacidades

- Compilación de documentos largos en un estado de adaptador de 15,3 MB mediante pasadas hacia delante sin retropropagación.
- Respuesta a preguntas sobre el documento compilado sin retener el texto original ni la caché KV.
- Internalización de documentos de hasta 60K+ tokens con memoria de compilación acotada (7,8 GiB de pico en H800).
- Capacidades heredadas de `google/gemma-2-2b-it` (generación de texto, razonamiento y código del modelo base), aunque la model card no las detalla para el adaptador.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- No se mencionan modos especiales (thinking, visión, audio) en la model card.

## Casos de uso

- Atención al cliente con base documental: se compila el manual de producto en un adaptador de 15,3 MB y el modelo responde consultas sin mantener el documento en contexto ni su caché KV, lo que reduce el coste de memoria por sesión.
- Análisis de contratos y documentos legales: el adaptador permite internalizar un contrato de decenas de miles de tokens y responder preguntas concretas sobre cláusulas sin exponer el texto completo en cada consulta.
- Procesamiento de informes técnicos extensos: se compila el informe una vez y se reutiliza el estado B para múltiples preguntas, con memoria de compilación de 7,8 GiB en H800 hasta 60K tokens.
- Despliegue en entornos con VRAM limitada: al separar el escritor (322,6 MB) del estado por documento (15,3 MB), es viable servir muchos documentos compilados en paralelo sobre una sola GPU.
- Evaluación de internalización de conocimiento: el adaptador sirve como referencia reproducible para medir F1 y Binding en dominios propios, con métricas publicadas de partida (46,10 / 33,33 de media en cuatro benchmarks).
- Investigación en meta-aprendizaje y test-time training: el código y los pesos permiten reproducir el método forward-only y experimentar con distintos rangos o pasadas internas.
- Pipelines de recuperación aumentada sin contexto largo: en lugar de inyectar fragmentos en el prompt, se compila el documento y se consulta el adaptador, lo que simplifica la gestión de ventanas de contexto.

## Benchmarks y rendimiento

| Benchmark | F1 | Binding |
|---|---|---|
| Validación in-domain | 58,97 | 42,71 |
| Test in-domain | 55,66 | 42,50 |
| LongBench zero-shot | 26,39 | 13,96 |
| Cross-domain zero-shot | 43,37 | 34,14 |
| Media de 4 benchmarks | 46,10 | 33,33 |

No se han publicado en la información disponible comparativas con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 322,6 MB en BF16 y el estado por documento 15,3 MB, a lo que hay que sumar la memoria del modelo base `google/gemma-2-2b-it` en BF16.
- Memoria pico de compilación: 7,8 GiB en H800 para documentos de hasta 60K tokens.
- GPU recomendadas: H800 para compilación de documentos largos según la model card; no se especifican otras.
- Cabe en GPU consumer: no disponible en la información proporcionada.
- Opciones de despliegue: el flujo oficial usa el repositorio `Tacit` con `transformers` y `FrozenHost`/`TacitCompiler`/`TacitWriter` sobre CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos similares. El adaptador se apoya en `google/gemma-2-2b-it` y no se ofrecen alternativas equivalentes de internalización de documentos en la model card.

## Limitaciones y advertencias

- El adaptador requiere el modelo base `google/gemma-2-2b-it` cargado por separado; no es un modelo autónomo.
- El uso del modelo base está sujeto a los Gemma Terms of Use, aunque el adaptador se publique bajo MIT.
- El rendimiento en LongBench zero-shot es bajo (F1 26,39 y Binding 13,96), lo que sugiere limitaciones en generalización fuera del dominio de entrenamiento.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específica del adaptador.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La compilación de documentos largos requiere un flujo de código específico (`TacitCompiler`) y no es compatible con pipelines estándar de inferencia sin adaptación.
- La fecha de creación del repositorio (2026) y la ausencia de descargas o likes indican que el modelo es reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zhyGuGu/Tacit-Gemma2-2B-r128
- Repositorio de código: https://github.com/zhyGuGu/Tacit
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Artículo: "Tacit: Learning to Learn from a Poor Gradient for Forward-Only Document Internalization" (arXiv preprint, 2026; enlace no disponible)
