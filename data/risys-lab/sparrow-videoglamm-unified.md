# RISys-Lab/sparrow-videoglamm-unified

## Resumen

SPARROW-VideoGLaMM es un adaptador de ajuste fino sobre el modelo VideoGLaMM, orientado a la segmentación de objetos en vídeo guiada por referencias en lenguaje natural (referring video object segmentation) y a la localización espacio-temporal de objetos descritos textualmente (video grounding). Lo desarrolla RISys-Lab y se corresponde con la implementación presentada en el artículo SPARROW (CVPR 2026), que propone mejorar la precisión espacial y la consistencia referencial temporal en modelos multimodales de vídeo con fundamentación a nivel de píxel.

El repositorio no contiene un modelo autónomo, sino únicamente los componentes que SPARROW añade a VideoGLaMM: el adaptador LoRA, la proyección del token `[SEG]`, el proyector y las cabezas de cajas y de filtrado. Para su uso es imprescindible descargar por separado el checkpoint base de VideoGLaMM, el proponente D-DETR (`RISys-Lab/sparrow-det-pretrain`, checkpoint `checkpoint-360360`) y el código de inferencia del repositorio SPARROW. El modelo se entrenó una sola vez y se evaluó sin cambios en cinco benchmarks de segmentación y grounding de vídeo.

Es relevante porque demuestra que un ajuste ligero mediante LoRA sobre un modelo multimodal de vídeo existente puede mejorar de forma sustancial la calidad de la máscara segmentada en tareas de referencias lingüísticas, manteniendo la licencia permisiva Apache 2.0 y un tamaño de repositorio muy reducido (0,1 GB), lo que facilita su integración en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre VideoGLaMM (modelo multimodal de vídeo con LLM y módulo de segmentación), con proyección `[SEG]`, proyector y cabezas de cajas y filtrado; proponente D-DETR externo |
| Parametros totales | no disponible (el repositorio solo contiene el adaptador y componentes auxiliares) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (se distribuye como adaptador LoRA y componentes auxiliares; el formato exacto no se especifica) |

## Arquitectura y entrenamiento

SPARROW se construye sobre VideoGLaMM, un modelo multimodal que combina un codificador visual, un LLM y un módulo de segmentación que emite el token especial `[SEG]` para producir máscaras a nivel de píxel. La contribución de SPARROW consiste en un adaptador LoRA entrenado sobre el checkpoint público de VideoGLaMM, junto con una proyección específica para el token `[SEG]`, un proyector y dos cabezas adicionales: una para la predicción de cajas y otra de filtrado. El sistema completo incorpora además un proponente D-DETR (checkpoint `checkpoint-360360` de `RISys-Lab/sparrow-det-pretrain`) que aporta propuestas de objetos.

El entrenamiento se realizó una única vez y el mismo checkpoint se evaluó sin modificaciones en los cinco benchmarks reportados. En inferencia, el modelo activa el prompt `[SEG]` sobre 8 fotogramas y conserva un prompt adicional solo cuando este concuerda con la trayectoria del fotograma 0 (puerta de 0,1). Los prompts de caja redujeron las puntuaciones en este backbone y por ello se desactivan en inferencia. Estos hiperparámetros se seleccionaron sobre Ref-DAVIS17 y Ref-YouTube-VOS y se comprobaron sobre MeViS valid_u. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Segmentación de objetos en vídeo guiada por referencias en lenguaje natural (referring video object segmentation).
- Localización espacio-temporal de objetos descritos textualmente (video grounding) con salida de cajas y máscaras.
- Generación de máscaras a nivel de píxel mediante el token `[SEG]` sobre múltiples fotogramas.
- Predicción de cajas delimitadoras mediante cabeza dedicada.
- Filtrado de propuestas de objetos mediante cabeza específica.
- Integración con un proponente D-DETR externo para generar propuestas de región.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Anotación automática de vídeo para datasets de segmentación: el modelo genera máscaras por fotograma a partir de descripciones textuales, lo que permite preanotar grandes volúmenes de vídeo y reducir el coste de etiquetado manual en pipelines de investigación.
- Edición y posproducción de vídeo: dado un vídeo y una referencia como "la motocicleta roja", el modelo produce la máscara del objeto a lo largo del tiempo, lo que facilita tareas de rotoscopia, sustitución de fondo o seguimiento de objetos.
- Vigilancia y análisis de escenas: localización de personas u objetos descritos textualmente en secuencias de cámaras, con salida de cajas y máscaras para su posterior análisis.
- Robótica y percepción: segmentación de objetos referidos por instrucciones en lenguaje natural en flujos de vídeo, útil para tareas de manipulación o navegación asistida.
- Análisis deportivo: seguimiento de jugadores u objetos descritos en lenguaje natural a lo largo de un partido, con máscaras temporales consistentes.
- Investigación en visión por computador: banco de pruebas para estudiar la consistencia referencial temporal y la precisión espacial en modelos multimodales de vídeo, ya que el adaptador se puede combinar con el checkpoint base de VideoGLaMM y evaluar en Ref-DAVIS17, MeViS, Ref-YouTube-VOS, VidSTG y VideoGCG.

## Benchmarks y rendimiento

| Benchmark | VideoGLaMM (paper) | + SPARROW (paper) | Este modelo |
|---|---|---|---|
| Ref-DAVIS17 val J&F | 69,5 | 76,8 | 69,09 |
| MeViS valid_u J&F | 48,5 | 57,4 | 50,12 |
| Ref-YouTube-VOS val J&F | 66,8 | 68,9 | 60,61 |
| VidSTG interrogative mIoU | 39,66 | 45,06 | 38,90 |
| VideoGCG mIoU | 62,34 | 65,59 | 66,70 |

Notas del autor: VidSTG se evaluó sobre una de cada diez muestras de test (1.031 de 10.303) con cajas de referencia corregidas; VideoGCG corresponde a mevis_gcg + vidstg_gcg con decodificación greedy, con recall 0,601, METEOR 0,208 y CIDEr 1,549; Ref-YouTube-VOS se puntuó localmente contra las anotaciones válidas y no en el servidor oficial; MeViS val no se ejecutó. Con `[SEG]` solo en el fotograma 0, el mismo checkpoint obtiene 66,07 / 48,58 / 57,72 en Ref-DAVIS17 / MeViS valid_u / Ref-YouTube-VOS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del checkpoint base de VideoGLaMM, del proponente D-DETR y del tamaño de los fotogramas procesados.
- GPU recomendadas: no disponible; por el tipo de carga (modelo multimodal de vídeo con backbone visual y LLM), se requiere una GPU con memoria suficiente para el modelo base completo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el autor proporciona código propio de setup, evaluación y entrenamiento en `backbones/videoglamm` del repositorio SPARROW.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (Ref-DAVIS17 J&F) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPARROW-VideoGLaMM (este) | Adaptador LoRA sobre VideoGLaMM | no disponible | 69,09 | Apache 2.0 | Hugging Face (adaptador) |
| VideoGLaMM (base) | Modelo multimodal de vídeo | no disponible | 69,5 (paper) | no disponible en la información | Checkpoint público en el repositorio de VideoGLaMM |
| SPARROW (paper) | Implementación del artículo | no disponible | 76,8 | no disponible | No es el checkpoint de este repositorio |

No se dispone de datos de otros modelos comparables (por ejemplo, variantes de referring video object segmentation) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: requiere el checkpoint base de VideoGLaMM, el proponente D-DETR `checkpoint-360360` de `RISys-Lab/sparrow-det-pretrain` y el código del repositorio SPARROW para funcionar.
- Este checkpoint no es el que respalda las cifras de VideoGLaMM publicadas en el artículo; es una reimplementación separada sobre el código público de VideoGLaMM.
- Los resultados de este modelo quedan por debajo de las cifras del artículo en Ref-DAVIS17 (69,09 frente a 76,8), MeViS valid_u (50,12 frente a 57,4), Ref-YouTube-VOS (60,61 frente a 68,9) y VidSTG (38,90 frente a 45,06); solo supera al artículo en VideoGCG (66,70 frente a 65,59).
- Ref-YouTube-VOS se evaluó localmente contra las anotaciones válidas, no en el servidor oficial, por lo que las cifras no son directamente comparables con las publicadas oficialmente.
- MeViS val no se ejecutó; los resultados de MeViS corresponden a valid_u.
- Los prompts de caja empeoran el rendimiento en este backbone y están desactivados en inferencia.
- No se documentan sesgos conocidos, riesgo de alucinación, limitaciones de idioma ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base de VideoGLaMM y del proponente D-DETR.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/sparrow-videoglamm-unified
- Proponente D-DETR: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Repositorio SPARROW (código): https://github.com/RISys-Lab/SPARROW/tree/main/backbones/videoglamm
- Artículo SPARROW (arXiv): https://arxiv.org/abs/2603.12382
- Repositorio VideoGLaMM: https://github.com/mbzuai-oryx/VideoGLaMM
