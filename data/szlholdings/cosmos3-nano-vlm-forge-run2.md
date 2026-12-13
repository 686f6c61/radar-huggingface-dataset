# SZLHOLDINGS/cosmos3-nano-vlm-forge-run2

## Resumen

Cosmos3-Nano-VLM Forge Run2 es un modelo de lenguaje y vision (VLM) de tipo image-text-to-text publicado por SZLHOLDINGS bajo el identificador `cosmos3-nano-vlm-forge-run2`. Se construye sobre una base denominada Cosmos3-Nano-VLM, descrita por el autor como una fusión de Qwen3-VL-8B con 750 tensores, y se somete a un ajuste fino supervisado (SFT) sobre un conjunto de datos propietario de 4.970 filas denominado "forge clean set". El modelo tiene 8.767 millones de parámetros y un repositorio de 17,5 GB en formato safetensors, con arquitectura declarada `qwen3_vl` y pipeline de transformers.

La relevancia de esta ficha es fundamentalmente metodológica y de trazabilidad: el propio autor documenta en la model card que la evaluación posterior al entrenamiento arroja un veredicto "RED", con un empeoramiento de la pérdida de validación de texto de -0,1522 respecto al modelo base (2,0062 frente a 1,8540). El autor indica explícitamente que el modelo se publica por transparencia y procedencia de artefactos, no como una mejora desplegable, y que los pesos se liberan en abierto por directriz del propietario.

Se trata, por tanto, de un artefacto de investigación con fines de auditoría y reproducción, no de un modelo recomendado para producción. La información disponible sobre idiomas, cuantizaciones y detalles de arquitectura más allá de la base Qwen3-VL es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3-VL (tag `qwen3_vl`); fusión declarada de Qwen3-VL-8B con 750 tensores |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 8.192 tokens (contexto de entrenamiento documentado); contexto máximo de inferencia no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16/fp32 master durante entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada, ver limitaciones) |
| Formato de pesos | safetensors (5 shards, 17,53 GB); checkpoint consolidado `model.pt` de 17.534.556.999 bytes |

## Arquitectura y entrenamiento

El modelo parte de una base descrita como Cosmos3-Nano-VLM, una fusión de Qwen3-VL-8B con 750 tensores. La arquitectura es un transformer multimodal con torre de visión y cuerpo de lenguaje, compatible con la librería `transformers` y el pipeline `image-text-to-text`. El ajuste fino se realizó sobre las capas finales del modelo de lenguaje (layers 28-36), manteniendo congeladas la torre de visión y las capas iniciales.

El entrenamiento consistió en 2 épocas sobre un conjunto limpio de 4.970 filas, equivalentes a 2.485 pasos de optimizador con acumulación de gradiente 4, micro-batch 1 y contexto de 8.192 tokens. Se usó bf16 con Adam fusionado, master en fp32, learning rate 2e-5 con decaimiento coseno, warmup de 2 pasos y semilla 0. La pérdida final de entrenamiento fue 0,1153. El autor documenta la ejecución en una GPU Blackwell del estate, con inicio el 2026-12-08T16:38Z y finalización a las 18:24:49Z.

La evaluación posterior (lap108f/k) se realizó sobre una muestra de texto de 100 filas de validación y 100 de entrenamiento, cargando el checkpoint exacto (750/750 claves, 0 faltantes, 0 inesperadas). Los resultados muestran degradación: pérdida de validación base 1,8540 frente a 2,0062 de Run2, con una mejora de validación negativa de -0,1522. El autor clasifica el resultado como "RED" y señala que hay intentos posteriores (forge_bf1) en curso.

## Capacidades

- Generación de texto conversacional en formato multimodal image-text-to-text, según el pipeline declarado.
- Procesamiento de imágenes y texto conjuntamente, heredado de la base Qwen3-VL.
- Ajuste fino supervisado orientado a conversación (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` según tags).
- Capacidades de tool calling, agentes, matemáticas o razonamiento avanzado: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de procedencia de artefactos: el modelo sirve como caso de estudio reproducible de un pipeline de SFT con evaluación negativa documentada, útil para investigadores que estudien prácticas de publicación transparente.
- Reproducción de experimentos de ajuste fino sobre Qwen3-VL: permite replicar la receta (2 épocas, 4.970 filas, capas 28-36) para comparar metodologías de congelación selectiva.
- Investigación sobre degradación por sobreajuste: la diferencia entre pérdida de entrenamiento (2,1708) y validación (2,0062) frente a la base (1,8540) ofrece un caso concreto para estudiar olvido catastrófico en ajustes cortos.
- Evaluación de pipelines de conversión de checkpoints: los 5 shards safetensors con verificación sha256 y mapeo exacto 750/750 permiten validar herramientas de conversión de `model.pt` a formato Hugging Face.
- Docencia y formación en MLOps: el modelo ilustra buenas prácticas de trazabilidad (hashes, tamaños, fechas, veredictos) y de gestión de experimentos fallidos.
- Pruebas de infraestructura de inferencia: al ser un VLM de ~8,7B parámetros en safetensors, puede usarse para validar despliegues de transformers o servidores compatibles con endpoints, sin expectativa de calidad de producción.
- No se recomienda su uso en atención al cliente, generación de código en producción ni tareas que requieran fiabilidad, dado el veredicto negativo del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta métricas de pérdida durante el ajuste y la evaluación:

| Metrica | Modelo base | Run2 |
|---|---|---|
| Pérdida de validación (texto, 100 filas) | 1,8540 | 2,0062 |
| Pérdida de entrenamiento (texto, 100 filas) | no disponible | 2,1708 |
| Mejora de validación | referencia | -0,1522 (negativa) |
| Pérdida final de entrenamiento (SFT) | no disponible | 0,1153 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 17,5 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto corto.
- En cuantización de 8 bits: en torno a 9-10 GB de VRAM; en 4 bits: en torno a 5-6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 para cuantización.
- Cabe en GPU de consumo (RTX 4090, 3090) en bf16 con contexto limitado o en cuantizaciones de 8/4 bits, siempre que se generen los pesos cuantizados.
- Opciones de despliegue: `transformers` (librería declarada), servidores compatibles con endpoints; vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-VLM Forge Run2 | 8,77B | 8.192 (entrenamiento) | Pérdida val. 2,0062 (degradada frente a base) | other | Hugging Face, 5 shards safetensors |
| Qwen3-VL-8B (base declarada) | ~8B | no disponible en esta ficha | Pérdida val. 1,8540 en el eval del autor | según Qwen | Hugging Face |
| Cosmos3-Nano-VLM (base) | ~8,77B (750 tensores) | no disponible | Referencia del eval | no disponible | Referenciado por el autor, disponibilidad no confirmada |

No se dispone de datos de benchmarks que permitan comparar con alternativas de la misma categoría más allá de la comparación interna con la base.

## Limitaciones y advertencias

- El autor declara veredicto "RED": el modelo degrada la pérdida de validación de texto frente a la base (-0,1522), por lo que no debe usarse como mejora desplegable.
- Riesgo elevado de alucinación y de respuestas degradadas, dado el ajuste fino sobre un conjunto pequeño (4.970 filas) y la evaluación negativa.
- El ajuste solo cubre las capas 28-36 del LM; la torre de visión y las capas iniciales están congeladas, lo que limita la adaptación multimodal.
- Idiomas soportados no declarados; no se garantiza comportamiento multilingüe.
- Licencia "other": es necesario revisar los términos completos del repositorio antes de cualquier uso comercial; no se especifican restricciones en la información disponible.
- Contexto de entrenamiento de 8.192 tokens; no se documenta el contexto máximo de inferencia.
- No se publican cuantizaciones oficiales; cualquier GGUF o AWQ sería de terceros y sin verificación del autor.
- El modelo se publica por transparencia y procedencia, no como artefacto listo para producción; el autor indica que hay intentos posteriores en curso.
- La model card contiene terminología interna del autor ("estate", "lap108e", "forge_bf1") que dificulta la reproducibilidad externa.
- Sesgos conocidos: no documentados; al heredar de Qwen3-VL, podrían persistir sesgos de la base, pero no se detallan.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/cosmos3-nano-vlm-forge-run2
- Model card del autor (incluida en el repositorio, sección README)
- Publicación de LinkedIn referenciada en la búsqueda web: https://www.linkedin.com/posts/ray-parent-81555272_viredup-visucceed-forgenerationstocome-activity-6497922659773407232-m8-- (no relacionada con el modelo; sin relevancia técnica)
- Paper, blog, repositorio o demo oficiales: no disponibles en la información proporcionada.
