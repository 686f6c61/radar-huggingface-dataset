# t9er/filmmaker-qwen4-35b-a3b-v6-final

## Resumen

filmmaker-qwen4-35b-a3b-v6-final es un ajuste fino (fine-tune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario t9er y publicado en Hugging Face. Se trata de un modelo derivado de la familia Qwen4 con arquitectura Mixture of Experts (MoE), según se deduce del sufijo "35B-A3B" (35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token), aunque la model card no aporta confirmacion explicita de estos datos. El ajuste se ha realizado mediante GRPO (Group Relative Policy Optimization), la tecnica de aprendizaje por refuerzo introducida en DeepSeekMath, empleando la libreria TRL.

El modelo no incluye informacion sobre el dominio concreto de especializacion mas alla del nombre "filmmaker", que sugiere un enfoque hacia tareas relacionadas con cine, guion o produccion audiovisual, si bien esto no se documenta en la model card. Tampoco se especifican los datos de entrenamiento, el numero de pasos, la composicion del dataset ni los hiperparametros utilizados en el proceso de GRPO.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: cero descargas, cero likes, licencia no especificada y ausencia de benchmarks. Se trata de un experimento de ajuste comunitario sobre una base Qwen4, util como referencia de como aplicar GRPO con TRL sobre un modelo MoE de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture of Experts (MoE), inferida del sufijo A3B del modelo base; no confirmada en la model card |
| Parametros totales | 35.000 millones (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | aproximadamente 3.000 millones (segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card indica "licence: license" sin concretar) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,7 GB |
| Libreria | transformers |
| Metodo de entrenamiento | GRPO (TRL 1.15.0) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen/Qwen4-35B-A3B, del que no se detalla en la model card ni el tipo de atencion, ni la composicion del dataset de preentrenamiento, ni el numero de tokens. Por la nomenclatura "35B-A3B" cabe inferir una arquitectura Mixture of Experts con 35.000 millones de parametros totales y unos 3.000 millones activos por token, pero esta interpretacion no viene confirmada explicitamente en la documentacion proporcionada.

El ajuste fino se ha realizado con GRPO, una variante de aprendizaje por refuerzo sin modelo critico (critic-free) que estima la ventaja relativa agrupando multiples muestras de respuesta para una misma pregunta. El entrenamiento se ejecuto con TRL 1.15.0, Transformers 5.27.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se especifican la funcion de recompensa empleada, el volumen de datos de preferencia, el numero de pasos ni los hiperparametros de GRPO (tamano de grupo, coeficiente KL, tasa de aprendizaje).

## Capacidades

- Generacion de texto conversacional: la model card incluye un ejemplo de uso con `pipeline("text-generation")` sobre un mensaje de rol usuario.
- Razonamiento por refuerzo: al haberse entrenado con GRPO, se espera mejora en tareas de razonamiento verificable, aunque no se documenta que tipo de recompensa se optimizo.
- Especializacion probable en dominio audiovisual o de guion ("filmmaker"), no confirmada en la documentacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de guiones y dialogos: el modelo, por su nombre y base Qwen4, podria emplearse para redactar escenas, dialogos y tratamientos cinematograficos, aunque la ausencia de documentacion sobre el dataset de ajuste impide garantizar calidad en este dominio.
- Asistencia en preproduccion audiovisual: generacion de sinopsis, fichas de personaje y escaletas a partir de un briefing, apoyandose en la ventana de contexto del modelo base (no publicada).
- Prototipado de asistentes conversacionales: el ejemplo de la model card con `pipeline` permite integrarlo rapidamente en demos de chat multi-turno.
- Experimentacion con GRPO: sirve como referencia practica para investigadores que quieran reproducir un pipeline de TRL + GRPO sobre un MoE de 35B.
- Evaluacion comparativa de ajustes comunitarios: util para estudiar como un fine-tune de GRPO modifica el comportamiento de un Qwen4 base en tareas de razonamiento.
- Generacion de texto creativo en general: cuentos, relatos y descripciones, aprovechando la base Qwen4, si bien no hay evidencia publicada de su rendimiento especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 70 GB para 35.000 millones de parametros, lo que exige GPU de 80 GB (A100, H100) o reparto multi-GPU.
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 35-40 GB; cabe en una A100 de 40 GB o en dos RTX 4090.
- VRAM estimada con cuantizacion a 4 bits: aproximadamente 18-22 GB; podria caber en una RTX 4090 (24 GB) o RTX 3090, siempre que existan pesos cuantizados, que no se publican en el repo.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; A100 40 GB o doble RTX 4090 para 8 bits.
- Cabe en GPU de consumo: solo con cuantizacion agresiva (4 bits) y si se generan los pesos GGUF/AWQ a partir de los safetensors originales; no hay versiones cuantizadas oficiales.
- Opciones de despliegue: transformers (soporte nativo segun la model card); vLLM, llama.cpp, Ollama y TGI no estan confirmados para este checkpoint, aunque vLLM y TGI suelen soportar arquitecturas Qwen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| filmmaker-qwen4-35b-a3b-v6-final | 35B totales / ~3B activos (inferido) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (inferido) | no disponible | no disponible | Hugging Face |
| DeepSeekMath (referencia GRPO) | no disponible | no disponible | no disponible | paper arXiv:2402.03300 |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen4, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: no evaluado; el ajuste con GRPO puede incrementar la verbosidad o la confianza en respuestas incorrectas si la recompensa no penaliza la fabricacion de datos.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto efectiva y la cobertura linguistica.
- Restricciones de licencia: la model card indica "licence: license" sin especificar terminos, por lo que no se puede garantizar el uso comercial. Es imprescindible contactar con el autor o consultar la licencia del modelo base Qwen4 antes de cualquier despliegue en produccion.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes, sin benchmarks ni evaluaciones independientes; no se recomienda su uso en entornos productivos sin una evaluacion propia.
- El nombre "filmmaker" sugiere una especializacion no documentada; no hay evidencia de que el ajuste mejore tareas audiovisuales frente al modelo base.
- El tamano del repo (3,7 GB) es inferior al esperado para 35.000 millones de parametros en BF16 (unos 70 GB), lo que sugiere que los pesos publicados podrian estar en un formato comprimido, cuantizado o incompleto; conviene verificarlo antes de la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t9er/filmmaker-qwen4-35b-a3b-v6-final
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
