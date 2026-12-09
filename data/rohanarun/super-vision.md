# rohanarun/Super-Vision

## Resumen

Super-Vision es un modelo de visión-lenguaje publicado por rohanarun en Hugging Face, obtenido mediante la fusión de un adaptador LoRA sobre el checkpoint `google/gemma-4-E4B-it`. Se presenta como un modelo unificado capaz de resolver trece tareas de visión distintas (segmentación de vocabulario abierto, segmentación referencial, pointing y conteo, keypoints de pose, grounding de interfaces gráficas, profundidad y 3D, OCR y diagramas, seguimiento en vídeo, física contrafactual, ausencia significativa, mirada e intención, riesgo causal y SQL sobre píxeles) en lugar de requerir un modelo especializado por tarea.

El modelo se entrenó con el framework Halo (SFT de VLM más LoRA, learning rate 8e-05, una época) sobre un dataset privado del autor, y se desarrolló en el contexto de la competición WhiteCircle Halo. Los pesos publicados son los pesos completos fusionados (LoRA integrado mediante `merge_and_unload`), con 7.941.100.832 parámetros y un repositorio de 25,9 GB en formato safetensors.

Su relevancia reside en la propuesta de consolidar tareas visuales heterogéneas en un único modelo conversacional con una ventana de contexto heredada de la familia Gemma 4, aunque con un número de descargas muy bajo (3) y sin datos de benchmarks estandarizados publicados, por lo que su validación externa es aún limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), base Gemma 4 E4B; adaptación mediante LoRA fusionado |
| Parametros totales | 7.941.100.832 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un checkpoint instructivo multimodal de la familia Gemma 4, y se inicializa desde un checkpoint intermedio del propio autor (`sv13-gemma4-e4b-sft-34525ad2`, correspondiente a una ronda 2 de SFT curricular dirigido, con fusión SMPO de etapa 2 cuando aplica). Sobre esa base se aplicó un ajuste supervisado (SFT) de visión-lenguaje con LoRA usando el framework Halo, con learning rate 8e-05 y una única época sobre el dataset privado `rohanarun/Super-Vision-13-dataset`. Posteriormente, el adaptador se fusionó en los pesos completos mediante `merge_and_unload`, de modo que el repositorio contiene un único checkpoint standalone sin necesidad de cargar el adaptador por separado.

La innovación principal no es arquitectónica sino de cobertura de tareas: el entrenamiento busca que un mismo modelo conversacional emita salidas estructuradas correctas (máscaras de segmentación, puntos, keypoints, cajas, consultas SQL, etc.) para trece tareas visuales distintas, midiendo además la tasa de formato válido. Según la model card, la tasa de formato válido pasa del 36 % en la base al 95 % en el modelo ajustado (media macro), lo que sugiere que buena parte de la mejora proviene de aprender a producir la estructura de salida esperada más que de una mejora uniforme en precisión semántica.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes y vídeo.
- Segmentación de vocabulario abierto y segmentación referencial (referring segmentation).
- Pointing y conteo de objetos.
- Estimación de keypoints de pose.
- Grounding de interfaces gráficas (GUI grounding), útil para agentes que operan sobre pantallas.
- Estimación de profundidad y razonamiento 3D.
- OCR, comprensión de documentos y diagramas.
- Seguimiento de objetos en vídeo (video tracking).
- Razonamiento sobre física contrafactual.
- Detección de ausencia significativa (objetos que deberían estar y no están).
- Inferencia de mirada e intención (gaze/intent).
- Evaluación de riesgo causal en escenas.
- Generación de consultas SQL sobre píxeles (SQL-over-pixels).
- Conversación multi-turno en formato image-text-to-text compatible con `transformers`.
- No se documenta soporte explícito de tool calling ni de modo thinking en la información disponible.

## Casos de uso

- Anotación automática de datasets de visión: el modelo puede generar máscaras de segmentación de vocabulario abierto y segmentación referencial para preetiquetar imágenes, reduciendo el coste de anotación manual antes de una revisión humana.
- Automatización de interfaces y RPA: gracias al GUI grounding, puede localizar elementos de una pantalla a partir de una instrucción en lenguaje natural, integrándose en agentes que rellenan formularios o navegan aplicaciones.
- Digitalización de documentos: la tarea de OCR y diagramas alcanza un reward de 1.000 en la evaluación del autor, lo que lo hace adecuado para extraer texto y estructura de facturas, informes o esquemas.
- Análisis de vídeo para vigilancia o deporte: el seguimiento de objetos y los keypoints de pose permiten construir pipelines de análisis de movimiento, aunque el rendimiento en tracking es el punto más débil según la tabla publicada.
- Analítica visual sin pipeline SQL: la tarea SQL-over-pixels permite plantear consultas directamente sobre imágenes, útil en cuadros de mando o inspección visual de tableros.
- Seguridad y evaluación de riesgos en escenas: la detección de riesgo causal y de ausencia significativa puede emplearse en inspección industrial o entornos donde la falta de un elemento (EPI, señal, componente) es crítica.
- Investigación en razonamiento visual: la combinación de física contrafactual y mirada/intención lo hace útil como banco de pruebas para estudiar razonamiento de sentido común sobre imágenes.

## Benchmarks y rendimiento

Los únicos datos disponibles son las recompensas por tarea publicadas por el autor (base frente a ajustado), no benchmarks estándar como MMLU o HumanEval:

| Tarea | Reward base | Reward ajustado | Delta | Formato base % | Formato ajustado % |
|---|---|---|---|---|---|
| open_vocab_seg | 0.042 | 0.460 | +0.418 | 17 | 100 |
| referring_seg | 0.228 | 0.624 | +0.397 | 17 | 100 |
| pointing_count | 0.414 | 0.673 | +0.259 | 17 | 100 |
| pose_keypoints | 0.245 | 0.631 | +0.386 | 0 | 100 |
| gui_grounding | 0.928 | 0.998 | +0.070 | 100 | 100 |
| depth_3d | 0.259 | 0.412 | +0.152 | 0 | 100 |
| doc_ocr_diagram | 0.153 | 1.000 | +0.847 | 0 | 100 |
| video_tracking | 0.354 | 0.339 | -0.016 | 0 | 50 |
| counterfactual_physics | 0.429 | 0.978 | +0.549 | 17 | 100 |
| meaningful_absence | 0.659 | 0.910 | +0.250 | 100 | 100 |
| sql_over_pixels | 0.623 | 0.583 | -0.040 | 67 | 100 |
| gaze_intent | 0.331 | 0.254 | -0.077 | 50 | 100 |
| causal_hazard | 0.552 | 0.831 | +0.278 | 83 | 83 |
| MACRO | 0.401 | 0.669 | +0.267 | 36 | 95 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB solo para pesos (7,94 mil millones de parámetros), más overhead de activaciones y del codificador visual; en la práctica, entre 18 y 24 GB para contextos moderados.
- GPU recomendadas: H200 (usada por el autor en Modal durante el entrenamiento), H100, A100 40/80 GB para despliegue cómodo y contextos largos.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bfloat16 con margen ajustado; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB requeriría cuantización, no documentada oficialmente.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (ruta oficial indicada en la model card); vLLM, TGI o llama.cpp no están confirmados para esta variante multimodal concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rohanarun/Super-Vision | 7,94 B | no disponible | 13 tareas visuales unificadas sobre Gemma 4 E4B | gemma | Hugging Face, 3 descargas |
| google/gemma-4-E4B-it | no disponible | no disponible | VLM instructivo generalista | gemma | Hugging Face, ampliamente usado |
| Qwen2.5-VL (variantes 7B) | ~7 B | 128k (según variante) | VLM generalista con grounding y OCR | Apache 2.0 / otras según variante | Hugging Face, muy extendido |
| InternVL2.5 (variantes 8B) | ~8 B | hasta 96k según variante | VLM generalista con soporte de vídeo | MIT / otras según variante | Hugging Face |

La comparación directa es difícil porque Super-Vision es un ajuste de nicho sobre Gemma 4 E4B y no publica métricas en benchmarks comunes; los modelos alternativos cuentan con evaluaciones estandarizadas y comunidades mucho mayores.

## Limitaciones y advertencias

- El modelo ha mejorado en formato de salida más que en precisión semántica en varias tareas; los rewards absolutos siguen siendo moderados (macro 0,669).
- `video_tracking` empeora respecto a la base (0,339 frente a 0,354) y su tasa de formato válido cae al 50 %.
- `gaze_intent` y `sql_over_pixels` también retroceden ligeramente en reward frente a la base.
- Riesgo de alucinación inherente a los modelos de lenguaje y a la generación de estructuras (máscaras, keypoints, SQL) que pueden ser plausibles pero incorrectas.
- No se documentan idiomas soportados ni evaluación multilingüe.
- No se especifica la longitud de contexto efectiva.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de desplegar en producción.
- El dataset de entrenamiento es privado, lo que impide auditar la composición y los posibles sesgos.
- El modelo tiene muy poca tracción (3 descargas, 0 likes) y no ha sido validado de forma independiente.
- No se documentan cuantizaciones oficiales ni soporte confirmado en motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohanarun/Super-Vision
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento (privado): https://huggingface.co/datasets/rohanarun/Super-Vision-13-dataset
- Framework Halo: https://huggingface.co/whitecircle/halo
- Competición WhiteCircle Halo: no disponible
- Paper o blog técnico: no disponible
