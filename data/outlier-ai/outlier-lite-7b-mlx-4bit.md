# Outlier-Ai/Outlier-Lite-7B-MLX-4bit

## Resumen

Outlier-Lite-7B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Qwen2.5-7B-Instruct, publicada por Outlier-Ai para su ejecución local en Apple Silicon (M1, M2, M3, M4) mediante el framework MLX. El modelo resuelve el problema de desplegar un LLM de 7.600 millones de parámetros en equipos Mac sin GPU dedicada, reduciendo el peso a aproximadamente 8,6 GB y permitiendo inferencia offline sobre Metal.

La model card es explícita: se trata de un artefacto de investigación ("research checkpoint") que no forma parte del producto Outlier y que ha sido reemplazado ("superseded") por la línea v1.8 del autor. El repositorio se conserva por reproducibilidad e interés histórico, no como recomendación de producción. La información técnica sobre el proceso de cuantización es escasa: la card menciona la etiqueta "awq" entre los tags, pero no documenta la receta exacta ni ofrece métricas de degradación respecto al modelo base.

Por su base Qwen2.5-7B-Instruct, hereda las capacidades del modelo original: generación de texto, razonamiento, código, matemáticas, soporte multilingüe en 15 idiomas y function calling. La licencia Apache 2.0 se mantiene del modelo original. Es relevante ahora únicamente como referencia para quienes investigan cuantización MLX o necesitan reproducir experimentos previos; para uso real, el autor dirige a sus tiers actuales (Nano 4B, Core 27B, Vision 35B-A3B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado a 4 bits en formato MLX |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 32.768 tokens, pero la card no lo confirma para esta cuantizacion) |
| Tipos de cuantizacion | 4 bits (MLX); la card incluye la etiqueta "awq" sin especificar la receta |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); tamano del repo 8,6 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen2.5-7B-Instruct original, un transformer decoder-only denso con atención completa y sin mezcla de expertos. No se ha reentrenado ni ajustado: la relación declarada con el modelo base es "quantized". Los pesos se han convertido al formato MLX para aprovechar el backend Metal en Apple Silicon, con cuantizacion a 4 bits que reduce el peso desde los aproximadamente 15 GB en bf16 hasta los 8,6 GB del repositorio.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en esta versión; esos datos corresponden al modelo base Qwen2.5-7B-Instruct y no se reproducen aquí. Tampoco se especifica la técnica exacta de cuantización (aunque el tag "awq" sugiere un enfoque de cuantización consciente de activaciones, no se confirma). La card advierte que el artefacto puede contener "adapters, overlays o variantes de cuantización experimentales" que no llegaron al producto final, por lo que las afirmaciones técnicas de revisiones anteriores deben considerarse provisionales.

## Capacidades

- Generación de texto y conversación multi-turno en modo instruct/chat.
- Razonamiento y resolución de problemas de conocimiento general.
- Generación de código y matemáticas (heredado de Qwen2.5-7B-Instruct).
- Function calling y tool use (el modelo base lo soporta; la card incluye el tag "function-calling").
- Capacidades multilingües en 15 idiomas, incluido el español.
- Ejecución 100% local y offline sobre Apple Silicon (M1/M2/M3/M4) mediante MLX y Metal.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en esta versión.

## Casos de uso

- Reproducción de experimentos de cuantización MLX: investigadores que necesiten comparar la degradación de un Qwen2.5-7B en 4 bits frente al original pueden cargar este checkpoint y medir perplejidad o exactitud en tareas controladas.
- Asistente de escritorio offline en Mac: un desarrollador puede integrar el modelo en una app local para resúmenes, redacción o Q&A sin enviar datos a la nube, aprovechando los 8,6 GB de peso que caben en un Mac con 16 GB de RAM unificada.
- Prototipado de agentes con tool calling en local: el soporte de function calling del modelo base permite probar flujos de llamadas a herramientas antes de migrar a un tier de producción.
- Generación de código en entornos sin conectividad: útil en escenarios de desarrollo en campo o con requisitos de confidencialidad, aunque el autor recomienda su modelo Qwen3-Coder-30B-A3B para código en producción.
- Evaluación comparativa de frameworks: sirve como referencia para comparar MLX frente a llama.cpp u Ollama en el mismo hardware Apple Silicon.
- Docencia y formación: permite demostrar en un aula el funcionamiento de un LLM cuantizado y su inferencia local sin depender de servicios externos.
- Archivado histórico: conservación del linaje Outlier para quienes estudian la evolución de los tiers del autor (Nano, Lite, Quick, Core).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que "los números de experimentos internos no son los tests de release" y no incluye tabla de métricas para este checkpoint.

## Requisitos de hardware

- VRAM/RAM unificada estimada: ~8,6 GB de pesos; se recomienda un mínimo de 16 GB de memoria unificada para dejar margen al contexto y al sistema.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4); el formato MLX no es compatible con GPUs NVIDIA o AMD.
- Cabe en Mac consumer: sí, en cualquier Mac con 16 GB o más de memoria unificada; en modelos de 8 GB no es viable.
- Opciones de despliegue: framework MLX (librería `mlx`), `mlx-lm` para generación, y la app Outlier (aunque este checkpoint no se distribuye en ella). No es compatible con vLLM, TGI ni llama.cpp en su formato actual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Outlier-Lite-7B-MLX-4bit | 7,6 B | no disponible | MLX 4-bit | Apache 2.0 | Research, superseded |
| Outlier-Lite-9B-MLX-4bit | 9 B | no disponible | MLX 4-bit | no disponible | Tier actual del autor |
| Outlier-Nano-4B-MLX-4bit | 4 B | no disponible | MLX 4-bit | no disponible | Tier de entrada actual |
| Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 tokens (según modelo base) | safetensors bf16 | Apache 2.0 | Modelo original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia card lo marca como "research checkpoint" no distribuido en la app y "superseded" por la línea v1.8; no debe usarse como recomendación de producción.
- Degradación por cuantización: la cuantización a 4 bits puede introducir pérdida de precisión frente al modelo base, especialmente en tareas de razonamiento matemático y código; no se documenta la magnitud.
- Riesgo de alucinación: inherente a los LLM de 7 B; sin datos específicos de este checkpoint.
- Sesgos: heredados del corpus de entrenamiento de Qwen2.5, no evaluados en esta versión.
- Limitaciones de plataforma: solo funciona en Apple Silicon con MLX; no es portable a CUDA, ROCm ni CPU convencional en su formato actual.
- Contexto no confirmado: aunque el modelo base soporta 32.768 tokens, la card no verifica la longitud efectiva tras la cuantización.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte para este artefacto.
- Contenido de la card: incluye enlaces de marketing y referencias a productos de pago; las afirmaciones técnicas de revisiones previas deben tratarse como provisionales según el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Lite-7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Tier actual Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Tier actual Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Tier actual Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Tier actual Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Tier multimodal Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B (MLX): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del autor: https://outlier.host/
