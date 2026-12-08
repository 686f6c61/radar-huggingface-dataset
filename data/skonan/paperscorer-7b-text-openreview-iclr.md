# skonan/PaperScorer-7B-Text-OpenReview-ICLR

## Resumen

PaperScorer-7B-Text-OpenReview-ICLR es un ajuste fino supervisado (SFT) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario skonan, entrenado para predecir el veredicto de aceptación o rechazo de artículos académicos con el formato y los criterios de la conferencia ICLR. El modelo recibe el texto completo de un artículo en Markdown y emite una decisión binaria en forma de `\boxed{Accept}` o `\boxed{Reject}`, junto con log-probabilidades que permiten calibrar la confianza de la predicción.

El modelo resuelve un problema concreto: la estimación automática de la probabilidad de aceptación de un envío antes de su revisión formal. Se entrenó sobre el conjunto iclr-21k (split balanceado 85/5/10) con LLaMA-Factory y FSDP2, partiendo de la base instructiva de Qwen2.5 con 7.615.616.512 parámetros totales. La ventana de contexto utilizada en entrenamiento es de 24.480 tokens, suficiente para artículos completos.

Su relevancia actual radica en la combinación de una predicción binaria con una metodología de calibración explícita (temperature scaling con término de tasa base) que transforma la evidencia del modelo en una probabilidad de aceptación ajustable a la tasa de aceptación de cualquier venue. No obstante, se trata de un modelo de nicho, con solo 34 descargas y una licencia no estándar, orientado a investigación sobre meta-evaluación académica más que a producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 24.480 tokens (cutoff_len de entrenamiento); contexto nativo de Qwen2.5 no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | inglés (en) |
| Licencia | other (no se detalla el texto de la licencia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune SFT del transformer decoder-only Qwen2.5-7B-Instruct, sin cambios arquitectónicos respecto al base. El entrenamiento se realizó con LLaMA-Factory y FSDP2, con un learning rate de 1e-6, scheduler cosine_then_constant (decay_ratio 0.75, min_lr_rate 0.001), batch size 32 y cutoff_len de 24.480 tokens. El checkpoint publicado corresponde al step 1322, final de la época 2 de 4.

Los datos de entrenamiento provienen de iclr-21k con un split balanceado 85/5/10 (entrenamiento, validación y test). Las entradas son conversaciones de tres turnos en formato sharegpt (system, human, gpt): un system prompt fijo de revisor experto, un preámbulo de usuario específico para ICLR que incluye el título y el cuerpo del artículo en Markdown, y una respuesta gold con el veredicto en `\boxed{}`. La innovación destacable no está en la arquitectura sino en la capa de calibración: la log-odds `ℓ = logprob(Accept) − logprob(Reject)` en el token de decisión se transforma en probabilidad calibrada mediante `p_accept = σ(ℓ/τ + log(π/(1−π)))`, con τ = 1.135 y π configurable según la tasa de aceptación del venue.

## Capacidades

- Predicción binaria de aceptación/rechazo de artículos académicos con el formato de decisión de ICLR.
- Emisión de log-probabilidades en el token de decisión, que permiten calcular log-odds y probabilidades calibradas.
- Procesamiento de artículos completos en Markdown, incluyendo título y cuerpo, hasta 24.480 tokens.
- Calibración ajustable a la tasa de aceptación de distintos venues mediante el parámetro π (por ejemplo, π = 0.25 para un venue con 25 % de aceptación).
- Integración con un orquestador externo (PaperScorer) que acepta PDF, directorio LaTeX o identificador de arXiv.
- Servido mediante vLLM con API compatible con OpenAI.
- Capacidades heredadas del modelo base Qwen2.5-7B-Instruct (generación de texto, razonamiento, código) potencialmente degradadas por el ajuste fino específico; no documentadas en la model card.
- Soporte de tool calling y agentes: no documentado para este fine-tune.
- Capacidades multilingües: limitadas al inglés según la metadata.

## Casos de uso

- Triaje previo de envíos a conferencias: un comité o autor puede pasar un artículo anonimizado por el modelo para obtener una probabilidad de aceptación calibrada antes de la revisión formal, usando el pipeline `paperscorer run` sobre un PDF o un directorio LaTeX.
- Investigación sobre meta-evaluación: estudiar qué señales textuales correlacionan con la aceptación en ICLR, aprovechando que el modelo expone log-odds y permite analizar la calibración por bins.
- Estimación de dificultad de un manuscrito: comparar la probabilidad calibrada de un mismo artículo frente a distintas tasas de aceptación (π = 0.25, 0.306, 0.5) para contextualizar su solidez relativa.
- Automatización de flujos de revisión internos: integrar el servidor vLLM en un pipeline que reciba envíos vía API, consulte `/submit` y `/status/$JOB` y registre veredictos y probabilidades para auditoría.
- Análisis retrospectivo de literatura: procesar lotes de artículos ya publicados y contrastar las predicciones con los resultados reales para medir sesgos del modelo por área o longitud.
- Docencia y formación de revisores: usar la salida del modelo como ejemplo de decisión estructurada y discutir con estudiantes por qué la evidencia textual apunta a aceptación o rechazo.
- Evaluación de robustez de revisión: someter versiones anonimizadas o reformateadas de un mismo artículo y observar la variación en `ℓ` y en `p_accept`.

## Benchmarks y rendimiento

Resultados in-distribution sobre `iclr-balanced-test` (2025/26), con decisión tomada cuando `ℓ ≥ 0` y sin ajuste de umbral:

| n_test | Accuracy | AUC | pA | A_rec | R_rec |
|---|---|---|---|---|---|
| 1667 | 66,0 % | 0,720 | 47 % | 62,8 % | 69,3 % |

Calibración (error esperado de calibración, 10 bins):

| Conjunto | Sin calibración | Calibrada |
|---|---|---|
| iclr-balanced-test (π = 0.5) | 0,027 | 0,023 |
| ICLR test con tasa natural | 0,128 (sin término de tasa base) | 0,038 (con término de tasa base) |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15-16 GB solo para pesos, más overhead de KV cache; en la práctica se recomienda al menos 24 GB para contexto largo (24.480 tokens).
- Cuantización en 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4-5 GB, aunque no se distribuyen pesos cuantizados oficialmente.
- GPU recomendadas: A100 40/80 GB o H100 para throughput alto con contexto completo; RTX 4090 (24 GB) viable en BF16 con contexto moderado; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con BF16 y contexto recortado, o en GPUs de 16 GB si se cuantiza.
- Despliegue: vLLM (`vllm serve skonan/PaperScorer-7B-Text-OpenReview-ICLR --task generate --gpu-memory-utilization 0.85`), servidor FastAPI del orquestador PaperScorer en el puerto 8003, y CLI `paperscorer` para ejecución headless.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaperScorer-7B-Text-OpenReview-ICLR | 7,6 B | 24.480 | Veredicto ICLR (texto) | other | Hugging Face, 34 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6 B | contexto nativo de Qwen2.5 | Instrucción general | licencia Qwen | Hugging Face, ampliamente usado |
| Otras variantes PaperScorer (visión, arXiv) | 7 B (según familia) | 24.480 | Veredicto con imágenes o dominio arXiv | other | Mismo repositorio del autor |

No se dispone de datos de benchmarks de modelos alternativos de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no se garantiza comportamiento en otros idiomas.
- Dominio restringido a ICLR: las predicciones fuera de ese venue o de ese estilo de revisión pueden no ser válidas, y la calibración requiere reajustar π.
- Riesgo de alucinación y de sobreajuste a artefactos del dataset iclr-21k (por ejemplo, formato, longitud o estilo de escritura), no evaluado en la model card.
- Sesgos potenciales por área temática, institución o estilo de redacción no cuantificados; la accuracy global del 66 % oculta posible variabilidad por subpoblaciones.
- Asimetría de datos de entrenamiento: los modelos entrenados con ICLR vieron unas 21.000 muestras, frente a una brecha de aproximadamente 3× respecto a los entrenados con arXiv, lo que invalida comparaciones directas sin ajustar.
- Licencia "other" sin texto detallado: es necesario consultar los términos del autor antes de cualquier uso comercial.
- El modelo base Qwen2.5-7B-Instruct tiene su propia licencia, que puede imponer restricciones adicionales.
- Solo 34 descargas y 0 likes: ecosistema mínimo, sin garantías de mantenimiento ni de soporte.
- El pipeline recomendado depende de un repositorio externo (zlab-princeton/PaperScorer) y de vLLM; cambios en esas dependencias pueden romper la integración.
- No se distribuyen pesos cuantizados oficiales; el usuario debe generarlos y validar su impacto en la calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skonan/PaperScorer-7B-Text-OpenReview-ICLR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del orquestador: https://github.com/zlab-princeton/PaperScorer
