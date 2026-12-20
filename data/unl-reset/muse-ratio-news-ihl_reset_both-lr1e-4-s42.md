# unl-reset/muse-ratio-news-ihl_reset_both-lr1e-4-s42

## Resumen

`unl-reset/muse-ratio-news-ihl_reset_both-lr1e-4-s42` es un checkpoint experimental de tipo Llama, con 6.738.415.616 parámetros, obtenido mediante ajuste fino del modelo base `muse-bench/MUSE-news_target` sobre el conjunto de datos `muse-bench/MUSE-News`. Lo publica el usuario `unl-reset` y se distribuye en formato safetensors bajo licencia Llama 2, con un tamaño de repositorio de 13,5 GB. La model card lo describe como un "standalone merged checkpoint" entrenado con tasa de aprendizaje 0,0001 durante 2 épocas.

El interés del modelo no reside en sus capacidades de generación de texto, sino en su propósito como objeto de estudio: forma parte de la familia de experimentos MUSE orientados a evaluar técnicas de borrado de conocimiento o de datos (*machine unlearning*) en modelos de lenguaje. El propio autor advierte de que el umbral de retención no se cumple ("Retain threshold satisfied: False"), de que la selección se hizo retrospectivamente sobre el benchmark y de que no existe un conjunto de validación independiente. Es, por tanto, un artefacto de investigación, no un modelo listo para producción.

El checkpoint no incluye información sobre idiomas soportados, y la página del Hub no registra descargas ni valoraciones en el momento de la consulta. La búsqueda web asociada no ha devuelto documentación técnica relevante: el único resultado encontrado corresponde a la web oficial de la UEFA Nations League y no guarda relación con el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, según el tag `llama` del Hub) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 (`license: llama2`) |
| Formato de pesos | safetensors |
| Modelo base | muse-bench/MUSE-news_target |
| Dataset de ajuste | muse-bench/MUSE-News |
| Libreria | transformers |
| Tamano del repositorio | 13,5 GB |
| Epocas / learning rate | 2 epocas / 1e-4 |

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que se trata de un transformer de tipo Llama con 6.738.415.616 parámetros, derivado por ajuste fino del checkpoint `muse-bench/MUSE-news_target`. El entrenamiento se realizó sobre el dataset `muse-bench/MUSE-News` con una tasa de aprendizaje de 0,0001 y 2 épocas. No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal.

El nombre del checkpoint (`ihl_reset_both`) y la referencia explícita a un umbral de retención sugieren una variante experimental de un procedimiento de *unlearning* aplicado a un modelo ajustado sobre noticias, pero la model card no detalla el algoritmo, la métrica de retención ni el protocolo de evaluación. El autor indica que la selección del checkpoint se hizo de forma retrospectiva sobre el benchmark y que no se empleó una partición de validación independiente, lo que limita la interpretación de cualquier resultado.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Llama.
- Ajuste específico sobre el dominio de noticias (`MUSE-News`), orientado a experimentos de borrado de conocimiento o de datos.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el Hub no declara idiomas).
- No se documentan modos especiales como *thinking mode*, visión o audio.
- Compatible con `text-generation-inference` y con endpoints, según los tags del Hub.

## Casos de uso

- Investigación en *machine unlearning*: el checkpoint sirve como punto de comparación para medir cuánto conocimiento del dominio de noticias se ha eliminado o retenido frente al modelo base `muse-bench/MUSE-news_target`, usando el benchmark MUSE-News como referencia.
- Reproducción de experimentos de ablación: al estar parametrizado por tasa de aprendizaje y semilla (`lr1e-4-s42`), permite replicar la configuración exacta y compararla con otras variantes de la misma familia.
- Evaluación de protocolos de selección de checkpoints: el caso ilustra el riesgo de seleccionar modelos retrospectivamente sobre el benchmark sin validación independiente, y puede usarse como ejemplo negativo en metodología de evaluación.
- Estudio de degradación de capacidades tras el ajuste: comparar la perplejidad y las respuestas del modelo ajustado frente al base en tareas generales permite cuantificar el coste del procedimiento de borrado.
- Análisis de licencias y trazabilidad en modelos derivados: el checkpoint es un caso práctico para estudiar cómo se propagan las obligaciones de la licencia Llama 2 a los modelos ajustados.
- Docencia y formación: como ejemplo de model card con advertencias explícitas sobre validez experimental, útil para enseñar buenas prácticas de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica "Retain threshold satisfied: False", sin cifras asociadas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 13,5 GB solo para pesos, más memoria para KV cache y activaciones; en la práctica, del orden de 16-20 GB según longitud de contexto.
- VRAM estimada con cuantización de 8 bits: aproximadamente 7 GB de pesos.
- VRAM estimada con cuantización de 4 bits: aproximadamente 3,5-4 GB de pesos.
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para contextos moderados.
- Cabe en GPU de consumo (RTX 3090/4090 de 24 GB) en fp16 con contexto limitado, y en GPUs de 8-12 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag declarado) y endpoints compatibles; no se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| unl-reset/muse-ratio-news-ihl_reset_both-lr1e-4-s42 | 6.738.415.616 | no disponible | Llama 2 | Checkpoint experimental de *unlearning* |
| muse-bench/MUSE-news_target | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Llama 2 7B | ~6.740 millones | 4.096 tokens (versión estándar) | Llama 2 | Referencia de la misma familia y tamaño |

La comparación con Llama 2 7B es pertinente por el recuento de parámetros y la licencia, pero el checkpoint aquí descrito no está pensado para uso general. No se dispone de datos de rendimiento que permitan comparar calidad entre estas alternativas.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo experimental "no garantiza el borrado de ningún dato específico".
- El umbral de retención no se cumple ("Retain threshold satisfied: False"), por lo que el objetivo del procedimiento de *unlearning* no se alcanzó según el propio criterio del autor.
- Selección retrospectiva sobre el benchmark y ausencia de conjunto de validación independiente: los resultados pueden estar sobreajustados a la métrica de evaluación.
- Riesgo de alucinación y de sesgos: no evaluado en la información disponible; al derivar de un modelo Llama ajustado sobre noticias, hereda los sesgos del corpus y del modelo base.
- Idiomas soportados no declarados; no se recomienda su uso fuera del dominio de evaluación.
- Licencia Llama 2: impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de cualquier despliegue.
- No apto para producción: es un artefacto de investigación sin validación independiente ni documentación de robustez.
- No se documentan métodos de cuantización ni recetas de despliegue optimizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl_reset_both-lr1e-4-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Resultado de búsqueda web sin relación con el modelo (UEFA Nations League): https://www.uefa.com/uefanationsleague/
