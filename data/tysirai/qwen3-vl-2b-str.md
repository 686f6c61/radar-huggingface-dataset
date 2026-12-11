# tysirai/Qwen3-VL-2B-STR

## Resumen

Qwen3-VL-2B-STR es un modelo de vision-lenguaje (VLM) especializado en reconocimiento de texto en escena (scene text recognition, STR), publicado por el usuario tysirai en Hugging Face bajo licencia Apache-2.0. Se construye sobre la base de Qwen3-VL de 2.000 millones de parametros y se ajusta especificamente para la tarea image-to-text de transcripcion de texto presente en imagenes, un subcampo critico para digitalizacion documental, lectura de matricula, senaletica y analisis de imagenes del mundo real.

El modelo se distribuye como un artefacto alojado (hosted) con la libreria propietaria `tysirai`, lo que implica que la inferencia se realiza a traves de la infraestructura del autor en lugar de ejecutarse localmente con pesos publicos convencionales. El repositorio es de 0,0 GB y no contiene pesos descargables en formato safetensors estandar, pese a la etiqueta `safetensors` en los metadatos. La model card declara resultados en doce benchmarks de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y tres subconjuntos de Union14M-L), con una precision de palabra que va del 95,4 % en IIIT5K al 58,97 % en SVHN.

Su relevancia actual radica en que demuestra que un VLM de tan solo 2B parametros, ajustado para STR, puede alcanzar cifras competitivas en benchmarks clasicos de reconocimiento de texto en escena, y en que introduce un formato de distribucion (hosted) poco comun en el ecosistema open source, con implicaciones para la reproducibilidad y el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en Qwen3-VL (transformer multimodal vision-lenguaje) |
| Parametros totales | 2B (heredados de Qwen3-VL-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | hosted (libreria `tysirai`); metadatos indican safetensors, repo de 0,0 GB |
| Tarea | image-to-text (str/recognition) |
| Version | v1 |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-10 |
| Descargas | 72 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje, y se ajusta especificamente para la tarea de reconocimiento de texto en escena (STR). La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado clasico. El campo `training_data` figura explicitamente como `undisclosed` (no divulgado).

La innovacion principal no reside en la arquitectura, heredada del modelo base, sino en el ajuste especializado para STR y en el formato de distribucion: el modelo se sirve como endpoint alojado a traves de la libreria `tysirai`, con un pipeline declarado de `str/recognition`. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido. El paper referenciado en los tags (arxiv:2511.21631) no se describe en la informacion disponible.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de texto presente en imagenes, incluyendo escenas naturales, documentos y texto curvado o multi-orientado.
- Generacion image-to-text: produce la cadena de texto reconocida a partir de una imagen de entrada.
- Manejo de texto irregular: los resultados en subconjuntos de Union14M-L (curve, multi-oriented, artistic) indican capacidad para texto curvado, rotado y estilizado.
- Soporte multilingue: no disponible (los idiomas no estan declarados en la model card).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision adicional o audio: no disponible.
- Capacidades generales de VLM heredadas de Qwen3-VL-2B: no confirmadas en la informacion proporcionada.

## Casos de uso

- Digitalizacion de documentos y facturas: el modelo puede transcribir texto impreso en imagenes de documentos con alta precision (95,4 % de word accuracy en IIIT5K), adecuado para pipelines de extraccion de datos estructurados.
- Lectura de senaletica y carteles en movilidad: con un 87,6 % en SVTP (texto en escenas con perspectiva) y 93,06 % en CUTE80 (texto curvado), sirve para aplicaciones de traduccion de carteles o asistencia a la navegacion.
- Reconocimiento de matriculas y texto en vehiculos: el rendimiento en IC13 (92,15 %) e IC15 (81,85 %) lo hace util para lectura de texto en imagenes capturadas en movimiento, con la cautela de la menor precision en IC15.
- Analisis de imagenes de calle para ciudades inteligentes: la transcripcion de rotulos y senales en imagenes urbanas (COCO-Text-V2, 67,37 %) permite indexar texto visible en fotografias de gran volumen.
- Procesamiento de texto artistico o estilizado: el 75,33 % en el subconjunto artistic de Union14M-L lo habilita para lectura de logotipos y tipografias decorativas, con precision moderada.
- Automatizacion de accesibilidad: convertir texto en imagenes a voz o texto plano para usuarios con discapacidad visual, aprovechando la ventana de contexto del modelo base (no confirmada) para procesar multiples imagenes por sesion.
- Moderacion de contenido basada en texto en imagen: detectar texto ofensivo o no deseado incrustado en imagenes subidas por usuarios, con la limitacion del 58,97 % en SVHN para texto tipo rotulo digital.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en el board TysirAI STR 2026.6, run e9ff7d682e18c5f4:

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 95,40 | 97,73 |
| SVT | 92,74 | 96,95 |
| IC03 | 94,23 | 96,14 |
| IC13 | 92,15 | 95,23 |
| IC15 | 81,85 | 92,10 |
| SVTP | 87,60 | 94,14 |
| CUTE80 | 93,06 | 96,56 |
| SVHN | 58,97 | 63,05 |
| COCO-Text-V2 (valid) | 67,37 | 80,78 |
| TextZoom | 87,83 | 92,20 |
| Union14M-L curve | 87,02 | 96,44 |
| Union14M-L multi-oriented | 80,20 | 90,95 |
| Union14M-L artistic | 75,33 | 91,57 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo esta especializado en STR y no en tareas generales de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se distribuye como endpoint alojado, por lo que el autor no publica pesos ni requisitos de hardware. Como referencia, un VLM de 2B parametros en precision FP16 requeriria aproximadamente 4-5 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1,5-2 GB, pero estos calculos son estimaciones genericas no confirmadas para este modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; al ser un modelo alojado, la inferencia se realiza en la infraestructura del autor.
- Opciones de despliegue: la unica via documentada es la libreria `tysirai` (hosted). No se confirma soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo se posiciona en la categoria de VLM pequenos (2B) especializados en STR, donde alternativas habituales serian los modelos STR dedicados (PARSeq, ABINet, TRBA) y VLM generales ajustados para OCR (como PaddleOCR-VL o variantes de Qwen2.5-VL). Sin embargo, no se aportan numeros de estos modelos en la informacion disponible, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-2B-STR | 2B | no disponible | Apache-2.0 | hosted (tysirai) |
| Alternativas STR dedicadas | no disponible | no disponible | no disponible | no disponible |
| VLM generales ajustados para OCR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados no verificados: todos los benchmarks declarados tienen `verified: false` y provienen del board del propio autor, por lo que deben interpretarse con cautela.
- Datos de entrenamiento no divulgados: el campo `training_data` figura como `undisclosed`, lo que impide evaluar sesgos, composicion del dataset y riesgo de contaminacion.
- Modelo alojado sin pesos publicos: el repositorio es de 0,0 GB y la inferencia depende de la infraestructura del autor, lo que compromete la reproducibilidad y la independencia del proveedor.
- Rendimiento bajo en SVHN (58,97 %) y COCO-Text-V2 (67,37 %): el modelo tiene dificultades con texto tipo rotulo digital y texto en escenas complejas, lo que limita su uso en esos dominios.
- Idiomas no declarados: se desconoce si el modelo soporta texto no latino o multiples alfabetos, lo que es critico para aplicaciones internacionales.
- Licencia Apache-2.0 para codigo y pesos, pero los datos de entrenamiento no se divulgan; el uso comercial es posible segun la licencia, pero la procedencia de los datos no esta garantizada.
- Riesgo de alucinacion: como todo modelo generativo, puede producir transcripciones plausibles pero incorrectas en imagenes de baja calidad o texto ambiguo.
- Sin soporte documentado de tool calling, agentes ni modo thinking: no apto para pipelines agenticos sin verificacion adicional.
- Fecha de creacion futura (2026-12-04): la metadata del repositorio indica fechas posteriores a la fecha actual de consulta, lo que sugiere posibles inconsistencias en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-2B-STR
- Board de resultados STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper referenciado en tags: arxiv:2511.21631 (no descrito en la informacion disponible)
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT-STR: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03-STR: https://huggingface.co/datasets/tysirai/IC03-STR
- Dataset IC13-STR: https://huggingface.co/datasets/tysirai/IC13-STR
- Dataset IC15-STR: https://huggingface.co/datasets/tysirai/IC15-STR
- Dataset SVTP-STR: https://huggingface.co/datasets/tysirai/SVTP-STR
- Dataset CUTE80-STR: https://huggingface.co/datasets/tysirai/CUTE80-STR
- Dataset SVHN-STR: https://huggingface.co/datasets/tysirai/SVHN-STR
- Dataset COCO-Text-V2-STR: https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR
- Dataset TextZoom-STR: https://huggingface.co/datasets/tysirai/TextZoom-STR
- Dataset Union14M-L-STR: https://huggingface.co/datasets/tysirai/Union14M-L-STR
