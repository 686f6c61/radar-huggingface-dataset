# RISys-Lab/sparrow-det-pretrain

## Resumen

`RISys-Lab/sparrow-det-pretrain` es el checkpoint de preentrenamiento de la primera etapa del sistema SPARROW (CVPR 2026), un modelo de vision por computador orientado a la deteccion de objetos y el grounding de video a nivel de pixel. Lo desarrolla el laboratorio RISys-Lab y consiste en un proponedor de cajas (*box proposer*) agnostico a clases basado en D-DETR con un backbone SAM2 Hiera-L, entrenado sobre datos de deteccion y grounding siguiendo los esquemas de Groma y GLEE.

El modelo no es un modelo de lenguaje ni un MLLM completo: es un componente intermedio del pipeline SPARROW. Su funcion es proponer cajas candidatas sobre los fotogramas que SPARROW le indica; posteriormente, una cabeza de filtracion selecciona la caja que coincide con la expresion referencial y esa caja, junto con el token `[SEG]`, sirve de prompt para SAM2. Todos los modelos de la familia SPARROW (UniPixel-3B, GLUS y la variante VideoGLaMM de un solo checkpoint) reutilizan este mismo checkpoint.

Su relevancia radica en que expone de forma aislada y reutilizable la etapa de propuesta de cajas de un sistema de video grounding, con licencia Apache 2.0 y pesos en formato PyTorch. El repositorio ocupa 2,0 GB e incluye dos checkpoints (`checkpoint-360360`, el final, y `checkpoint-300000`, uno anterior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-DETR (proponedor de cajas agnostico a clases) con backbone SAM2 Hiera-L |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; las expresiones referenciales las procesa el MLLM de SPARROW) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin` + `config.json`) |
| Modelo base | facebook/sam2-hiera-large |
| Pipeline | object-detection |
| Tamano del repositorio | 2,0 GB |
| Checkpoints incluidos | checkpoint-360360 (final), checkpoint-300000 (anterior) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone SAM2 Hiera-L (`facebook/sam2-hiera-large`) con un decodificador D-DETR que actua como proponedor de cajas agnostico a clases. El modelo genera propuestas de caja sobre los fotogramas que se le pasan; no realiza clasificacion de clases ni segmentacion por si mismo. En el pipeline completo de SPARROW, estas propuestas alimentan una cabeza de filtracion que elige la caja alineada con la expresion referencial, y esa caja se usa como prompt para SAM2 junto con el token `[SEG]`.

El entrenamiento corresponde a la etapa 1 de SPARROW y sigue los esquemas de preentrenamiento de deteccion y grounding de Groma y GLEE. Las anotaciones utilizadas estan publicadas en el dataset `RISys-Lab/sparrow-dataset`, bajo la seccion `Detection Pretrain`. El procedimiento de entrenamiento detallado se documenta en `README_STAGE1.md` del repositorio de GitHub del proyecto. No se proporcionan en la informacion disponible el numero de tokens, el tamano exacto del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probable en un modelo de deteccion).

## Capacidades

- Propuesta de cajas de objetos (*box proposal*) agnostica a clases sobre imagenes y fotogramas de video.
- Integracion en pipelines de video grounding a nivel de pixel como primera etapa de SPARROW.
- Generacion de propuestas de caja que sirven como prompt para SAM2 junto con el token `[SEG]`.
- Soporte de grounding de video y pixel grounding cuando se combina con el resto de componentes de SPARROW (cabeza de filtracion y SAM2).
- No es un modelo de generacion de texto ni un MLLM: no procesa lenguaje natural por si mismo.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (*thinking*) ni capacidades de audio.

## Casos de uso

- Video grounding referencial: el modelo propone cajas candidatas sobre cada fotograma y la cabeza de filtracion de SPARROW selecciona la que corresponde a la expresion referencial; es adecuado porque aisla la etapa de propuesta y permite reutilizarla con distintos MLLM.
- Segmentacion de video guiada por texto: combinado con SAM2 y el token `[SEG]`, las cajas propuestas actuan como prompt para obtener mascaras a nivel de pixel del objeto referido.
- Investigacion en grounding a nivel de pixel: sirve como checkpoint de partida para experimentos de video grounding y pixel grounding con backbone SAM2 Hiera-L.
- Deteccion de objetos agnostica a clases: puede emplearse como proponedor de regiones en pipelines de deteccion abierta donde las clases se definen aguas abajo.
- Reentrenamiento y ajuste fino: al publicarse las anotaciones en `RISys-Lab/sparrow-dataset` y el procedimiento en `README_STAGE1.md`, es util como base para fine-tuning en dominios especificos de deteccion y grounding.
- Integracion en sistemas de VideoGLaMM de un solo checkpoint: el checkpoint final (`checkpoint-360360`) es el que usa SPARROW en UniPixel-3B, GLUS y la variante VideoGLaMM de un solo checkpoint, por lo que es el punto de entrada para reproducir esos sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 2,0 GB e incluye dos checkpoints; el peso de un checkpoint individual no se detalla.
- GPU recomendadas: no disponible. El backbone SAM2 Hiera-L sugiere GPUs con memoria suficiente para modelos de vision de ese tamano, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica que para inferencia bastan `config.json` y `pytorch_model.bin`; el codigo de SPARROW espera la carpeta con el nombre `ddetr_sam2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se apoya en `facebook/sam2-hiera-large` como backbone y sigue los esquemas de preentrenamiento de Groma y GLEE, pero no se aportan metricas comparativas.

| Modelo | Tipo | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|
| RISys-Lab/sparrow-det-pretrain | Proponedor de cajas D-DETR | SAM2 Hiera-L | Apache 2.0 | Hugging Face |
| facebook/sam2-hiera-large | Backbone de segmentacion | Hiera-L | no disponible en la informacion | Hugging Face |
| Groma | Grounding multimodal | no disponible | no disponible | GitHub |
| GLEE | Grounding multimodal | no disponible | no disponible | GitHub |

## Limitaciones y advertencias

- El modelo es solo la etapa 1 de SPARROW: no funciona de forma autonoma para grounding referencial sin la cabeza de filtracion y SAM2.
- No procesa lenguaje natural; las expresiones referenciales las interpreta el MLLM de SPARROW, no este checkpoint.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento en la informacion disponible.
- No se especifican sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `facebook/sam2-hiera-large` tiene su propia licencia que conviene verificar antes de un despliegue comercial.
- Para inferencia se requieren `config.json` y `pytorch_model.bin`; el resto de archivos del repositorio son para reanudar el entrenamiento.
- El codigo de SPARROW espera la carpeta del checkpoint bajo el nombre `ddetr_sam2`, lo que exige renombrar el directorio tras la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Dataset de anotaciones: https://huggingface.co/datasets/RISys-Lab/sparrow-dataset
- Repositorio GitHub de SPARROW: https://github.com/RISys-Lab/SPARROW
- Instrucciones de entrenamiento etapa 1: https://github.com/RISys-Lab/SPARROW/blob/main/README_STAGE1.md
- Paper (arXiv): https://arxiv.org/abs/2603.12382
- Imagen del proyecto: https://raw.githubusercontent.com/RISys-Lab/SPARROW/main/assets/sparrow.png
- Modelo base: https://huggingface.co/facebook/sam2-hiera-large
- Groma: https://github.com/FoundationVision/Groma
- GLEE: https://github.com/FoundationVision/GLEE
