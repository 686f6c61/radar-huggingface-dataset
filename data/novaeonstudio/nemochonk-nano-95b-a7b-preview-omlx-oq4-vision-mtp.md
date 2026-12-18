# NovaeonStudio/NemoChonk-Nano-95B-A7B-Preview-oMLX-oQ4-Vision-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oMLX-oQ4-Vision-MTP es una conversión cuantizada de la preview Mistral 5 Nano 95B-A7B de Mistral AI, publicada por Novaeon.Studio para Apple Silicon mediante la librería MLX y el formato oMLX. El checkpoint conserva los expertos nativos en MXFP4 y convierte el resto de pesos a oQ4, resultando en un archivo de aproximadamente 54,46 GiB (58,5 GB de repo) que acepta texto e imágenes y devuelve texto. No es un fine-tune ni una release oficial de Mistral, sino una conversión comunitaria.

El modelo es un MoE de 95.000 millones de parámetros totales con 7.000 millones activos por token, lo que lo sitúa en la categoría de modelos grandes con coste de inferencia reducido. Su relevancia actual radica en que permite ejecutar un modelo de escala 95B en un Mac con memoria unificada grande (el autor lo prueba en un M5 Max con 128 GiB), algo impracticable con pesos en fp16. La conversión mantiene capacidades de visión (pipeline image-text-to-text, arquitectura Pixtral) y decodificación especulativa multi-token (MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con visión (Pixtral), base Mistral Large 5 |
| Parametros totales | 95B (según nombre del modelo; no verificado) |
| Parametros activos | 7B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4 (pesos circundantes), MXFP4 nativo en expertos, 4-bit |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), 12 shards, 58,44 GB decimales |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de la familia Mistral Large 5, con 95B parámetros totales y 7B activos por token, según la nomenclatura del modelo. Incluye un codificador visual de tipo Pixtral para entrada image-text-to-text y soporte de decodificación especulativa multi-token (MTP), que el autor desactiva en sus pruebas. La conversión de Novaeon.Studio mantiene los expertos en MXFP4 nativo y cuantiza el resto de pesos a oQ4 para Apple Silicon, cargándolos con el loader de Mistral Large 5 de oMLX.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en la model card proporcionada. La información de entrenamiento del modelo base (mistralai/NemoChonk-Nano-95B-A7B-Preview) no está incluida en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y extracción de información visual (gráficos, facturas, tickets) con salida en texto o JSON.
- Razonamiento con modo de esfuerzo configurable (el autor solicita "low reasoning effort" en sus pruebas).
- Salida estructurada en JSON estricto (el modelo pasó 8/8 comprobaciones con parseo estricto en las pruebas del autor).
- Recuerdo de contexto multi-turno (recall de identificadores como `Q-832`).
- Aritmética básica y control negativo (responder `UNKNOWN` ante chart ausente).
- Decodificación especulativa MTP disponible en la arquitectura (desactivada en las pruebas del autor).
- Soporte de tool calling: no disponible en la información proporcionada.

## Casos de uso

- Extracción de campos de facturas y tickets a JSON: el modelo demostró extraer ID, estado e importes con dos decimales exactos (NX-418 · EUR 157.20, VK-593 · EUR 836.40) en las pruebas del autor, con parseo JSON estricto sin limpieza. Adecuado para pipelines de contabilidad donde un parser rechaza bloques Markdown.
- Lectura de gráficos y selección de opciones: en las pruebas, el modelo eligió correctamente la opción A y B en dos gráficos de barras con la misma pregunta, lo que lo hace útil para agentes que interpretan paneles visuales.
- Asistente local en Mac con memoria unificada grande: con 54,33 GiB de asignación pico MLX y 7,24 s de carga, cabe en un M5 Max de 128 GiB y permite inferencia privada sin nube.
- Procesamiento de documentos multi-página con recuperación: aunque el autor no lo probó, la combinación de visión y contexto conversacional lo hace candidato para extracción documental; requiere validación previa.
- Control negativo y detección de ausencia de información: el modelo respondió `UNKNOWN` cuando faltaba el gráfico, útil para sistemas que deben abstenerse en lugar de alucinar.
- Razonamiento aritmético con contexto visual: resolvió "18 de 45 → 40" en alemán, lo que sugiere uso en tareas de cálculo sobre datos extraídos de imágenes.
- Integración en aplicaciones oMLX en macOS: el checkpoint está pensado para el loader de Mistral Large 5 de oMLX (build b799745), por lo que encaja en apps nativas de Apple Silicon que ya usen esa librería.

## Benchmarks y rendimiento

El autor publica una comparación cualitativa de 8 tareas entre Nano oQ4 y un Qwen4 local oQ8 con LoRA, en un M5 Max de 128 GiB. No es un ranking ni una comparación de velocidad controlada.

| Check | Esperado | Nano oQ4 | Qwen4 oQ8 + LoRA |
|---|---|---|---|
| Aritmética en alemán | 18 de 45 → `40` | Pass | Pass |
| Ticket → JSON crudo | ID M7, status pending | Pass | Markdown fences |
| Recall multi-turno | `Q-832` | Pass | Pass |
| Chart ausente | `UNKNOWN` | Pass | Pass |
| Chart 1 | `A` | Pass | Pass |
| Chart 2 | `B` | Pass | Pass |
| Factura 1 | NX-418 · EUR 157.20 | Pass | Pass |
| Factura 2 | VK-593 · EUR 836.40 | Pass | Pass |
| **Estrictos** | **Una ejecución por caso** | **8/8** | **7/8** |

Tiempos de Nano (una observación por tarea, greedy, MTP off, cap de 512 tokens):

| Tarea | Tokens generados | Primer token (s) | Total (s) |
|---|---:|---:|---:|
| Aritmética en alemán | 33 | 2,448 | 3,613 |
| Ticket JSON | 43 | 0,197 | 0,933 |
| Recall | 47 | 0,091 | 0,902 |
| Chart ausente | 54 | 0,098 | 1,165 |
| Chart 1 | 21 | 3,596 | 3,997 |
| Chart 2 | 21 | 0,874 | 1,556 |
| Factura 1 | 56 | 1,076 | 2,266 |
| Factura 2 | 64 | 0,935 | 2,435 |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: asignación pico MLX de 54,33 GiB en las pruebas del autor; el repo ocupa 58,44 GB decimales en 12 shards safetensors.
- GPU recomendadas: Apple Silicon con memoria unificada grande; el autor probó en Apple M5 Max con 128 GiB. No hay datos para GPU NVIDIA.
- Cabe en consumer GPU: no hay datos; por el tamaño (54,33 GiB pico) no cabe en GPUs de 24 GB sin cuantización adicional.
- Despliegue: librería MLX y loader de Mistral Large 5 de oMLX (build b799745 o superior); el autor advierte que la app Mac 0.8.6rc2 lista el checkpoint como visión pero carece del loader. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: carga directa en 7,24 s; primer token entre 0,091 y 3,596 s según tarea (incluye prefill); total entre 0,902 y 3,997 s con 21-64 tokens generados. Una observación por tarea, no es una estimación de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oMLX-oQ4-Vision-MTP | 95B totales / 7B activos (no verificado) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX/oMLX, Apple Silicon |
| Qwen4-35B-A3B oQ8 (local, con LoRA) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face (NovaeonStudio) |
| Mistral Large 5 base (mistralai/NemoChonk-Nano-95B-A7B-Preview) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, pesos originales |

En la comparación del autor, Nano oQ4 obtuvo 8/8 estrictos frente a 7/8 del Qwen4 local (la diferencia fue un bloque Markdown en la salida JSON). Nano ocupó 4,51 GB menos de disco que el Qwen4 oQ8 (58,44 vs 62,95 GB). No hay comparación de velocidad controlada por usar rutas de servicio distintas.

## Limitaciones y advertencias

- Es una conversión comunitaria, no un fine-tune ni una release oficial de Mistral; el comportamiento puede diferir del modelo base.
- La evaluación del autor es una comprobación de integración de 8 tareas sintéticas, no un ranking ni un benchmark; no se probaron facturas reales, documentos largos, recuperación multipágina, uso de herramientas ni Turiq Bench.
- El autor advierte de que la app Mac oMLX 0.8.6rc2 lista el checkpoint como visión pero carece del loader de Mistral Large 5; es necesario verificar la build antes de descargar.
- Los tiempos publicados son una observación por tarea y no constituyen una estimación de throughput; las primeras peticiones de texto e imagen pueden incluir costes de warm-up.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir del nombre.
- Riesgo de alucinación en extracción documental: el autor recomienda verificar los valores extraídos contra el original antes de actuar sobre ellos.
- Licencia "mistral-5-ecosystem-open-weight-license": las restricciones concretas de uso comercial no están detalladas en la información disponible; consultar LICENSE.md.
- Idiomas soportados no disponibles; solo se observó funcionamiento en alemán e inglés en las pruebas.
- Longitud de contexto no disponible; no se debe asumir una ventana concreta.
- No hay soporte documentado para tool calling ni function calling en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/NovaeonStudio/NemoChonk-Nano-95B-A7B-Preview-oMLX-oQ4-Vision-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/734979ee6f2e51b194a223139ce58b00f7a6dde2
- Loader oMLX para Mistral Large 5: https://github.com/jundot/omlx/tree/b7997456c68efb997d819e458ec214407c519a21/omlx/patches/mistral_large5
- Qwen4-35B-A3B-oQ8-fp16-mtp (referencia del autor): https://huggingface.co/NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp
- Novaeon.Studio: https://novaeon.studio
