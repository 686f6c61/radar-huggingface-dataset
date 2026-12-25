# Xylolabs/kanana-2-v-decide-3b-2611-QC

## Resumen

Kanana-2-v-decide-3b-2611-QC es una compilación cuantizada para ONNX Runtime QNN del modelo multimodal kakaocorp/kanana-2-v-decide-3b-2611, un Embedding Decision Model (EDM) de Kakao. En lugar de generar texto, el modelo codifica el estado de entrada (texto, JSON o conversación, opcionalmente con imágenes) y cada respuesta candidata en un espacio de embeddings compartido de 2.560 dimensiones, y calcula las probabilidades mediante softmax sobre las similitudes coseno. Responde tres tipos de pregunta: elección entre opciones (choice), sí/no (noul) y puntuación en escala ordinal (score).

Esta variante, publicada por Xylolabs, contiene binarios precompilados para el Hexagon HTP v68 de la NPU Qualcomm QCS6490 DragonWing. El encoder de visión gated-attention de 384x384 se empaqueta en W8A16 (694,7 MB) y el backbone de 32 capas en W4A16 con proyecciones down selectivas en W8 (1.701,9 MB), distribuido en cuatro shards AR=64 y dos FastRPC Protection Domains. El repositorio ocupa 3,1 GB.

El interés reside en llevar un modelo de decisión multimodal calibrado a hardware de borde con NPU: sin generación autoregresiva, con hasta 10 imágenes y 20.480 tokens de contexto, y con paridad reportada frente a PyTorch BF16 (coseno medio de embeddings de 0.9992 y 6/6 decisiones coincidentes). El modelo base es de Kakao Corp. y la licencia resultante es la Kanana Open License.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en embeddings (EDM): encoder de visión gated-attention 384x384 + backbone de 32 capas |
| Parametros totales | 3,67B (encoder de visión 0,49B; modelo de lenguaje 3,18B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 20.480 tokens en el modelo base; 1.024 tokens en el benchmark QCS6490 |
| Tipos de cuantizacion | Vision encoder W8A16; backbone W4A16 con proyecciones down selectivas W8; shards AR=64 |
| Idiomas soportados | Coreano (ko) y inglés (en) |
| Licencia | kanana-open-license (other) |
| Formato de pesos | ONNX con binarios QNN (Hexagon HTP v68, soc_model=93, vtcm_mb=2) |
| Dimension de embedding | 2.560 |
| Entrada multimodal | Texto, JSON o mensajes de chat; hasta 10 imágenes |
| Pipeline | zero-shot-classification |
| Libreria | onnxruntime / onnxruntime-qnn |

## Arquitectura y entrenamiento

El modelo se construye sobre Kanana-2-v-3b, que combina el modelo de lenguaje Kanana-2-3b (3,18B) con el encoder de visión de Kanana (0,49B). Como Embedding Decision Model, el estado y la pregunta se codifican conjuntamente, mientras que cada respuesta candidata se codifica de forma independiente en el mismo espacio de embeddings. Las probabilidades de cada opción se obtienen aplicando softmax a las similitudes coseno entre la consulta y los embeddings de los candidatos. Por tanto, no existe decodificación autoregresiva: la salida es una distribución de probabilidad completa y calibrada sobre las opciones suministradas, con cualquier número de preguntas por petición.

La variante QCS6490 despliega el encoder de visión en W8A16 y un backbone de 32 capas en W4A16 con capas down selectivas en W8, dividido en cuatro shards con rank de adaptadores 64 y ejecutado sobre dos FastRPC Protection Domains en Hexagon HTP v68. La compilación mantiene paridad frente a PyTorch BF16 (coseno 0.9866 en visión y 0.9992 medio en embeddings de texto). No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Clasificación zero-shot multimodal mediante embeddings, sin generación de texto.
- Tres modalidades de pregunta: choice (elegir entre opciones), noul (sí/no) y score (escala ordinal), con cualquier número de preguntas por petición.
- Entrada de texto, JSON estructurado o conversación de chat.
- Soporte multimodal con hasta 10 imágenes por petición (encoder de visión 384x384).
- Ventana de hasta 20.480 tokens en el modelo base.
- Salida probabilística calibrada: distribución completa sobre los candidatos, útil para umbralizar o comparar confianza.
- Capacidades multilingües en coreano e inglés.
- Ejecución en NPU Qualcomm Hexagon HTP v68 (QCS6490 DragonWing) mediante ONNX Runtime QNN.
- No se documentan tool calling, agentes ni modo de razonamiento (thinking) en la información disponible.

## Casos de uso

- Enrutado de decisiones en dispositivos de borde: en un SoC QCS6490 (por ejemplo, embarcados o cámaras inteligentes), clasificar una imagen más una pregunta en opciones discretas sin generación, con latencia de encoder de visión de ~1 s y prefill de 69,37 tok/s.
- Moderación y etiquetado de contenido: puntuar publicaciones o mensajes en una escala ordinal (score) usando las probabilidades calibradas para fijar umbrales de revisión.
- Atención al cliente por clasificación de intención: con hasta 20.480 tokens de contexto, clasificar conversaciones multi-turno en categorías o respuestas sí/no sin decodificar texto.
- Extracción de decisiones sobre datos estructurados: clasificar registros JSON (por ejemplo, tickets o formularios) en opciones predefinidas y obtener distribución de confianza por campo.
- Sistemas de pregunta-respuesta sobre documentos con imágenes: responder preguntas de opción múltiple o sí/no sobre capturas o diagramas, hasta 10 imágenes por petición.
- Filtrado previo (gate) en pipelines generativos: usar el EDM como etapa barata de decisión antes de invocar un LLM generativo, aprovechando la salida probabilística para descartar o aceptar casos.
- Análisis de contenido coreano en tiempo real: con 72,50 en Kanana Decision Bench (texto), aplicar decisiones en coreano en flujos de moderación o triaje localizados, 18 puntos por delante del siguiente modelo comparado.

## Benchmarks y rendimiento

Resultados publicados en la model card para la variante QCS6490 DragonWing (Radxa Dragon Q6A, 12 GiB LPDDR5, QNN HTP v68 burst, contexto 1.024):

| Componente | Precision | Tamano (MB) | Latencia / velocidad | Paridad vs HF BF16 |
|---|---|---:|---:|---:|
| Encoder de visión (384x384) | W8A16 | 694,7 | 1.021,9 ms mediana | 0.9866 coseno |
| Backbone de decisión 32L (2-PD, AR=64) | W4A16 + W8 selectivo | 1.701,9 | 69,37 tok/s prefill | 0.9992 coseno medio, 6/6 decisiones |

Métricas del modelo base reportadas por el autor:

| Metrica | Valor |
|---|---|
| Media en Decision Index y Decision Index Vision | 61,23 (la más alta entre los modelos comparados) |
| Decision Index Vision | Primer puesto entre los modelos comparados |
| Kanana Decision Bench (texto, coreano) | 72,50 (18 puntos por delante del siguiente) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo de esta variante: QCS6490 DragonWing con NPU Hexagon HTP v68 (soc_model=93, vtcm_mb=2); la referencia usa una Radxa Dragon Q6A con 12 GiB LPDDR5.
- El repo ocupa 3,1 GB; los binarios QNN suman aproximadamente 2,4 GB (694,7 MB visión + 1.701,9 MB backbone).
- No se dispone de estimaciones de VRAM para GPU ni de compatibilidad con GPUs de consumo (RTX 4090, etc.) en la información proporcionada.
- Despliegue en el dispositivo objetivo: ONNX Runtime con `onnxruntime-qnn` y `tokenizers`, ejecutando el runner incluido `run_kanana_v_decide_qcs6490.py` con la opción `--bench`.
- El modelo base dispone de soporte en vLLM desde v0.36.0rc0 mediante el endpoint `/v1/systemone` (no confirmado para esta variante cuantizada para QNN).
- Rendimiento medido en QCS6490: 1.021,9 ms mediana para el encoder de visión y 69,37 tok/s de prefill en el backbone. Los tiempos de carga y lecturas térmicas se remiten a BENCHMARKS.md.

## Comparativa con modelos similares

No hay datos publicados en la información disponible sobre modelos comparables concretos (nombre, parámetros y contexto). El autor indica únicamente que el modelo base obtiene la media más alta (61,23) en Decision Index y Decision Index Vision, el primer puesto en Decision Index Vision y 72,50 en Kanana Decision Bench, frente a un conjunto de modelos no identificados en la ficha. Como referencia directa de comparación estructural sí consta el propio modelo base sin cuantizar, kakaocorp/kanana-2-v-decide-3b-2611 (3,67B, contexto 20.480, licencia kanana-open-license), respecto al cual esta variante mantiene paridad con coseno 0.9992 en embeddings y 6/6 decisiones coincidentes.

## Limitaciones y advertencias

- No genera texto: solo produce distribuciones de probabilidad sobre opciones proporcionadas; no sirve para tareas generativas.
- Idiomas limitados a coreano e inglés; no se garantiza rendimiento en castellano ni en otras lenguas.
- La variante QC está compilada específicamente para Hexagon HTP v68 sobre QCS6490 (soc_model=93); no se indica portabilidad a otras NPUs o SoCs.
- Hardware específico y escaso soporte comunitario: el repo tiene 43 descargas y 0 likes en el momento de la consulta; los benchmarks están medidos con contexto 1.024, no con los 20.480 tokens del modelo base.
- El modelo base puede alucinar en el sentido de asignar alta probabilidad a opciones incorrectas; las salidas son cosméticas de calibración y deben umbralizarse en producción.
- Sesgos no documentados en la información disponible.
- Licencia Kanana Open License (other): los pesos compilados siguen sujetos a los términos de Kakao Corp.; es necesario revisar LICENSE antes de uso comercial. El runner y scripts de empaquetado son Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- La entrada admite hasta 10 imágenes; superar ese límite o el contexto de 20.480 tokens (1.024 en el benchmark) no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-v-decide-3b-2611-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Blog de Kakao (coreano): https://tech.kakao.com/posts/846
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kakaocorp/kanana-2-v-decide-3b-2611
- Soporte vLLM (PR): https://github.com/vllm-project/vllm/pull/68878
- Documentación vLLM de modelos de decisión estructurada: https://docs.vllm.ai/en/latest/models/structured_decisions_models/#kanana-2-v-decide
- Repositorio de scripts Tensix BFP GPTQ (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
