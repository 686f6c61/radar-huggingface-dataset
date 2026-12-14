# peng12345/IF-YFXJ-32B-v2

## Resumen

IF-YFXJ-32B-v2 es un modelo de decisión multimodal (texto e imagen) publicado por el usuario peng12345 en Hugging Face, derivado de google/gemma-4-31B-it. Combina, a pesos de parámetros iguales, Sieve-31B-v4 y un fine-tune de decisión Gemma 4 v17. Su propósito no es la generación libre de texto, sino la clasificación y enrutamiento: recibe un estado o petición junto con un conjunto de opciones tipadas y devuelve probabilidades normalizadas sobre esas opciones.

El modelo se distribuye con un runtime propio que renderiza la petición en el formato de entrenamiento, lee la posición de respuesta, aplica un readout de decisión independiente en FP32 con 255 opciones y un logit soft cap, y expone los resultados mediante una API HTTP local en el puerto 8255. La capa de atención global puede atender de forma bidireccional dentro del prompt visible, mientras que las capas de ventana deslizante permanecen causales.

Es relevante porque propone un patrón distinto al de los LLM generativos: un backbone BF16 con un cabezal de decisión separado, pensado para tareas de enrutamiento y clasificación con opciones explícitas, con soporte de hasta ocho imágenes inline y una ventana de 32.768 tokens. El repositorio ocupa 62,6 GB y el autor declara que requiere una GPU de 80 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (atención global bidireccional en capas globales y causal en capas de ventana deslizante) con readout de decisión FP32 independiente |
| Parametros totales | No disponible (el nombre indica 32B, pero el recuento no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (el servicio publicado usa backbone BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (32 shards de backbone más el readout) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it y combina dos fuentes: Sieve-31B-v4 y un fine-tune de decisión Gemma 4 v17, mezclados a pesos de parámetros iguales. El backbone se ejecuta en BF16 y se acompaña de un readout de decisión independiente en FP32 con 255 opciones, que permite decisiones tipadas sobre texto e imagen.

El runtime incluido renderiza la petición en el formato de entrenamiento, lee la posición de respuesta, aplica el readout entrenado y el logit soft cap, normaliza sobre las opciones suministradas y devuelve probabilidades asociadas a los IDs de opción de la petición. Las capas de atención global pueden atender bidireccionalmente dentro del prompt visible, mientras que las capas de ventana deslizante son causales. El servicio publicado emplea atención empaquetada (packed attention), un límite de 32.768 tokens y hasta ocho imágenes inline. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión y clasificación tipada sobre texto e imagen, con hasta 255 opciones por petición.
- Enrutamiento de tickets y peticiones mediante preguntas de tipo "choice" con criterios definidos.
- Procesamiento multimodal: acepta hasta ocho imágenes inline junto con texto.
- Salida de probabilidades normalizadas por ID de opción, apta para umbrales y lógica de negocio.
- Atención bidireccional en capas globales sobre el prompt visible, útil para contexto de decisión completo.
- Servicio HTTP local compatible con endpoints, con endpoint `/v1/systemone` y comprobación `/health`.
- Modo offline de Hugging Face Hub y Transformers en el lanzador incluido.
- No se documentan capacidades de generación libre, tool calling, agentes o modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y un conjunto de opciones (facturación, devoluciones, soporte técnico) y devuelve probabilidades por opción, lo que permite asignar el ticket a un equipo con umbrales configurables.
- Clasificación de incidencias con evidencia visual: al aceptar hasta ocho imágenes inline, puede decidir categorías sobre capturas de pantalla o fotos de producto dañado junto con la descripción textual.
- Moderación y triaje de contenido: con opciones tipadas y probabilidades normalizadas, se integra en pipelines que requieren una decisión explicable sobre categorías predefinidas.
- Automatización de back-office: decisiones de tipo choice sobre documentos o formularios, aprovechando la ventana de 32.768 tokens para incluir contexto extenso.
- Sistemas de recomendación de acción siguiente: el readout de 255 opciones permite modelar decisiones con muchas alternativas discretas en un único paso de inferencia.
- Evaluación reproducible de decisiones: el kit oficial Decision Index 0.3 y el runner HTTP permiten medir el modelo en la suite congelada y comparar resultados entre versiones.
- Servicio local en infraestructura propia: el runtime incluido expone una API HTTP en el puerto 8255 con variables PORT, HOST y GPU_ID, adecuado para despliegues controlados sin salida a internet.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Decision Index 0.3 Text Public (Skill) | 73,32 |
| Decision Index 0.3 Text Public (Raw) | 79,61 |

La ejecución completa de la edición 0.3 Text Public comprende 140.620 peticiones repartidas en tres shards agrupados por casos. El kit oficial permite hasta 1.800 segundos por petición. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor declara que el modelo ocupa aproximadamente 63 GB en disco y requiere una GPU de 80 GB para el servicio publicado en BF16.
- GPU recomendadas: una GPU NVIDIA de 80 GB (por ejemplo, A100 80 GB o H100 80 GB) con driver compatible con CUDA 13.
- GPU de consumo: no cabe en GPU de consumo según los requisitos declarados.
- Entorno: Linux x86-64, Python 3.12, PyTorch 2.13.0+cu130 y Transformers 5.17.0.
- Despliegue: runtime propio incluido en el repositorio (`inference/serve.sh`), con API HTTP local en el puerto 8255 y endpoints `/health` y `/v1/systemone`. No se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el kit de evaluación admite timeouts de hasta 1.800 segundos por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IF-YFXJ-32B-v2 | No disponible (nombre indica 32B) | 32.768 tokens | Decisión multimodal con readout FP32 de 255 opciones | Apache 2.0 | Hugging Face, runtime propio |
| google/gemma-4-31B-it | No disponible en la información | No disponible en la información | LLM instructivo multimodal base | No disponible en la información | Hugging Face |
| Sieve-31B-v4 | No disponible en la información | No disponible en la información | Modelo fuente combinado en la mezcla | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; el tamaño de 32B procede únicamente del nombre del modelo y no debe usarse para inferir VRAM.
- No se documentan los idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- No se detallan sesgos conocidos ni tasas de alucinación; al ser un modelo de decisión, el riesgo principal es la calibración incorrecta de probabilidades sobre opciones.
- El modelo está diseñado para decidir entre opciones suministradas, no para generar texto libre; usarlo fuera de ese formato puede producir resultados no válidos.
- El runtime incluido es la vía de ejecución declarada; no se garantiza compatibilidad con otros motores de inferencia.
- Requiere hardware de 80 GB de VRAM en la configuración publicada, lo que limita su despliegue en entornos de consumo.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las licencias upstream de Gemma 4 31B IT y Sieve-31B-v4 incluidas en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peng12345/IF-YFXJ-32B-v2
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Fuente Sieve-31B-v4: https://huggingface.co/sthanika-ai/Sieve-31B-v4
- Artefactos de evaluación pública: https://huggingface.co/datasets/peng12345/IF-YFXJ-32B-v2-decision-index-results
- Kit oficial de evaluación Decision Index: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d#quickstart-local
