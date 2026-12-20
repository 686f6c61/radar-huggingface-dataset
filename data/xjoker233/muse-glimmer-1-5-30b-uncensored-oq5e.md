# xjoker233/Muse-Glimmer-1.5-30B-Uncensored-oQ5e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-oQ5e es una cuantización de precisión mixta en formato MLX (método oQ5e, con calibración imatrix) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, a su vez derivado de Muse-Glimmer-1.5-30B de Meta, un modelo denso multimodal de 29,6B de parámetros. La cuantización la publica el usuario xjoker233 y está pensada específicamente para ejecución en Apple Silicon mediante el runtime oMLX.

El modelo combina una ventana de contexto de 1.048.576 tokens con una arquitectura híbrida de atención (3:1 entre atención de ventana deslizante de 2048 tokens y atención completa), lo que lo hace apto para tareas de código y razonamiento agéntico con contextos muy largos. La cuantización aplica 5 bits afines (group_size=64) como base, con protección de mayor precisión en embed_tokens y capas de atención completa (6 bits) y en lm_head (8 bits), calibrada con 128 muestras de 512 tokens del dataset oqe_code_multilingual.

Su relevancia práctica radica en que permite ejecutar un modelo de 30B en Macs con 36 GB o más de memoria unificada, con un pico de memoria medido de unos 25,7–26,1 GB, y con soporte de decodificación especulativa DFlash-2 que multiplica por 2,5–3 la velocidad de decodificación sin pérdida apreciable de fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con atención híbrida (3:1 ventana deslizante 2048 + atención completa) |
| Parametros totales | 29,6B (modelo base); cuantización de 23,7 GB en disco |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | oQ5e (5-bit affine, group_size=64, con 6-bit en embed_tokens y capas de atención completa, 8-bit en lm_head); calibración imatrix con 128 muestras × 512 tokens |
| Idiomas soportados | No disponible (la model card no los declara; el dataset de calibración se llama oqe_code_multilingual) |
| Licencia | Apache 2.0, sujeta a la política de uso upstream de Muse-Glimmer |
| Formato de pesos | MLX (safetensors), librería mlx, runtime oMLX |
| Pipeline | image-text-to-text (multimodal entrada imagen + texto) |
| Modelo base | OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso multimodal de 29,6B de parámetros con atención híbrida: tres capas de atención de ventana deslizante de 2048 tokens por cada capa de atención completa, lo que permite alcanzar 1.048.576 tokens de contexto sin el coste cuadrático de una atención completa pura. El modelo acepta entradas de imagen y texto (pipeline image-text-to-text) y está orientado a generación de código y flujos agénticos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO: la model card de esta cuantización no los detalla y la información proporcionada no incluye la ficha del modelo base original. La innovación técnica destacable de esta versión concreta es la cuantización dinámica oQ5e con calibración imatrix, que protege con mayor precisión las capas más sensibles (embeddings, atención completa y cabeza de salida) para acercarse a la fidelidad del modelo en 5 bits. Además, el modelo está diseñado para funcionar junto al asistente DFlash-2 de decodificación especulativa, que acelera la generación manteniendo la fidelidad de los pesos objetivo de 5 bits.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" mediante el parámetro reasoning_effort ("low", "high", "xhigh"), según la configuración recomendada por Meta para flujos de código y agentes.
- Generación de código, incluyendo tareas complejas de múltiples archivos con reasoning_effort "high" o "xhigh".
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Soporte de tool calling y salida estructurada en JSON (hay throughput medido específicamente para "Structured JSON / Tool calls").
- Razonamiento agéntico multi-paso y flujos de trabajo con contexto largo (hasta 1.048.576 tokens).
- Capacidades multilingües: no disponible de forma explícita, aunque el dataset de calibración es multilingüe de código.
- Modo "uncensored": el modelo base está ajustado para reducir rechazos en contenido, según el nombre del modelo base.
- Decodificación especulativa opcional con DFlash-2 (assistant model de 4 bits en MLX).

## Casos de uso

- Generación de código en producción sobre Mac: el modelo produce código con calidad de 5 bits protegida y puede integrarse en editores o pipelines locales en Apple Silicon, con 44,5–50,2 tok/s medidos en M3 Max con DFlash-2.
- Asistentes de programación con contexto largo: con 1.048.576 tokens de ventana, permite cargar repositorios completos o documentación extensa sin truncar, útil para tareas de refactorización multi-archivo.
- Agentes con tool calling y salida estructurada: el modelo genera JSON y llamadas a herramientas a 51,3–57,9 tok/s en M3 Max con DFlash-2, adecuado para orquestadores de agentes locales.
- Razonamiento agéntico multi-paso: con reasoning_effort "high" o "xhigh" se usa en flujos que requieren planificación y verificación de pasos, como automatización de tareas de desarrollo.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados combinados con texto.
- Despliegue local con privacidad en equipos de desarrollo: al ejecutarse en oMLX sobre memoria unificada (36 GB / 64 GB+), los datos no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Evaluación de modelos sin censura en investigación: el ajuste "uncensored" permite estudiar respuestas del modelo en dominios sensibles sin filtros de rechazo, con las advertencias éticas y legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye mediciones de rendimiento de inferencia en Apple M3 Max (40-core GPU, 64 GB, 400 GB/s) con oMLX + DFlash-2 (block=8, verify_mode="dflash", petición única):

| Carga de trabajo | Solo objetivo | oMLX + DFlash-2 (block=8) | Memoria MLX pico |
|---|---:|---:|---:|
| Generación de código | 17,6 tok/s | 44,5 – 50,2 tok/s | ~25,7 GB |
| JSON estructurado / tool calls | 17,6 tok/s | 51,3 – 57,9 tok/s | ~25,7 GB |
| Contexto largo (PP4096/TG128) | 15,4 tok/s | 49,7 tok/s | ~26,1 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico medido de ~25,7 GB en generación de código y ~26,1 GB en contexto largo (PP4096/TG128); el repo ocupa 23,7 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada de 36 GB o 64 GB+ (según la model card).
- Referencia medida: Apple M3 Max de 40 núcleos de GPU, 64 GB, 400 GB/s de ancho de banda.
- No está pensado para GPUs NVIDIA/AMD: el formato es MLX y el runtime es oMLX, exclusivo de Apple Silicon.
- Opciones de despliegue: runtime oMLX con el asistente DFlash-2 (kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit) para decodificación especulativa; descarga con `hf download`.
- Configuración crítica en oMLX: fijar `"dflash_block_size": 8`, `"dflash_verify_mode": "dflash"` y `"dflash_draft_quant_enabled": false`; con el valor por defecto (9) y modo "adaptive" la velocidad de decodificación cae casi a la mitad.
- Muestreo recomendado: temperature 1.0, top_p 0.95, top_k 64; reasoning_effort "high" o "xhigh" para código complejo y "low" para ediciones rápidas.
- Latencia y throughput: 44,5–57,9 tok/s según carga con DFlash-2 frente a 15,4–17,6 tok/s solo con el objetivo (mejora de 2,5x–3x).
- Variante alternativa: xjoker233/Muse-Glimmer-1.5-30B-Uncensored-oQ4e ofrece ~16% más velocidad de decodificación y ~4,6 GB menos de huella de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-oQ5e (este) | 29,6B denso, cuantizado 5-bit | 1.048.576 | 44,5–57,9 tok/s en M3 Max con DFlash-2 | Apache 2.0 (sujeta a política upstream) | MLX / Apple Silicon |
| Muse-Glimmer-1.5-30B-Uncensored-oQ4e | 29,6B denso, cuantizado 4-bit | 1.048.576 (presumible, misma base) | ~16% más rápido que oQ5e, ~4,6 GB menos de memoria | Apache 2.0 (sujeta a política upstream) | MLX / Apple Silicon |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base sin cuantizar) | 29,6B denso | 1.048.576 | No disponible | Apache 2.0 (sujeta a política upstream) | Pesos completos, no MLX cuantizado |
| Muse-Glimmer-1.5-30B (Meta, original) | 29,6B denso multimodal | 1.048.576 | No disponible | Política de uso de Muse-Glimmer | Modelo original de Meta |

No se dispone de datos de benchmarks que permitan comparar la calidad frente a alternativas de otros proveedores; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo "uncensored", es esperable una menor mitigación de contenido sensible, sesgos y respuestas dañinas, aunque no se documenta.
- Riesgo de alucinación: no se documenta; como en todo modelo de 30B, existe riesgo, especialmente en contexto muy largo donde la atención de ventana deslizante puede perder detalle de posiciones antiguas.
- Limitaciones de contexto: aunque la ventana es de 1.048.576 tokens, la arquitectura híbrida 3:1 con ventana deslizante de 2048 implica que la atención completa solo ocurre en una de cada cuatro capas; la recuperación de información en posiciones muy lejanas no está garantizada.
- Restricciones de licencia: Apache 2.0, pero sujeta a la política de uso upstream de Muse-Glimmer; el ajuste "uncensored" puede entrar en conflicto con políticas de uso responsables en producción.
- Exclusividad de plataforma: el formato MLX y el runtime oMLX solo funcionan en Apple Silicon; no es desplegable en GPUs NVIDIA/AMD sin reconversión.
- Requisito de memoria: necesita al menos 36 GB de memoria unificada; en equipos de 32 GB no cabe con holgura (~26 GB de pico más el sistema).
- Configuración sensible: usar los valores por defecto de oMLX para DFlash (block_size 9, modo "adaptive") reduce la velocidad de decodificación casi a la mitad.
- Idiomas: no se declaran idiomas soportados; el soporte multilingüe no está garantizado más allá de lo que indique el modelo base.
- Datos de benchmarks ausentes: no hay evaluación publicada de calidad (MMLU, HumanEval, GSM8K) en la información disponible, por lo que la fidelidad de la cuantización solo está respaldada por la metodología imatrix, no por mediciones de precisión.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni historial de uso.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/xjoker233/Muse-Glimmer-1.5-30B-Uncensored-oQ5e
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Variante oQ4e: https://huggingface.co/xjoker233/Muse-Glimmer-1.5-30B-Uncensored-oQ4e
- Asistente DFlash-2 (MLX 4-bit): https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit
- Runtime oMLX: https://github.com/jundot/omlx
