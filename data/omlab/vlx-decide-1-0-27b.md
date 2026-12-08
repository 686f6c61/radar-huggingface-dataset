# omlab/VLX-Decide-1.0-27B

## Resumen

VLX-Decide-1.0-27B es un modelo de decisión multimodal desarrollado por OmAI Lab (omlab) y publicado en Hugging Face como versión preview. No es un modelo generativo al uso: su función es puntuar candidatos suministrados por el usuario para tareas de selección (`choice`), verificación binaria (`noul`) y evaluación ordinal (`score`), trabajando sobre texto, estado JSON, imágenes o vídeo. Se enmarca en lo que el autor denomina un modelo "System One", es decir, un componente de decisión rápida pensado para integrarse como subsistema dentro de pipelines mayores.

El modelo tiene 26.085.330.160 parámetros (unos 26,1 mil millones, comercializado como 27B) y un tamaño de repositorio de 52,2 GB, lo que es coherente con pesos en BF16. Su innovación arquitectónica declarada es una Mixture of Readouts (MoR) que combina un readout de código de respuesta con un readout de candidato con compuerta. La atención es no causal completa con pooling de puntero sobre el último token, y el modelo admite hasta 255 candidatos por pregunta.

Es relevante porque propone un patrón distinto al del chatbot generativo: en lugar de producir texto libre, devuelve una decisión estructurada sobre opciones predefinidas, lo que facilita su integración en sistemas de enrutamiento, clasificación zero-shot y verificación. La versión publicada es explícitamente preliminar y el autor anuncia una release oficial posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture of Readouts (MoR); atención no causal completa con last-token pointer pooling |
| Parametros totales | 26.085.330.160 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible (la model card indica "no truncation" como límite de entrada, sin cifra de tokens) |
| Tipos de cuantizacion | no disponible (solo se documenta BF16 para el backbone y FP32 para el readout) |
| Idiomas soportados | no disponible |
| Licencia | OmAI Model License v1.0 (identificador `omai-1.0`, licencia "other") |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con atención no causal completa y pooling de puntero sobre el último token. El componente diferencial es la Mixture of Readouts (MoR), que combina dos cabezas: un readout de código de respuesta y un readout de candidato con compuerta. El backbone se ejecuta en BF16 y el readout en FP32. El modelo consume estado en texto o JSON, además de imágenes y vídeo, y produce puntuaciones sobre un conjunto de candidatos suministrado en la petición, con un máximo de 255 opciones por pregunta.

No se han publicado en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se detalla el proceso de alineación ni la composición multimodal del corpus. El runtime es propio (`vlx_decide/`) y no utiliza `trust_remote_code`; el servidor oficial expone `GET /health` y `POST /v1/systemone`. Las dependencias declaradas incluyen PyTorch 2.10.0+cu126, Transformers 5.17.0, flash-linear-attention 0.5.2, causal-conv1d 1.7.0 y Triton 3.8.0, lo que sugiere el uso de kernels lineales y convolucionales en partes del modelo.

## Capacidades

- Puntuación de candidatos para selección (`choice`) entre hasta 255 opciones por pregunta.
- Verificación binaria (`noul`) de una hipótesis sobre un estado dado.
- Evaluación ordinal (`score`) de candidatos.
- Procesamiento de entradas multimodales: texto, estado JSON, imágenes y vídeo (enviados como data URLs en los campos `images` y `videos`).
- Clasificación zero-shot mediante el pipeline `zero-shot-classification`.
- Extracción de características (`feature-extraction`) según los tags del repositorio.
- Integración como servicio HTTP local con endpoint `/v1/systemone`.
- Soporte de evaluación mediante el framework JevBench (adaptador `typesafe`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido (thinking).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el estado del cliente en texto o JSON y una pregunta de tipo `choice` con los equipos disponibles como criterios, devolviendo el equipo adecuado. El ejemplo de la model card (facturación frente a soporte técnico) ilustra este patrón.
- Clasificación zero-shot de documentos: usar el pipeline `zero-shot-classification` para asignar categorías predefinidas a textos sin entrenamiento específico, aprovechando la capacidad de puntuar hasta 255 candidatos.
- Verificación de hipótesis en pipelines de datos: emplear el modo `noul` para comprobar si una afirmación se sostiene sobre un estado JSON estructurado, por ejemplo en validación de registros o control de calidad.
- Evaluación ordinal de respuestas: usar el modo `score` para ordenar candidatos generados por otro modelo según criterios definidos, actuando como reranker en un pipeline de generación y selección.
- Decisión multimodal sobre imágenes o vídeo: puntuar opciones a partir de fotogramas o clips enviados como data URLs, por ejemplo para triaje visual o selección de categoría en contenido audiovisual.
- Componente de decisión en sistemas agénticos: integrar el endpoint `/v1/systemone` como subsistema de elección rápida ("System One") dentro de una arquitectura mayor que delegue las decisiones costosas en otro modelo.
- Evaluación comparativa con JevBench: ejecutar el evaluador oficial contra el servidor local para medir el rendimiento del modelo en las tareas públicas (easy, original, hard) del benchmark.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente describe el procedimiento para ejecutar JevBench contra el modelo, pero no incluye cifras de resultados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 51 GB de memoria GPU con el modelo cargado en el entorno probado (BF16 backbone, FP32 readout).
- GPU recomendadas: una NVIDIA con al menos 80 GB de memoria (A100 80 GB, H100 80 GB). La evaluación oficial se realizó con 8 x NVIDIA H100 80 GB, una réplica por GPU.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB, RTX 3090 con 24 GB) en la configuración documentada; no se ofrecen pesos cuantizados.
- Opciones de despliegue: servidor propio incluido en el paquete (`vlx_decide_server.py`) sobre CUDA con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Límite de entrada: sin truncación documentada.
- Latencia y throughput: no disponibles; solo se indica batch size 1 en la configuración de evaluación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión multimodal con readout de candidatos) ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Versión preview: el autor indica explícitamente que se trata de una versión preliminar y que la release oficial se actualizará próximamente, por lo que la API y los pesos pueden cambiar.
- Licencia OmAI Model License v1.0: es una licencia "other" con términos propios; es imprescindible revisar LICENSE y NOTICE antes de cualquier uso comercial.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento correcto fuera del inglés sin validación previa.
- Longitud de contexto no especificada: aunque se indica "no truncation", no se declara un límite numérico de tokens, lo que dificulta planificar entradas largas.
- Sin datos de entrenamiento ni de alineación: no se puede evaluar el riesgo de sesgos ni el grado de alucinación en las puntuaciones; al ser un modelo de scoring, el riesgo se traslada a decisiones mal clasificadas.
- Requisito de hardware elevado: unos 51 GB de VRAM en la configuración probada impiden su uso en GPU de consumo y encarecen el despliegue.
- Sin cuantizaciones publicadas: no hay GGUF ni otras variantes que permitan reducir el footprint.
- Dependencias de software muy específicas (PyTorch 2.10, Transformers 5.17, Triton 3.8): pueden generar problemas de compatibilidad en entornos existentes.
- Runtime propio sin `trust_remote_code`: obliga a usar el servidor incluido y a mantener el paquete completo (pesos, tokenizer y configuración) en el mismo directorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omlab/VLX-Decide-1.0-27B
- Organización OmAI Lab: https://huggingface.co/omlab
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-27B/blob/main/LICENSE
- Aviso legal (NOTICE): https://huggingface.co/omlab/VLX-Decide-1.0-27B/blob/main/NOTICE
- Dependencias (requirements.txt): https://huggingface.co/omlab/VLX-Decide-1.0-27B/blob/main/requirements.txt
