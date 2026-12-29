# tysirai/Qwen3-VL-2B-STR

## Resumen

Qwen3-VL-2B-STR es un modelo de vision-lenguaje (VLM) especializado en reconocimiento de escenas de texto (STR, *scene text recognition*), publicado por el usuario tysirai en Hugging Face. Se trata de un modelo alojado (*hosted*) de aproximadamente 2.000 millones de parametros construido sobre la base de Qwen3-VL-2B, adaptado especificamente a la tarea `image-to-text` para transcribir texto presente en imagenes naturales: rotulos, senales, matriculas, carteles y texto en escenas no controladas.

El modelo resuelve el problema de extraer cadenas de texto legibles a partir de recortes e imagenes de escena, evaluado sobre el conjunto de benchmarks clasicos del area (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L). Su relevancia actual radica en ofrecer una alternativa ligera (2B de parametros, licencia Apache-2.0) para pipelines de OCR en produccion que necesitan ejecutarse con recursos limitados y sin dependencias de APIs propietarias.

La arquitectura subyacente hereda el diseno de Qwen3-VL: un transformer multimodal con codificador visual y LLM de 2B de parametros. La model card no detalla la longitud de contexto, los parametros activos ni los datos de entrenamiento (marcados como *undisclosed*), por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3-VL-2B; detalles de capas no disponibles |
| Parametros totales | ~2.000 millones (2B), segun el nombre del modelo |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no revelados |
| Formato de pesos | Safetensors |
| Tarea (pipeline) | `image-to-text` (reconocimiento de texto en escena) |
| Repositorio | 0.0 GB reportados en el momento de la consulta |
| Version | v1 |
| Descargas / likes | 488 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo se presenta como una adaptacion de Qwen3-VL-2B a la tarea especifica de STR (*str/recognition*). La arquitectura, segun los metadatos, corresponde a un VLM con codificador visual y un LLM de 2B de parametros; la model card no desglosa el numero de capas, la dimension de los embeddings ni la longitud de contexto. El campo `kind: hosted` indica que el autor distribuye el modelo alojado en su propia plataforma (libreria `tysirai`), aunque los pesos estan en formato safetensors.

No se publican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card declara explicitamente que los datos de entrenamiento son *undisclosed* (no revelados). Si se conoce que el modelo esta disenado para la tarea de reconocimiento de texto en escenas y que se evalua sobre los conjuntos estandar del area (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y Union14M-L), lo que sugiere un ajuste fino orientado a STR. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Reconocimiento de texto en imagenes de escena (STR): transcripcion de palabras y cadenas de texto en imagenes naturales.
- Generacion de texto a partir de imagen (`image-to-text`) como tarea principal.
- Procesamiento de imagen con texto regular y curvo (evaluado sobre el subconjunto `curve` de Union14M-L).
- Procesamiento de texto con orientaciones multiples (subconjunto `multi-oriented`).
- Procesamiento de texto artistico o estilizado (subconjunto `artistic`).
- Manejo de texto en escenas con desenfoque, baja resolucion o ruido (evaluado en SVHN y COCO-Text-V2, con resultados inferiores).
- Capacidades generales de VLM heredadas de Qwen3-VL-2B no documentadas en la informacion disponible.
- Soporte de *tool calling*, agentes, razonamiento multi-paso, vision general, audio o modo *thinking*: no documentado en la informacion disponible.
- Soporte multilingue: no disponible (el campo de idiomas figura como no disponible).

## Casos de uso

- **Digitalizacion de senales y rotulos en movilidad o automocion**: el modelo transcribe texto en imagenes capturadas por camaras en movimiento (evaluado con SVTP, SVT, IIIT5K), adecuado para sistemas de lectura de senales, matriculas o carteles en entornos no controlados.
- **Accesibilidad para personas con discapacidad visual**: transcripcion de texto presente en el entorno a partir de fotos tomadas con dispositivos moviles; el modelo de 2B de parametros puede ejecutarse en dispositivos con GPU de consumo, lo que facilita la integracion en apps locales.
- **Moderacion y extraccion de texto en redes sociales / UGC**: deteccion de texto incrustado en imagenes subidas por usuarios (memes, capturas, carteles publicitarios) para filtros de contenido; el modelo procesa texto artistico y con orientaciones multiples.
- **Procesamiento de documentos fotografiados fuera de estudio**: lectura de carteles, pizarras o etiquetas en fotos de baja calidad; los resultados en COCO-Text-V2 (67,37 de word accuracy) indican que funciona mejor con recortes controlados que con escenas complejas, por lo que se recomienda como paso previo de recorte.
- **Pipelines de OCR industrial**: como componente de reconocimiento en flujos que separan deteccion de texto y reconocimiento; puede desplegarse en servidores con una sola GPU para procesamiento por lotes.
- **Investigacion en STR**: reproduccion y comparacion de resultados en los benchmarks clasicos (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80) con una base ligera y de licencia permisiva.
- **Integracion en herramientas de lectura de recibos y etiquetas**: transcripcion de texto en fotografias de tickets o etiquetas de producto tomadas en condiciones controladas, donde los resultados de IIIT5K (95,4 %) y IC03 (94,23 %) son representativos.
- **Sistemas embebidos de vision con recursos limitados**: al ser un modelo de 2B en safetensors y con licencia Apache-2.0, puede desplegarse en entornos donde no se pueden usar modelos de mayor tamano.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (todos marcados como `verified: false`, es decir, no verificados de forma independiente). Fuente: TysirAI str board 2026.6, run `e9ff7d682e18c5f4`.

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test (v1) | 95,40 | 97,73 |
| SVT | test (v1) | 92,74 | 96,95 |
| IC03 | test (v1) | 94,23 | 96,14 |
| IC13 | test (v1) | 92,15 | 95,23 |
| IC15 | test (v1) | 81,85 | 92,10 |
| SVTP | test (v1) | 87,60 | 94,14 |
| CUTE80 | test (v1) | 93,06 | 96,56 |
| SVHN | test (v1) | 58,97 | 63,05 |
| COCO-Text-V2 | valid (v1) | 67,37 | 80,78 |
| TextZoom | test (v1) | 87,83 | 92,20 |
| Union14M-L (`curve`) | benchmark_curve (v1) | 87,02 | 96,44 |
| Union14M-L (`multi-oriented`) | benchmark_multi_oriented (v1) | 80,20 | 90,95 |
| Union14M-L (`artistic`) | benchmark_artistic (v1) | 75,33 | 91,57 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de tareas no relacionadas con STR en la informacion disponible. Los resultados de SVHN (58,97) y COCO-Text-V2 (67,37) son notablemente inferiores al resto, mientras que los conjuntos de recortes de palabras (IIIT5K, IC03, CUTE80) superan el 93 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2B de parametros, en FP16 serian aproximadamente 4-5 GB de pesos mas el codificador visual y cache de activaciones, y en cuantizacion de 8 bits o 4 bits, alrededor de 2-3 GB (estimacion orientativa no confirmada en la model card).
- GPU recomendadas: no disponibles; por tamano, cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090 y en GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, segun el tamano del modelo (2B); la model card no publica requisitos especificos.
- Opciones de despliegue: no disponibles en la model card. La libreria declarada es `tysirai` y el modelo figura como `hosted`, por lo que el autor puede ofrecer una via de inferencia gestionada; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El formato safetensors facilita su uso con frameworks de inferencia que soporten Qwen3-VL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. El modelo se presenta como una adaptacion especifica de Qwen3-VL-2B a STR, y los unicos puntos de referencia son los resultados del propio autor en la tabla de benchmarks (marcados como no verificados). No se dispone de datos de modelos STR alternativos en la informacion proporcionada para construir una tabla comparativa fiable.

## Limitaciones y advertencias

- Resultados de benchmarks no verificados: todos los valores del `model-index` aparecen con `verified: false`; deben considerarse declaraciones del autor antes de tomarlos como referencia.
- Rendimiento bajo en texto en escenas complejas: SVHN (58,97 % de word accuracy) y COCO-Text-V2 (67,37 %) indican que el modelo no es fiable en escenas con fuertes variaciones de iluminacion, baja resolucion o mucho ruido.
- Limitacion en texto artistico y multi-orientacion: Union14M-L artistic (75,33 %) y multi-oriented (80,20 %) muestran margen de mejora frente a recortes de palabras limpios.
- Datos de entrenamiento no revelados: la model card marca `training_data: undisclosed`, lo que impide auditar sesgos, composicion linguistica o posible contaminacion con los conjuntos de evaluacion.
- Idioma no especificado: el campo de idiomas figura como no disponible; no hay garantia de soporte multilingue documentado.
- Longitud de contexto no disponible: no se puede planificar la gestion de imagenes de gran resolucion o prompts largos sin datos del autor.
- Riesgo de alucinacion en VLM: no se documenta ninguna mitigacion especifica; en tareas de transcripcion, el riesgo de inventar caracteres no presentes en la imagen no esta evaluado en la informacion disponible.
- Licencia Apache-2.0 en codigo y pesos, pero datos de entrenamiento no divulgados: la licencia permisiva permite uso comercial del modelo, aunque la falta de trazabilidad de los datos de entrenamiento puede ser un riesgo en entornos regulados.
- Repositorio con 0,0 GB reportados en el momento de la consulta: verificar la disponibilidad real de los pesos antes de planificar el despliegue.
- Dependencia de una libreria propia del autor (`tysirai`): puede requerir pasos adicionales de integracion frente a librerias estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-2B-STR
- Resultados del leaderboard STR (dataset): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia (arxiv): https://arxiv.org/abs/2511.21631
- Datasets de evaluacion referenciados en el `model-index`: `tysirai/IIIT5K-STR`, `tysirai/SVT-STR`, `tysirai/IC03-STR`, `tysirai/IC13-STR`, `tysirai/IC15-STR`, `tysirai/SVTP-STR`, `tysirai/CUTE80-STR`, `tysirai/SVHN-STR`, `tysirai/COCO-Text-V2-STR`, `tysirai/TextZoom-STR`, `tysirai/Union14M-L-STR` (todos bajo https://huggingface.co/datasets/tysirai/)
- Repositorio de codigo, blog o demo: no disponibles en la informacion proporcionada.
