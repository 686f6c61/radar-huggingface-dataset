# unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.7_rol0.5-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.7_rol0.5-s42` es un derivado de Llama 2 7B publicado por el grupo de investigacion unl-reset. Se trata de un modelo sometido a un proceso de *unlearning* (desaprendizaje) sobre el dataset TOFU (Task of Fictitious Unlearning), un benchmark academico disenado para evaluar la capacidad de eliminar selectivamente el conocimiento de un conjunto concreto de datos ficticios sin degradar el rendimiento general del modelo. El sufijo del identificador (`forget01`, `reglu`, `lr1e-05`, `beta0.7`, `rol0.5`, `s42`) indica la configuracion experimental concreta: conjunto de olvido 01, funcion de activacion ReGLU, tasa de aprendizaje 1e-5, beta 0.7, un parametro `rol` de 0.5 y semilla 42.

El modelo cuenta con 6.738.415.616 parametros (aproximadamente 6,7 mil millones, coherente con la arquitectura Llama 2 7B) y un repositorio de 40,4 GB en formato safetensors. No se especifica la longitud de contexto en la informacion disponible, aunque al derivar de Llama 2 7B cabe esperar el contexto nativo de esa familia, si bien este dato no se confirma en la model card.

Su relevancia es fundamentalmente investigadora: sirve como artefacto reproducible para estudiar tecnicas de desaprendizaje, comparar el equilibrio entre olvido efectivo y retencion de capacidades, y analizar el impacto de hiperparametros como la tasa de aprendizaje o el coeficiente beta en el proceso. No esta pensado como modelo de produccion general, sino como resultado experimental dentro de una linea de investigacion sobre privacidad y control de datos en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 2 7B) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU en el modelo base y embeddings rotatorios (RoPE). El identificador del modelo menciona `reglu`, lo que sugiere que en la configuracion experimental se empleo una funcion de activacion ReGLU en lugar de la SwiGLU original, aunque la model card no detalla el alcance exacto de esa modificacion ni si afecta a todas las capas.

El entrenamiento consiste en un proceso de *unlearning* sobre el dataset TOFU, cuyo objetivo es hacer que el modelo "olvide" un subconjunto especifico de datos (aqui `forget01`) manteniendo el comportamiento sobre el resto. Los hiperparametros reflejados en el nombre son tasa de aprendizaje 1e-5, beta 0.7, `rol` 0.5 y semilla 42. La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset mas alla de TOFU, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se detalla la innovacion tecnica concreta del metodo de desaprendizaje mas alla de los hiperparametros citados.

## Capacidades

- Generacion de texto autoregresiva heredada de Llama 2 7B, potencialmente degradada en las areas afectadas por el proceso de olvido.
- Razonamiento y respuesta a instrucciones en la medida en que el modelo base las soportaba, aunque no se confirma que este ajustado para seguir instrucciones.
- Capacidad de codigo y matematicas heredada de Llama 2 7B, sin datos especificos de rendimiento tras el desaprendizaje.
- Soporte de tool calling / function calling: no disponible de forma nativa en Llama 2 7B base; no se documenta en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; la model card no especifica idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre desaprendizaje: el modelo sirve como artefacto reproducible para estudiar como afectan hiperparametros como beta o la tasa de aprendizaje al equilibrio entre olvido y retencion. Es adecuado porque el identificador codifica la configuracion exacta, lo que facilita la comparacion entre variantes.
- Evaluacion de benchmarks de privacidad: permite medir la eficacia del olvido sobre TOFU `forget01` y comparar con otras ejecuciones del mismo grupo, usando las metricas estandar del benchmark.
- Analisis de degradacion de capacidades: util para cuantificar cuanto rendimiento general (perplejidad, tareas downstream) se pierde tras el proceso de olvido, comparando con el Llama 2 7B original.
- Estudio de robustez frente a ataques de extraccion: sirve para probar si el conocimiento "olvidado" puede recuperarse mediante prompting adversarial o fine-tuning posterior.
- Reproducibilidad de experimentos academicos: al fijar semilla 42 y una configuracion concreta, permite replicar resultados en papers de desaprendizaje.
- Docencia y formacion: util como ejemplo practico de tecnicas de control de datos en modelos de lenguaje dentro de cursos de ML y privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13-14 GB para los 6,7 mil millones de parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 7-8 GB; en 4 bits, aproximadamente 4-5 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas para FP16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para inferencia comoda.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16 con margen, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a los formatos correspondientes.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (tofu-ihl-llama2-7b-forget01) | 6,74 B | no disponible | Unlearning sobre TOFU | Llama 2 | Hugging Face |
| Llama 2 7B (meta-llama/Llama-2-7b-hf) | 6,74 B | 4.096 tokens (nativo) | Modelo base general | Llama 2 | Hugging Face |
| Otros derivados de unlearning sobre TOFU | ~6,7 B | no disponible | Unlearning experimental | Llama 2 | Hugging Face (varios autores) |
| Mistral 7B | 7,24 B | 8.192 tokens | Modelo base general | Apache 2.0 | Hugging Face |

La comparativa con Mistral 7B se incluye como referencia de tamano y categoria, no como equivalente funcional: Mistral no es un modelo de desaprendizaje y su licencia es mas permisiva. No se dispone de datos de rendimiento comparado para este modelo concreto.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion; su calidad puede estar degradada respecto al Llama 2 7B original.
- Riesgo de alucinacion: inherente a los modelos de 7B; el proceso de desaprendizaje puede incrementar inconsistencias en las areas afectadas.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B, sin que la model card documente mitigaciones adicionales.
- Limitaciones de contexto e idioma: no se especifican en la informacion disponible; se desconoce si el desaprendizaje afecta al comportamiento multilingue.
- Restricciones de licencia: sujeto a la Llama 2 Community License, que impone condiciones de uso comercial, requisitos de atribucion y restricciones para empresas con mas de 700 millones de usuarios mensuales.
- Caveat de reproducibilidad: el proceso de olvido puede no ser robusto; el conocimiento "eliminado" podria recuperarse mediante fine-tuning o prompting adversarial, lo que es precisamente objeto de estudio del benchmark TOFU.
- Sin garantias del autor sobre el alcance real del olvido: la model card es minima y no aporta metricas de eficacia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr1e-05_beta0.7_rol0.5-s42
- Llama 2 7B base: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Benchmark TOFU (paper): https://arxiv.org/abs/2401.06121
- Repositorio TOFU (referencia): https://github.com/locuslab/tofu
