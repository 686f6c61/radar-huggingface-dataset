# Seaofstarstc/DTLR-DeepSeek-R1-Distill-Qwen-1.5B-GSM8K

## Resumen

DTLR-DeepSeek-R1-Distill-Qwen-1.5B-GSM8K es un ajuste fino del modelo DeepSeek-R1-Distill-Qwen-1.5B, desarrollado por el usuario Seaofstarstc, que aplica la técnica DTLR (Differentiable Soft Token Latent Reasoning) para entrenar razonamiento latente mediante trayectorias de tokens suaves diferenciables. El modelo se entrena sobre el conjunto GSM8K con aumentación de razonamiento inverso, optimizando la entropía cruzada de la respuesta final a través de dichas trayectorias.

Se distribuye como un checkpoint completo de 1.777 millones de parámetros en formato safetensors, con las actualizaciones LoRA fusionadas en el backbone Qwen2. Su relevancia radica en que permite evaluar razonamiento matemático con decodificación de tokens suaves (soft thinking) usando un motor SGLang modificado, en lugar de la generación discreta estándar de Transformers.

El modelo está orientado a investigación en razonamiento latente y evaluación en GSM8K, con licencia MIT y soporte únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) con ajuste DTLR |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2 con 1.777 millones de parámetros, destilado por DeepSeek a partir de R1. Sobre esa base se aplica un ajuste fino con la metodología DTLR, que introduce trayectorias de tokens suaves diferenciables y entrena con entropía cruzada sobre la respuesta final. Las actualizaciones LoRA se fusionan en el backbone, por lo que el checkpoint resultante es un modelo completo estándar.

Los datos de entrenamiento son GSM8K con aumentación de razonamiento inverso. La inferencia con tokens suaves requiere un motor SGLang modificado (Soft Thinking) y un lanzador específico que activa decodificación Gumbel con temperatura de distribución 0,6, temperatura Gumbel 0,5 y top-k 50. La generación discreta estándar con `generate()` de Transformers también es posible, pero no ejecuta el modo de razonamiento latente.

## Capacidades

- Generación de texto en inglés con formato conversacional.
- Razonamiento matemático orientado a problemas de GSM8K.
- Razonamiento latente mediante tokens suaves (soft thinking) con el motor SGLang modificado.
- Evaluación reproducible con el script `eval_softthinking.sh` del repositorio DTLR.
- Carga estándar con `AutoModelForCausalLM` y `AutoTokenizer` de Transformers.
- Compatibilidad con text-generation-inference y endpoints compatibles según los tags del Hub.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Investigación en razonamiento latente: el modelo sirve como checkpoint de referencia para reproducir experimentos DTLR sobre GSM8K y comparar decodificación discreta frente a tokens suaves.
- Evaluación de matemáticas de primaria: permite medir precisión en problemas GSM8K con el pipeline de evaluación incluido en el repositorio.
- Estudio de decodificación Gumbel: útil para analizar el efecto de temperatura de distribución, temperatura Gumbel y top-k en la calidad del razonamiento.
- Base para experimentos de destilación: al derivar de DeepSeek-R1-Distill-Qwen-1.5B, sirve como punto de partida para nuevos ajustes con LoRA sobre tareas matemáticas.
- Prototipado de inferencia con SGLang: permite validar integraciones del motor modificado Soft Thinking en entornos de investigación.
- Análisis de trayectorias de tokens suaves: adecuado para inspeccionar cómo evolucionan las distribuciones intermedias durante el razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,6 GB de pesos más overhead de activaciones y KV cache; alrededor de 5-6 GB en la práctica.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; A100, H100 o RTX 4090 para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: Transformers para generación discreta; SGLang modificado (Soft Thinking) para inferencia con tokens suaves; text-generation-inference según los tags del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| DTLR-DeepSeek-R1-Distill-Qwen-1.5B-GSM8K | 1,777 M | no disponible | Razonamiento latente con tokens suaves | MIT |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,777 M | no disponible | Destilación de R1 sobre Qwen2 | MIT |
| Qwen2.5-1.5B | 1,54 B | no disponible | Modelo base generalista | Apache 2.0 |

El modelo DTLR comparte arquitectura y tamaño con DeepSeek-R1-Distill-Qwen-1.5B, pero añade el ajuste específico para razonamiento latente sobre GSM8K. Frente a Qwen2.5-1.5B, el checkpoint DTLR está especializado en matemáticas y requiere un motor de inferencia modificado para aprovechar su modo soft thinking.

## Limitaciones y advertencias

- El modo de razonamiento latente solo funciona con el motor SGLang modificado de Soft Thinking; `generate()` de Transformers ejecuta generación discreta y no reproduce el comportamiento entrenado.
- Entrenado exclusivamente en inglés y sobre GSM8K; el rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en problemas matemáticos fuera de la distribución de GSM8K.
- No se han publicado benchmarks que permitan verificar la ganancia frente al modelo base.
- Licencia MIT para las contribuciones DTLR, pero el checkpoint deriva de DeepSeek (MIT) y Qwen2.5 (Apache 2.0); deben conservarse los avisos upstream incluidos en NOTICE.
- El repositorio tiene pocas descargas (76) y ningún like, por lo que no hay validación comunitaria extensa.
- La fecha de creación del checkpoint es posterior a la de muchos modelos de referencia; conviene verificar compatibilidad de versiones de SGLang y Transformers.

## Enlaces

- Hugging Face: https://huggingface.co/Seaofstarstc/DTLR-DeepSeek-R1-Distill-Qwen-1.5B-GSM8K
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio DTLR: https://github.com/yuyao-cs/DTLR
- Instrucciones de inferencia DTLR: https://github.com/yuyao-cs/DTLR/blob/main/docs/inference.md#install-the-inference-environment
- Motor Soft Thinking: https://github.com/UCSB-AI/Soft-Thinking
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
