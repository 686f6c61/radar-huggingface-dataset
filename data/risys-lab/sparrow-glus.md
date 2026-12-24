# RISys-Lab/sparrow-glus

## Resumen

SPARROW-GLUS es un checkpoint de adaptacion para segmentacion de objetos en video guiada por lenguaje (referring video object segmentation) desarrollado por RISys-Lab. Se construye sobre el modelo base GLUS-A de Swindl y anade unicamente los componentes especificos de SPARROW: un adaptador LoRA, la proyeccion del token de segmentacion, el proyector, las cabezas de caja y filtrado, y el embedding del token de caja. No redistribuye los pesos completos de GLUS-A.

El modelo resuelve el problema de alinear precision espacial y consistencia temporal en modelos multimodal de video que producen mascaras a nivel de pixel. SPARROW fue publicado en CVPR 2026 y este checkpoint permite reproducir los resultados del articulo sobre el backbone GLUS-A sin reentrenar desde cero, siempre que se combine con el modelo base, el propuesta D-DETR y el codigo del repositorio.

Es relevante para equipos que trabajan en grounding de video, anotacion automatica de video y segmentacion referencial, ya que ofrece un mecanismo de doble prompt (expresion de texto y caja) con una cabeza de filtrado que decide cuando usar la caja. El tamano del repositorio es de 0,1 GB, lo que refleja que solo contiene los modulos incrementales y no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de video con backbone GLUS-A, adaptador LoRA, proyector, proyeccion del token de segmentacion, cabezas de caja y filtrado, y decodificador SAM2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repositorio de 0,1 GB con adaptador y cabezas; se desconoce el formato exacto) |

## Arquitectura y entrenamiento

SPARROW-GLUS parte del modelo base Swindl/GLUS-A y aplica un adaptador LoRA junto con modulos adicionales: una proyeccion del token de segmentacion, un proyector, cabezas de caja y filtrado, y un embedding para el token de caja. El decodificador SAM2 propio de GLUS-A se mantiene sin cambios. El mecanismo de doble prompt combina una expresion referencial en texto con una caja candidata; la cabeza de filtrado, a partir de un token de caja dedicado, decide si se usa la caja en funcion de una puntuacion umbral (0,2 en la configuracion de inferencia reportada).

El entrenamiento se realiza sobre el backbone GLUS-A con el proposer D-DETR (checkpoint-360360 de RISys-Lab/sparrow-det-pretrain, guardado como `ddetr_sam2`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El articulo SPARROW (arXiv:2603.12382, CVPR 2026) describe el metodo completo, pero la model card no detalla hiperparametros de entrenamiento.

## Capacidades

- Segmentacion de objetos en video guiada por lenguaje (referring video object segmentation).
- Grounding de video con doble prompt: expresion textual mas caja candidata, con filtrado automatico de la caja.
- Consistencia temporal de mascaras a nivel de pixel mediante el decodificador SAM2.
- Generacion de mascaras para benchmarks de segmentacion referencial (Ref-DAVIS17, MeViS, Ref-YouTube-VOS).
- Evaluacion de grounding espacio-temporal en VidSTG (mIoU interrogativo).
- Evaluacion en VideoGCG mediante prompting de frases como expresiones referenciales (GLUS no genera leyendas).
- No se documentan capacidades de generacion de texto libre, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Anotacion automatica de video: dado un video y una descripcion textual de un objeto, el modelo genera mascaras por fotograma que pueden usarse como preanotacion en pipelines de etiquetado, reduciendo el trabajo manual en datasets de segmentacion.
- Grounding de video en busqueda multimodal: localizar y seguir un objeto descrito en lenguaje natural dentro de un archivo de video, util en sistemas de indizacion y recuperacion de contenido audiovisual.
- Edicion y postproduccion: aislar objetos concretos en secuencias de video para rotoscopia asistida, composicion o eliminacion de elementos, usando la expresion textual mas la caja como prompt.
- Analisis de video para vigilancia o trafico: seguimiento de entidades descritas por atributos (por ejemplo, vehiculos o personas con caracteristicas concretas) con mascaras consistentes en el tiempo.
- Investigacion en vision por computador: reproduccion de resultados de SPARROW sobre GLUS-A para comparar metodos de segmentacion referencial en Ref-DAVIS17, MeViS y Ref-YouTube-VOS.
- Evaluacion de grounding espacio-temporal: uso del modelo en tareas de localizacion temporal y espacial de acciones u objetos descritos, como en VidSTG, para validar sistemas de comprension de video.
- Integracion en pipelines de datos para roboces o conduccion: generacion de mascaras de objetos referidos por lenguaje para entrenamiento de modelos downstream que requieren supervision a nivel de pixel.

## Benchmarks y rendimiento

| Benchmark | GLUS-A (paper) | + SPARROW (paper) | Este modelo |
|---|---|---|---|
| Ref-DAVIS17 val J&F | 72,9 | 75,5 | 73,71 |
| MeViS valid_u J&F | 59,8 | 61,9 | 59,57 |
| Ref-YouTube-VOS val J&F | 67,3 | 69,1 | 66,71 |
| VidSTG interrogative mIoU | 29,92 | 35,17 | 35,53 |
| VideoGCG mIoU | no disponible | no disponible | 76,30 (protocolo propio) |

Notas de la model card: en VidSTG se evalua una de cada cinco muestras de test (2.061 de 10.303) con cajas ground-truth corregidas. En VideoGCG, GLUS no puede escribir leyendas, por lo que cada frase ground-truth se usa como expresion referencial (GLUS-A obtiene 76,29 con este metodo); este resultado no es comparable con el protocolo del articulo (GLUS-A 45,86, + SPARROW 47,91). Ref-YouTube-VOS se evalua localmente contra las anotaciones validas, no en el servidor oficial. MeViS val no se ejecuto. El umbral de filtrado de 0,2 se eligio sobre Ref-DAVIS17, que tambien se reporta en la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio solo contiene los modulos incrementales (0,1 GB), pero la inferencia requiere cargar GLUS-A, el decodificador SAM2 y el proposer D-DETR, cuyo consumo conjunto no se detalla.
- GPU recomendadas: no disponible. No se especifican GPUs de referencia en la model card.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan backends especificos (vLLM, llama.cpp, Ollama, TGI). El codigo de referencia esta en el repositorio SPARROW, carpeta `backbones/glus`, que cubre configuracion, evaluacion y entrenamiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ref-DAVIS17 J&F | MeViS valid_u J&F | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SPARROW-GLUS (este modelo) | no disponible | no disponible | 73,71 | 59,57 | Apache-2.0 | Hugging Face (adaptador) |
| GLUS-A (base) | no disponible | no disponible | 72,9 (paper) | 59,8 (paper) | no disponible | Hugging Face (Swindl/GLUS-A) |
| SPARROW-GLUS sin token de caja | no disponible | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (RISys-Lab/sparrow-glus-no-box-token) |

La model card no incluye comparativas con otros modelos de segmentacion referencial de video distintos de GLUS-A y la variante sin token de caja.

## Limitaciones y advertencias

- El repositorio no es autocontenido: requiere el modelo base Swindl/GLUS-A, el proposer D-DETR (checkpoint-360360 de RISys-Lab/sparrow-det-pretrain como `ddetr_sam2`) y el codigo de `backbones/glus`.
- Los resultados de Ref-YouTube-VOS se evaluan localmente y no en el servidor oficial, por lo que pueden no ser directamente comparables con cifras publicadas.
- MeViS val no se ejecuto; el resultado de MeViS corresponde a valid_u.
- El resultado de VideoGCG usa un protocolo propio (frases ground-truth como expresiones referenciales) y no es comparable con el protocolo del articulo.
- VidSTG se evalua sobre un subconjunto (una de cada cinco muestras) con cajas ground-truth corregidas.
- El umbral de filtrado de 0,2 se selecciono sobre Ref-DAVIS17, el mismo benchmark que se reporta, lo que puede introducir sesgo de seleccion.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache-2.0.
- No se documentan requisitos de hardware ni latencias, lo que dificulta la planificacion de despliegue en produccion.
- El modelo no genera texto libre ni leyendas; su uso esta limitado a tareas de segmentacion y grounding.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/sparrow-glus
- Modelo base: https://huggingface.co/Swindl/GLUS-A
- Variante sin token de caja: https://huggingface.co/RISys-Lab/sparrow-glus-no-box-token
- Proposer D-DETR: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Pagina del proyecto: https://risys-lab.github.io/SPARROW/
- Articulo (arXiv): https://arxiv.org/abs/2603.12382
- Repositorio de codigo: https://github.com/RISys-Lab/SPARROW
- Codigo del backbone GLUS: https://github.com/RISys-Lab/SPARROW/tree/main/backbones/glus
