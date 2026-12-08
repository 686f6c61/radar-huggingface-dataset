# sergolsub/copernicus-31B-MLX-4bit

## Resumen

Copernicus-31B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Poindexter-Labs/Copernicus-31B, publicada por el usuario sergolsub. Su propósito es permitir la ejecución del modelo original de 31.273 millones de parámetros en hardware Apple Silicon mediante la librería `mlx_lm`, reduciendo el peso en disco desde los 33,77 GB de la versión de 8 bits hasta los 18,42 GB. La conversión no implica reentrenamiento ni cambios arquitectónicos: se parte de la conversión de 8 bits del mismo autor, se desquantiza y se recuantiza con cuantización afín de 4 bits y el mismo tamaño de grupo.

El modelo base pertenece a la familia Gemma 4 (según los tags del repositorio), con arquitectura transformer de 31B parámetros, aunque la model card no detalla la composición exacta de capas ni la longitud de contexto. La relevancia de esta ficha radica en que documenta una conversión práctica para desarrollo local en Mac, con métricas de latencia, memoria y calidad medidas sobre un conjunto de evaluación propio orientado a decisiones (clasificación, elección entre opciones y puntuación de severidad), no a generación de texto libre.

La licencia Apache 2.0 se hereda del repositorio upstream. El autor advierte explícitamente de que, en caso de conflicto, prevalece la licencia del repositorio original. La model card incluye sumas de verificación SHA-256 de todos los archivos, lo que facilita la validación de descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, según tags; detalle de capas no disponible) |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX 4 bits (cuantización afín, mismo group size que la versión de 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base; prevalece la del upstream en caso de conflicto) |
| Formato de pesos | safetensors en layout MLX (13 shards), más scripts Python de inferencia |

## Arquitectura y entrenamiento

El modelo base Copernicus-31B es un transformer de 31B parámetros etiquetado como `gemma4` en los tags de Hugging Face. La model card de esta conversión no aporta detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni composición del dataset de entrenamiento. Tampoco se documenta si el modelo original pasó por RLHF, DPO u otras fases de alineamiento.

La innovación técnica de este repositorio no está en la arquitectura, sino en el proceso de cuantización y en la infraestructura de evaluación que lo acompaña. La conversión a 4 bits se realizó a partir de la versión de 8 bits del mismo autor (desquantización seguida de recuantización afín de 4 bits con el mismo tamaño de grupo), y se evalúa con un conjunto de pruebas propio que mide precisión, tasa de respuestas "noul", acierto en elección, puntuación y perplejidad de calibración. Además, se incluye una comparación de divergencia KL entre las distribuciones de probabilidad de decisión de la versión de 8 bits y la de 4 bits (KL medio de 6,52e-03, p95 de 2,45e-02, máximo de 7,14e-02 sobre 100 filas). El repositorio incorpora scripts específicos (`copernicus_mlx.py`, `d3_mlx.py`, `knowline_mlx.py`) y ficheros de configuración (`decision_config.json`, `joint_config.json`) para la inferencia con cabezas de decisión.

## Capacidades

- Inferencia de texto mediante `mlx_lm` en Apple Silicon, con un cargador propio (`Copernicus`) que expone un método `decide`.
- Modo de decisión estructurada: clasificación binaria tipo "noul", elección entre criterios con etiquetas (`choice`) y puntuación ordinal sobre una lista de criterios (`score`).
- Procesamiento de entradas con contexto conversacional (el ejemplo de la model card usa un mensaje de cliente con número de pedido e incidencia).
- Soporte de plantilla de chat (`chat_template.jinja`) para formateo de conversaciones.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible; la model card no las menciona.

## Casos de uso

- Triaje de tickets de soporte: el método `decide` con tipo `choice` permite enrutar una incidencia a un equipo concreto (por ejemplo, facturación frente a envíos) según los criterios definidos, tal como muestra el ejemplo de la model card con el pedido #7821.
- Detección de intención de reembolso: con el tipo `noul` se puede clasificar si el cliente solicita un reembolso a partir del texto libre de la incidencia, como en el ejemplo del pedido #4411 cobrado dos veces.
- Priorización de incidencias técnicas: el tipo `score` con criterios ordinales ("cosmetic", "annoying", "blocks") permite asignar severidad a errores de infraestructura, como el fallo de exportación por cuota de disco.
- Clasificación por lotes en local: al ejecutarse en un Mac mini M4 Pro con 48 GB y ocupar 18,56 GB de memoria residente, es viable procesar colas de decisiones en un equipo de sobremesa sin GPU dedicada.
- Prototipado de sistemas de decisión antes de desplegar en servidor: la conversión de 4 bits permite validar umbrales y criterios con una calidad cercana a la de 8 bits (84,4 % frente a 87,8 % de precisión) antes de invertir en infraestructura mayor.
- Evaluación comparativa de cuantizaciones: los scripts y métricas incluidas (KL, perplejidad, latencia) sirven para auditar el impacto de la cuantización en un pipeline propio antes de adoptar el modelo en producción.
- Automatización de respuestas en aplicaciones macOS: al integrarse con `mlx_lm`, puede incorporarse en herramientas nativas de Apple Silicon para tareas de etiquetado y decisión sin conexión a servicios externos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación propia del autor sobre un conjunto de decisión, medida en un Mac mini M4 Pro de 48 GB. No son benchmarks estándar (MMLU, HumanEval, GSM8K).

| Versión | Precisión | noul | choice | score | PPL | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|
| 8 bits | 87,8 % | 90,0 % | 92,0 % | 80,0 % | 1,867 | 33,77 GB | 4712 ms |
| 4 bits | 84,4 % | 87,5 % | 88,0 % | 76,0 % | 1,889 | 18,42 GB | 4680 ms |
| original (bf16) | no medido | no medido | no medido | no medido | no medido | no medido | no medido |

Divergencia KL de las probabilidades de decisión entre la versión de 8 bits y la de 4 bits: media 6,52e-03, p95 2,45e-02, máximo 7,14e-02 sobre 100 filas. No se registraron probabilidades del modelo original, por lo que no hay KL directa bf16 → 4 bits.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,42 GB en disco y 18,56 GB de memoria residente máxima medida en la conversión de 4 bits.
- Hardware de referencia: Mac mini M4 Pro con 48 GB de memoria unificada; el modelo se cargó en 6,47 s.
- GPU recomendadas: Apple Silicon con al menos 24-32 GB de memoria unificada para margen de seguridad; no se documenta soporte para GPU NVIDIA o AMD en esta conversión.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente (M-series Pro/Max con 32 GB o más); no aplica a GPUs discretas convencionales por el formato MLX.
- Opciones de despliegue: `mlx_lm` y el cargador propio `copernicus_mlx.py`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: mediana de 4680 ms por decisión y 0,32 decisiones cortas por segundo en modo sostenido, según la medición del autor.
- Almacenamiento: 18,5 GB de repositorio, repartidos en 13 shards safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| copernicus-31B-MLX-4bit | 31,27B | no disponible | MLX 4 bits | Apache 2.0 | Hugging Face, 44 descargas |
| copernicus-31B-MLX-8bit | 31,27B | no disponible | MLX 8 bits | Apache 2.0 | Hugging Face |
| Poindexter-Labs/Copernicus-31B (bf16) | 31,27B | no disponible | bf16 | Apache 2.0 | Hugging Face (upstream) |

No se dispone de información sobre otros modelos comparables de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: no evaluado en la información disponible; las métricas publicadas miden decisiones estructuradas, no generación abierta.
- La cuantización a 4 bits degrada la calidad respecto a 8 bits: precisión del 84,4 % frente al 87,8 %, y puntuación del 76,0 % frente al 80,0 %.
- No hay medición de la divergencia KL frente al modelo original en bf16, solo frente a la versión de 8 bits, lo que limita la evaluación del impacto real de la cuantización.
- Longitud de contexto e idiomas soportados no documentados; no se puede garantizar un comportamiento multilingüe ni conversaciones largas.
- Restricciones de licencia: Apache 2.0 heredada; el autor indica que prevalece la licencia del repositorio upstream en caso de conflicto, por lo que conviene revisar el LICENSE original antes de uso comercial.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no hay pesos GGUF ni soporte para otras plataformas de inferencia.
- El repositorio tiene muy poca adopción (44 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que la validación comunitaria es mínima.
- El uso previsto en los ejemplos es la decisión estructurada; no se documenta su comportamiento en tareas generativas generales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/copernicus-31B-MLX-4bit
- Modelo base: https://huggingface.co/Poindexter-Labs/Copernicus-31B
- Conversión de 8 bits del mismo autor: https://huggingface.co/sergolsub/copernicus-31B-MLX-8bit
