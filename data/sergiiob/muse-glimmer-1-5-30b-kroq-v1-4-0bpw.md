# SergiioB/Muse-Glimmer-1.5-30B-KroQ-v1-4.0bpw

## Resumen
Muse-Glimmer-1.5-30B-KroQ-v1-4.0bpw es un checkpoint cuantizado del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicado por el autor SergiioB bajo la técnica propia KroQ v1.0 (Kronecker-Fisher Quantization). El modelo base es un Transformer causal denso de aproximadamente 29.6B de parámetros con un codificador de visión (Perception Vision Encoder) que acepta entradas de imagen y texto. La cuantización reduce el peso en disco de 55.46 GiB (BF16) a 20.32 GiB, lo que permite ejecutarlo en una única GPU de 24-32 GB.

La relevancia principal es doble: por un lado, permite desplegar un modelo multimodal de casi 30B en hardware de gama alta para consumo o estaciones de trabajo; por otro, preserva exactamente en BF16 los 1,020 tensores no lineales (codificador de visión, embeddings, normas y cabeza LM), de modo que las capacidades de imagen no sufren degradación. Según las mediciones del autor sobre wikitext-2, retiene el 99.41% de la perplejidad del profesor BF16 (9.9267 frente a 9.8683) y mantiene un 95.01% de acuerdo top-1.

El formato propietario KRQ1 y el runtime xe-serve están pensados para GPUs Intel Arc (Battlemage, por ejemplo Arc Pro B70) con kernels OpenCL de precisión 0-ULP. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (base Muse-Glimmer-1.5-30B) con codificador de visión Perception Vision Encoder |
| Parametros totales | ~29.6B (modelo base); 10.910.253.344 parámetros reportados en metadatos del Hub para el checkpoint |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | KroQ v1.0 (KRQ1), 3.9999 bpw efectivo mediante asignación fraccional MCKP (3.5-5.0 bpw en pasos de 0.125 bpw); 416 matrices lineales cuantizadas |
| Idiomas soportados | No disponibles (la receta de Fisher usa estadísticas de 6 dominios: chat_instruct, code, math_stem, multilingual, structured_json y wiki) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con payload KRQ1 (6 shards, 21,820,917,896 bytes) |

## Arquitectura y entrenamiento
El checkpoint no reentrena el modelo base: aplica una cuantización posterior de dos caras basada en Fisher de Kronecker (H_128 más ponderación D_y) sobre las 416 proyecciones lineales del modelo de lenguaje, con un trellis mode=7 (K=256/512/1024) de precisión 0-ULP y refinamiento de signo Lever F. La asignación de bits se hace con un problema de mochila multi-constraint (MCKP) lagrangiano de 13 niveles para repartir el presupuesto entre capas, y a continuación se aplica un "sanado" (healing) por capas en 52/52 capas (8 pasos por capa) más dos pasos de Forward-KL streaming en modo inverso con 0 bytes adicionales de almacenamiento.

Como innovación técnica destacable, todos los tensores no lineales (1,020 tensores, 9,225,799,680 bytes, incluido el codificador de visión completo) se conservan bit a bit del BF16 original, con verificación y cero discrepancias. El autor reporta pruebas formales en Lean 4 con 334 teoremas y verificación de integridad de la ruta de comunicación (roundtrip de dequantización 0-ULP, ABI C++20/C11) y un ratio de KL predicho de 0.6817x respecto a una cuantización uniforme de 4.0 bpw. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF o DPO).

## Capacidades
- Generación de texto conversacional en inglés y otros idiomas (idiomas concretos no disponibles).
- Razonamiento y respuesta a instrucciones en multimodal de imagen y texto (pipeline image-text-to-text).
- Entrada de imágenes y vídeo: el codificador de visión Perception se conserva completo en BF16.
- Soporte de API compatible con OpenAI (`/v1/chat/completions`) a través de xe-serve, además de interfaz web `/ui`.
- Procesamiento de contexto largo mediante atención: la longitud exacta no está especificada en la información disponible.
- Ejecución en tensor parallel (`--tp 2`) para repartir el modelo entre GPUs.
- Capacidad de cuantización fraccional por capa (asignación MCKP) que permite mantener el presupuesto global de bits.
- No se documentan en la información disponible capacidades de tool calling, agentes, audio o modo thinking.

## Casos de uso
- Despliegue multimodal en estación de trabajo con una sola GPU de 24-32 GB: cargando 20.32 GiB de pesos con xe-serve en una Intel Arc Pro B70 (32 GB) quedan márgenes para la caché KV, lo que permite servir un modelo de ~30B con visión sin infraestructura multi-GPU.
- Asistencia visual para documentación técnica: el modelo puede describir capturas de pantalla, diagramas o gráficos al tiempo que razona en texto; la conservación exacta del codificador de visión evita la pérdida de calidad que sufren otros esquemas de cuantización que también cuantizan el encoder.
- Atención al cliente con imágenes (por ejemplo, preguntas sobre productos o incidencias): la ventana de contexto larga y el soporte multi-turno permiten gestionar conversaciones con historial extenso; la API OpenAI facilita la integración en backends existentes.
- Procesamiento de documentos escaneados: extracción y resumen de información visual junto con texto en pipelines de análisis documental, aprovechando la ventana de contexto y el formato de entrada image-text-to-text.
- Demo o desarrollo local con cuantización de bajo coste: el checkpoint permite experimentar con un modelo ~30B en una Arc Pro B70 o en dos mediante `--tp 2`, con mayor velocidad de arranque y menor consumo de VRAM que el BF16.
- Investigación sobre cuantización post-entrenamiento: el repositorio puede servir de referencia para reproducir la receta KroQ v1 y sus verificaciones (roundtrip 0-ULP, passthrough byte-exact), útil en estudios de compresión de modelos multimodales.
- Servicio en contenedor: la imagen GHCR de xe-serve facilita el despliegue como servicios REST con `/ui` y la ruta `/v1/chat/completions`.

## Benchmarks y rendimiento
El autor publica mediciones propias de perplejidad en `wikitext-2-raw-v1` (4,088 tokens de evaluación) y de calidad de cuantización; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Variante | Tamaño en disco | PPL eval (↓) | Δ PPL vs BF16 | Forward KL (↓) | Acuerdo top-1 (↑) | SQNR medio de pesos |
|---|---:|---:|---:|---:|---:|---:|
| `meta-models/Muse-Glimmer-1.5-30B` (BF16) | 55.46 GiB | 9.8683 | 0.0000 | 0.00 mnat | 100.00% | ∞ |
| KroQ v1.0 4.0 bpw (pre-FKL) | 20.32 GiB | 9.9519 | +0.0836 | 12.90 mnat | 95.11% | 22.93 dB |
| KroQ v1.0 4.0 bpw (post-FKL, publicado) | 20.32 GiB | 9.9267 | +0.0584 | 13.10 mnat | 95.01% | 22.93 dB |

Gates de integridad reportados por el autor: formato KRQ1 (`wire_ver_u32 = 1`, `kroq_v1_cubic02_bresenham_1_8`), roundtrip de dequantización 0-ULP PASS, passthrough de tensores de visión, embeddings, normas y LM head PASS (1,020 tensores, 9,225,799,680 bytes, 0 discrepancias), ABI C++20 xe-serve y C11 PASS, overhead del sanado FKL en 0 bytes.

## Requisitos de hardware
- VRAM para inferencia: 20.32 GiB de pesos (21.8 GB en 6 shards) más buffers de activaciones y caché KV; el autor indica que encaja en una GPU de 24-32 GB con margen para KV.
- GPU recomendadas: Intel Arc Pro B70 (32 GB) en una o dos unidades; la cuantización se realizó nativamente en 2x Intel Arc Pro B70 (`bmg_g31`, kernel OpenCL trellis 0-ULP). Otras GPUs no están documentadas en la información disponible.
- Cabe en GPU de consumo: no confirmado por el autor en la información disponible; por tamaño de pesos (20.32 GiB) encajaría en GPUs de 24 GB o más, pero el runtime xe-serve está orientado a Intel Arc Battlemage.
- Opciones de despliegue: xe-serve v0.20.0 (binario Linux x86_64, pack de kernels AOT sin spill, imagen GHCR); llama.cpp, Ollama, vLLM y TGI no están soportados explícitamente en la información (formato propietario KRQ1).
- Tensor parallel: soportado con `--tp 2` (2x Intel Arc Pro B70).
- Latencia y throughput: no disponibles en la información de la búsqueda.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/runtime | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-KroQ-v1-4.0bpw | ~29.6B (base); 10.91B en metadatos | No disponible | Apache-2.0 | KRQ1 / safetensors / xe-serve | Hugging Face, 0 descargas, 0 likes |
| Muse-Glimmer-1.5-30B (BF16 base) | ~29.6B | No disponible | Apache-2.0 | safetensors / BF16 | Hugging Face |
| Otras cuantizaciones del mismo base | No disponible | No disponible | Apache-2.0 | No disponible | No disponible |

No se conocen en la información proporcionada otros modelos comparables de la misma categoría (multimodal ~30B) con datos que permitan una comparación numérica fiable.

## Limitaciones y advertencias
- Sesgos: no se documentan en la información proporcionada los sesgos del modelo base; el hecho de que las estadísticas de Fisher provengan de 6 dominios no elimina los sesgos inherentes del modelo original.
- Riesgo de alucinación: como todo modelo generativo de ~30B, puede inventar contenido; no se publican evaluaciones de fiabilidad ni de tasas de alucinación.
- Idiomas: la lista de idiomas no está disponible; no se puede asumir un soporte multilingüe amplio sin validación.
- Contexto: la longitud máxima de contexto no está especificada y debe verificarse antes de usarlo en producción.
- Licencia: Apache-2.0 permite uso comercial, pero el formato KRQ1 y xe-serve son herramientas del autor; conviene revisar la compatibilidad de licencia de terceros en la pila de despliegue.
- Formato propietario: KRQ1 no se carga en los toolchains estándar (llama.cpp, vLLM, TGI); requiere xe-serve, lo que limita la portabilidad y la comunidad (0 descargas en el Hub).
- Verificación limitada: los números de calidad son mediciones del propio autor en un único conjunto de evaluación (wikitext-2) y no hay benchmarks públicos de tarea (MMLU, HumanEval) ni validación independiente.
- El checkpoint está recién publicado (creado y actualizado el 2026-12-29) y no tiene historial de uso ni retroalimentación de la comunidad.
- Dependencia de GPU Intel Arc: el rendimiento en otras GPUs no está documentado y el soporte de la ruta ABI C++20/C11 puede no estar disponible en entornos sin xe-serve.

## Enlaces
- Checkpoint cuantizado: https://huggingface.co/SergiioB/Muse-Glimmer-1.5-30B-KroQ-v1-4.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Especificación KroQ (Lean 4): https://github.com/SergiioB/kroq
- Runtime xe-serve v0.20.0: https://github.com/SergiioB/xe-serve/releases/tag/v0.20.0
- Colección KroQ v1: https://huggingface.co/collections/SergiioB/kroq-v1-kronecker-fisher-quantized-models-6b33fa136dc0f5dcf309297b
- Dataset de evaluación wikitext-2-raw-v1 (referenciado en la model card): https://huggingface.co/datasets/Salesforce/wikitext
