# omlab/VLX-Decide-1.0-2B

## Resumen

VLX-Decide-1.0-2B es un modelo multimodal de decisión desarrollado por OmAI Lab (omlab), publicado en Hugging Face bajo la licencia OmAI Model License v1.0. A diferencia de un modelo generativo al uso, se presenta como un "System One model" orientado a puntuar candidatos ya proporcionados por el usuario, en lugar de generar texto libre. Soporta tres modos de decisión: selección entre opciones (`choice`), verificación binaria (`noul`) y evaluación ordinal (`score`), sobre entradas de texto, estado JSON, imágenes o vídeo.

El modelo tiene 2.213.241.664 parámetros (aproximadamente 2,2 mil millones) almacenados en formato safetensors, con un repositorio de 4,4 GB. Su pipeline declarado en Hugging Face es `zero-shot-classification`, lo que encaja con su función de puntuar candidatos sin entrenamiento específico por tarea. Su relevancia radica en el enfoque: en lugar de pedir a un LLM que "elija", expone una API estructurada (`decide`) que devuelve puntuaciones sobre candidatos tipados, algo útil para integrar decisiones en pipelines automatizados.

La información pública disponible es escasa: la model card no detalla arquitectura interna, longitud de contexto, idiomas soportados ni datos de entrenamiento. La única innovación técnica mencionada explícitamente es una "Mixture of Readouts" (MoR) que combina una lectura de código de respuesta con una lectura de candidato con compuerta (gated candidate readout). El modelo requiere `trust_remote_code=True` y ejecución en entorno CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario `vlx_decide`; readout híbrido "Mixture of Readouts") |
| Parámetros totales | 2.213.241.664 (~2,2 B) |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OmAI Model License v1.0 (`omai-1.0`, categoría `other`) |
| Formato de pesos | safetensors (con `custom_code` y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura base (no se especifica si es un transformer denso, híbrido o de otro tipo). Lo único documentado es el mecanismo de salida: una "Mixture of Readouts" (MoR) que combina un readout de código de respuesta con un readout de candidato con compuerta. Esta estructura está pensada para puntuar candidatos tipados en tres modalidades de pregunta (`choice`, `noul`, `score`) a partir de un estado multimodal (texto, JSON, imagen o vídeo).

No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. Tampoco se detalla el mecanismo de procesamiento de imágenes y vídeo (se aceptan como data URLs en el servidor local, pero no se especifica el encoder visual). El modelo se distribuye con código personalizado (`vlx_decide`) que debe cargarse con `trust_remote_code=True`.

## Capacidades

- Decisión por selección (`choice`): puntúa un conjunto de candidatos etiquetados y devuelve la elección.
- Verificación binaria (`noul`): evalúa si una afirmación o candidato se cumple respecto a un estado dado.
- Evaluación ordinal (`score`): asigna una puntuación ordenada a candidatos o estados.
- Entrada multimodal: acepta texto plano, estado en JSON, imágenes y vídeo (vía data URLs en el servidor local).
- Clasificación zero-shot: el pipeline declarado es `zero-shot-classification`, por lo que puede usarse para clasificar sin ejemplos específicos de la tarea.
- Servidor local propio: expone `GET /health` y `POST /v1/systemone` para integración vía HTTP.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo "thinking" ni audio.

## Casos de uso

- Enrutado de decisiones en pipelines: dado un estado JSON y un conjunto de acciones candidatas, el modelo puntúa cuál elegir, integrándose como paso de decisión determinista entre etapas de un sistema mayor.
- Clasificación zero-shot de documentos o tickets: usar el modo `choice` con etiquetas candidatas para asignar categorías sin entrenamiento específico.
- Verificación de hechos o consistencia: el modo `noul` permite comprobar si una afirmación se sostiene frente a un estado de referencia, útil en validación de respuestas generadas por otros modelos.
- Evaluación ordinal de calidad: el modo `score` sirve para ordenar candidatos (por ejemplo, respuestas generadas) por preferencia o adecuación.
- Decisión sobre contenido visual: al aceptar imágenes y vídeo, puede puntuar opciones en escenarios como inspección visual, moderación o selección de frames relevantes.
- Servicio de decisión interno: desplegado con `vlx_decide_server.py`, expone un endpoint HTTP que otros servicios pueden consultar para resolver decisiones estructuradas sin depender de un LLM generativo.
- Evaluación automatizada de sistemas: como juez de selección entre respuestas o configuraciones candidatas en procesos de evaluación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 2,2 B de parámetros, en FP16 se requieren aproximadamente 4,4 GB solo para pesos; en FP32, unos 8,8 GB. A esto hay que sumar el overhead del código personalizado y del procesamiento de imágenes/vídeo, no cuantificado.
- GPU recomendadas: el autor indica un entorno CUDA (`device="cuda:0"`), pero no especifica modelos de GPU concretos.
- GPU de consumo: no confirmado. Por tamaño de pesos, cabría en GPUs de consumo con 8-12 GB o más en FP16, pero no hay validación oficial.
- Opciones de despliegue: servidor propio incluido (`vlx_decide_server.py`), carga vía `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión multimodal con API de puntuación de candidatos) ni datos de rendimiento que permitan una comparación fundamentada.

## Limitaciones y advertencias

- Información pública muy limitada: no se documentan arquitectura base, contexto, idiomas ni datos de entrenamiento, lo que dificulta evaluar su robustez.
- Requiere `trust_remote_code=True`: ejecuta código personalizado del autor, con el riesgo de seguridad que ello implica en entornos de producción.
- Licencia `omai-1.0` (categoría `other`): es necesario revisar el texto de LICENSE y NOTICE antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Riesgo de alucinación y sesgo: no evaluado ni documentado por el autor.
- Idiomas: no declarados; no puede asumirse un buen rendimiento en castellano.
- No es un modelo generativo: no produce texto libre, solo puntúa candidatos proporcionados, lo que limita su uso a tareas de selección, verificación y scoring.
- Adopción muy baja (57 descargas, 1 like en el momento de la consulta): poca validación por parte de la comunidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omlab/VLX-Decide-1.0-2B
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-2B/blob/main/LICENSE
- NOTICE: https://huggingface.co/omlab/VLX-Decide-1.0-2B/blob/main/NOTICE
- Perfil del autor: https://huggingface.co/omlab
