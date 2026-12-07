# play0718/EgoAction-LLaVA-OneVision-2-8B

## Resumen

EgoAction-LLaVA-OneVision-2-8B es un modelo multimodal de tipo image-text-to-text especializado en la segmentacion y descripcion densa de acciones manuales en video en primera persona (video egocentrico). Lo desarrolla el autor play0718 como parte del trabajo *EgoActionBench: Benchmarking Dense Action Captioning for Egocentric Human Videos*, y se construye mediante fine-tuning del backbone LLaVA-OneVision-2-8B-Instruct de lmms-lab-encoder.

El modelo recibe un clip de video junto con su duracion y genera subtitulos en ingles que incluyen marcas de inicio y fin en segundos para la mano izquierda, la mano derecha y ambas manos. Resuelve el problema del etiquetado denso de acciones en video egocentrico, una tarea relevante para investigacion en percepcion de primera persona, robotica asistida y analisis de actividades manuales.

Tecnicamente es un transformer multimodal de aproximadamente 8.500 millones de parametros, entrenado en dos fases: supervised fine-tuning seguido de GRPO (optimizacion de politica con refuerzo). El checkpoint publicado corresponde al paso 200 de GRPO con muestreo de video a 2 fps, y obtiene un EgoActionScore de 47,9 sobre 100 en el benchmark propuesto por los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLaVA-OneVision-2), vision-language model |
| Parametros totales | 8.527.213.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible en la model card; el modelo base declara Apache License 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA-OneVision-2 del backbone lmms-lab-encoder/LLaVA-OneVision-2-8B-Instruct, un vision-language model que combina un codificador visual con un modelo de lenguaje para tareas de image-text-to-text. El pipeline declarado es image-text-to-text y requiere `trust_remote_code=True` para cargarse con Transformers.

El entrenamiento se realizo en dos etapas sobre el backbone: primero supervised fine-tuning y despues GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo. El checkpoint publicado es el del paso 200 de GRPO, con un muestreo de video a 2 fps. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni los hiperparametros de RL, por lo que esos datos figuran como no disponibles.

## Capacidades

- Segmentacion temporal de acciones manuales en video egocentrico, con marcas de inicio y fin en segundos.
- Descripcion densa (dense captioning) de acciones para mano izquierda, mano derecha y ambas manos.
- Comprension de video en primera persona (egocentric video understanding).
- Generacion de texto conversacional en ingles.
- Procesamiento conjunto de imagen/video y texto (image-text-to-text).
- Salida estructurada a nivel de accion, consumible por el evaluador del benchmark (predictions.jsonl).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Anotacion automatica de video egocentrico: el modelo genera subtitulos con marcas temporales de inicio y fin por mano, lo que permite pre-etiquetar clips de primera persona y reducir el coste de anotacion manual en datasets de acciones.
- Analisis de actividades de la vida diaria (ADL): procesar grabaciones de camaras corporales para segmentar tareas manuales (cocinar, manipular objetos) y alimentar estudios de comportamiento o ergonomia.
- Investigacion en robotica de imitacion: extraer segmentos de accion por mano a partir de demostraciones en primera persona para construir datasets de aprendizaje por imitacion.
- Evaluacion comparativa de modelos de accion: servir como referencia reproducible en EgoActionBench para medir la calidad de captioning denso de acciones frente a otros modelos.
- Supervision en entornos asistidos: detectar y describir acciones manuales en grabaciones de primera persona para tareas de monitorizacion o asistencia (con las cautelas de licencia y sesgo indicadas abajo).
- Generacion de metadatos para busqueda y recuperacion de video: convertir clips egocentricos en descripciones con timestamps que permitan indexar y buscar por accion y mano.

## Benchmarks y rendimiento

La model card reporta un unico resultado agregado sobre el benchmark propuesto por los autores.

| Benchmark | Metrica | Resultado |
|---|---|---|
| EgoActionBench | EgoActionScore (0-100) | 47,9 |

| Etapa de entrenamiento | Checkpoint (paso) | Muestreo de video |
|---|---|---|
| GRPO | 200 | 2 fps |

No se han publicado en la informacion disponible resultados desglosados por metrica (MMLU, HumanEval, GSM8K u otras) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 17 GB solo para pesos (8.527 millones de parametros), mas overhead de activaciones y del codificador visual; se recomienda al menos 24 GB para margen comodo.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia sin restricciones y lotes mayores; RTX 4090 (24 GB) viable en bfloat16 con lotes pequenos.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090) en bfloat16; en tarjetas de 16 GB requeriria cuantizacion, cuyos formatos no estan documentados en la informacion disponible.
- Opciones de despliegue: Transformers 5.7.0 (entorno de inferencia del benchmark) con `AutoModelForImageTextToText` y `AutoProcessor`, `trust_remote_code=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El muestreo de video a 2 fps condiciona el coste computacional por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EgoAction-LLaVA-OneVision-2-8B | ~8,5 B | no disponible | Captioning denso de acciones egocentricas | no disponible (base Apache 2.0) | Hugging Face, acceso bajo solicitud |
| LLaVA-OneVision-2-8B-Instruct (backbone) | ~8 B | no disponible | VLM general image-text-to-text | Apache 2.0 | Hugging Face |
| Alternativas especificas de accion egocentrica | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye resultados comparativos de rendimiento frente a otros modelos, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera de la tarea de captioning de acciones egocentricas no esta documentado.
- Solo ingles: la model card declara unicamente el idioma en; no se garantiza calidad en castellano ni en otros idiomas.
- Resultado de benchmark moderado: EgoActionScore de 47,9 sobre 100, lo que indica margen de mejora en precision de segmentacion y descripcion.
- Riesgo de alucinacion: al ser un modelo generativo de descripciones, puede producir acciones o marcas temporales inexistentes; requiere validacion en produccion.
- Sesgos: no se documentan analisis de sesgo; los datasets de video egocentrico pueden reflejar sesgos demograficos y de contexto de grabacion.
- Licencia: la model card no especifica licencia propia; solo indica que el modelo base declara Apache 2.0. Antes de uso comercial debe confirmarse la licencia aplicable al checkpoint.
- Acceso restringido: requiere solicitar acceso en la pagina del modelo y autenticarse con `hf auth login`.
- Dependencia de version: el entorno de inferencia del benchmark usa Transformers 5.7.0 y `trust_remote_code=True`, lo que implica ejecutar codigo remoto.
- Fecha de publicacion futura (2026-12-07) y cero descargas: ecosistema y soporte comunitario practicamente inexistentes por ahora.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/play0718/EgoAction-LLaVA-OneVision-2-8B
- Paper (arXiv): https://arxiv.org/abs/2611.03646
- Pagina del proyecto: https://egoaction-bench.github.io/
- Repositorio del benchmark: https://github.com/player0718/EgoActionBench
- Instrucciones de inferencia: https://github.com/player0718/EgoActionBench/blob/main/inference/README.md
- Suite de inferencia: https://github.com/player0718/EgoActionBench/tree/main/inference
- Protocolo de evaluacion: https://github.com/player0718/EgoActionBench#evaluation-protocol
- Dataset EgoActionBench: https://huggingface.co/datasets/play0718/EgoActionBench
- Modelo base: https://huggingface.co/lmms-lab-encoder/LLaVA-OneVision-2-8B-Instruct
