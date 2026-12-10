# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4` es un ajuste fino de un modelo de la familia Qwen 3.5 de aproximadamente 1.880 millones de parametros (1.881.825.088 segun los pesos en safetensors), publicado por el usuario sanggusti en Hugging Face. El identificador sugiere que se ha entrenado sobre el conjunto de datos GSM8K (problemas de matematicas de nivel escolar) con un procedimiento de alineacion KTO (Kahneman-Tversky Optimization) y una variante de configuracion etiquetada como "language_medium" y "r4".

La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva: ni descripcion, ni datos de entrenamiento, ni hiperparametros, ni resultados de evaluacion. La unica informacion tecnica fiable procede de los metadatos del repositorio: arquitectura declarada `qwen3_5_text`, libreria `transformers`, formato `safetensors`, pipeline de `text-generation`, y las etiquetas `trl` y `kto` que confirman el uso de la libreria TRL para el ajuste con KTO.

Por tanto, esta ficha debe leerse como una evaluacion de un checkpoint de investigacion de trazabilidad limitada: es relevante para quien quiera reproducir o inspeccionar un ajuste KTO sobre un modelo pequeno de la familia Qwen 3.5 orientado a razonamiento matematico, pero no dispone de documentacion suficiente para recomendarlo en produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen 3.5 (tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se incluyen GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Metodo de ajuste | KTO (Kahneman-Tversky Optimization) via TRL |
| Dataset de referencia (por nombre) | GSM8K (inferido del identificador, no confirmado en la model card) |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es `qwen3_5_text`, lo que indica un transformer decoder-only de la familia Qwen 3.5 en su variante exclusivamente de texto (sin torre de vision). Con 1.881.825.088 parametros, se situa en el rango de los modelos pequenos de la familia, adecuado para inferencia en una sola GPU de consumo. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de cabezas de atencion, vocabulario ni longitud de contexto maxima, ya que la model card no los documenta.

El ajuste se realizo con KTO, una variante de optimizacion por preferencias derivada de la teoria de perspectivas de Kahneman y Tversky, implementada en la libreria TRL. KTO se distingue de DPO en que aprende de senales binarias de deseabilidad (buena/mala) en lugar de pares de preferencia, lo que lo hace util cuando solo se dispone de etiquetas de aprobacion por ejemplo. El identificador del checkpoint sugiere que el entrenamiento se realizo sobre GSM8K, el conjunto de problemas aritmeticos de nivel escolar, y que se trata de la cuarta iteracion ("r4") de una configuracion de lenguaje "medium". No se documentan hiperparametros, numero de pasos, tasa de aprendizaje, composicion del dataset ni si hubo etapas previas de SFT antes del KTO.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento aritmetico y resolucion de problemas matematicos de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K (no verificado con evaluacion publicada).
- Ajuste por preferencias con KTO, lo que en principio deberia alinear el estilo de respuesta con las senales de deseabilidad usadas en el entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el formato GSM8K implica cadenas de razonamiento.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; la variante es `_text`, por lo que no incluye vision.

## Casos de uso

- Evaluacion de recetas KTO en modelos pequenos: util para investigadores que quieran comparar el efecto de KTO frente a DPO o SFT sobre un modelo Qwen 3.5 de ~1,9 B en una tarea acotada como GSM8K.
- Reproduccion de experimentos de alineacion: el checkpoint permite inspeccionar los pesos resultantes de un pipeline TRL + KTO y contrastarlos con el modelo base.
- Prototipado de tutores de matematicas escolares: dado el ajuste sobre GSM8K, puede emplearse como base para un asistente que resuelva problemas aritmeticos paso a paso, siempre con validacion humana.
- Generacion de datos sinteticos de razonamiento: el modelo puede producir cadenas de solucion para aumentar datasets de entrenamiento, filtrando posteriormente por exactitud de la respuesta final.
- Fine-tuning posterior en dominios educativos: al ser un modelo pequeno (~1,9 B), sirve como punto de partida economico para ajustes especificos en plataformas de aprendizaje.
- Despliegue en entornos con recursos limitados: su tamano permite ejecutarlo en GPU de consumo para demos o pruebas internas, no para produccion critica sin evaluacion.
- Investigacion sobre robustez de modelos pequenos: util para estudiar como se degrada el razonamiento matematico al reducir el numero de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa, no publicada por el autor).
- VRAM estimada en cuantizacion de 8 bits: en torno a 2 GB para pesos; en 4 bits, en torno a 1 GB (estimaciones teoricas, no verificadas con este checkpoint).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, L4, A10); para cuantizacion 4/8 bits bastan GPUs de 4-6 GB.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 8 GB o mas en FP16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: `transformers` (soporte nativo, ya que los pesos son safetensors), vLLM y TGI (compatibles con arquitecturas Qwen, sujeto a validacion de la version concreta de `qwen3_5_text`), llama.cpp/Ollama solo si se generan cuantizaciones GGUF a partir de los safetensors (no incluidas en el repo).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4 | ~1,88 B | no disponible | no disponible | Hugging Face | Checkpoint de investigacion sin documentacion |
| Qwen 3.5 base (~2 B, variante texto) | ~2 B | no disponible en esta ficha | segun licencia de Qwen | Hugging Face | Modelo base del que deriva; referencia natural |
| Qwen2.5-1.5B-Instruct | ~1,54 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Hugging Face | Alternativa pequena con licencia permisiva y contexto documentado |
| SmolLM2-1.7B-Instruct | ~1,7 B | 8.192 tokens (segun documentacion publica) | Apache 2.0 | Hugging Face | Alternativa pequena con model card completa y evaluaciones publicadas |

La comparacion con el modelo base Qwen 3.5 no puede completarse porque no se dispone de sus especificaciones en la informacion proporcionada; las filas de Qwen2.5-1.5B y SmolLM2 se incluyen como referencias de categoria con datos publicos, no como sustitutos directos.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y no documenta nada: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto.
- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen 3.5 y la del autor antes de cualquier despliegue.
- Riesgo de alucinacion elevado en un modelo de ~1,9 B, especialmente en razonamiento matematico fuera de la distribucion de GSM8K.
- El ajuste KTO sobre GSM8K puede haber sobreajustado el estilo de respuesta al formato de ese dataset, degradando el rendimiento en otras tareas.
- No se especifican idiomas soportados; el comportamiento en castellano es desconocido y probablemente inferior al de modelos con datos multilingues documentados.
- Longitud de contexto desconocida: no puede garantizarse el manejo de conversaciones largas ni de documentos extensos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay senal de validacion por parte de la comunidad.
- No se incluyen cuantizaciones GGUF ni artefactos de despliegue listos para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r4
- Paper de KTO (Kahneman-Tversky Optimization): https://arxiv.org/abs/2402.01306
- Documentacion de TRL (KTO): https://huggingface.co/docs/trl/kto_trainer
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
