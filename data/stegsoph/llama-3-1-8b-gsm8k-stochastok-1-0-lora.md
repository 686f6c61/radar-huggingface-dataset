# stegsoph/llama-3.1-8b-gsm8k-stochastok-1.0-lora

## Resumen

`llama-3.1-8b-gsm8k-stochastok-1.0-lora` es un adaptador LoRA (PEFT) desarrollado por el usuario stegsoph sobre el modelo base `meta-llama/Llama-3.1-8B` de Meta. El adaptador está ajustado específicamente para resolver problemas aritméticos de tipo GSM8K y forma parte del experimento descrito en el paper "Stochasticity in Tokenization Improves Robustness" (arXiv:2604.16037), que estudia si la introducción de estocasticidad en la tokenización (StochasTok) durante el ajuste fino mejora la robustez del modelo.

El entrenamiento consistió en 200 pasos de optimizador sobre el dataset `openai/gsm8k` con tokenizaciones StochasTok a α = 1.0. Al tratarse de un adaptador y no de pesos completos, el repositorio ocupa apenas 0,1 GB y debe cargarse junto con el modelo base de 8.000 millones de parámetros. El interés actual es fundamentalmente de investigación: permite replicar el setup experimental del paper sin necesidad de reentrenar el modelo completo, y sirve para evaluar hasta qué punto la variabilidad en la segmentación en tokens afecta a la robustez en razonamiento matemático.

No se dispone de datos de evaluación publicados en la información proporcionada, ni de resultados de benchmarks que confirmen el impacto cuantitativo de esta configuración concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) con adaptador LoRA (PEFT) |
| Parámetros totales | Modelo base: 8.000 millones; adaptador LoRA: no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B) |
| Tipos de cuantización | No disponible (el adaptador se publica en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible explícitamente; el modelo base Llama 3.1 soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B, un transformer decoder-only con atención completa, RoPE, GQA (8 cabezas KV por 32 cabezas de consulta en el 8B), activaciones SwiGLU y normalización RMSNorm. El modelo base fue preentrenado por Meta sobre más de 15 billones de tokens y posteriormente sometido a alineación (SFT, RLHF y DPO según la documentación oficial de Llama 3.1).

El adaptador LoRA fue ajustado durante 200 pasos de optimizador sobre `openai/gsm8k` empleando tokenizaciones StochasTok con α = 1.0. StochasTok introduce estocasticidad en el proceso de segmentación en tokens, de modo que una misma secuencia puede tokenizarse de maneras distintas en cada paso; el objetivo experimental del paper es evaluar si esta variabilidad actúa como una forma de regularización que mejora la robustez del modelo ante cambios de tokenización en inferencia. No se detallan en la model card el rango del LoRA, los módulos objetivo, la tasa de aprendizaje, el tamaño de lote ni la composición exacta del dataset de entrenamiento más allá de la referencia a GSM8K.

## Capacidades

- Razonamiento aritmético de tipo GSM8K: el adaptador está especializado en resolver problemas verbales de matemáticas de nivel escolar siguiendo el formato `Question: <problema>\nAnswer:` con respuesta final tras `####`.
- Generación de texto autoregresiva heredada del modelo base Llama 3.1 8B.
- Soporte de tool calling y function calling: heredado del modelo base Llama 3.1, que incluye formato de llamada a herramientas; no se ha verificado su preservación tras el ajuste LoRA.
- Capacidades multilingües: heredadas del modelo base; no verificadas en el adaptador.
- Modo de razonamiento extendido (cadena de pensamiento): el formato GSM8K implica razonamiento paso a paso, pero no se documenta un modo "thinking" específico.
- No se documentan capacidades de visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Investigación sobre tokenización estocástica: replicar el experimento del paper arXiv:2604.16037 cargando el adaptador sobre Llama 3.1 8B y comparando métricas en GSM8K frente a un ajuste LoRA estándar (sin StochasTok). Es el uso principal para el que se publica el adaptador.
- Evaluación de robustez ante variaciones de tokenización: medir cómo cambia la precisión en GSM8K cuando el prompt se tokeniza de formas distintas, aprovechando que el adaptador fue entrenado con α = 1.0.
- Banco de pruebas para pipelines de evaluación matemática: usar el adaptador como baseline especializado en GSM8K dentro de un arnés de evaluación que compare checkpoints LoRA con y sin estocasticidad.
- Estudio de generalización fuera de dominio: aplicar el adaptador a problemas aritméticos de otros datasets (p. ej., MATH, SVAMP) para analizar si la regularización por tokenización estocástica transfiere a distribuciones distintas.
- Fine-tuning incremental sobre el adaptador: partir de este LoRA como inicialización para experimentos posteriores con otros α o con datasets mixtos, ya que el formato PEFT permite componer adaptadores.
- Docencia y formación en PEFT: ejemplo reproducible y de tamaño reducido (0,1 GB) para explicar cómo se publica y carga un adaptador LoRA sobre un modelo de 8B con la librería `peft`.
- Análisis de sensibilidad de modelos de razonamiento: cuantificar la varianza de las respuestas del modelo ante distintas semillas de tokenización en inferencia, útil para estudiar fiabilidad en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el requisito real viene del modelo base Llama 3.1 8B.
- VRAM estimada para inferencia del modelo base en FP16/BF16: en torno a 16 GB, más overhead de contexto y activaciones.
- VRAM estimada con cuantización 8 bits: aproximadamente 8-9 GB; con 4 bits (GGUF Q4_K_M o AWQ/GPTQ): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en BF16 con contextos largos; RTX 4090 (24 GB) es suficiente para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en BF16 o en GPUs de 8-12 GB si se cuantiza el modelo base a 4/8 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama requieren fusionar o cargar el adaptador junto con el modelo base (en vLLM se soporta `--enable-lora`; en llama.cpp es necesario convertir y combinar el LoRA). La librería de referencia es `peft` con `transformers`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stegsoph/llama-3.1-8b-gsm8k-stochastok-1.0-lora | Adaptador sobre 8B | 128.000 (base) | GSM8K con tokenización estocástica | llama3.1 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B | 8B | 128.000 | Propósito general | llama3.1 | Hugging Face (oficial) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | Instrucciones y razonamiento general | llama3.1 | Hugging Face (oficial) |
| Adaptadores LoRA comunitarios sobre Llama 3.1 8B para GSM8K | Adaptador sobre 8B | 128.000 (base) | GSM8K estándar | llama3.1 | Hugging Face (múltiples repositorios) |

La comparativa cuantitativa de rendimiento no está disponible porque el autor no publica métricas en la model card.

## Limitaciones y advertencias

- Especialización muy estrecha: el adaptador fue ajustado durante solo 200 pasos sobre GSM8K; es previsible que degrade capacidades generales del modelo base (instrucciones generales, código, conversación) al cargarse sin composición adicional.
- Sin métricas publicadas: no hay evaluación de precisión en GSM8K ni en otros benchmarks en la información disponible, por lo que no se puede verificar el efecto del ajuste.
- Riesgo de alucinación: como cualquier modelo de 8B ajustado en un dominio acotado, puede producir razonamientos plausibles pero incorrectos, especialmente fuera de la distribución GSM8K.
- Formato de prompt rígido: la model card exige `Question: <problema>\nAnswer:` y leer la respuesta tras `####`; otros formatos pueden degradar el rendimiento.
- Licencia llama3.1: el uso comercial está sujeto a la Llama 3.1 Community License, que incluye restricciones (p. ej., umbral de 700 millones de usuarios mensuales para licencia separada y política de uso aceptable de Meta).
- Idiomas no declarados en la model card del adaptador; el multilingüismo depende del modelo base y no ha sido validado tras el ajuste.
- Repositorio con 0 descargas y 0 likes y creado el 2026-12-28: no hay evidencia de uso comunitario ni de mantenimiento.
- El adaptador requiere descargar y aceptar la licencia del modelo base `meta-llama/Llama-3.1-8B` en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/stegsoph/llama-3.1-8b-gsm8k-stochastok-1.0-lora
- Paper de referencia (Stochasticity in Tokenization Improves Robustness): https://arxiv.org/abs/2604.16037
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Librería PEFT: https://huggingface.co/docs/peft
