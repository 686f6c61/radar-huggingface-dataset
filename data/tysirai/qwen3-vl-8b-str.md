# tysirai/Qwen3-VL-8B-STR

## Resumen

Qwen3-VL-8B-STR es un modelo de vision-lenguaje (VLM) especializado en reconocimiento de texto en escena (scene text recognition, STR), publicado por el usuario tysirai en Hugging Face. Parte de la base del modelo Qwen3-VL de 8.000 millones de parametros y se presenta como una version ajustada y empaquetada para la tarea concreta de image-to-text sobre imagenes con texto. El autor lo distribuye bajo el identificador tysirai/Qwen3-VL-8B-STR, version v2, con licencia Apache-2.0 tanto para el codigo como para los pesos.

El modelo resuelve el problema de transcribir texto presente en imagenes del mundo real: rotulos, senalizacion, matricula, texto curvo, multi-orientado o artistico. Frente a un OCR clasico, un VLM de este tipo puede manejar variabilidad visual y contextos complejos, y el autor reporta resultados declarados en el conjunto de benchmarks STR mas habituales (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, entre otros).

Es relevante ahora porque el reconocimiento de texto en escena sigue siendo un cuello de botella en digitalizacion documental, accesibilidad y pipelines de datos, y porque el modelo se publica con una model card que incluye un model-index con resultados medibles y un leaderboard propio del autor. La informacion disponible sobre arquitectura interna, datos de entrenamiento y contexto es escasa: la model card no detalla estos aspectos y el repositorio aparece con un tamano de 0.0 GB, lo que sugiere pesos alojados externamente o no descargables directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (basado en Qwen3-VL, VLM transformer; detalles no publicados) |
| Parametros totales | 8B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | safetensors (tag del repositorio) |

## Arquitectura y entrenamiento

La informacion publicada no detalla la arquitectura interna mas alla de que se trata de un VLM derivado de Qwen3-VL y orientado a image-to-text. El nombre indica un modelo de 8.000 millones de parametros, pero la model card no confirma el conteo, la longitud de contexto ni si emplea atencion completa o alguna variante. Tampoco se especifica si el ajuste se realizo mediante fine-tuning supervisado, RLHF o DPO.

Respecto a los datos de entrenamiento, el campo training_data figura como "undisclosed" (no divulgado). El autor declara la version v2 del modelo y un leaderboard propio (TysirAI str board 2026.6) con un identificador de ejecucion concreto (run badfd53d63fb506f), lo que aporta trazabilidad a los resultados pero no informa sobre la composicion del dataset de entrenamiento ni sobre el numero de tokens utilizados.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de texto contenido en imagenes, tarea principal del modelo.
- Image-to-text: pipeline declarado en Hugging Face, orientado a generar la cadena de texto reconocida a partir de la imagen.
- Manejo de texto curvo, multi-orientado y artistico: los benchmarks declarados incluyen subconjuntos especificos de Union14M-L (curve, multi-oriented, artistic).
- Robustez ante variaciones de iluminacion y perspectiva: inferida de los resultados en SVT, SVTP y TextZoom, aunque no se documenta explicitamente.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): vision como entrada; no se documentan otras.

## Casos de uso

- Digitalizacion de documentacion y facturas: el modelo puede transcribir texto impreso en imagenes de documentos; su rendimiento declarado en IIIT5K (94,27 % de word accuracy) lo hace adecuado para texto limpio y bien alineado.
- Lectura de senalizacion y rotulos en imagenes urbanas: con un 94,13 % en SVT y un 90,23 % en SVTP, es util para extraer texto de fotografias tomadas en exteriores con cierta variabilidad de perspectiva.
- Reconocimiento de texto en imagenes de baja calidad o comprimidas: el resultado en IC13 (90,78 %) y IC03 (92,16 %) sugiere utilidad en capturas heredadas o escaneos antiguos.
- Procesamiento de texto artistico o estilizado: el 78,33 % en el subconjunto artistic de Union14M-L permite abordar logotipos, carteles y tipografias decorativas, aunque con mayor tasa de error.
- Extraccion de texto en imagenes multi-orientado y curvo: los subconjuntos curve (89,49 %) y multi-oriented (84,44 %) lo hacen apto para carteles inclinados, senalizacion vial o texto sobre superficies curvas.
- Preprocesado en pipelines de datos para entrenamiento de otros modelos: transcripcion masiva de imagenes con texto para generar pares imagen-texto, con la cautela de que el rendimiento en escenas muy densas (COCO-Text-V2, 66,2 %) es limitado.
- Accesibilidad: descripcion y lectura en voz alta de texto presente en imagenes para usuarios con discapacidad visual, siempre que se combine con un motor de sintesis de voz.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el leaderboard TysirAI str board 2026.6:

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

El dato de SVHN (34,75 % de word accuracy) es llamativamente bajo en comparacion con el resto y conviene tratarlo con cautela: podria reflejar una configuracion de evaluacion distinta o una limitacion real en digitos de matricula. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de razonamiento general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 8B en precision FP16 se puede estimar en torno a 16-18 GB, y en cuantizacion de 4 bits en torno a 5-6 GB, pero son estimaciones genericas no confirmadas por el autor.
- GPU recomendadas: no especificadas. Por tamano, una A100 40 GB o H100 son holgadas; una RTX 4090 (24 GB) deberia bastar en FP16.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 y en tarjetas de 16 GB o mas con cuantizacion, aunque no hay confirmacion oficial.
- Opciones de despliegue: no se documentan. La libreria declarada es "tysirai" (no estandar), lo que puede complicar el uso con vLLM, llama.cpp, Ollama o TGI sin adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparacion en la informacion proporcionada. Como referencia cualitativa, la familia Qwen3-VL original (de Alibaba) cubre tareas generales de vision-lenguaje, mientras que este modelo se presenta como una especializacion en STR; sin embargo, no se han publicado en la informacion disponible los resultados de los modelos base para comparar de forma directa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-8B-STR | 8B (segun nombre) | no disponible | STR / image-to-text | Apache-2.0 | Hugging Face |
| Qwen3-VL (base) | no disponible en esta ficha | no disponible | VLM general | no disponible en esta ficha | Hugging Face |
| Otros STR especializados | no disponible | no disponible | STR | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados no verificados: todas las metricas del model-index estan marcadas como verified: false y proceden del leaderboard del propio autor.
- Rendimiento bajo en SVHN (34,75 %): el modelo parece tener dificultades con digitos de matricula o texto numerico en escenas, un caso de uso frecuente.
- Rendimiento limitado en escenas densas: COCO-Text-V2 con 66,2 % de word accuracy indica que el texto en entornos complejos y con muchas instancias sigue siendo un punto debil.
- Datos de entrenamiento no divulgados: no se puede evaluar la composicion del dataset, el sesgo ni la cobertura idiomatica.
- Idiomas no declarados: no hay garantia de soporte multilingue mas alla de lo que sugieran los benchmarks (mayoritariamente en ingles).
- Riesgo de alucinacion: como VLM generativo, puede producir transcripciones plausibles pero incorrectas, especialmente en imagenes borrosas o con tipografias extranas.
- Licencia Apache-2.0 permite uso comercial, pero el campo training_data "undisclosed" impide conocer posibles restricciones de los datos originales.
- Repositorio de 0.0 GB y libreria no estandar ("tysirai"): la descarga y el despliegue pueden requerir pasos adicionales no documentados.
- Fecha de creacion futura (2026-12-04) en los metadatos: conviene verificar la vigencia y el estado real del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-8B-STR
- Leaderboard de resultados STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia citado en los tags (arxiv:2511.21631): https://arxiv.org/abs/2511.21631
