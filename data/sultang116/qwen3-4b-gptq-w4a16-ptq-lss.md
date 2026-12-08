# Sultang116/Qwen3-4B-GPTQ-W4A16-PTQ-LSS

## Resumen

Qwen3-4B-GPTQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-4B, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantizacion de solo pesos (weight-only) en 4 bits mediante GPTQ, con activaciones en bfloat16 (esquema W4A16), empaquetada en el formato `pack-quantized` de compressed-tensors y pensada para servirse con vLLM. El modelo base Qwen3-4B es un transformer denso de aproximadamente 4.022 millones de parametros desarrollado por el equipo Qwen de Alibaba, con licencia Apache-2.0.

El problema que aborda este checkpoint no es el rendimiento bruto, sino la reproducibilidad de un estudio sobre el impacto de la cuantizacion post-entrenamiento (PTQ) en simulacion social basada en LLM. El autor lo genero para medir como la cuantizacion de solo pesos (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de modelos usados en tareas de simulacion social, como la prediccion de respuestas a encuestas y de efectos de tratamiento, comparandolo con el modelo base en bfloat16.

Es relevante ahora porque ofrece un artefacto pequeno (2,7 GB en el repositorio) que reduce aproximadamente a la mitad el peso del Qwen3-4B original en bf16, con una degradacion de perplejidad medida de solo +1,34 % en WikiText-2, y porque documenta de forma inusualmente rigurosa la receta de cuantizacion, el dataset de calibracion y las huellas de integridad del checkpoint. No obstante, es un checkpoint de investigacion, no un modelo afinado ni evaluado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B); pesos cuantizados con GPTQ |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | GPTQ W4A16: pesos int4, group size 128, simetrico, observer memoryless_minmax, actorder static, block_size 128, dampening_frac 0.01; activaciones bfloat16; `lm_head` excluido y mantenido en bfloat16 |
| Idiomas soportados | no disponibles (calibracion en ingles C4; el modelo base Qwen3-4B es multilingue) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-4B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; libreria vllm |

## Arquitectura y entrenamiento

El checkpoint deriva del Qwen3-4B en la revision `1cfa9a7208912126459214e8b04321603b3df60c`, un transformer denso de unos 4.022 millones de parametros. La model card no describe la arquitectura interna del modelo base (atencion, normalizacion, etc.) ni sus datos de entrenamiento originales; esa informacion corresponde a la model card de Qwen/Qwen3-4B y no se incluye aqui. Lo que si detalla es el proceso de cuantizacion: GPTQ de solo pesos en 4 bits con grupo de 128, simetrico, usando el observer `memoryless_minmax`, `actorder: static`, tamano de bloque 128 y un factor de amortiguamiento de 0,01. Las activaciones permanecen en bfloat16 y la capa `lm_head` se excluye de la cuantizacion.

La calibracion se realizo con datos en ingles de C4 (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador de C4 empleado en el paper de GPTQ. Las herramientas usadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico para cargar y generar con vLLM 0.25.0 usando el kernel Marlin. La receta exacta esta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`. No se mencionan RLHF, DPO ni innovaciones de decodificacion en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3-4B, aunque no se documentan evaluaciones especificas en este checkpoint.
- Codigo y matematicas: presumiblemente soportadas por el modelo base, sin datos de benchmark en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada para este checkpoint.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el modelo base Qwen3-4B es multilingue, pero la calibracion de esta cuantizacion se hizo solo con ingles, lo que puede sesgar el comportamiento en otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Servido eficiente: compatible con vLLM mediante el kernel Marlin, con pesos int4 y activaciones bf16.

## Casos de uso

- Estudio de sensibilidad a la cuantizacion: reproducir el experimento del autor comparando este checkpoint con el Qwen3-4B en bf16 en tareas de simulacion social (respuestas a encuestas y prediccion de efectos de tratamiento), midiendo el desplazamiento de comportamiento atribuible a la PTQ.
- Simulacion social a escala: usar el modelo para generar respuestas sinteticas de agentes en encuestas o escenarios contrafactuales, aprovechando el menor peso del checkpoint para ejecutar muchas instancias en paralelo en una sola GPU.
- Despliegue con vLLM en entornos con VRAM limitada: servir el modelo con `vllm serve` en GPUs de gama media, ya que los pesos int4 reducen el espacio ocupado frente al bf16 y el kernel Marlin esta verificado.
- Evaluacion de pipelines de cuantizacion: emplear el checkpoint como referencia para validar recetas GPTQ propias (group size, actorder, dampening) comparando la perplejidad frente a los 13,645 del modelo base.
- Investigacion sobre robustez de LLM en ciencias sociales computacionales: analizar si la cuantizacion introduce sesgos sistematicos en la prediccion de opiniones o efectos de tratamiento, un aspecto poco estudiado frente a las metricas clasicas de perplejidad.
- Prototipado de bajo coste: usar el checkpoint como sustituto ligero del Qwen3-4B en fases de desarrollo y pruebas de integracion, antes de pasar a produccion con el modelo completo, dado que la degradacion medida es pequena (+1,34 % de perplejidad).

## Benchmarks y rendimiento

La unica metrica publicada es la perplejidad de tokens en WikiText-2 raw test, con ventanas no solapadas de 2048 tokens, siguiendo el protocolo de los papers de GPTQ y AWQ.

| Modelo | Perplejidad de tokens | Incremento de perplejidad |
|---|---|---|
| Qwen3-4B (bf16) | 13,645 | — |
| Este modelo (GPTQ W4A16) | 13,828 | +1,34 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 2,7 GB (repositorio completo); con cache KV y overhead de vLLM, cabe holgadamente en GPUs de 8 GB o mas.
- GPU recomendadas: cualquier GPU con soporte del kernel Marlin en vLLM (Ampere o superior), como RTX 3090, RTX 4090, A100 o H100. Para cargas de investigacion pequenas, una RTX 4090 es suficiente.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB o superiores, dependiendo de la longitud de contexto y del tamano de lote.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor). No se documenta compatibilidad con llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Qwen3-4B GPTQ W4A16) | 4,02 B | int4 W4A16, group 128 | no disponible | 13,828 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-4B (bf16) | 4,02 B | ninguna (bf16) | no disponible | 13,645 | Apache-2.0 | Hugging Face |
| Qwen3-4B AWQ / RTN (mencionados en el estudio) | 4,02 B | int4/int8 AWQ, RTN | no disponible | no disponible | Apache-2.0 | no disponible |

La model card menciona que el estudio compara RTN, GPTQ y AWQ a 8 y 4 bits, pero no publica los resultados de las variantes AWQ ni RTN, por lo que la comparativa cuantitativa con esas alternativas no esta disponible.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social; no debe asumirse calidad de produccion.
- Perplejidad no equivale a calidad: un incremento de +1,34 % en WikiText-2 no garantiza que las tareas de razonamiento, codigo o matematicas se mantengan intactas.
- Calibracion solo en ingles: el dataset C4 en ingles puede degradar el comportamiento en castellano u otros idiomas respecto al modelo base.
- Riesgo de alucinacion: inherente al modelo base Qwen3-4B; no se documenta ninguna mitigacion adicional en este checkpoint.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada; los sesgos del modelo base se heredan y pueden amplificarse con la cuantizacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3-4B y citar adecuadamente.
- Dependencia de herramienta: verificado solo con vLLM 0.25.0 y kernel Marlin; otros motores de inferencia pueden no cargar el formato `pack-quantized`.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-4B-GPTQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
