# sepsy070716/Muse-Glimmer-1.5-30B-AMQ4-VLM

## Resumen

Muse-Glimmer-1.5-30B-AMQ4-VLM es una cuantización mixta de precisión (AMQ 4.0, con LSQ recortado y torre de visión completa) del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario `sepsy070716` a partir del checkpoint `meta-models/Muse-Glimmer-1.5-30B-INT4`. El modelo original es un VLM denso de 30.000 millones de parámetros, y esta variante lo empaqueta en formato MLX/Metal para Apple Silicon, con un peso total de 14,6 GB repartido en cuatro shards safetensors.

La ficha es relevante porque demuestra que es posible ejecutar un modelo visión-lenguaje de 30B en un Mac de 32 GB de RAM unificada: el autor reporta 13,15 GiB de memoria activa y un pico de 15,467 GiB con decodificación especulativa DFlash2. No obstante, la información disponible es notablemente escasa: no hay documentación de arquitectura detallada, datos de entrenamiento, idiomas soportados ni benchmarks estándar (MMLU, HumanEval, GSM8K), y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM con torre de visión); detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo); desglose exacto no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AMQ 4.0 (cuantización mixta con LSQ recortado), 4 bits; checkpoint base en INT4 |
| Idiomas soportados | No disponibles (la model card menciona evaluación en inglés, coreano, código y matemáticas, sin lista oficial) |
| Licencia | Apache 2.0 (incluye `LICENSE` y `USAGE_POLICY.md` del modelo base) |
| Formato de pesos | Safetensors (4 shards, 14,6 GB), librería MLX |

## Arquitectura y entrenamiento

Muse-Glimmer-1.5-30B es un modelo denso de tipo transformer con capacidades de visión-lenguaje (`image-text-to-text`), etiquetado explícitamente como `dense` y `vlm` en sus tags. Esta variante conserva la torre de visión completa y aplica una cuantización mixta AMQ 4.0 con cuantización por mínimos cuadrados (LSQ) recortada, pensada para minimizar la pérdida de calidad en las capas más sensibles del bloque multimodal. El resultado se distribuye en formato MLX nativo para Apple Silicon (Metal).

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo original se sometió a RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones de arquitectura del modelo base. La única innovación documentada en este repositorio es la propia cuantización AMQ 4.0 y el runtime DFlash2 de decodificación especulativa incluido en `runtime/amq3/glimmer_dflash2.py`, que el autor reporta con una tasa de aceptación de borrador del 29,62% en JSON y del 32,71% en búsqueda binaria de código, con 49 ms de coste por borrador.

## Capacidades

- Generación de texto conversacional (pipeline declarado `conversational`, con `chat_template.jinja`).
- Comprensión de imagen y texto combinados (`image-text-to-text`): el modelo acepta imágenes junto con instrucciones textuales.
- Razonamiento y generación de código y matemáticas, respaldado por las métricas de perplejidad de holdout en los dominios de código (PPL 1,423) y matemáticas (PPL 1,822).
- Capacidades multilingües parcialmente evidenciadas por la evaluación en inglés y coreano (PPL 12,210 en inglés y 10,394 en coreano).
- Ejecución local en Apple Silicon mediante MLX/Metal.
- Decodificación especulativa opcional (DFlash2) para acelerar la inferencia.
- Soporte de tool calling y comportamientos agénticos: no disponible.

## Casos de uso

- Inferencia local de un VLM de 30B en un Mac de 32 GB: el uso más directo y documentado, ya que el modelo cabe con 13,15 GiB activos y un pico de 15,467 GiB con decodificación especulativa.
- Descripción y análisis de imágenes en flujo offline y privado: al ejecutarse íntegramente en Metal, permite procesar capturas, documentos escaneados o fotografías sin enviar datos a servidores externos.
- Asistentes conversacionales locales con entrada multimodal: el modelo incluye plantilla de chat y configuración de generación, por lo que se puede servir mediante un bucle de conversación con imágenes adjuntas.
- Prototipado de pipelines de visión-lenguaje en investigación: la disponibilidad de los scripts de cuantización (`quant_ops.py`) y del runtime MLX permite reproducir y comparar variantes de cuantización frente a los JSON de referencia incluidos en `benchmarks/`.
- Evaluación académica de cuantización mixta: el repositorio incluye tres ficheros de benchmarks (AMQ4 VLM, base 4-bit MLX y AMQ3 RTN sin visión), útiles como material de estudio de compromisos memoria-calidad.
- Generación asistida de código y cálculo en un equipo de sobremesa Apple: las perplejidades bajas en código y matemáticas sugieren un rendimiento razonable en tareas técnicas, aunque sin benchmarks estandarizados que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta métricas propias de perplejidad y de memoria:

| Metrica | Valor | Notas |
|---|---:|---|
| RAM activa | 13,15 GiB | Pesos VLM completos cargados |
| RAM pico (con DFlash2) | 15,467 GiB | Según el autor, cómodo en un Mac de 32 GB |
| PPL holdout, ingles | 12,210 (NLL 2,5023) | Conjunto de holdout no visto |
| PPL holdout, coreano | 10,394 (NLL 2,3412) | Conjunto de holdout no visto |
| PPL holdout, codigo | 1,423 (NLL 0,3530) | Conjunto de holdout no visto |
| PPL holdout, matematicas | 1,822 (NLL 0,6001) | Conjunto de holdout no visto |
| DFlash2 M=8, json_20 | 9,73 tok/s | Aceptación de borrador 29,62%, borrador 49 ms |
| DFlash2 M=8, code_bsearch | 10,61 tok/s | Aceptación de borrador 32,71%, borrador 49 ms |

## Requisitos de hardware

- VRAM/RAM unificada estimada: 13,15 GiB activos para los pesos del VLM completos en AMQ 4.0.
- Pico observado: 15,467 GiB al activar la decodificación especulativa DFlash2.
- Hardware objetivo: Apple Silicon con Metal; un Mac de 32 GB de memoria unificada ejecuta el modelo con margen según el autor.
- No hay información sobre funcionamiento en GPU NVIDIA/AMD ni en CUDA: el repositorio usa la librería MLX, específica de Apple Silicon.
- Opciones de despliegue: MLX con los scripts incluidos en `runtime/amq4/` y `runtime/amq3/`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 9,73 tok/s en la tarea JSON con 20 casos y 10,61 tok/s en búsqueda binaria de código usando DFlash2 con M=8 y 49 ms por borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-AMQ4-VLM | 30B denso | No disponible | MLX, 4 bits, Apple Silicon | Apache 2.0 | Repositorio público, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B denso | No disponible | INT4 (formato no especificado) | No disponible aquí | Modelo base |
| Variante AMQ3 RTN sin visión del mismo autor | 30B denso | No disponible | MLX, Apple Silicon | No disponible | Incluida como referencia en `benchmarks/` |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en parámetros, contexto o rendimiento. La referencia AMQ3 RTN aparece citada como baseline en el repositorio, pero sin cifras en la información disponible.

## Limitaciones y advertencias

- La información técnica del modelo base es mínima: no hay datos de arquitectura interna, contexto máximo ni datos de entrenamiento.
- Las únicas métricas publicadas son perplejidad y velocidad generadas por el propio autor; no hay evaluación independiente ni benchmarks estándar reconocidos.
- La perplejidad en inglés (12,210) es alta en términos comparativos, lo que sugiere una calidad limitada en lenguaje natural general.
- La cuantización AMQ 4.0 introduce pérdida adicional frente al modelo original, no cuantificada contra el integer 4-bit original.
- El modelo está restringido de facto a Apple Silicon (MLX/Metal); no es directamente utilizable en CUDA ni en la mayoría de servidores de producción convencionales.
- A pesar de la licencia Apache 2.0, el repositorio incluye un `USAGE_POLICY.md` heredado del modelo base cuyas restricciones no se detallan en la información disponible; conviene revisarlo antes de uso comercial.
- Repositorio con 0 descargas y 0 likes y creado el mismo día de la consulta: no hay evidencia de uso en comunidad ni de mantenimiento.
- Se desconoce el soporte real de tool calling, agentes o modos de razonamiento; la model card no menciona etiquetas think.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sepsy070716/Muse-Glimmer-1.5-30B-AMQ4-VLM
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
