# sciedoc/neurojenml

## Resumen

NeuroJenML es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario sciedoc y entrenado sobre el modelo base google/medgemma-4b-it, un modelo multimodal de 4.000 millones de parametros especializado en dominio medico. El adaptador está diseñado específicamente para predecir patología central (central pathology) a partir de hallazgos periféricos de la enfermedad de Alzheimer, lo que lo convierte en una herramienta de investigación orientada a la correlación entre biomarcadores periféricos y afectación cerebral.

El modelo se distribuye como un repositorio PEFT de 2,0 GB con pesos en formato safetensors y configuración LoRA de rango 16 y alpha 32 (escalado 2,0x). Se entrenó durante 2 épocas sobre 2.565 ejemplos, alcanzando una pérdida de entrenamiento de 0,4940 y una pérdida de validación de aproximadamente 0,2018. Es relevante ahora porque demuestra el patrón de adaptación ligera de modelos médicos abiertos para tareas clínicas muy específicas sin necesidad de reentrenar el modelo base completo.

No obstante, la información pública disponible es muy limitada: no se especifican la licencia, los idiomas soportados, el pipeline ni resultados de benchmarks, lo que condiciona su uso en producción fuera de entornos de investigación controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (base: google/medgemma-4b-it) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (PEFT / LoRA) |
| Rango LoRA | r=16, alpha=32, scaling=2.0x |
| Modelo base | google/medgemma-4b-it |
| Libreria | peft |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

El adaptador se construye sobre google/medgemma-4b-it, un modelo multimodal de 4.000 millones de parametros orientado al dominio médico. La adaptación se realiza mediante LoRA con rango 16, alpha 32 y factor de escalado 2,0x, lo que introduce un conjunto reducido de matrices de bajo rango entrenables sobre las capas del modelo base sin modificar sus pesos originales. El repositorio ocupa 2,0 GB, coherente con el almacenamiento del adaptador junto con artefactos asociados.

El entrenamiento consistió en un ajuste supervisado (SFT) de 2 épocas sobre 2.565 ejemplos, con una pérdida de entrenamiento final de 0,4940 y una pérdida de validación de 0,2018297165632248. No se documentan en la información disponible la composición del dataset, el número de tokens de entrenamiento, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Predicción de patología central a partir de hallazgos periféricos de la enfermedad de Alzheimer (tarea principal declarada).
- Generación de texto en dominio médico heredada del modelo base MedGemma-4B-it.
- Procesamiento multimodal (el modelo base es multimodal; el adaptador no documenta cambios en esta capacidad).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en biomarcadores de Alzheimer: el adaptador puede utilizarse para estimar la probabilidad de patología central a partir de datos periféricos en cohortes de estudio, facilitando análisis retrospectivos de correlación entre marcadores sanguíneos o periféricos y afectación cerebral.
- Selección de pacientes para estudios clínicos: en fase de cribado, el modelo puede priorizar sujetos con mayor probabilidad de patología central antes de pruebas confirmatorias más costosas (PET, resonancia), reduciendo el coste del reclutamiento.
- Análisis exploratorio de datasets clínicos: integrado en pipelines de investigación, permite generar predicciones a escala sobre conjuntos de datos tabulares o multimodales ya anonimizados.
- Apoyo a la estratificación de riesgo en cohortes longitudinales: combinado con el modelo base MedGemma, puede enriquecer informes con una estimación de patología central a partir de hallazgos periféricos registrados en historia clínica.
- Validación de hipótesis sobre la relación periferia-cerebro en demencia: el adaptador sirve como herramienta de modelado para comparar la capacidad predictiva de distintos conjuntos de hallazgos periféricos.
- Prototipado de asistentes clínicos de investigación: al ser un adaptador PEFT ligero sobre un modelo de 4B, puede desplegarse en entornos de laboratorio con GPU de gama media para experimentación con informes médicos asistidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados por el autor son las métricas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Training loss | 0,4940 |
| Validation loss | 0,2018297165632248 |
| Epocas | 2 |
| Ejemplos de entrenamiento | 2.565 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 4.000 millones de parametros, la VRAM depende del modelo base y de la cuantizacion aplicada. Como referencia orientativa, un modelo de 4B en precisión completa (fp16/bf16) requiere del orden de 8-10 GB de VRAM para pesos, más memoria para el contexto y el adaptador.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base, serían razonables GPUs con 16 GB o más (A100, H100, RTX 4090, RTX A6000) para fp16; GPUs de 8-12 GB podrían ser suficientes con cuantizacion de 8 o 4 bits.
- Cabe en consumer GPU: previsiblemente sí en GPUs de gama alta como RTX 4090 (24 GB) y potencialmente en RTX 3090/4080 con cuantizacion; no confirmado en la información disponible.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT/Hugging Face Transformers. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada; la integración con llama.cpp u Ollama requeriría fusionar el adaptador con el modelo base y convertirlo a GGUF, lo cual no está documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas. A continuación se indican los datos conocidos del modelo base y del adaptador, sin inventar cifras de modelos comparables:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sciedoc/neurojenml (adaptador LoRA) | No disponible (base 4B) | No disponible | No disponible | Hugging Face (PEFT) |
| google/medgemma-4b-it (modelo base) | 4.000 millones | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de adaptadores LoRA médicos sobre modelos abiertos | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre 2.565 ejemplos, el adaptador puede reflejar los sesgos de la cohorte utilizada, que no se describe.
- Riesgo de alucinación: no evaluado en la información disponible. Al ser un adaptador sobre un modelo de lenguaje médico, persiste el riesgo inherente de generación de contenido clínicamente incorrecto.
- Limitaciones de contexto o idioma: no disponibles. No se especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no está declarada en la información proporcionada, por lo que no puede asumirse su uso comercial. Además, el uso queda condicionado por la licencia del modelo base google/medgemma-4b-it, que debe verificarse por separado.
- Caveat para producción: el modelo está orientado a investigación (predicción de patología central a partir de hallazgos periféricos) y no se documentan validaciones clínicas, métricas de rendimiento en test ni aprobaciones regulatorias. No debe emplearse como herramienta de diagnóstico sin validación adicional.
- El repositorio no declara pipeline, idiomas ni licencia, lo que dificulta su integración en flujos de producción con requisitos de trazabilidad.
- El adaptador requiere cargar el modelo base google/medgemma-4b-it; no es un modelo autónomo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sciedoc/neurojenml
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
