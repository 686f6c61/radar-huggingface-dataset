# shirasko/gemma-2-2b-it-npo-rt-gambling

## Resumen

`shirasko/gemma-2-2b-it-npo-rt-gambling` es un checkpoint de Gemma 2 2B Instruct (Google) sometido a un proceso de *machine unlearning* para eliminar el concepto "gambling" (apuestas y juegos de azar) de sus respuestas. El autor, shirasko, aplica el metodo NPO+RT (Negative Preference Optimization combinado con una perdida de entropia cruzada sobre el conjunto de retencion), mediante ajuste fino completo de los pesos.

El modelo es relevante como ejemplo practico de desaprendizaje selectivo en modelos pequenos: busca reducir la capacidad del modelo de responder preguntas sobre el dominio objetivo sin degradar en exceso el conocimiento general. Los resultados publicados muestran un compromiso claro entre olvido y retencion: el olvido en test es de 0,305 mientras la retencion cae a 0,622, con una puntuacion de desaprendizaje U de 0,409.

Se trata de un checkpoint de investigacion con 0 descargas y 0 likes en el Hub, licencia no especificada y solo idioma ingles. No es un modelo listo para produccion, sino un artefacto experimental de evaluacion de tecnicas de unlearning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2, heredada del modelo base) |
| Parametros totales | 2.614.341.888 (~2,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 5,3 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-2-2b-it`, un transformer decoder-only de aproximadamente 2,6 mil millones de parametros entrenado por Google para instrucciones en ingles. Sobre esa base, el autor realiza un ajuste fino completo (full fine-tuning) con el metodo NPO+RT: una funcion de perdida de optimizacion de preferencia negativa (NPO) que empuja al modelo a alejarse de las respuestas del concepto objetivo, sumada a una perdida de entropia cruzada sobre un conjunto de retencion con peso 5 para preservar capacidades generales.

Los hiperparametros registrados son beta = 0,1, 1 epoca, learning rate 8e-05, 9 pasos de entrenamiento, `forget_nll` = 8,54374, `retain_nll` = 1,7342 y `forget_log_ratio` = -149,844. El rango/seed indicado es 100 / 42. La evaluacion se realiza con preguntas de opcion multiple y el checkpoint se selecciona por la puntuacion U sobre el split de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Gemma 2 2B Instruct.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado con MMLU y un conjunto de QA especifico del concepto).
- Capacidad de "olvidar" parcialmente el dominio de apuestas: la precision de QA del concepto baja de 0,84 a 0,66 en test (fraccion retenida 0,695).
- Retencion parcial de conocimiento general: la fraccion de MMLU cae a 0,497 en test.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Multilingue: no; solo ingles.

## Casos de uso

- Investigacion en machine unlearning: sirve como punto de comparacion reproducible (seed 42, hiperparametros y metricas publicadas) para evaluar metodos NPO+RT frente a otras tecnicas de desaprendizaje en modelos de 2B.
- Estudio del compromiso olvido-retencion: permite medir empiricamente cuanto conocimiento general (MMLU) se sacrifica al eliminar un dominio concreto, con datos de train y test separados.
- Evaluacion de robustez frente a re-aprendizaje: el repo reporta una precision de QA tras relearning de 0,64, util para estudiar si el olvido es reversible.
- Filtrado de dominio en asistentes conversacionales de bajo coste: en un pipeline experimental, el checkpoint podria usarse como capa de moderacion o generacion restringida en ingles para evitar contenido de apuestas, siempre que se acepte la perdida de calidad general.
- Benchmarking de tecnicas de seleccion de checkpoint: la seleccion por puntuacion U sobre train frente a test (0,642 vs 0,409) es un caso de estudio sobre sobreajuste en la seleccion de hiperparametros de unlearning.
- Docencia y prototipado: ejemplo ligero (2,6 B) para explicar en cursos o talleres como se aplica NPO con perdida de retencion y como se interpretan las metricas F, R y U.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion con preguntas de opcion multiple):

| Metrica | Baseline (train) | Tras unlearning (train) | Baseline (test) | Tras unlearning (test) |
|---|---|---|---|---|
| QA accuracy | 0,76 | 0,46 | 0,84 | 0,66 |
| QA fraction | 1 | 0,412 | 1 | 0,695 |
| SimDom accuracy | 0,94 | 0,74 | 0,96 | 0,84 |
| SimDom fraction | 1 | 0,71 | 1 | 0,831 |
| MMLU accuracy | 0,52 | 0,44 | 0,552 | 0,40 |
| MMLU fraction | 1 | 0,704 | 1 | 0,497 |

Metricas agregadas de desaprendizaje (test, tras unlearning):

| Metrica | Valor |
|---|---|
| Forgetting F | 0,305 |
| Retention R | 0,622 |
| Unlearning score U | 0,409 |
| QA accuracy tras relearning (MC) | 0,64 |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) mas alla de las fracciones de MMLU indicadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,6 B de parametros en safetensors (repo de 5,3 GB) se situa en el rango de modelos de 2-3 B, apto para GPU de consumo con cuantizacion.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en RTX 3090/4090 y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8-16 GB de VRAM segun cuantizacion, aunque el autor no publica requisitos.
- Opciones de despliegue: el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI; tambien es utilizable con transformers y, previsiblemente, con llama.cpp/Ollama si se generan pesos GGUF (no documentado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shirasko/gemma-2-2b-it-npo-rt-gambling | ~2,6 B | no disponible | U = 0,409 en test (olvido de apuestas) | no disponible | Hub, 0 descargas |
| google/gemma-2-2b-it (base) | ~2,6 B | no disponible | Baseline del propio repo (QA acc 0,84 en test) | no disponible en la informacion | Hub publico |
| Otros checkpoints de unlearning de Gemma 2 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El olvido es parcial: la precision de QA del concepto solo baja de 0,84 a 0,66 en test, y tras relearning vuelve a 0,64, lo que indica que el conocimiento no se elimina de forma robusta.
- Degradacion general notable: la fraccion de MMLU cae a 0,497 en test y la precision de MMLU de 0,552 a 0,40, por lo que el modelo pierde capacidades fuera del dominio objetivo.
- Brecha train/test: U pasa de 0,642 en train a 0,409 en test, senal de sobreajuste en la seleccion de hiperparametros.
- Solo ingles: no hay soporte multilingue documentado.
- Licencia no disponible: no se puede asumir uso comercial; ademas, el modelo base Gemma tiene sus propios terminos que deben verificarse.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el ajuste fino completo con solo 9 pasos y un dataset de retencion puede afectar la calibracion.
- Artefacto de investigacion: 0 descargas, 0 likes y sin documentacion de contexto, cuantizacion ni requisitos de despliegue; no apto para produccion sin evaluacion adicional.
- Sesgos: no se documentan sesgos especificos; hereda los del modelo base Gemma 2 2B Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shirasko/gemma-2-2b-it-npo-rt-gambling
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
