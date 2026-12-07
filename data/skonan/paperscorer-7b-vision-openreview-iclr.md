# skonan/PaperScorer-7B-Vision-OpenReview-ICLR

## Resumen

PaperScorer-7B-Vision-OpenReview-ICLR es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen2.5-VL-7B-Instruct, desarrollado por el usuario skonan y vinculado al proyecto PaperScorer del laboratorio zlab-princeton. Su tarea es predecir el veredicto de aceptacion o rechazo de articulos academicos enviados a ICLR, combinando el texto completo del articulo en Markdown con capturas de pantalla pagina a pagina como entrada visual. El modelo no genera una revision cualitativa: emite una decision binaria (Accept o Reject) y una probabilidad calibrada de aceptacion.

El modelo se entrena sobre el conjunto iclr-21k con un split balanceado 85/5/10 y se distribuye como un checkpoint intermedio (paso 2648, final de la epoca 2 de 4) del proceso de entrenamiento. Con 8.292.166.656 parametros y una ventana de entrenamiento de 24.480 tokens, esta pensado para integrarse en un pipeline de evaluacion automatizada de articulos, no como asistente conversacional general.

Su relevancia actual radica en que ofrece una senal cuantitativa y calibrada sobre la probabilidad de aceptacion en ICLR (tasa base del 31,4 %), con resultados medidos sobre 1.670 articulos de test: 68,3 % de exactitud y AUC de 0,736. Es una herramienta de investigacion sobre metaevaluacion academica, no un reemplazo del proceso de revision por pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL), vision-lenguaje |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 24.480 tokens (cutoff_len de entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors sin cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | other (heredada del modelo base Qwen2.5-VL-7B-Instruct; terminos concretos no disponibles) |
| Formato de pesos | safetensors (tamano del repo: 33,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer denso multimodal que procesa texto e imagenes. En esta variante, cada pagina del articulo se aporta como una captura de pantalla, con un token `<image>` por pagina anadido al final del mensaje de usuario. La entrada sigue el formato sharegpt de tres turnos (system, human, gpt): un system prompt fijo de revisor experto y un preambulo de usuario especifico del dominio ICLR que pide predecir el resultado de aceptacion con salida en `\boxed{Accept}` o `\boxed{Reject}`.

El entrenamiento se realizo con LLaMA-Factory y FSDP2, con tasa de aprendizaje 1e-6, scheduler cosine_then_constant (decay_ratio 0,75, min_lr_rate 0,001), batch size 16 y cutoff_len de 24.480. Se usaron aproximadamente 21.000 ejemplos durante 4 epocas (unas 2.644 pasos por epoca); el checkpoint publicado corresponde al paso 2.648, al final de la segunda epoca. La innovacion destacable no esta en la arquitectura sino en la calibracion: el modelo produce log-odds de la decision (diferencia de log-probabilidades entre Accept y Reject en el token de decision) que se transforman en probabilidad calibrada mediante escalado de temperatura (τ = 1,251) mas un termino de tasa base.

## Capacidades

- Prediccion binaria de aceptacion o rechazo de articulos academicos estilo ICLR, con salida en `\boxed{}` y log-odds asociados.
- Procesamiento multimodal: texto del articulo en Markdown mas capturas de pantalla por pagina.
- Entrada desde PDF, directorio de fuentes LaTeX o identificador de arXiv (mediante el orquestador PaperScorer).
- Calibracion de probabilidad de aceptacion para tasas base arbitrarias de distintas conferencias.
- Razonamiento de un solo paso sobre el articulo completo; no es un modelo de agente multi-paso.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: no dispone de modo thinking explicito; su "decision" se extrae del token de decision.

## Casos de uso

- Triaje previo al envio: un autor puede pasar su PDF anonimizado por el pipeline y obtener una probabilidad de aceptacion calibrada para ICLR, usando `p_accept` con la tasa base del 31,4 % para decidir si conviene enviar o reforzar el articulo.
- Estimacion de competitividad entre venues: reutilizando la formula de calibracion con la tasa de aceptacion de otra conferencia (`pi`), se obtiene la probabilidad de aceptacion en ese venue sin reentrenar.
- Investigacion en metaevaluacion: analizar correlaciones entre caracteristicas del articulo y veredictos predichos, con la ventaja de disponer de log-odds continuos en lugar de una etiqueta binaria.
- Deteccion de senales de rechazo: identificar articulos con `p_accept` muy por debajo de la tasa base para priorizar revision humana o reescritura.
- Integracion en pipelines de revision asistida: el servidor vLLM con API compatible con OpenAI permite encadenar la puntuacion con herramientas de gestion editorial y generar informes agregados.
- Analisis retrospectivo de datasets: puntuar lotes de articulos historicos de ICLR para estudiar sesgos del proceso de revision o calibrar heuristicas internas.
- Prototipado de asistentes de revision: usar la salida estructurada como componente de un sistema mayor que combine la senal del modelo con revision humana.

## Benchmarks y rendimiento

Evaluacion in-distribution sobre `iclr-balanced-test` (1.670 articulos de 2025/26), con decision tomada por el propio modelo (Accept si los log-odds ≥ 0), sin umbral ajustado:

| Metrica | Valor |
|---|---|
| n_test | 1.670 |
| Exactitud | 68,3 % |
| AUC | 0,736 |
| Tasa de aceptacion predicha (pA) | 51 % |
| Recall de aceptacion (A_rec) | 69,2 % |
| Recall de rechazo (R_rec) | 67,4 % |

Calibracion (error de calibracion esperado, 10 bins):

| Conjunto | ECE sin calibrar | ECE calibrado |
|---|---|---|
| iclr-balanced-test (π = 0,5) | 0,049 | 0,031 |
| Test ICLR a tasa natural | 0,127 (sin termino de tasa base) | 0,023 (con termino de tasa base) |

Parametros de calibracion: τ = 1,251, π = 0,314. La decision no cambia con la calibracion: el modelo acepta si y solo si `p_accept ≥ π`.

## Requisitos de hardware

- VRAM estimada: el repo pesa 33,2 GB en safetensors; en bf16/fp16 se necesitan aproximadamente 17-18 GB solo para pesos, mas overhead de activaciones y cache KV. Para inferencia comoda con contexto largo se recomienda 24 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones o contextos reducidos. El modelo base Qwen2.5-VL-7B es viable en GPU de consumo de gama alta.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantizacion, aunque no se publican pesos cuantizados en el repo.
- Despliegue: vLLM (documentado en la model card con `vllm serve ... --task generate --gpu-memory-utilization 0.85`), servidor FastAPI del orquestador PaperScorer, o CLI `paperscorer run`. No se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaperScorer-7B-Vision-OpenReview-ICLR | 8,29 B | 24.480 (entrenamiento) | Veredicto ICLR texto+vision | other | Hugging Face |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | ~7 B | no disponible | Vision-lenguaje general | no disponible | Hugging Face |
| Otros PaperScorer (variantes texto y dominio arXiv) | no disponible | no disponible | Veredicto academico | other | Proyecto PaperScorer |

La model card advierte de una asimetria de datos: los modelos entrenados con ICLR vieron unas 21.000 muestras (4 epocas), mientras que los entrenados con arXiv presentan una brecha de datos de aproximadamente 3x, por lo que las comparaciones directas entre variantes deben tenerlo en cuenta. No se dispone de datos de benchmarks de modelos alternativos de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y evaluado en ingles; su uso con articulos en otros idiomas no esta validado.
- Dominio estrecho: predice veredictos estilo ICLR; extrapolar a otras conferencias requiere recalibrar con la tasa base correspondiente y no garantiza validez.
- Riesgo de alucinacion y sobreconfianza: aunque la calibracion reduce el ECE, la exactitud del 68,3 % implica errores frecuentes; no debe sustituir la revision por pares.
- Sesgos potenciales: entrenado sobre decisiones historicas de ICLR, puede heredar sesgos del proceso de revision (por area, institucion o estilo de escritura), aunque no se documentan analisis especificos.
- Checkpoint intermedio: es el paso 2.648 (epoca 2 de 4), no el modelo final del entrenamiento; el rendimiento puede diferir del modelo completamente entrenado.
- Licencia "other" heredada de Qwen2.5-VL-7B-Instruct: las condiciones exactas para uso comercial no estan detalladas en la informacion disponible y deben consultarse en el modelo base.
- Sin cuantizaciones publicadas ni datos de latencia/throughput, lo que limita la planificacion de despliegues en produccion.
- La entrada requiere anonimizacion previa y preparacion especifica (paperprep) para PDF y LaTeX; el formato de prompt es estricto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skonan/PaperScorer-7B-Vision-OpenReview-ICLR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Repositorio del orquestador PaperScorer: https://github.com/zlab-princeton/PaperScorer
- Paper con la seccion de calibracion (Seccion 5 y Apendice I.3): no disponible el enlace directo en la informacion proporcionada.
