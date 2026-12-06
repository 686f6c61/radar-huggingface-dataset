# unl-reset/tofu-ihl-llama2-7b-forget05-fila-lr1e-05-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget05-fila-lr1e-05-s42` es un derivado de Llama 2 de 7B publicado por el usuario `unl-reset` en Hugging Face. Por el nombre y la model card, se trata de un checkpoint sometido a un proceso de *unlearning* (desaprendizaje) sobre el conjunto de datos TOFU (Task of Fictitious Unlearning), un benchmark academico disenado para evaluar si un modelo puede olvidar selectivamente el conocimiento asociado a autores ficticios concretos sin degradar el resto de sus capacidades. El sufijo `forget05` indica que se ha aplicado sobre la particion de olvido "05" del dataset, y `lr1e-05-s42` sugiere una tasa de aprendizaje de 1e-5 y una semilla aleatoria 42.

El modelo conserva la arquitectura original de Llama 2 7B (transformer decoder-only denso) con 6.738.415.616 parametros, segun los pesos en safetensors del repositorio, que ocupa 13,5 GB. No es un modelo pensado para uso general en produccion: es un artefacto de investigacion para estudiar metodologias de desaprendizaje, olvido selectivo y mitigacion de memorizacion en modelos de lenguaje. Su relevancia radica en que contribuye al corpus abierto de checkpoints de referencia para reproducir y comparar tecnicas de unlearning.

La informacion publica disponible es muy limitada: la model card apenas contiene una linea descriptiva, no se declaran idiomas soportados, no hay pipeline definido y el repositorio no registra descargas ni interacciones. Cualquier evaluacion funcional debe hacerse contra el modelo base Llama 2 7B y contra los checkpoints de referencia del benchmark TOFU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2 7B: 4096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only denso con normalizacion RMSNorm, activacion SwiGLU, atencion multi-cabeza con RoPE y 32 capas. El checkpoint parte de los pesos preentrenados de Llama 2 y ha sido sometido a un proceso de *machine unlearning* sobre TOFU, un dataset de 200 autores ficticios con 20 preguntas y respuestas cada uno, disenado para medir la capacidad de un modelo de olvidar un subconjunto de datos (*forget set*) manteniendo el rendimiento en el conjunto retenido (*retain set*) y en benchmarks generales.

La model card no documenta el algoritmo de desaprendizaje concreto (puede ser gradient ascent, preference optimization, NPO, task arithmetic u otro), ni el numero de pasos, ni la composicion exacta del dataset de entrenamiento. Los hiperparametros inferidos del nombre del repositorio son una tasa de aprendizaje de 1e-5 y semilla 42, aplicados sobre la particion `forget05`. No se indica si hubo RLHF, DPO ni ninguna fase adicional de alineamiento tras el desaprendizaje.

## Capacidades

- Generacion de texto autoregresiva en ingles (idioma predominante de Llama 2), aunque la model card no declara idiomas oficialmente.
- Razonamiento basico y respuesta a preguntas, heredados del modelo base, potencialmente degradados tras el proceso de olvido.
- Generacion de codigo y matematicas basicas, en la medida en que el checkpoint las conserve respecto a Llama 2 7B.
- Capacidad de servir como referencia experimental en estudios de unlearning: comparacion de retencion de conocimiento, medicion de leakage y evaluacion de olvido selectivo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- No se documenta ninguna capacidad especial adicional.

## Casos de uso

- Investigacion en machine unlearning: usar el checkpoint como linea base para comparar la eficacia de distintos algoritmos de olvido sobre la particion `forget05` de TOFU, midiendo la degradacion en el conjunto retenido.
- Auditoria de privacidad y memorizacion: evaluar si el modelo sigue reproduciendo informacion de los autores ficticios que deberia haber olvidado, mediante ataques de extraccion o prompts de completado.
- Reproducibilidad academica: replicar experimentos de articulos que citan este checkpoint como referencia de unlearning con semilla 42 y learning rate 1e-5.
- Estudio de olvido selectivo frente a fine-tuning: comparar el comportamiento del checkpoint con un fine-tuning convencional sobre el mismo subconjunto para cuantificar la diferencia entre "olvidar" y "no haber visto".
- Evaluacion de robustez post-unlearning: someter al modelo a jailbreaks y prompts adversarios para medir si el conocimiento supuestamente eliminado reaparece bajo reformulaciones.
- Analisis de trade-off olvido-retencion: medir la curva entre reduccion de leakage en el forget set y perdida de capacidad en MMLU, GSM8K o HumanEval respecto al Llama 2 7B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de TOFU (como forget quality, model utility o retain performance), ni resultados en MMLU, HumanEval, GSM8K u otros. Cualquier cifra de rendimiento debe obtenerse ejecutando el checkpoint contra los scripts oficiales del benchmark TOFU y contra el modelo base Llama 2 7B como referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 16-20 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 7 GB de pesos, viable en GPUs de 12 GB con contexto corto.
- Cuantizacion a 4 bits (GPTQ, AWQ, GGUF Q4): alrededor de 4 GB de pesos, cabe en GPUs consumer de 8 GB como RTX 3060 Ti, RTX 4060 o RTX 3070.
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB) o A6000 (48 GB).
- Cabe en GPU consumer: si, en RTX 4090 en FP16 con contexto limitado, y en GPUs de 8-12 GB con cuantizacion a 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), transformers con accelerate.
- Latencia y throughput estimados: no disponibles; al ser un Llama 2 7B estandar, el throughput esperado es el tipico de ese tamano (del orden de miles de tokens por segundo en A100 con vLLM en batch, y decenas de tokens por segundo en consumer en generacion individual), pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b-forget05-fila-lr1e-05-s42 | 6,74 B | no disponible | Unlearning TOFU | Llama 2 | Hugging Face |
| meta-llama/Llama-2-7b-hf | 6,74 B | 4096 | Modelo base general | Llama 2 | Hugging Face |
| locuslab/tofu_llama2_7b (referencia TOFU) | 6,74 B | 4096 | Fine-tuning TOFU de referencia | Llama 2 | Hugging Face |
| Checkpoints de unlearning TOFU de otros autores (p. ej. NPO, GradAscent) | 6,74 B | 4096 | Unlearning TOFU | Llama 2 | Hugging Face |

La comparacion relevante es contra el modelo base Llama 2 7B (para medir degradacion) y contra los checkpoints de referencia del benchmark TOFU publicados por locuslab y por otros grupos de investigacion. No hay datos de rendimiento publicados para este checkpoint concreto que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card es practicamente vacia: no documenta el algoritmo de unlearning, los hiperparametros completos, el dataset exacto ni las metricas obtenidas. La trazabilidad experimental es muy limitada.
- El proceso de unlearning puede degradar capacidades generales del modelo base de forma no controlada; no se aportan mediciones de model utility.
- Riesgo de alucinacion y de leakage: el conocimiento supuestamente olvidado puede reaparecer bajo reformulaciones, ataques de extraccion o prompts adversarios.
- Sesgos heredados de Llama 2 7B, incluyendo sesgos de genero, raza y religion presentes en los datos de preentrenamiento.
- Idiomas soportados no declarados; se asume el comportamiento de Llama 2 (predominantemente ingles), con rendimiento limitado en castellano.
- Licencia Llama 2 Community License: uso comercial permitido con restricciones (limite de 700 millones de usuarios mensuales, obligaciones de atribucion, restricciones de uso aceptable). Verificar el archivo LICENSE.txt y el Notice del repositorio.
- No apto para produccion: es un artefacto de investigacion sin evaluacion de seguridad ni de calidad.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget05-fila-lr1e-05-s42
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Benchmark TOFU (paper): https://arxiv.org/abs/2401.06121
- Repositorio TOFU de referencia: https://github.com/locuslab/tofu
- Licencia Llama 2: https://ai.meta.com/llama/license/
