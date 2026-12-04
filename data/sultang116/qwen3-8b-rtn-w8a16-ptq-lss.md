# Sultang116/Qwen3-8B-RTN-W8A16-PTQ-LSS

## Resumen
Qwen3-8B-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-8B de Alibaba Qwen, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento de solo pesos (weight-only) en formato W8A16: los pesos se almacenan como enteros de 8 bits con grupo de 128 y simetria, mientras que las activaciones permanecen en bfloat16. La capa `lm_head` se mantiene en bfloat16. El objetivo declarado por el autor no es distribuir un modelo de produccion, sino servir de material de estudio sobre como la cuantizacion post-entrenamiento afecta al comportamiento de LLMs empleados en simulacion social.

El modelo base Qwen3-8B es un transformer denso de aproximadamente 8.190 millones de parametros, con licencia Apache-2.0 y capacidades de razonamiento, generacion de codigo y soporte multilingue. Esta version conserva la arquitectura y el tokenizador del original; solo cambia el formato numerico de los pesos. El autor reporta una perdida de calidad minima: un incremento de perplejidad de tan solo el 0,26 % en WikiText-2 y una recuperacion de MMLU del 99,99 % respecto al modelo en bfloat16.

Su relevancia es doble. Por un lado, demuestra que la cuantizacion RTN a 8 bits en solo pesos es practicamente transparente en calidad para este tamano de modelo, lo que la convierte en una opcion atractiva para reducir huella de memoria en despliegue. Por otro, su naturaleza de checkpoint de investigacion implica que no ha sido ajustado ni evaluado para usos generales, por lo que debe tratarse con cautela fuera del contexto del estudio para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B); cuantizacion weight-only W8A16 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | RTN W8A16: pesos int8, grupo 128, simetrico, observer memoryless_minmax; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados de Qwen3-8B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen3-8B, un transformer denso decoder-only. Sobre esa base, este checkpoint aplica una cuantizacion post-entrenamiento de solo pesos mediante RTN (round-to-nearest), sin calibracion ni datos de ajuste. Los pesos se cuantizan a enteros de 8 bits con estrategia de grupo de tamano 128 y esquema simetrico, usando el observer `memoryless_minmax`. Las activaciones no se cuantizan y permanecen en bfloat16, de ahi la denominacion A16. La capa de salida `lm_head` queda excluida de la cuantizacion y se conserva en bfloat16.

El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el autor verifica que el checkpoint carga y genera con vLLM 0.25.0. No se realizo ningun entrenamiento adicional, RLHF ni DPO sobre este checkpoint: es una transformacion puramente numerica del modelo base en la revision `b968826d9c46dd6066d109eabc6255188de91218`. El autor incluye metadatos de construccion (`agent30_build.json`), la receta exacta (`recipe.yaml`) y un fichero `SHA256SUMS` con hashes por fichero, ademas de una huella global del checkpoint (`ckpt_sha`).

## Capacidades
- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-8B original, incluyendo modos de razonamiento con etiquetas think.
- Generacion de codigo y matematicas: el modelo base esta entrenado para tareas de programacion y resolucion de problemas matematicos.
- Soporte multilingue: heredado del modelo base (no se detalla la lista exacta de idiomas en la informacion disponible).
- Tool calling y function calling: capacidad del Qwen3-8B original, presumiblemente preservada tras la cuantizacion.
- Razonamiento multi-paso y uso como agente: heredado del modelo base.
- Capacidades especiales: el modelo base Qwen3 soporta modo de pensamiento explicito; esta version cuantizada no anade ni elimina capacidades, solo cambia la precision numerica de los pesos.

## Casos de uso
- Estudio de cuantizacion en simulacion social: es el proposito declarado del checkpoint; permite comparar el comportamiento del modelo cuantizado frente al bfloat16 en tareas de prediccion de respuestas a encuestas y efectos de tratamiento.
- Despliegue con memoria reducida: al almacenar los pesos en int8, la huella de memoria del modelo baja aproximadamente a la mitad respecto al bfloat16, lo que facilita servirlo en GPUs con VRAM limitada usando vLLM.
- Servicio de inferencia con vLLM: el autor confirma compatibilidad con vLLM 0.25.0; se puede lanzar con `vllm serve` y aprovechar el batching continuo y el page attention del servidor.
- Generacion de codigo asistida: al conservar las capacidades del Qwen3-8B, puede usarse en tareas de autocompletado y generacion de codigo donde la precision de pesos int8 sea suficiente.
- Prototipado de pipelines de agentes: su soporte heredado de tool calling permite integrarlo en flujos de agentes con llamadas a funciones, con menor coste de memoria que la version completa.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia W8A16 frente a variantes GPTQ o AWQ a 8 y 4 bits dentro del mismo estudio, permitiendo medir el impacto de cada metodo.

## Benchmarks y rendimiento

| Modelo | Perplejidad (WikiText-2) | Incremento PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Qwen3-8B-RTN-W8A16-PTQ-LSS | 9,747 | +0,26 % | 0,7493 | 99,99 % |

Los datos de perplejidad se calculan sobre WikiText-2 raw test con ventanas no solapadas de 2048 tokens, siguiendo la metodologia de los articulos de GPTQ y AWQ. MMLU se mide con 5-shot. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al ser W8A16, los pesos ocupan aproximadamente 8 GB (frente a unos 16 GB en bfloat16); el repo pesa 9,6 GB. Hay que sumar la memoria para activaciones en bfloat16 y la cache KV, que dependen de la longitud de contexto y del tamano de lote.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con lotes grandes; tambien funciona en GPUs consumer de gama alta.
- GPU consumer: cabe en tarjetas con 16 GB o mas de VRAM, como RTX 4080, RTX 4090 o RTX 5080, siempre que se limite el contexto y el lote. En tarjetas de 12 GB puede ser ajustado segun la longitud de contexto.
- Opciones de despliegue: vLLM es la opcion verificada por el autor (version 0.25.0). El formato compressed-tensors `pack-quantized` esta orientado a vLLM; no se confirma soporte en llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-RTN-W8A16-PTQ-LSS | 8,19 B | no disponible | W8A16 RTN | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-8B (bf16) | 8,19 B | no disponible | ninguna (bf16) | Apache-2.0 | Hugging Face, amplio ecosistema |
| Variantes GPTQ/AWQ de Qwen3-8B | 8,19 B | no disponible | 8 y 4 bits con calibracion | Apache-2.0 | Hugging Face (segun autor del estudio) |

La comparativa directa con otras variantes cuantizadas del mismo modelo base se limita a lo declarado en la model card: el autor menciona haber producido tambien variantes GPTQ y AWQ a 8 y 4 bits dentro del mismo estudio, pero no se ofrecen sus resultados en la informacion disponible. Frente al Qwen3-8B en bfloat16, la diferencia de calidad medida es marginal (+0,26 % de perplejidad y 99,99 % de recuperacion MMLU).

## Limitaciones y advertencias
- Checkpoint de investigacion: el autor lo declara explicitamente como material para estudiar el efecto de la cuantizacion en simulacion social; no esta ajustado ni evaluado para otros usos.
- Riesgo de alucinacion: heredado del Qwen3-8B base; la cuantizacion no lo elimina y podria alterarlo de forma no medida en tareas fuera del estudio.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; se heredan los del modelo base.
- Idiomas: no se detalla la cobertura linguistica de esta version; se asume la del Qwen3-8B original, pero no esta verificado.
- Licencia: Apache-2.0 permite uso comercial, pero al ser un checkpoint de investigacion conviene validar la calidad en el dominio concreto antes de usarlo en produccion.
- Compatibilidad: el formato compressed-tensors `pack-quantized` esta pensado para vLLM; otros motores de inferencia podrian no cargarlo.
- Integridad: el autor proporciona `SHA256SUMS` y `ckpt_sha`, por lo que conviene verificar los hashes tras la descarga.
- Contexto: la longitud de contexto no se especifica en la informacion disponible y debe consultarse en la model card del Qwen3-8B base.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
