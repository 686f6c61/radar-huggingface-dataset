# zaharinea/T-Decision-1-2B-SystemOne-GGUF

## Resumen

T-Decision-1-2B-SystemOne-GGUF es un empaquetado comunitario del modelo T-Decision-1-2B desarrollado por t-tech, redistribuido por el usuario zaharinea. Se trata de un modelo multimodal de 2.390.384.448 parámetros (aproximadamente 2,4 mil millones) orientado a tareas de clasificación y toma de decisiones, con capacidad para procesar texto e imágenes. La modificación introducida por este empaquetado consiste en añadir soporte nativo para "Decision Models" y un endpoint `POST /v1/systemone`, manteniendo intactos los pesos originales y el proyector de visión en BF16.

El modelo emplea la ruta de puntuación de tokens `pplx-decider` de llama.cpp junto con el prompt propio de T-Decision y un mapeo de tokens New256. Es relevante porque propone un paradigma distinto al de la generación autoregresiva convencional: devuelve decisiones con cero tokens de salida, lo que reduce latencia y coste en escenarios de clasificación. Está pensado para ejecutarse en entornos locales mediante llama.cpp y LM Studio, y se distribuye bajo licencia Apache 2.0.

La información pública disponible es limitada: no se detallan los datos de entrenamiento, los benchmarks ni la composición del dataset. Los idiomas declarados son inglés y ruso. El repositorio ocupa 2,8 GB e incluye la cuantización Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal con proyector de visión BF16; ruta de puntuación de tokens `pplx-decider` en llama.cpp) |
| Parametros totales | 2.390.384.448 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (incluida en este repo); otras cuantizaciones disponibles en el repositorio upstream de t-tech |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector de visión BF16) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base T-Decision-1-2B en la documentación proporcionada. Se sabe que es un modelo multimodal (`image-text-to-text`) con un proyector de visión en BF16, y que el empaquetado utiliza la ruta de puntuación de tokens `pplx-decider` de llama.cpp con el prompt propio de T-Decision y el mapeo de tokens New256. Esta ruta selecciona una rutina de inferencia distinta de la generación autoregresiva: en lugar de producir tokens de salida, calcula puntuaciones sobre opciones predefinidas.

El empaquetado comunitario no modifica los tensores del modelo original: el script `build_systemone_gguf.py` reproduce el cambio de metadatos con el paquete `gguf-py` de llama.cpp (commit 4c92c5b) y verifica que los tensores de entrada se preservan byte a byte. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Clasificación y toma de decisiones mediante puntuación de opciones, con modos `choice`, `noul` y `score`.
- Procesamiento de texto, JSON estructurado e imágenes en línea (inline images).
- Devolución de decisiones con cero tokens de salida, lo que elimina la latencia de decodificación generativa.
- Soporte de un endpoint nativo `POST /v1/systemone` con esquema de petición y respuesta propio.
- Capacidades multilingües limitadas a inglés y ruso.
- Integración con llama.cpp y LM Studio (probado con el runtime llama.cpp 2.86.0 en Apple Silicon).
- Ordenación específica de opciones en el modo `noul` (primero falso, luego verdadero) y omisión del campo `x_label_mass` presente en el adaptador.

## Casos de uso

- Clasificación binaria de contenido: el modelo puede evaluar si un texto o imagen cumple un criterio determinado usando el modo `noul`, con orden de opciones falso/verdadero y sin generar texto adicional, lo que simplifica el parseo de la respuesta.
- Moderación de contenido multimodal: al aceptar imágenes en línea, puede puntuar publicaciones que combinan texto e imagen para decidir si requieren revisión humana, con latencia mínima al no producir tokens de salida.
- Enrutamiento de consultas en pipelines RAG: dado un conjunto de opciones predefinidas, el modo `choice` permite seleccionar la categoría o el flujo adecuado para cada consulta entrante sin coste de generación.
- Puntuación de relevancia en motores de búsqueda: el modo `score` asigna valores a pares consulta-documento, útil para reordenar resultados en un reranker ligero ejecutado en local.
- Validación de formularios y JSON estructurado: el endpoint nativo acepta JSON estructurado, lo que permite verificar si una carga útil cumple un esquema o una regla de negocio concreta.
- Asistentes locales en dispositivos Apple Silicon: gracias a la cuantización Q4_K_M y al soporte de LM Studio, puede desplegarse en un portátil para tareas de decisión offline sin conexión a la nube.
- Automatización de triaje en atención al cliente: clasificar tickets entrantes en categorías predefinidas con el modo `choice` para derivarlos al equipo correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2,39 mil millones de parámetros y cuantización Q4_K_M, el peso del modelo ronda los 1,4-1,5 GB, a lo que se suma el proyector de visión en BF16 y la sobrecarga del runtime.
- GPU recomendadas: no especificadas por el autor; el modelo fue probado en Apple Silicon con el runtime llama.cpp 2.86.0 de LM Studio.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido, aunque no se han publicado requisitos mínimos oficiales.
- Opciones de despliegue: llama.cpp, LM Studio (instalación mediante `lms get zaharinea/t-decision-1-2b@q4_k_m --gguf --yes`), y cualquier runtime compatible con GGUF que soporte la ruta `pplx-decider`.
- Latencia y throughput: no disponibles; el autor destaca la ausencia de tokens de salida como ventaja de latencia, pero no aporta cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría de "decision models" con puntuación de tokens y endpoint nativo es poco común, y no se han facilitado alternativas con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La información pública es muy escasa: no hay datos de entrenamiento, benchmarks, longitud de contexto ni sesgos conocidos.
- El endpoint nativo `POST /v1/systemone` usa un esquema de petición y respuesta propio, distinto del adaptador original; no es compatible de forma directa con APIs estándar de chat completions.
- El modo `noul` ordena las opciones como falso y luego verdadero, y omite el campo `x_label_mass` del adaptador, lo que puede romper integraciones que esperen el formato original.
- Solo se declaran inglés y ruso; no hay soporte documentado de castellano.
- La licencia Apache 2.0 permite uso comercial, pero el empaquetado es comunitario y no oficial de t-tech; conviene validar el comportamiento antes de usarlo en producción.
- Riesgo de alucinación no evaluado: al tratarse de un modelo de decisión con puntuación de opciones, el riesgo se traslada a una clasificación incorrecta más que a texto inventado, pero no hay métricas publicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria amplia.

## Enlaces

- [Hugging Face: zaharinea/T-Decision-1-2B-SystemOne-GGUF](https://huggingface.co/zaharinea/T-Decision-1-2B-SystemOne-GGUF)
- [Modelo base: t-tech/T-Decision-1-2B](https://huggingface.co/t-tech/T-Decision-1-2B)
- [GGUF oficial upstream: t-tech/T-Decision-1-2B-GGUF](https://huggingface.co/t-tech/T-Decision-1-2B-GGUF/tree/3f0d7bbb2836f22b559af575e4f055f430afb2e2)
- [LM Studio Hub: zaharinea/t-decision-1-2b](https://lmstudio.ai/zaharinea/t-decision-1-2b)
- [llama.cpp (commit 4c92c5b, paquete gguf-py)](https://github.com/ggml-org/llama.cpp/tree/4c92c5bfb7cab395af9fc0fe0939e34ae5083345/gguf-py)
