# Sultang116/Llama-3.1-70B-Instruct-RTN-W8A16-PTQ-LSS

## Resumen

Llama-3.1-70B-Instruct-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-70B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) de 8 bits con activaciones en bfloat16, generada mediante el metodo RTN (round-to-nearest, sin calibracion) con tamano de grupo 128 y esquema simetrico. El resultado se almacena en formato compressed-tensors `pack-quantized`, pensado para su carga directa en vLLM con el kernel Marlin.

El modelo no es un modelo nuevo ni un fine-tuning: es una celda de una malla experimental controlada (la coleccion PTQ-LSS) disenada para estudiar como la cuantizacion post-entrenamiento afecta al comportamiento de LLMs en tareas de simulacion social, como la prediccion de respuestas a encuestas y de efectos de tratamiento. Todos los checkpoints de la coleccion se construyeron con la misma receta, datos de calibracion y versiones de herramientas; solo varian el metodo (RTN, GPTQ, AWQ), el ancho de bits y el modelo base.

La relevancia de este checkpoint es metodologica: proporciona un punto de comparacion reproducible frente al modelo base en bfloat16, con huella de integridad publicada y una receta exacta. No esta ajustado ni evaluado para usos generales, por lo que debe tratarse como material de investigacion. El modelo base subyacente es un transformer denso de 70B parametros con una ventana de contexto de 128.000 tokens, pero las especificaciones del checkpoint no anaden capacidades nuevas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), pesos cuantizados con compressed-tensors |
| Parametros totales | 19.750.200.416 (según safetensors del checkpoint cuantizado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1) |
| Tipos de cuantizacion | W8A16: pesos int8, grupo 128, simetrico, observador memoryless_minmax; activaciones en bfloat16; lm_head en bfloat16 |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion especifica en este checkpoint) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion de solo pesos del modelo meta-llama/Llama-3.1-70B-Instruct en la revision `1605565b47bb9346c5515c34102e054115b4f98b`. La arquitectura subyacente es la de Llama 3.1: un transformer denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU. La cuantizacion se aplica exclusivamente a los pesos de las capas lineales; la capa `lm_head` se mantiene en bfloat16 para preservar la calidad de la distribucion de salida.

El metodo empleado es RTN (round-to-nearest), es decir, redondeo directo sin calibracion ni optimizacion de escalas. Los pesos se almacenan como enteros de 8 bits con cuantizacion por grupo de 128 elementos y esquema simetrico, usando el observador `memoryless_minmax` de llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. No hay entrenamiento adicional, RLHF ni DPO especificos de este checkpoint: todas las capacidades provienen del modelo base. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. La verificacion de carga y generacion se realizo con vLLM 0.25.0 usando el kernel Marlin, y en el estudio se ejecuto con paralelismo de pipeline (PP=2, Ray) sobre dos maquinas NVIDIA GB10.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Llama 3.1 70B Instruct, sin modificaciones por la cuantizacion.
- Generacion de codigo y matematicas: capacidades del modelo base, no reevaluadas en este checkpoint.
- Soporte de tool calling / function calling: heredado del modelo base Instruct, no verificado en esta version cuantizada.
- Razonamiento multi-paso y uso como agente: posible en teoria por herencia del base, pero no evaluado ni garantizado en este checkpoint.
- Capacidades multilingues: las del modelo base (8 idiomas oficiales de Llama 3.1), sin evaluacion especifica publicada para esta version.
- Modo thinking: no disponible.
- Vision y audio: no disponibles (modelo solo texto).
- Simulacion social: unica capacidad evaluada explicitamente en el estudio de origen, mediante prediccion de respuestas a encuestas y de efectos de tratamiento.

## Casos de uso

- Investigacion sobre cuantizacion post-entrenamiento: usar este checkpoint como celda de control W8A16 RTN para comparar frente a GPTQ, AWQ y el modelo base en bfloat16, manteniendo constantes receta, calibracion y versiones de herramientas.
- Simulacion social basada en LLM: replicar experimentos de prediccion de respuestas a encuestas y de efectos de tratamiento, donde el checkpoint fue disenado y evaluado especificamente.
- Despliegue de bajo coste en inferencia: servir el modelo con vLLM usando el kernel Marlin para reducir el footprint de pesos frente al bfloat16, manteniendo activaciones en 16 bits.
- Reproducibilidad de experimentos: verificar la integridad del checkpoint mediante `ckpt_sha` y `SHA256SUMS` antes de incorporarlo a un pipeline de investigacion.
- Comparativas de calidad de cuantizacion: medir perplexity en WikiText-2 y otras metricas de comportamiento para cuantificar la degradacion (o no) frente al modelo base.
- Despliegue en entornos multi-GPU con paralelismo de pipeline: replicar la configuracion PP=2 con Ray sobre dos nodos, como en el estudio original.
- Base para estudios de robustez: analizar si la cuantizacion W8A16 altera sesgos o comportamientos del modelo base en tareas de simulacion.

## Benchmarks y rendimiento

El unico dato de calidad publicado es la perplexity de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | Token PPL | Incremento de PPL |
|---|---|---|
| Llama-3.1-70B-Instruct (bf16) | 3.778 | — |
| Este modelo (W8A16 RTN) | 3.762 | -0.41% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El descenso de perplexity de -0,41% es anomalo respecto a lo esperado en cuantizacion (normalmente se observa un ligero aumento) y debe interpretarse con cautela: puede deberse a la variabilidad de la metrica o a efectos del redondeo, no a una mejora real de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 74 GB solo para pesos en W8A16 (el repo ocupa 73,7 GB), mas overhead de activaciones, cache KV y estado del runtime de vLLM.
- GPU recomendadas: dos GPU con al menos 40-48 GB cada una (A100 80GB, H100 80GB, L40S 48GB) usando paralelismo de pipeline o tensor; el estudio original uso PP=2 sobre dos NVIDIA GB10.
- Cabe en consumer GPU: no de forma directa. Una RTX 4090 (24 GB) o RTX 3090 (24 GB) no puede alojar los pesos completos; requeriria offload a CPU o particionado en varias GPU, con degradacion severa de latencia.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor); llama.cpp, Ollama y TGI no estan verificados para este formato compressed-tensors `pack-quantized`.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (W8A16 RTN) | ~70B (19,75B en safetensors cuantizado) | 128.000 | W8A16, grupo 128, simetrico | Llama 3.1 Community | Hugging Face, 26 descargas |
| meta-llama/Llama-3.1-70B-Instruct (bf16) | 70B | 128.000 | bf16 | Llama 3.1 Community | Hugging Face, ampliamente usado |
| Otros checkpoints PTQ-LSS (GPTQ, AWQ, 4 bits) | ~70B | 128.000 | GPTQ / AWQ, 8 y 4 bits | Llama 3.1 Community | Coleccion PTQ-LSS del mismo autor |

No se dispone de datos de rendimiento comparativo en benchmarks estandar entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe usarse en produccion sin evaluacion propia.
- Calidad no verificada fuera del dominio del estudio: solo se publica perplexity en WikiText-2; no hay evaluaciones de razonamiento, codigo, matematicas ni tool calling.
- Metodo RTN sin calibracion: al no usar datos de calibracion, las escalas de cuantizacion pueden ser suboptimas en algunas capas frente a GPTQ o AWQ, con riesgo de degradacion no detectada por la perplexity.
- Riesgo de alucinacion: heredado del modelo base; la cuantizacion puede amplificarlo en dominios no evaluados.
- Sesgos: no se han publicado analisis de sesgo especificos para este checkpoint; los del modelo base aplican.
- Restricciones de licencia: Llama 3.1 Community License, con la Acceptable Use Policy asociada; el uso comercial esta permitido bajo condiciones, pero requiere revision de los terminos.
- Idiomas: no hay evaluacion multilingue especifica; el comportamiento en idiomas distintos del ingles no esta verificado.
- Integridad: debe comprobarse `ckpt_sha` y `SHA256SUMS` antes de usar el checkpoint; el autor advierte que `agent30_build.json` fue editado para sustituir rutas absolutas locales.
- Formato de despliegue restringido: el formato compressed-tensors `pack-quantized` esta verificado solo con vLLM 0.25.0 y kernel Marlin; otros runtimes pueden no cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-70B-Instruct-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
