# vllm-sr/mobius-1-flash-INT4

## Resumen

MOBIUS-1 Flash INT4 es la version cuantizada a 4 bits del modelo MOBIUS-1 Flash de vllm-sr, un modelo de decision multimodal disenado para responder preguntas estructuradas (clasificacion zero-shot, verificacion, extraccion de spans, deteccion de objetos, seguimiento) sobre entradas de texto, imagen, video y PDF, devolviendo en cada caso una respuesta y una probabilidad de confianza. A diferencia de un LLM generativo al uso, el modelo expone una interfaz `decide` con tipos de pregunta declarativos como `choice`, `noul` (si/no), `score`, `extract`, `span`, `verify`, `relation`, `box` y `track`.

La arquitectura se basa en un "loop transformer" con tres bucles de cuatro capas que se ejecutan dos veces compartiendo pesos, seguido de una lectura unica del estado y una rama por tipo de pregunta, sobre un nucleo congelado al que se anaden seis extensiones. El modelo cuantizado ocupa 6,4 GiB (pesos de lenguaje y vision) y, segun el autor, cabe en una GPU de 12 GB junto con las seis extensiones cargadas (9,4 GiB en total), lo que lo situa como una alternativa ligera para tareas de enrutamiento, extraccion y clasificacion en produccion.

Es relevante ahora porque la cuantizacion INT4 preserva, segun los datos del autor, un 99 % de coincidencia con la version BF16 sobre 49.971 preguntas, y porque el ecosistema de despliegue (vLLM Semantic Router, ROCm, y soporte nativo en desarrollo para vLLM, SGLang, Ollama, llama.cpp y Transformers) apunta a un uso como modelo de decision en pipelines multimodales de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop transformer (3 bucles de 4 capas ejecutados dos veces con pesos compartidos, nucleo congelado con seis extensiones) |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado; no inferir tamano de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (compressed-tensors); versiones hermanas BF16 y FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tags: transformers, custom_code, compressed-tensors) |

Datos adicionales del repositorio: tamano del repo 7,8 GB, pipeline `zero-shot-classification`, 464 descargas y 17 likes en el momento de la consulta, creado el 2026-12-26 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

La model card describe MOBIUS-1 Flash como un "loop transformer" con tres bucles de cuatro capas que se ejecutan dos veces con los mismos pesos, una unica lectura del estado y una rama dedicada para cada tipo de pregunta, montado sobre un nucleo congelado al que se anclan seis extensiones. La cuantizacion INT4 se aplica mediante `compressed-tensors` sobre los pesos de lenguaje y vision, con un tamano resultante de 6,4 GiB. El modelo se carga con `AutoModel.from_pretrained(..., trust_remote_code=True)` y requiere `transformers>=5.17` y `pillow`; en AMD se indica la build ROCm de PyTorch (`rocm7.2`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal. La unica metrica de fidelidad de cuantizacion publicada es que la salida INT4 coincide con BF16 en 99 de cada 100 casos sobre 49.971 preguntas del propio autor.

## Capacidades

- Tareas de decision estructurada mediante la interfaz `decide(state, questions)`: `choice` (seleccion entre criterios), `noul` (pregunta si/no con probabilidad de "si"), `score`, `extract`, `span`, `verify`, `relation`, `box` y `track`.
- Clasificacion zero-shot sobre texto, imagen, video y PDF por la misma llamada.
- Extraccion de informacion y etiquetado de tokens (`token-classification` en los tags).
- Deteccion de objetos y seguimiento (`object-detection`, tipo de pregunta `box` y `track`).
- Salida calibrada: cada respuesta incluye `confidence` y, en `choice`, la distribucion `probabilities` por criterio.
- Multimodalidad: procesa texto, imagen, video y PDF.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas ni tool calling generico; el modelo esta orientado a responder preguntas declarativas, no a conversar.

## Casos de uso

- Enrutamiento de tickets de atencion al cliente: con una pregunta `choice` sobre criterios como `returns` o `billing`, el modelo asigna el ticket al equipo correspondiente y devuelve probabilidades (el ejemplo de la model card obtiene `returns` con 0,994 para una reclamacion por pedido roto), util para triaje automatico con umbral de confianza.
- Moderacion y deteccion de sentimiento en soporte: una pregunta `noul` como "¿esta molesto el cliente?" devuelve una probabilidad (0,981 en el ejemplo), apta para priorizar colas o activar escalado.
- Extraccion de campos de facturas y PDF: combinando el soporte de PDF con preguntas `extract` y `span`, el modelo puede poblar campos estructurados en un pipeline de contabilidad o gestion documental.
- Inspeccion visual en linea de produccion: las preguntas `box` y `track` permiten localizar y seguir objetos en imagenes o video, por ejemplo para control de calidad o conteo en cintas transportadoras.
- Verificacion de afirmaciones sobre documentos: la pregunta `verify` compara una afirmacion con el contenido de un PDF o imagen, adecuada para revision de contratos o comprobacion de informes.
- Analisis de video para vigilancia o deporte: `track` sobre secuencias de video permite seguir entidades a lo largo del tiempo sin necesidad de un pipeline generativo pesado.
- Clasificacion zero-shot de contenido en un router semantico: al integrarse con vLLM Semantic Router, el modelo decide a que modelo o flujo derivar una consulta, con latencia declarada de 103 ms por decision y 309 ms para 64 respuestas sobre un mismo texto en una AMD Instinct MI325X.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la model card son los siguientes (no se han encontrado tablas comparativas con MMLU, HumanEval, GSM8K ni similares):

| Metrica | Resultado | Condiciones |
|---|---|---|
| Decision Bench | 92,3 % de acierto (988 de 1.071) | Ejecucion propia del autor |
| Coincidencia con BF16 | 99 de cada 100 | 49.971 preguntas propias |
| 64 respuestas sobre un texto | 309 ms | Una AMD Instinct MI325X |
| Latencia por decision | 103 ms | Declarada en la cabecera de la model card |

No hay datos publicados de benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Peso de los pesos INT4: 6,4 GiB (lenguaje y vision).
- Memoria total con extensiones: 9,4 GiB con las seis extensiones cargadas, segun el autor.
- Cabe en GPU de consumo de 12 GB, segun la model card.
- GPU recomendadas: el unico dato de rendimiento publicado corresponde a una AMD Instinct MI325X; no se especifican recomendaciones para A100, H100 o RTX 4090.
- Despliegue: servido mediante vLLM Semantic Router (`vllm-sr serve vllm-sr/mobius-1-flash-INT4 --engine --platform rocm`), con soporte nativo en desarrollo para vLLM, SGLang, Ollama, llama.cpp y Transformers. La carga directa con `transformers>=5.17` y `trust_remote_code=True` es la via mas simple.
- Latencia y throughput: 309 ms para 64 respuestas sobre un texto en MI325X; el resto de cifras de latencia o throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOBIUS-1 Flash INT4 | no disponible | no disponible | INT4 | Apache-2.0 | Hugging Face (vllm-sr/mobius-1-flash-INT4) |
| MOBIUS-1 Flash BF16 | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face (vllm-sr/mobius-1-flash) |
| MOBIUS-1 Flash FP8 | no disponible | no disponible | FP8 | Apache-2.0 | Hugging Face (vllm-sr/mobius-1-flash-FP8) |

No se dispone de informacion sobre modelos comparables de la misma categoria (modelos de decision multimodales con interfaz declarativa de preguntas), por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; el modelo devuelve probabilidades calibradas, pero se recomienda aplicar umbrales de confianza antes de actuar sobre la salida.
- Limitaciones de contexto o idioma: no se especifican ni la longitud de contexto ni los idiomas soportados; no se puede asumir cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y con las obligaciones de NOTICE; no se indican restricciones adicionales.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio en el entorno de inferencia.
- La cuantizacion INT4 supone una perdida de fidelidad declarada de aproximadamente 1 caso en 100 frente a BF16, segun datos del propio autor.
- El soporte nativo en vLLM, SGLang, Ollama, llama.cpp y Transformers esta anunciado como trabajo en curso, no como disponible.
- Tamaño de parametros no verificado; no inferir requisitos de VRAM a partir del recuento de parametros del repositorio.

## Enlaces

- Modelo INT4 en Hugging Face: https://huggingface.co/vllm-sr/mobius-1-flash-INT4
- Modelo BF16 (card completa): https://huggingface.co/vllm-sr/mobius-1-flash
- Modelo FP8: https://huggingface.co/vllm-sr/mobius-1-flash-FP8
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/vllm-sr/mobius-1-flash
- Coleccion MOBIUS: https://huggingface.co/collections/vllm-sr/mobius-10-6b29e646abb22c91a84a0556
- Documentacion del modelo en vLLM Semantic Router: https://vllm-sr.ai/docs/model-runtime/supported-models/mobius/mobius-1-flash
- Repositorio vLLM Semantic Router: https://github.com/vllm-project/semantic-router
- Issue de soporte nativo en vLLM, SGLang, Ollama, llama.cpp y Transformers: https://github.com/vllm-project/semantic-router/issues/10366
- Script de instalacion de vLLM Semantic Router: https://vllm-sr.ai/install.sh
