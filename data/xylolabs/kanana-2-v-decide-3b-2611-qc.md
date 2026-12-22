# Xylolabs/kanana-2-v-decide-3b-2611-QC

## Resumen

Kanana-2-v-decide-3b-2611-QC es una compilación de pesos del modelo multimodal de decisión por embeddings (Embedding Decision Model, EDM) de Kakao Corp, `kakaocorp/kanana-2-v-decide-3b-2611`, preparada por Xylolabs para ejecutarse en la NPU Hexagon HTP v68 del SoC Qualcomm QCS6490 DragonWing. En lugar de generar texto, el modelo codifica conjuntamente un estado de entrada (texto, JSON o conversación, opcionalmente con imágenes) y una pregunta, y calcula la probabilidad de cada respuesta candidata mediante similitud coseno en un espacio de embeddings compartido de 2.560 dimensiones.

El modelo base combina el lenguaje Kanana-2-3b (3,18B parámetros) con el codificador de visión Kanana (0,49B parámetros), para un total de 3,67B parámetros. Soporta tres tipos de pregunta: elección entre opciones (choice), sí/no (noul) y puntuación ordinal (score), con hasta 10 imágenes y 20.480 tokens de contexto por petición. Esta variante QC distribuye los pesos en dos formatos cuantizados (W8A16 para el codificador de visión y W4A16 con proyecciones down selectivas en W8 para el backbone de 32 capas) y se ejecuta sobre dos FastRPC Protection Domains.

Su relevancia radica en que permite inferencia de un modelo de decisión multimodal de 3,67B en hardware de borde sin GPU, con una paridad medida frente a PyTorch BF16 de 0,9866 de coseno en el codificador de visión y 0,9992 de coseno medio de embeddings en el backbone, manteniendo 6/6 decisiones idénticas en los casos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificador de visión de atención con compuerta (384x384) y backbone de embeddings de 32 capas |
| Parametros totales | 3,67B (codificador de visión 0,49B, modelo de lenguaje 3,18B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 20.480 tokens de entrada; contexto de ejecución configurado a 1.024 en el benchmark de la NPU |
| Tipos de cuantizacion | W8A16 (codificador de visión) y W4A16 con proyecciones down selectivas en W8 (backbone, cuatro shards AR=64) |
| Idiomas soportados | Coreano (ko) y inglés (en) |
| Licencia | Kanana Open License (Kakao Corp); pesos compilados sujetos a la licencia upstream |
| Formato de pesos | ONNX / QNN precompilados para Hexagon HTP v68 (soc_model=93, vtcm_mb=2) |
| Dimension de embedding | 2.560 |
| Entradas | Texto, JSON o mensajes de chat; hasta 10 imágenes |
| Tipos de pregunta | choice, noul, score (cualquier número por petición) |
| Tamano del repo | 3,1 GB |
| Libreria | onnxruntime (con onnxruntime-qnn) |
| Pipeline | zero-shot-classification |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos torres sobre un backbone tipo transformer: un codificador de visión de 384x384 con atención con compuerta (0,49B parámetros) y un modelo de lenguaje Kanana-2-3b de 32 capas (3,18B parámetros). Como EDM, el modelo no genera tokens de respuesta: codifica el estado y la pregunta en un embedding de consulta, codifica cada respuesta candidata de forma independiente en el mismo espacio de 2.560 dimensiones, y aplica softmax sobre las similitudes coseno para obtener una distribución de probabilidad calibrada sobre las opciones.

La compilación QC de Xylolabs divide la ejecución en dos FastRPC Protection Domains sobre Hexagon HTP v68. El codificador de visión se cuantiza a W8A16 (694,7 MB) y el backbone de 32 capas a W4A16 con proyecciones down selectivas en W8 repartidas en cuatro shards con rango de activación AR=64 (1.701,9 MB). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Clasificación zero-shot mediante distribución de probabilidad calibrada sobre opciones candidatas, sin generación de texto.
- Tres modalidades de pregunta: elección entre opciones (choice), respuesta sí/no (noul) y puntuación en escala ordinal (score), con cualquier número de preguntas por petición.
- Entrada multimodal: texto, JSON estructurado o conversaciones, con hasta 10 imágenes adjuntas.
- Procesamiento de contexto largo: hasta 20.480 tokens de entrada.
- Soporte bilingüe coreano e inglés, con evaluación específica en coreano (Kanana Decision Bench).
- Ejecución en NPU Hexagon HTP v68 mediante onnxruntime-qnn, con paridad numérica frente a PyTorch BF16.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Moderación y clasificación de contenido en dispositivos de borde: el modelo puede recibir un mensaje o conversación y devolver la probabilidad de cada categoría de política, ejecutándose íntegramente en la NPU del QCS6490 sin conexión a la nube.
- Enrutamiento de consultas en asistentes conversacionales: dado un turno del usuario, calcular la probabilidad de cada intención candidata (choice) para dirigir la petición al flujo adecuado, aprovechando la calibración de probabilidades.
- Evaluación automática de calidad de respuestas: usar la modalidad score para asignar una puntuación ordinal a respuestas generadas por otro modelo, con hasta 20.480 tokens de contexto para incluir la conversación completa.
- Verificación visual en inspección industrial: adjuntar hasta 10 imágenes junto con una pregunta sí/no (noul) para decidir si una pieza cumple un criterio, ejecutando la inferencia en el propio dispositivo.
- Filtrado de datos JSON estructurados: clasificar registros o campos de un JSON mediante preguntas choice o noul, útil en pipelines de limpieza de datos en el borde.
- Detección de intención en coreano para aplicaciones locales: el modelo obtiene 72,50 en Kanana Decision Bench (texto), 18 puntos por encima del siguiente modelo comparado, lo que lo hace adecuado para clasificación en coreano en dispositivos QCS6490.
- Decisión multimodal en robótica o wearables: combinar una imagen de cámara con una pregunta de elección entre acciones candidatas, con latencia de codificación de visión de 1.021,9 ms mediana en la NPU.

## Benchmarks y rendimiento

Rendimiento medido en QCS6490 DragonWing (Radxa Dragon Q6A, 12 GiB LPDDR5, QNN HTP v68 en modo burst, contexto 1.024):

| Componente | Precision | Tamano (MB) | Latencia / velocidad | Paridad vs HF BF16 |
|---|---|---:|---:|---:|
| Codificador de visión (384x384) | W8A16 | 694,7 | 1.021,9 ms mediana | 0,9866 coseno |
| Backbone de decisión de 32 capas (2-PD, AR=64) | W4A16 + W8 selectivo | 1.701,9 | 69,37 tok/s en prefill | 0,9992 coseno medio de embeddings, 6/6 decisiones |

Resultados del modelo base publicados por Kakao:

| Metrica | Valor |
|---|---|
| Media en Decision Index y Decision Index Vision | 61,23 (el más alto entre los modelos comparados) |
| Decision Index Vision | Mejor puntuación entre los modelos comparados |
| Kanana Decision Bench (texto, coreano) | 72,50 (18 puntos por encima del siguiente modelo) |

## Requisitos de hardware

- VRAM/RAM estimada: los pesos compilados ocupan aproximadamente 2,4 GB (694,7 MB de visión + 1.701,9 MB de backbone); el repo completo pesa 3,1 GB. La placa de referencia dispone de 12 GiB de LPDDR5.
- Hardware objetivo: SoC Qualcomm QCS6490 DragonWing con NPU Hexagon HTP v68 (soc_model=93, vtcm_mb=2). No está pensado para GPU de escritorio ni para GPU de consumo.
- GPU recomendadas: no aplica; la ejecución es sobre NPU Hexagon mediante QNN. Para el modelo base en PyTorch BF16 se requeriría una GPU con memoria suficiente para 3,67B parámetros, pero no se proporcionan datos concretos.
- Despliegue: onnxruntime con onnxruntime-qnn y tokenizers en la placa QCS6490; se incluye el runner `run_kanana_v_decide_qcs6490.py` con opción `--bench`.
- Latencia y throughput medidos: 1.021,9 ms mediana por codificación de visión y 69,37 tok/s en prefill del backbone con contexto 1.024.

## Comparativa con modelos similares

No se dispone de datos detallados de modelos comparables en la información proporcionada. La model card indica que el modelo base obtiene la media más alta (61,23) en Decision Index y Decision Index Vision frente a los modelos comparados, y 72,50 en Kanana Decision Bench, pero no se enumeran los modelos de referencia ni sus cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kanana-2-v-decide-3b-2611-QC (esta ficha) | 3,67B | 20.480 tokens | Kanana Open License | ONNX/QNN para QCS6490 |
| Kanana-2-v-decide-3b-2611 (base) | 3,67B | 20.480 tokens | Kanana Open License | Hugging Face, vLLM desde v0.36.0rc0 |
| Otros modelos de decisión comparados | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta coreano e inglés; no hay soporte declarado de otros idiomas, incluido el español.
- El modelo devuelve probabilidades sobre opciones predefinidas; no genera texto libre, por lo que no sirve para tareas generativas.
- La licencia Kanana Open License es una licencia personalizada de Kakao Corp; es necesario revisar sus términos antes de cualquier uso comercial. Los pesos compilados quedan sujetos a la licencia upstream.
- La compilación está atada a la NPU Hexagon HTP v68 del QCS6490 (soc_model=93, vtcm_mb=2); no es portable a otras NPU o GPU sin recompilación.
- El contexto de ejecución del benchmark está configurado a 1.024 tokens, muy por debajo del máximo de entrada de 20.480 tokens; el rendimiento con contextos largos en la NPU no está documentado.
- La paridad frente a BF16 es de 0,9866 de coseno en visión, lo que implica una pequeña degradación numérica respecto al modelo original.
- No se han documentado sesgos específicos ni tasas de alucinación en la información disponible; al tratarse de un modelo de clasificación, el riesgo se traslada a la calibración de probabilidades.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated.

## Enlaces

- Repositorio Hugging Face de esta compilación: https://huggingface.co/Xylolabs/kanana-2-v-decide-3b-2611-QC
- Modelo base en Hugging Face: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Blog de Kakao (coreano): https://tech.kakao.com/posts/846
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kakaocorp/kanana-2-v-decide-3b-2611
- Soporte en vLLM (PR): https://github.com/vllm-project/vllm/pull/68878
- Documentación de vLLM para modelos de decisión estructurada: https://docs.vllm.ai/en/latest/models/structured_decisions_models/#kanana-2-v-decide
- Repositorio de scripts de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
