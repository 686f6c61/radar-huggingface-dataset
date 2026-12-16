# Seaofstarstc/DTLR-DeepSeek-R1-Distill-Qwen-7B-DeepScaleR

## Resumen

DTLR-DeepSeek-R1-Distill-Qwen-7B-DeepScaleR es un ajuste fino (finetune) del modelo DeepSeek-R1-Distill-Qwen-7B, desarrollado por el usuario Seaofstarstc, que aplica la metodologia DTLR (Differentiable Token-Level Reasoning) para entrenar razonamiento latente mediante tokens suaves diferenciables. El modelo parte de la arquitectura Qwen2 de 7.615 millones de parametros y se ha entrenado sobre el dataset DeepScaleR-Preview-Dataset con un objetivo de entropia cruzada sobre la respuesta final a traves de trayectorias de tokens suaves diferenciables.

La propuesta tecnica es relevante porque introduce una capa de "soft thinking" o razonamiento latente: en lugar de generar tokens discretos durante la fase de pensamiento, el modelo puede operar sobre distribuciones de tokens diferenciables, lo que permite entrenar el proceso de razonamiento de extremo a extremo mediante retropropagacion. Esto lo diferencia de los modelos de razonamiento estandar que dependen de RLHF o de cadenas de pensamiento discretas.

El checkpoint se distribuye como un modelo completo con las actualizaciones LoRA fusionadas en el backbone, en formato safetensors y compatible con la libreria transformers, aunque la inferencia con tokens suaves requiere un motor SGLang modificado del proyecto Soft Thinking. La licencia es MIT y el modelo esta orientado principalmente a tareas de razonamiento matematico y generacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16; repo de 15,2 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only con 7.615 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA cuyas actualizaciones se fusionaron posteriormente en el backbone, dando lugar a un checkpoint completo y autonomo. El entrenamiento utiliza el dataset agentica-org/DeepScaleR-Preview-Dataset, orientado a problemas matematicos de razonamiento.

La innovacion principal es el objetivo de entrenamiento DTLR: entropia cruzada sobre la respuesta final a traves de trayectorias de tokens suaves diferenciables. En lugar de entrenar solo con tokens discretos, el modelo aprende a razonar en un espacio latente de tokens suaves, lo que permite propagar gradientes a traves del proceso de pensamiento. En inferencia, el modelo puede usarse de dos formas: generacion discreta estandar con `generate()` de Transformers, o decodificacion con tokens suaves mediante el motor SGLang modificado del proyecto Soft Thinking, que emplea decodificacion Gumbel con temperatura de distribucion 0,6, temperatura Gumbel 0,5 y top-k 50.

## Capacidades

- Generacion de texto en ingles con soporte conversacional.
- Razonamiento matematico, entrenado especificamente sobre el dataset DeepScaleR.
- Razonamiento latente mediante tokens suaves (soft thinking) cuando se usa el motor de inferencia modificado.
- Generacion discreta estandar compatible con el pipeline `text-generation` de transformers.
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- No se documenta soporte de tool calling, function calling ni capacidades de vision o audio.
- No se documenta soporte multilingue mas alla del ingles.

## Casos de uso

- Evaluacion de investigacion en razonamiento latente: el modelo sirve como referencia para reproducir y comparar la metodologia DTLR frente a modelos de razonamiento discreto, usando el script de evaluacion sobre GSM8K incluido en el repositorio.
- Resolucion de problemas matematicos de nivel escolar y competitivo: el ajuste sobre DeepScaleR lo orienta a problemas de algebra y aritmetica, donde el razonamiento paso a paso mejora la precision de la respuesta final.
- Experimentos de decodificacion con tokens suaves: investigadores que trabajen en soft thinking pueden integrar este checkpoint en el motor SGLang modificado para estudiar el efecto de la temperatura Gumbel y el top-k en la calidad del razonamiento.
- Generacion de texto conversacional en ingles: al ser un modelo de 7B con formato conversacional, puede desplegarse como chatbot de proposito general en entornos de investigacion.
- Base para ajustes finos posteriores: al estar fusionado el LoRA y distribuirse en formato Transformers estandar, sirve como punto de partida para nuevos finetunes con tecnicas de razonamiento.
- Benchmarking de infraestructura de inferencia: util para comparar el rendimiento de transformers frente a SGLang modificado en cargas de razonamiento con decodificacion latente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la existencia de resultados en el repositorio del proyecto (yuyao-cs/DTLR) y un script de evaluacion sobre GSM8K, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB para los pesos del modelo (7.615 millones de parametros a 2 bytes por parametro), mas memoria para el contexto y el KV cache.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB seria necesario cuantizar, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (generacion discreta), text-generation-inference y endpoints compatibles segun los tags; para inferencia con tokens suaves se requiere el SGLang modificado del proyecto Soft Thinking.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DTLR-DeepSeek-R1-Distill-Qwen-7B-DeepScaleR | 7,6B | no disponible | Razonamiento latente con tokens suaves (DTLR) | MIT | Hugging Face (72 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6B | no disponible | Distilacion de R1 sobre Qwen2 | MIT | Hugging Face |
| Qwen2.5-7B | 7,6B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |

El modelo comparado mas directo es su base DeepSeek-R1-Distill-Qwen-7B, del que hereda arquitectura y pesos iniciales; la diferencia es el ajuste DTLR sobre DeepScaleR y la capacidad de inferencia con tokens suaves. Frente a Qwen2.5-7B, que es el origen arquitectonico, el modelo esta especializado en razonamiento matematico y no en proposito general.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Qwen2.5 y DeepSeek-R1 hereda los sesgos de sus datos de entrenamiento originales.
- Riesgo de alucinacion: presente como en cualquier modelo de 7B; el entrenamiento en matematicas no elimina el riesgo en dominios fuera de distribucion.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: MIT para las contribuciones DTLR, pero el checkpoint deriva de DeepSeek (MIT) y Qwen2.5 (Apache 2.0), cuyos avisos deben conservarse segun la model card.
- Caveat de produccion: la inferencia con tokens suaves requiere un motor SGLang modificado y un entorno especifico; con `generate()` estandar solo se obtiene generacion discreta, por lo que el comportamiento puede diferir del entrenado.
- El numero de descargas (72) y likes (0) indica un modelo muy reciente y poco validado por la comunidad; no hay benchmarks publicados en la informacion disponible.
- El repositorio ocupa 15,2 GB, lo que puede incluir pesos duplicados o en multiples precisiones; conviene revisar el contenido antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Seaofstarstc/DTLR-DeepSeek-R1-Distill-Qwen-7B-DeepScaleR
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Repositorio DTLR: https://github.com/yuyao-cs/DTLR
- Instrucciones de inferencia DTLR: https://github.com/yuyao-cs/DTLR/blob/main/docs/inference.md
- Motor Soft Thinking: https://github.com/UCSB-AI/Soft-Thinking
- Dataset DeepScaleR: https://huggingface.co/datasets/agentica-org/DeepScaleR-Preview-Dataset
