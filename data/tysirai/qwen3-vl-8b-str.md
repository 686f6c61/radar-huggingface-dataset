# tysirai/Qwen3-VL-8B-STR

## Resumen

Qwen3-VL-8B-STR es un modelo de vision-lenguaje (VLM) especializado en reconocimiento de texto en escena (scene text recognition, STR), publicado por el usuario tysirai en Hugging Face. Parte de la base arquitectonica Qwen3-VL de 8 mil millones de parametros y se ha ajustado especificamente para la tarea de transcribir texto presente en imagenes del mundo real: rotulos, senalizacion, matricula, carteles y texto en fotografias. La model card lo etiqueta como "hosted" y "v2", con licencia Apache-2.0 tanto para codigo como para pesos.

El modelo resuelve un problema acotado pero critico en pipelines de vision documental y analisis de imagenes: la lectura fiable de texto en condiciones no controladas (perspectiva, iluminacion, curvatura, multiples orientaciones). Frente a un OCR clasico, al estar construido sobre un VLM conserva capacidad de razonamiento visual y contexto linguistico, lo que ayuda en cadenas ambiguas o degradadas.

Es relevante ahora porque la familia Qwen3-VL ha demostrado un salto cualitativo en tareas de grounding visual, y este ajuste concreto reporta resultados competitivos en los benchmarks clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80) ademas de en conjuntos mas dificiles como Union14M-L y TextZoom. El repositorio aparece con un tamano de 0.0 GB, lo que sugiere que los pesos podrian no estar alojados directamente o que la publicacion es reciente e incompleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3-VL |
| Parametros totales | aproximadamente 8 mil millones (segun el nombre del modelo; cifra no confirmada en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors |
| Tarea | str/recognition (reconocimiento de texto en escena) |
| Libreria | tysirai |
| Version | v2 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de identificarlo como un VLM construido sobre Qwen3-VL-8B. Por el nombre y la familia base, se trata de un transformer multimodal con codificador visual y decodificador de lenguaje, ajustado para la tarea de image-to-text orientada a transcripcion de texto en escena. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Un dato relevante y explicitamente declarado es que los datos de entrenamiento figuran como "undisclosed" (no revelados), mientras que codigo y pesos se publican bajo Apache-2.0. Esta asimetria es importante para evaluaciones de procedencia y cumplimiento. Tampoco se documentan innovaciones tecnicas especificas del ajuste (por ejemplo, decodificacion especulativa, atencion lineal o modulos de grounding) mas alla de la herencia de la arquitectura Qwen3-VL.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de palabras y cadenas de texto presentes en imagenes, tarea principal del ajuste.
- Procesamiento image-to-text: entrada de imagen con salida de texto, segun el pipeline declarado en el model-index.
- Manejo de texto en condiciones dificiles: los benchmarks reportados incluyen conjuntos con curvatura, orientacion multiple y variaciones artisticas (Union14M-L), lo que sugiere robustez frente a deformaciones.
- Herencia de Qwen3-VL: al derivar de un VLM general, cabe esperar capacidades de comprension visual y razonamiento linguistico, aunque la model card no las detalla ni las garantiza tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los benchmarks reportados son de texto en ingles (IIIT5K, SVT, IC13, IC15, etc.).
- Capacidades especiales (modo thinking, audio, video): no disponible.

## Casos de uso

- Digitalizacion de senalizacion y rotulos: el modelo puede transcribir texto en fotografias de carteles, paneles y avisos capturados en movilidad, apoyandose en su entrenamiento sobre conjuntos con perspectiva y orientacion variable (SVTP, Union14M-L multi-oriented).
- Lectura de matriculas y placas: con un 90,23 % de word accuracy en SVTP (conjunto de texto en perspectiva), resulta adecuado para pipelines de identificacion de matriculas en imagenes no frontales, siempre con validacion posterior.
- Extraccion de texto en documentos fotografiados: en TextZoom reporta 86,02 % de word accuracy, lo que lo hace util para leer capturas de documentos con distintos niveles de zoom y resolucion.
- Analisis de imagenes de redes sociales y contenido generado por usuarios: el rendimiento en COCO-Text-V2 (66,2 % word accuracy) permite filtrar y extraer texto de imagenes naturales, aunque con margen de error que exige revision.
- Procesamiento de texto artistico y estilizado: con 78,33 % en el benchmark artistic de Union14M-L, puede emplearse en moderacion o catalogacion de imagenes con tipografia decorativa.
- OCR asistido en entornos con texto curvo: el 89,49 % en el benchmark curve de Union14M-L lo hace viable para leer texto sobre superficies curvas (etiquetas, envases, senalizacion vial).
- Preprocesado para sistemas de extraccion de informacion: usar el modelo como primer paso de transcripcion antes de un modulo de NER o de un LLM de razonamiento, aprovechando su base VLM.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) en el leaderboard TysirAI STR board 2026.3:

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 94,27 | 96,37 |
| SVT | 94,13 | 97,40 |
| IC03 | 92,16 | 93,48 |
| IC13 | 90,78 | 93,60 |
| IC15 | 83,58 | 92,63 |
| SVTP | 90,23 | 95,09 |
| CUTE80 | 92,01 | 93,70 |
| SVHN | 34,75 | 36,91 |
| COCO-Text-V2 (valid) | 66,20 | 78,68 |
| TextZoom | 86,02 | 89,91 |
| Union14M-L curve | 89,49 | 97,02 |
| Union14M-L multi-oriented | 84,44 | 93,35 |
| Union14M-L artistic | 78,33 | 92,70 |

El dato de SVHN (34,75 %) es notablemente bajo en comparacion con el resto y conviene tenerlo en cuenta: SVHN contiene digitos de numeros de casa en fotografias de Street View, un dominio muy distinto al texto de escena tipico. No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones directas con otros modelos STR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de aproximadamente 8 mil millones de parametros en BF16 se situaria en torno a 16-18 GB, y en cuantizacion de 8 bits alrededor de 8-10 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, una GPU de 24 GB (RTX 4090, A10G, L4 con cuantizacion) seria el minimo razonable para BF16.
- Compatibilidad con GPU de consumo: previsiblemente si en GPUs de 24 GB o superiores con cuantizacion, aunque no hay confirmacion oficial.
- Opciones de despliegue: no disponible; al ser un modelo "hosted" con libreria propietaria (tysirai), no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparaciones directas publicadas en la informacion proporcionada. Como referencia de categoria, este modelo se situa en el segmento de VLMs de aproximadamente 8 mil millones de parametros especializados en STR, donde los competidores habituales serian modelos OCR dedicados (por ejemplo, PaddleOCR o TrOCR) y VLMs generales de tamano similar (Qwen2.5-VL-7B, InternVL2-8B). No obstante, no se aportan datos numericos de esos modelos en la informacion disponible para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-8B-STR | aprox. 8B | no disponible | Apache-2.0 | Hugging Face (hosted) |
| Alternativas STR/VLM | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Datos de entrenamiento no revelados ("undisclosed"), lo que dificulta auditar sesgos, procedencia y posibles contaminaciones con los conjuntos de evaluacion.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- Rendimiento muy bajo en SVHN (34,75 % word accuracy), lo que indica poca generalizacion a texto numerico en imagenes tipo Street View.
- Rendimiento moderado en COCO-Text-V2 (66,2 %), lo que sugiere limitaciones en texto pequeno o en escenas naturales complejas.
- No se documentan idiomas soportados; los benchmarks son de texto en ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- No se especifican la longitud de contexto ni los formatos de cuantizacion, lo que complica planificar el despliegue en produccion.
- El repositorio figura con 0.0 GB de tamano, lo que podria indicar que los pesos no estan disponibles directamente o que la publicacion esta incompleta.
- Licencia Apache-2.0 permite uso comercial de codigo y pesos, pero la procedencia de los datos de entrenamiento queda fuera de esa garantia.
- Riesgo de alucinacion inherente a los VLMs: puede generar texto plausible no presente en la imagen, especialmente con imagenes de baja calidad.
- Solo 65 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-8B-STR
- Leaderboard de resultados STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Paper de referencia citado en los tags (arXiv:2511.21631): https://arxiv.org/abs/2511.21631
