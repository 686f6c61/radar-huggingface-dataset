# the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano

## Resumen

BUSTA-BB-Nemotron-3-Nano es un ajuste fino de NVIDIA Nemotron 3 Nano 30B-A3B BF16 desarrollado por The MITRE Corporation para razonamiento sobre ejecucion de codigo binario x86-64. El modelo recibe el desensamblado de un basic block y un estado deseado del registro de salida, y devuelve predicciones estructuradas de los valores de los registros de entrada, etiquetando cada registro como "knowable" (determinable) o "unknowable" (indeterminable, cuando varios valores de entrada son compatibles con el mismo estado de salida). Forma parte de la familia BUSTA-BB, junto con una variante sobre Qwen3-1.7B.

El modelo parte de una arquitectura Nemotron H (hibrida, con capas de atencion y componentes tipo Mamba/SSM segun la nomenclatura del autor base) con 31.577.937.344 parametros totales, de los cuales aproximadamente 3B estan activos por token al tratarse de un modelo MoE. El ajuste se realizo con Group Relative Policy Optimization (GRPO) combinado con Low-Rank Adaptation (LoRA), tecnicas de RL y adaptacion eficiente de parametros que permiten especializar el modelo sin reentrenar todos los pesos.

La relevancia del modelo radica en su aplicacion a ingenieria inversa y analisis de malware: predecir valores de entrada de un basic block a partir de su salida es un problema inverso de razonamiento sobre ejecucion que tradicionalmente requiere emulacion o analisis simbolico. El modelo alcanza un 99,8% de respuestas validas y un 95,2% de acierto en valores de registros "knowable" sobre el conjunto de evaluacion del paper, lo que lo situa muy por encima del modelo base y de la variante pequena de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (hibrida, transformer con componentes SSM/Mamba; implementacion `nemotron_h` en transformers) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | ~3B (modelo MoE, segun nomenclatura A3B del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en bfloat16; el base admite cuantizacion estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | NVIDIA Nemotron Open Model License (pesos derivados); contribuciones de MITRE (deltas de pesos y documentacion) bajo Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 13 shards, ~59 GB); adapter LoRA separado de 207 MB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base NVIDIA Nemotron 3 Nano 30B-A3B BF16, un modelo MoE con 31,6B parametros totales y aproximadamente 3B activos por token, construido sobre la arquitectura Nemotron H que combina capas de atencion con componentes de espacio de estados (SSM/Mamba). El repositorio incluye los pesos completos ya fusionados (LoRA mergeado en el base), de modo que carga directamente con `AutoModelForCausalLM` de transformers usando `dtype="bfloat16"` y `device_map="auto"`.

El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) y LoRA, una combinacion de RL con adaptacion de bajo rango que permite especializar el modelo en la tarea de prediccion de registros sin reentrenar el base completo. Los datos de entrenamiento del paper provienen de ejecuciones emuladas de basic blocks extraidos de binarios Windows PE del corpus Assemblage, con splits disjuntos por funcion fuente. El dataset distribuido contiene 17.801 ejemplos (15.243 de entrenamiento, 2.076 de validacion y 482 de test) procedentes de 31 binarios fuente con licencias permisivas. La funcion objetivo puntua tanto las predicciones de valores de registros de entrada como las etiquetas knowable/unknowable.

## Capacidades

- Prediccion de valores de registros de entrada de un basic block x86-64 a partir de su desensamblado y de un estado de salida deseado.
- Clasificacion de cada registro predicho como knowable o unknowable, indicando cuando multiples valores de entrada son compatibles con la misma salida.
- Generacion de salida estructurada (formato parseable) con alta tasa de validez (99,8% en la evaluacion del paper).
- Razonamiento sobre ejecucion de bajo nivel: interpretacion de instrucciones x86-64 y su efecto sobre el estado de registros.
- Capacidad conversacional heredada del base (tag `conversational`), aunque el ajuste esta orientado a la tarea especifica.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues limitadas al ingles (`language: en`).

## Casos de uso

- Analisis de malware: dado el desensamblado de un basic block sospechoso y un estado de salida observado, el modelo propone los valores de entrada plausibles, ayudando al analista a reconstruir flujos de datos sin ejecutar la muestra.
- Ingenieria inversa de binarios Windows PE: prediccion de estados de registros para comprender la semantica de fragmentos de codigo ofuscados o sin simbolos, acelerando la labor de desensamblado manual.
- Generacion de hipotesis para verificación simbolica: las predicciones knowable/unknowable sirven como candidatos iniciales que luego se validan con un motor de ejecucion simbolica o emulacion, reduciendo el espacio de busqueda.
- Triaje de muestras en pipelines de seguridad: integrado como paso previo de un analisis automatizado, el modelo filtra basic blocks con predicciones de alta confianza y deriva los unknowable a revision manual.
- Investigacion en razonamiento sobre programas: el modelo y su dataset permiten reproducir y extender los experimentos del paper sobre razonamiento de ejecucion binaria con modelos pequenos y medianos.
- Formacion y docencia en analisis binario: uso como herramienta de apoyo para ilustrar como se relacionan los estados de entrada y salida de un basic block en x86-64.
- Evaluacion comparativa de tecnicas de RL: el ajuste GRPO+LoRA sobre un MoE de 30B sirve como referencia para estudiar la eficacia de RL en tareas de razonamiento estructurado.

## Benchmarks y rendimiento

Resultados del paper (tabla 1) sobre 635 ejemplos retenidos del split de test. "Valid" mide la tasa de respuestas parseables; "Coverage" el porcentaje de registros esperados que el modelo predice; las tres ultimas columnas miden acierto en valores knowable, en etiquetas knowable vs unknowable, y en valores unknowable.

| Modelo | Valid | Coverage | Knowable value | Labels | Unknowable value |
|---|---:|---:|---:|---:|---:|
| Qwen3-1.7B (base) | 97,2% | 77,8% | 73,2% | 59,5% | 6,3% |
| BUSTA-BB-Qwen3-1.7B | 94,1% | 89,4% | 85,3% | 72,8% | 10,2% |
| Nemotron-3-Nano (base) | 72,0% | 68,3% | 63,3% | 58,4% | 9,3% |
| BUSTA-BB-Nemotron-3-Nano | 99,8% | 99,5% | 95,2% | 91,2% | 11,8% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 63 GB de pesos (31,6B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 80 GB para comodidad.
- GPU recomendadas: NVIDIA A100 80GB, H100 80GB, o configuraciones multi-GPU (por ejemplo 2x RTX 4090 24GB o 2x A6000 48GB) mediante `device_map="auto"`.
- No cabe en una unica GPU de consumo (RTX 4090 24GB, RTX 3090 24GB) en bfloat16; requeriria cuantizacion (no documentada en la model card) o descarga por capas.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (soporte `custom_code` para `nemotron_h`); vLLM, llama.cpp, Ollama y TGI no estan documentados para esta arquitectura en la informacion disponible.
- Alternativa ligera: usar el adapter LoRA de 207 MB sobre el base Nemotron 3 Nano para reducir la descarga, aunque el requisito de VRAM del base es el mismo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Knowable value (paper) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUSTA-BB-Nemotron-3-Nano | 31,6B (MoE, ~3B activos) | no disponible | 95,2% | NVIDIA Nemotron Open Model License | Hugging Face (pesos completos y LoRA) |
| BUSTA-BB-Qwen3-1.7B | 1,7B | no disponible | 85,3% | Apache-2.0 (fine-tune y base) | Hugging Face |
| Nemotron-3-Nano (base) | 31,6B (MoE, ~3B activos) | no disponible | 63,3% | NVIDIA Nemotron Open Model License | Hugging Face |
| Qwen3-1.7B (base) | 1,7B | no disponible | 73,2% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La evaluacion cubre unicamente basic blocks individuales de binarios Windows PE x86-64; el rendimiento en otras arquitecturas, ejecucion multi-bloque y programas completos no esta medido en el paper.
- El modelo puede omitir registros, devolver salida malformada o dar valores incorrectos; cada prediccion debe tratarse como candidato y verificarse de forma independiente cuando la correccion importe.
- El acierto en valores de registros unknowable es bajo (11,8%), por lo que la prediccion de valores indeterminables no es fiable.
- Sesgos conocidos: no documentados especificamente; al derivar de un base entrenado con datos generales, puede heredar sesgos de ese corpus.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; la tarea exige validacion externa.
- Limitacion idiomatica: solo ingles (`language: en`).
- Restricciones de licencia: los pesos son obra derivada de NVIDIA y se redistribuyen bajo la NVIDIA Nemotron Open Model License, que impone condiciones para redistribuir derivados; las contribuciones de MITRE (deltas y documentacion) son Apache-2.0. Revisar los terminos antes de uso comercial.
- Longitud de contexto no documentada en la model card; conviene consultar la del base Nemotron 3 Nano.
- El modelo esta pensado para investigacion sobre razonamiento de comportamiento de bajo nivel, no como herramienta de produccion sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano
- Adapter LoRA: https://huggingface.co/the-mitre-corporation/BUSTA-BB-Nemotron-3-Nano-LoRA
- Dataset BUSTA-BB-Execution: https://huggingface.co/datasets/the-mitre-corporation/BUSTA-BB-Execution
- Modelo base NVIDIA Nemotron 3 Nano 30B-A3B BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper (arXiv): https://arxiv.org/abs/2610.36288
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
