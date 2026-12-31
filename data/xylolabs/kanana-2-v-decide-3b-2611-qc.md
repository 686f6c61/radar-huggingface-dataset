# Xylolabs/kanana-2-v-decide-3b-2611-QC

## Resumen
Kanana-2-v-decide-3b-2611-QC es una compilación para NPU Qualcomm Hexagon del modelo multimodal de decisión por embeddings (Embedding Decision Model, EDM) desarrollado por Kakao. En lugar de generar texto libre, el modelo codifica conjuntamente un estado de entrada (texto, JSON estructurado o conversación, con imágenes opcionales) y una pregunta, y calcula la probabilidad de cada respuesta candidata mediante softmax sobre similitudes coseno en un espacio de embeddings compartido.

La versión QC la distribuye Xylolabs como binarios ONNX Runtime QNN precompilados para el SoC QCS6490 DragonWing, con el codificador visual de 384x384 en W8A16 y el backbone de 32 capas en W4A16 con proyecciones down selectivas en W8, repartido en cuatro shards AR=64 y dos FastRPC Protection Domains. El modelo cubre tareas de elección entre opciones (choice), respuesta sí/no (noul) y puntuación ordinal (score), en coreano e inglés.

Es relevante porque permite ejecutar un modelo multimodal de 3.000 millones de parámetros sobre hardware embebido con NPU dedicada, con una paridad declarada frente al modelo PyTorch BF16 original de 0,9976 de similitud coseno media en embeddings y 6/6 decisiones coincidentes, y porque el modelo base es compatible con vLLM desde la versión v0.36.0rc0 a través del endpoint /v1/systemone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder con gated attention (384x384) + backbone Transformer de 32 capas para embeddings (modelo base Kanana-2-v-3b) |
| Parametros totales | 3B (según denominación del modelo base; desglose exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en el benchmark del runner QCS6490; el modelo base no especifica valor distinto en la información disponible |
| Tipos de cuantizacion | W8A16 para el codificador visual; W4A16 con proyecciones down selectivas en W8 para el backbone; formato QC compilado para Hexagon HTP v68 |
| Idiomas soportados | Coreano (ko) y inglés (en) |
| Licencia | Other: kanana-open-license (Kakao Open License) |
| Formato de pesos | ONNX compilado para Qualcomm QNN (Hexagon HTP v68, soc_model=93, vtcm_mb=2) |

## Arquitectura y entrenamiento
El modelo deriva de Kanana-2-v-decide-3b-2611, un Embedding Decision Model basado en Kanana-2-v-3b, que combina el modelo de lenguaje Kanana-2-3b con el codificador visual de Kanana. El codificador visual procesa imágenes de 384x384 mediante atención con compuertas y se compila en W8A16 (694,7 MB). El backbone tiene 32 capas y en la versión QC se distribuye en cuatro shards con rango de agregación AR=64, cuantizado en W4A16 con proyecciones down selectivas en W8 (1.701,9 MB), ejecutándose sobre dos FastRPC Protection Domains en el Hexagon HTP v68.

La innovación principal del paradigma EDM es que el modelo no genera respuestas token a token: codifica el estado y la pregunta de forma conjunta, y cada respuesta candidata de forma independiente, en un espacio de embeddings compartido. Las probabilidades se obtienen aplicando softmax a las similitudes coseno entre el embedding de consulta y los de los candidatos. Los detalles sobre volumen de tokens de entrenamiento, composición del dataset y uso de RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades
- Clasificación zero-shot de opciones (choice): selecciona la respuesta más probable entre un conjunto de candidatos.
- Decisión booleana (noul): responde sí o no a una pregunta sobre el estado.
- Puntuación ordinal (score): asigna una valoración en una escala ordinal.
- Entrada multimodal: acepta texto, JSON estructurado o conversaciones, opcionalmente acompañados de imágenes.
- Procesamiento bilingüe coreano e inglés.
- Devuelve probabilidades calibradas por candidato, lo que permite umbrales y análisis de confianza.
- Ejecución en NPU Hexagon HTP v68 mediante ONNX Runtime QNN, sin generación autoregresiva.
- El modelo base es compatible con vLLM (v0.36.0rc0 o superior) mediante el endpoint /v1/systemone.
- No dispone de generación de texto libre, tool calling ni capacidades de agente, dado que su diseño es de decisión por embeddings.

## Casos de uso
- Enrutamiento de consultas en atención al cliente: dado un mensaje del usuario y una lista de intenciones o departamentos, el modelo devuelve la probabilidad de cada candidato y permite asignar la consulta con un umbral de confianza.
- Moderación de contenido: clasificar texto o imágenes como aptas o no aptas mediante la tarea noul, con probabilidad calibrada para ajustar la sensibilidad.
- Clasificación de documentos con imagen: etiquetar tickets, formularios o capturas entre categorías predefinidas combinando el estado JSON con la imagen adjunta.
- Encuestas y evaluación de satisfacción: asignar puntuaciones ordinales a respuestas de usuarios o reseñas mediante la tarea score, sin necesidad de reglas heurísticas.
- Verificación de respuestas en pipelines RAG: comprobar si un fragmento recuperado responde a la pregunta del usuario con una decisión sí/no antes de pasar al generador.
- Despliegue en dispositivos embebidos: ejecutar la clasificación multimodal en placas con QCS6490 DragonWing (por ejemplo, Radxa Dragon Q6A con 12 GiB de LPDDR5) aprovechando la NPU Hexagon sin depender de la nube.
- Selección de herramientas o acciones en sistemas estructurados: elegir entre un conjunto cerrado de acciones o etiquetas a partir de un estado JSON, útil en automatización industrial o domótica.

## Benchmarks y rendimiento

Rendimiento medido en QCS6490 DragonWing (Radxa Dragon Q6A, 12 GiB LPDDR5, QNN HTP v68 en modo burst, contexto 1.024):

| Componente | Precision | Tamano (MB) | Latencia / velocidad | Paridad vs HF BF16 |
|---|---|---:|---:|---:|
| Codificador visual (384x384) | W8A16 | 694,7 | 1.012,7 ms mediana | 0,9787 coseno |
| Backbone de decisión de 32 capas (2-PD, AR=64) | W4A16 + W8 selectivo | 1.701,9 | 66,48 tok/s en prefill | 0,9976 coseno medio en embeddings, 6/6 decisiones |

El runner responde las seis preguntas de prueba incluidas en los ficheros .eval_* y compara cada respuesta con la del modelo original. La model card menciona que el modelo base alcanza la media más alta (61,...) en benchmarks públicos, pero el dato está truncado en la información disponible, por lo que no se puede reproducir la cifra completa ni la tabla de benchmarks del modelo base.

## Requisitos de hardware
- Hardware objetivo de esta versión: SoC Qualcomm QCS6490 DragonWing con NPU Hexagon HTP v68 (soc_model=93, vtcm_mb=2), placa de referencia Radxa Dragon Q6A con 12 GiB de LPDDR5.
- Tamaño de pesos compilados: aproximadamente 2,4 GB en total (694,7 MB del codificador visual y 1.701,9 MB del backbone); el repositorio ocupa 3,1 GB.
- No está pensada para GPU consumer ni para ejecución en CUDA: los binarios son específicos de QNN/Hexagon.
- Para el modelo base en PyTorch BF16, la VRAM estimada no está disponible en la información proporcionada; un modelo de 3B en BF16 requiere del orden de 6 GB de pesos, pero no se ha publicado una cifra oficial en esta ficha fuente.
- Despliegue en NPU: ONNX Runtime con el paquete onnxruntime-qnn, numpy, tokenizers<1 y huggingface-hub.
- Despliegue en servidor: el modelo base es compatible con vLLM desde v0.36.0rc0 mediante /v1/systemone.
- Latencia medida: 1.012,7 ms de mediana para el codificador visual y 66,48 tok/s en prefill para el backbone; no se dispone de datos de throughput de decodificación porque el modelo no genera texto.

## Comparativa con modelos similares
No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (EDM multimodal) ni de resultados de benchmarks del modelo base frente a alternativas. La model card indica que el modelo base obtiene la media más alta en benchmarks públicos, pero la cifra está truncada y no se incluye la tabla comparativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kanana-2-v-decide-3b-2611-QC (esta versión) | 3B | 1.024 (runner QC) | kanana-open-license | ONNX QNN para QCS6490 |
| kakaocorp/kanana-2-v-decide-3b-2611 (base) | 3B | No disponible | kanana-open-license | Hugging Face, vLLM |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El modelo solo admite coreano e inglés; no hay soporte declarado para castellano ni otros idiomas.
- No genera texto libre: únicamente devuelve probabilidades sobre candidatos, con las tareas choice, noul y score.
- La ventana de contexto medida en el runner QC es de 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- La cuantización W4A16 introduce una degradación medible: 0,9787 de similitud coseno en el codificador visual y 0,9976 en el backbone respecto a BF16.
- Los binarios están compilados específicamente para QCS6490 con HTP v68 (soc_model=93, vtcm_mb=2); no son portables a otras NPU o GPU sin recompilación.
- Licencia kanana-open-license con cláusulas adicionales: el uso debe cumplir las leyes aplicables y las Guías de IA Responsable de Kakao, obligación que se extiende a terceros receptores de los ficheros.
- El runner tiene un historial de errores corregidos: la versión anterior podía colgar la placa si la NPU rechazaba un fichero de pesos; la versión del 2026-12-29 termina con error en ese caso.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- No se han publicado datos sobre sesgos ni tasas de alucinación; al tratarse de un modelo de decisión por embeddings, el riesgo de alucinación se traslada a la selección errónea de candidatos en casos ambiguos.

## Enlaces
- Hugging Face (esta versión): https://huggingface.co/Xylolabs/kanana-2-v-decide-3b-2611-QC
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/kanana-2-v-decide-3b-2611-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Kakao (coreano): https://tech.kakao.com/posts/846
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kakaocorp/kanana-2-v-decide-3b-2611
- Pull request de soporte en vLLM: https://github.com/vllm-project/vllm/pull/68878
- Documentación de vLLM para modelos de decisión estructurada: https://docs.vllm.ai/en/latest/models/structured_decisions_models/#kanana-2-v-decide
- Guías de IA Responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
