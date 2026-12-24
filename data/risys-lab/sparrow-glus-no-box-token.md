# RISys-Lab/sparrow-glus-no-box-token

## Resumen

SPARROW-GLUS sin token `[BOX]` es una variante del modelo SPARROW, presentado en CVPR 2026, adaptada sobre el modelo base GLUS-A de Swindl. Se trata de un sistema de segmentación de vídeo guiada por referencias textuales (referring video object segmentation) y grounding de vídeo, que toma una expresion en lenguaje natural y produce la mascara del objeto referido a lo largo del tiempo. El repositorio contiene unicamente los componentes que SPARROW anade a GLUS-A: un adaptador LoRA, la proyeccion del token `[SEG]`, el proyector y las cabezas de caja y filtracion, manteniendo el decodificador SAM2 propio de GLUS-A.

La particularidad de esta variante es que prescinde del token dedicado `[BOX]`: la caja del doble prompt de SPARROW se selecciona mediante la cabeza de filtracion a partir del token `[SEG]`. El modelo equivalente con token `[BOX]` se publica por separado y obtiene puntuaciones analogas. El checkpoint unico se evalua sobre Ref-DAVIS17, MeViS, Ref-YouTube-VOS, VidSTG y VideoGCG. El tamano del repositorio es de 0,1 GB y la licencia es Apache 2.0.

Al requerir el modelo base Swindl/GLUS-A, un proponente D-DETR (`checkpoint-360360` de RISys-Lab/sparrow-det-pretrain) y el codigo del repositorio SPARROW para su uso, no es un modelo autocontenido: es un paquete de adaptacion para un pipeline de segmentacion de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre GLUS-A (modelo de lenguaje multimodal con token `[SEG]`, proyector y decodificador SAM2) mas cabezas de caja y filtracion; proponente D-DETR auxiliar |
| Parametros totales | No disponible (el repositorio de 0,1 GB contiene solo LoRA, proyeccion `[SEG]`, proyector y cabezas) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos para el pipeline de SPARROW; el proponente D-DETR se guarda como `ddetr_sam2`) |

## Arquitectura y entrenamiento

SPARROW construye sobre GLUS-A, un modelo multimodal de video con capacidad de grounding de píxeles, y le anade un adaptador LoRA junto con una proyeccion para el token `[SEG]`, un proyector y dos cabezas: una de caja (box head) y otra de filtracion. El decodificador SAM2 original de GLUS-A se conserva para generar las mascaras. Un proponente D-DETR (`checkpoint-360360` de RISys-Lab/sparrow-det-pretrain) actua como generador de propuestas de objetos, y el doble prompt de SPARROW combina esa informacion con la referencia textual.

Esta variante concreta elimina el token `[BOX]` dedicado: la caja se elige a partir del token `[SEG]` mediante la cabeza de filtracion. En la evaluacion se emplea un umbral de filtracion de 0,2 (se usa la caja cuando su puntuacion de filtracion es al menos 0,2), ajustado sobre Ref-DAVIS17. No se dispone de informacion en la model card sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El articulo asociado es "SPARROW: Learning Spatial Precision and Temporal Referential Consistency in Pixel-Grounded Video MLLMs" (Alansari et al., CVPR 2026), arXiv:2603.12382.

## Capacidades

- Segmentacion de video guiada por referencias textuales (referring video object segmentation): dado un video y una expresion en lenguaje natural, produce la mascara del objeto referido a lo largo de los fotogramas.
- Video grounding: localizacion temporal y espacial de objetos referidos (benchmark VidSTG).
- Segmentacion de objetos referidos por frase en VideoGCG, aunque GLUS no puede escribir subtitulos: cada frase de referencia se introduce como expresion referente.
- Doble prompt interno mediante cabeza de filtracion, que decide cuando aplicar la caja propuesta por D-DETR.
- Decodificacion de mascaras a traves del decodificador SAM2 del modelo base.
- No se dispone de informacion sobre soporte de tool calling, agentes, capacidades multilingues especificas ni modos thinking en la documentacion proporcionada.

## Casos de uso

- Edicion de video asistida por texto: el modelo permite seleccionar objetos a partir de descripciones en lenguaje natural y segmentarlos fotograma a fotograma, lo que facilita tareas de rotoscoping y borrado de elementos.
- Efectos visuales y postproduccion: la segmentacion referida de video puede emplearse para aislar objetos concretos (por ejemplo, "la persona con abrigo rojo") en secuencias largas sin anotaciones manuales por fotograma.
- Video grounding en busqueda de contenido: localizar el intervalo temporal y espacial donde aparece un objeto descrito en texto, util en catalogos y plataformas de video.
- Analisis de video en vigilancia y trafico: seguimiento segmentado de objetos referidos por descripcion (vehiculos, peatones) para estudios de flujos y ocupacion.
- Generacion de mascaras para pipelines de edicion autonoma: permitir que un agente de edicion solicite mascaras de objetos referidos y las use para recomposicion o reemplazo de fondo.
- Entrenamiento y evaluacion en investigacion de segmentacion de video referida: el modelo, con el proponente D-DETR y el codigo del repositorio, sirve como línea base reproducible sobre Ref-DAVIS17, MeViS y Ref-YouTube-VOS.
- Anotacion semiautomatica de datasets: reducir el coste de generar mascaras de video al pasar una descripcion textual y obtener la segmentacion del objeto.

## Benchmarks y rendimiento

| Benchmark | GLUS-A (articulo) | + SPARROW (articulo) | Este modelo |
|---|---|---|---|
| Ref-DAVIS17 val J&F | 72,9 | 75,5 | 73,75 |
| MeViS valid_u J&F | 59,8 | 61,9 | 59,65 |
| Ref-YouTube-VOS val J&F | 67,3 | 69,1 | 66,74 |
| VidSTG interrogative mIoU | 29,92 | 35,17 | 35,13 |
| VideoGCG mIoU (protocolo propio) | 76,29 (con frases como referencia) | - | 76,25 |

Notas de evaluacion indicadas por el autor: VidSTG se evalua sobre una de cada cinco muestras de test (2.061 de 10.303) con cajas ground-truth corregidas; VideoGCG no es comparable con el protocolo del articulo (GLUS-A 45,86 y + SPARROW 47,91 en dicho protocolo); Ref-YouTube-VOS se puntua localmente contra las anotaciones validas, no en el servidor oficial; MeViS val no se ejecuto. Ref-DAVIS17 es tambien el conjunto sobre el que se eligio el umbral de filtracion de 0,2.

## Requisitos de hardware

- No se proporciona informacion de VRAM en la documentacion disponible; al tratarse de un adaptador LoRA sobre GLUS-A hay que contar con la memoria necesaria para el modelo base y el decodificador SAM2, ademas del proponente D-DETR.
- GPU recomendadas: no disponibles en la informacion proporcionada. El repositorio ocupa 0,1 GB, pero no refleja la huella de inferencia del modelo base.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica usar el codigo de `backbones/glus` del repositorio SPARROW (configuracion, evaluacion y entrenamiento) junto con el modelo base Swindl/GLUS-A y el proponente `checkpoint-360360` de RISys-Lab/sparrow-det-pretrain guardado como `ddetr_sam2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPARROW-GLUS sin token `[BOX]` (este) | No disponible (LoRA sobre GLUS-A) | No disponible | Ref-DAVIS17 J&F 73,75; VidSTG mIoU 35,13 | Apache 2.0 | Hugging Face (requiere modelo base y codigo) |
| SPARROW-GLUS con token `[BOX]` | No disponible (LoRA sobre GLUS-A) | No disponible | Segun el autor, misma puntuacion | Apache 2.0 | Hugging Face |
| GLUS-A (modelo base) | No disponible | No disponible | Ref-DAVIS17 J&F 72,9; Ref-YouTube-VOS J&F 67,3 | No disponible | Hugging Face |
| SPARROW completo (articulo) | No disponible | No disponible | Ref-DAVIS17 J&F 75,5; VidSTG mIoU 35,17 | No disponible | Articulo y repositorio |

## Limitaciones y advertencias

- No es un modelo autonomo: necesita el modelo base Swindl/GLUS-A, el proponente D-DETR (`checkpoint-360360` de RISys-Lab/sparrow-det-pretrain) y el codigo `backbones/glus` del repositorio SPARROW.
- Las cifras de este checkpoint quedan por debajo de las del articulo en Ref-DAVIS17 (73,75 frente a 75,5), MeViS (59,65 frente a 61,9) y Ref-YouTube-VOS (66,74 frente a 69,1).
- MeViS val no se evaluo; Ref-YouTube-VOS se evalua localmente y no en el servidor oficial.
- VidSTG se puntua sobre un subconjunto (2.061 de 10.303 muestras) y con cajas ground-truth corregidas.
- La puntuacion de VideoGCG (76,25) usa un protocolo propio en el que la frase de referencia se pasa como expresion referente, no comparable con el protocolo del articulo.
- El umbral de filtracion de 0,2 se eligio sobre Ref-DAVIS17, el mismo conjunto que se reporta, lo que puede introducir optimismo en esa cifra.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni cuantizaciones. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha.
- En produccion, verificar la licencia y los terminos del modelo base GLUS-A y del proponente D-DETR, ya que la licencia Apache 2.0 de este repositorio solo cubre los artefactos aqui publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RISys-Lab/sparrow-glus-no-box-token
- Modelo equivalente con token `[BOX]`: https://huggingface.co/RISys-Lab/sparrow-glus
- Modelo base GLUS-A: https://huggingface.co/Swindl/GLUS-A
- Proponente D-DETR (checkpoint-360360): https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Codigo SPARROW (backbones/glus): https://github.com/RISys-Lab/SPARROW/tree/main/backbones/glus
- Pagina del proyecto: https://risys-lab.github.io/SPARROW/
- Articulo (arXiv): https://arxiv.org/abs/2603.12382
