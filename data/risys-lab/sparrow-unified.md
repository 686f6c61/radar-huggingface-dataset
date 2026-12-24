# RISys-Lab/sparrow-unified

## Resumen

SPARROW es un adaptador de segmentacion de video referida (referring video object segmentation) desarrollado por RISys-Lab, presentado en CVPR 2026. Se trata de una re-implementacion sobre el codigo publico de VideoGLaMM, entrenada una sola vez y utilizada sin cambios en cinco benchmarks distintos. Su objetivo es localizar y segmentar en el video el objeto descrito por una expresion linguistica, combinando grounding temporal con precision espacial a nivel de pixel.

El modelo no es un checkpoint autonomo: este repositorio de 0,1 GB contiene unicamente el adaptador LoRA, la proyeccion `[SEG]`, el proyector y las cabezas de cajas y filtrado que SPARROW anade a VideoGLaMM. Para su uso completo es necesario descargar el checkpoint base de VideoGLaMM, el proponente D-DETR (`checkpoint-360360` de RISys-Lab/sparrow-det-pretrain) y el codigo del repositorio de SPARROW. Los pesos se distribuyen bajo licencia Apache 2.0.

Es relevante ahora porque propone un unico checkpoint para tareas heterogeneas de segmentacion y grounding de video (Ref-DAVIS17, MeViS, Ref-YouTube-VOS, VidSTG y VideoGCG) sin ajuste especifico por benchmark, y porque publica de forma transparente los resultados obtenidos frente a los del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA + proyeccion `[SEG]` + proyector + cabezas de cajas y filtrado sobre VideoGLaMM (MLLM con backbone D-DETR/SAM2 como proponente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

SPARROW se construye como una extension modular de VideoGLaMM: un adaptador LoRA sobre el backbone multimodal, una proyeccion especifica `[SEG]` que genera el token de segmentacion, un proyector que comunica las features con el proponente D-DETR (`checkpoint-360360`, guardado como `ddetr_sam2`) y cabezas adicionales de prediccion de cajas y filtrado. El proponente D-DETR se preentrena por separado en el repositorio RISys-Lab/sparrow-det-pretrain y se integra en el pipeline de evaluacion.

El entrenamiento se realizo una unica vez y el mismo checkpoint se evalua en los cinco benchmarks sin ajustes por tarea. En inferencia, el modelo emite el prompt `[SEG]` en 8 fotogramas y conserva un prompt adicional solo cuando coincide con la trayectoria del fotograma 0 (puerta de 0,1). Los prompts de caja se desactivan porque reducen el rendimiento en este backbone. Estos hiperparametros se seleccionaron en Ref-DAVIS17 y Ref-YouTube-VOS y se comprobaron en MeViS valid_u. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Segmentacion de objetos de video a partir de referencias en lenguaje natural (referring video object segmentation).
- Grounding temporal de video: localizacion de objetos en el eje temporal.
- Generacion de cajas delimitadoras y mascarillas por fotograma mediante el proponente D-DETR y las cabezas de prediccion.
- Capacidad de grounding interrogativo (VidSTG) y generacion de descripciones con grounding (VideoGCG).
- Inferencia con multiples prompts `[SEG]` y filtrado selectivo de prompts adicionales.
- No disponible: soporte de tool calling, funcionamiento como agente, modo thinking, vision-audio o capacidades multilingues explicitas.

## Casos de uso

- Anotacion automatica de datasets de segmentacion de video: el modelo genera mascarillas y cajas referidas por expresiones linguisticas, reduciendo el coste manual en pipelines de etiquetado de videos.
- Edicion y postproduccion: aislamiento del objeto mencionado en el guion ("el hombre con abrigo rojo") a lo largo de la secuencia para rotoscopia o efectos.
- Vigilancia y analitica de video: seguimiento de un objeto descrito en texto en grabaciones de seguridad o trafico, integrado en sistemas de analisis post-grabacion.
- Robótica y conduccion autonoma: grounding referido para localizar objetos relevantes descritos verbalmente en secuencias de camara.
- Indexacion y busqueda de video: localizacion de entidades concretas descritas por texto para construir indices con regiones temporales y espaciales.
- Evaluacion comparativa de MLLMs de video: el checkpoint permite reproducir benchmarks de segmentacion referida (Ref-DAVIS17, MeViS, Ref-YouTube-VOS, VidSTG, VideoGCG) con la configuracion documentada.

## Benchmarks y rendimiento

| Benchmark | VideoGLaMM (paper) | + SPARROW (paper) | Este modelo |
|---|---|---|---|
| Ref-DAVIS17 val J&F | 69,5 | 76,8 | 69,09 |
| MeViS valid_u J&F | 48,5 | 57,4 | 50,12 |
| Ref-YouTube-VOS val J&F | 66,8 | 68,9 | 60,61 |
| VidSTG interrogative mIoU | 39,66 | 45,06 | 38,90 |
| VideoGCG mIoU | 62,34 | 65,59 | 66,70 |

Notas de evaluacion: VidSTG se evaluo sobre una de cada diez muestras de test (1.031 de 10.303) con cajas ground truth corregidas; VideoGCG se midio con decodificacion greedy (recall 0,601, METEOR 0,208, CIDEr 1,549); Ref-YouTube-VOS se puntuo localmente contra las anotaciones validas y no en el servidor oficial; MeViS val no se ejecuto. Con `[SEG]` solo en el fotograma 0, el mismo checkpoint obtiene 66,07 / 48,58 / 57,72 en Ref-DAVIS17 / MeViS valid_u / Ref-YouTube-VOS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio indica que la configuracion, evaluacion y entrenamiento se cubren desde el codigo de SPARROW (`backbones/videoglamm`); no se listan frameworks de servicio (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Ref-DAVIS17 J&F | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPARROW (este repo) | no disponible | no disponible | 69,09 (este modelo) / 76,8 (paper) | Apache 2.0 | Hugging Face + GitHub |
| VideoGLaMM | no disponible | no disponible | 69,5 (paper) | no disponible | GitHub mbzuai-oryx/VideoGLaMM |
| D-DETR de SPARROW (componente) | no disponible | no disponible | no aplica | no disponible | Hugging Face RISys-Lab/sparrow-det-pretrain |

## Limitaciones y advertencias

- Este repositorio no es un modelo autonomo: requiere el checkpoint base de VideoGLaMM, el proponente D-DETR y el codigo del repositorio para funcionar.
- Los resultados de "Este modelo" quedan por debajo de los del paper en Ref-DAVIS17 (69,09 frente a 76,8), MeViS valid_u (50,12 frente a 57,4) y Ref-YouTube-VOS (60,61 frente a 68,9); solo supera al paper en VideoGCG (66,70 frente a 65,59). La model card aclara que no es el checkpoint detras de los numeros del paper.
- VidSTG se evaluo sobre una muestra parcial (1.031 de 10.303) con cajas ground truth corregidas, no sobre el conjunto completo.
- Ref-YouTube-VOS se puntuo localmente, no en el servidor oficial; MeViS val no se ejecuto.
- Los prompts de caja reducen el rendimiento en este backbone y se desactivan en inferencia.
- Uso comercial permitido por la licencia Apache 2.0, pero la licencia del checkpoint base de VideoGLaMM no se especifica en la informacion disponible y debe comprobarse antes de integrarlo en produccion.
- No se documentan sesgos, riesgo de alucinacion ni cobertura de idiomas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion externa muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/sparrow-unified
- Paper: https://arxiv.org/abs/2603.12382
- Pagina del proyecto: https://risys-lab.github.io/SPARROW/
- Repositorio de codigo: https://github.com/RISys-Lab/SPARROW
- Backbone de evaluacion: https://github.com/RISys-Lab/SPARROW/tree/main/backbones/videoglamm
- Proponente D-DETR: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Repositorio base VideoGLaMM: https://github.com/mbzuai-oryx/VideoGLaMM
