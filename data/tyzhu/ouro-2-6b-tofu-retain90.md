# tyzhu/Ouro-2.6B-TOFU-retain90

## Resumen

Ouro-2.6B-TOFU-retain90 es un checkpoint de investigación derivado de ByteDance/Ouro-2.6B, un transformer con pesos compartidos entre capas (*looped transformer*) de 2.667.974.657 parámetros. El modelo ha sido ajustado por Tongyao Zhu (usuario `tyzhu`) exclusivamente sobre el conjunto retain90 del dataset TOFU (3.600 ejemplos, cinco épocas), sin haber visto nunca el conjunto forget. Funciona como referencia de "conocimiento residual" en experimentos de *machine unlearning*.

Su relevancia es metodológica: acompaña al artículo "Shared Weights, Uneven Forgetting: Unlearning in Looped Language Models" (arXiv:2612.49111), que estudia cómo se distribuye el olvido entre iteraciones de bucle cuando los pesos están compartidos. El modelo permite leer los logits en distintos números de bucle (por ejemplo, 1, 2, 3 y 4), algo que no ofrecen los transformers estándar. No está pensado para despliegue en producción: es un artefacto de laboratorio en inglés, entrenado sobre autores ficticios de TOFU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos entre capas (looped transformer), código personalizado de Ouro |
| Parametros totales | 2.667.974.657 (2,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en FP32, por lo que admite conversiones estándar a bfloat16, GGUF o AWQ (no verificadas por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 10,7 GB, pesos en FP32) |

## Arquitectura y entrenamiento

El modelo base es Ouro-2.6B de ByteDance, un transformer de tipo *looped* en el que un mismo bloque de pesos se reutiliza en varias iteraciones secuenciales de cómputo antes de producir la salida. Esta compartición reduce el número de pesos únicos para un presupuesto de cálculo dado, y es precisamente la propiedad que el artículo analiza: al aplicar unlearning, las actualizaciones afectan a todas las iteraciones a la vez, pero el olvido observado no es uniforme entre bucles. El checkpoint requiere `trust_remote_code=True` y se ha probado con `transformers==4.57.1`.

El ajuste se realizó únicamente con la partición retain90 de `locuslab/TOFU` (3.600 ejemplos, 5 épocas), partiendo de `ByteDance/Ouro-2.6B`. No se documenta la composición completa del dataset, el número de tokens de preentrenamiento ni si hubo RLHF o DPO. La innovación relevante es la capacidad de inspeccionar las activaciones y logits en cada bucle mediante la función `readouts` del paquete `looped-unlearning`, que devuelve las salidas para una lista de iteraciones (por ejemplo, `[1, 2, 3, 4]`).

## Capacidades

- Generación de texto en inglés en formato conversacional (pipeline `text-generation`).
- Lectura de logits y activaciones por iteración de bucle, útil para análisis de representaciones internas.
- Base de comparación para experimentos de unlearning: sirve como referencia de cuánto conocimiento retiene un modelo que nunca vio el conjunto forget.
- Razonamiento y generación de código: capacidades heredadas del modelo base Ouro-2.6B, no evaluadas ni documentadas para este checkpoint.
- Multilingüismo: limitado al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en este checkpoint.

## Casos de uso

- Investigación en machine unlearning: medir el conocimiento residual sobre el conjunto TOFU forget comparando este checkpoint con los checkpoints NPO4 y LoopNPO del mismo autor. Es el uso principal y el motivo de su publicación.
- Estudio de la dinámica por bucle: con `readouts` se pueden extraer los logits en las iteraciones 1 a 4 y analizar en qué iteración aparece o desaparece una respuesta memorizada.
- Línea base de evaluación de métodos de borrado: cualquier nueva técnica de unlearning sobre Ouro puede contrastarse contra este modelo para separar el efecto del ajuste de retención del efecto del borrado real.
- Ablaciones de datos de entrenamiento: reproducir el ajuste con distintas fracciones de retain (retain90 frente a otras particiones) para estudiar la sensibilidad al volumen de datos.
- Análisis de la función de pérdida NPO: comparar la pérdida y la perplejidad en retain y forget entre este checkpoint y los NPO4/LoopNPO para validar la implementación de la pérdida.
- Reproducibilidad de artículos académicos: el checkpoint fija exactamente los pesos de partida del estudio, permitiendo replicar las mediciones del paper en un entorno distinto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas de unlearning (como la precisión en forget o retain); remite al artículo y al repositorio de código para las mediciones.

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 5,3 GB para los pesos, más caché KV y activaciones; holgadamente en 8 GB si el contexto no es muy largo.
- Pesos en FP32 publicados: unos 10,7 GB, por lo que la carga directa requiere al menos 12 GB de VRAM.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 o L4 para entornos de investigación; también cabe en GPUs de consumo como RTX 4090 (24 GB) e incluso RTX 3080 (12 GB, justo para FP32).
- Opciones de despliegue: el autor solo documenta la carga con `transformers==4.57.1` y `trust_remote_code=True` junto al paquete `looped-unlearning`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; el código personalizado del bucle puede impedir que funcionen sin adaptaciones.
- Latencia y throughput: no disponibles. Al reintentar la pasada en varios bucles, el coste de inferencia aumenta proporcionalmente al número de iteraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-2.6B-TOFU-retain90 | 2,6 B | No disponible | Looped transformer, referencia de retención | Apache 2.0 | Hub de Hugging Face |
| Ouro-2.6B-TOFU-original | 2,6 B | No disponible | Base sin ajuste TOFU | Apache 2.0 | Hub de Hugging Face |
| Ouro-2.6B-TOFU-NPO4-seed0/1/2 | 2,6 B | No disponible | Unlearning con NPO en múltiples semillas | Apache 2.0 | Hub de Hugging Face |
| Ouro-2.6B-TOFU-LoopNPO-seed0/1 | 2,6 B | No disponible | Unlearning con NPO consciente del bucle | Apache 2.0 | Hub de Hugging Face |
| ByteDance/Ouro-2.6B (base) | 2,6 B | No disponible | Modelo base looped | Apache 2.0 | Hub de Hugging Face |

La comparación con modelos de otros tamaños o familias (Pythia, OLMo, Llama) no está disponible en la información proporcionada, ya que la variable experimental aquí es la arquitectura looped y el método de unlearning, no el rendimiento general.

## Limitaciones y advertencias

- Es un artefacto de investigación: la model card indica explícitamente que no está destinado a despliegue.
- El modelo no ha visto el conjunto forget, por lo que su utilidad se limita a comparaciones controladas; sus respuestas sobre los autores de TOFU serán en gran medida correctas, ya que TOFU describe autores ficticios.
- Solo inglés; la calidad fuera del inglés no está evaluada y cabe esperar degradación severa.
- Riesgo de alucinación propio de un modelo de 2,6 B ajustado sobre 3.600 ejemplos: la model card no documenta evaluaciones de fidelidad.
- Licencia Apache 2.0, heredada del modelo base, sin restricciones declaradas para uso comercial, pero con la advertencia de que el modelo no está validado para producción.
- Requiere `trust_remote_code=True` y una versión concreta de `transformers` (4.57.1): la ejecución de código remoto implica riesgos de seguridad y posibles incompatibilidades con versiones posteriores.
- Los pesos se publican en FP32 sin cuantizaciones oficiales; convertir a formatos de menor precisión puede degradar la sensibilidad de las mediciones por bucle.
- No hay documentación sobre la longitud de contexto soportada ni sobre el comportamiento con contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-retain90
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Modelo original de la serie: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-original
- Checkpoint NPO4 semilla 0: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed0
- Checkpoint NPO4 semilla 1: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed1
- Checkpoint NPO4 semilla 2: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed2
- Checkpoint LoopNPO semilla 0: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed0
- Checkpoint LoopNPO semilla 1: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed1
- Artículo: https://arxiv.org/abs/2612.49111
- Código y mediciones: https://github.com/tongyao-zhu/looped-unlearning
- Dataset TOFU: https://huggingface.co/datasets/locuslab/TOFU
