# RISys-Lab/sparrow-det-pretrain

## Resumen

SPARROW detection pretraining (box proposer) es el primer estadio de SPARROW (CVPR 2026), un conjunto de modelos de grounding visual en video con salida a nivel de píxel desarrollado por RISys-Lab. Este checkpoint concreto es un proponedor de cajas agnóstico a clases basado en D-DETR con backbone SAM2 Hiera-Large, entrenado sobre datos de detección y grounding siguiendo los esquemas de Groma y GLEE.

El modelo resuelve la etapa de propuesta de regiones dentro del pipeline SPARROW: genera cajas candidatas sobre los fotogramas que se le presentan, una cabeza de filtrado selecciona la que mejor coincide con la expresión referencial y esa caja, junto con el token `[SEG]`, actúa como prompt para SAM2. Todos los modelos SPARROW publicados (UniPixel-3B, GLUS y la variante VideoGLaMM de un solo checkpoint) reutilizan este proponedor.

Es relevante para investigadores que quieran reproducir o extender pipelines de pixel grounding en video, o reutilizar el proponedor de cajas de forma independiente en tareas de detección agnóstica a clases. El repositorio ocupa 2,0 GB e incluye dos checkpoints (`checkpoint-360360` final y `checkpoint-300000` intermedio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-DETR (proponedor de cajas agnostico a clases) con backbone SAM2 Hiera-Large |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en `pytorch_model.bin`, sin GGUF ni safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`) + `config.json` |

## Arquitectura y entrenamiento

El modelo es un proponedor de cajas D-DETR agnóstico a clases construido sobre el backbone de visión Hiera-Large de `facebook/sam2-hiera-large`, afinado a partir de ese checkpoint base. La salida del proponedor son cajas candidatas por fotograma, que en el pipeline SPARROW se filtran mediante una cabeza de selección guiada por la expresión referencial y después se usan como prompt de SAM2 junto con el token `[SEG]` para producir la segmentación a nivel de píxel.

El preentrenamiento en detección y grounding sigue las recetas de Groma y GLEE. Las anotaciones empleadas están publicadas en el dataset `RISys-Lab/sparrow-dataset`, bajo la partición `Detection Pretrain`. El repositorio incluye dos checkpoints: `checkpoint-360360`, que es el final y el que usan UniPixel-3B, GLUS y el modelo VideoGLaMM de un solo checkpoint, y `checkpoint-300000`, un checkpoint anterior. Los scripts de entrenamiento están en `README_STAGE1.md` del repositorio de SPARROW.

## Capacidades

- Propuesta de cajas agnóstica a clases sobre fotogramas de imagen o vídeo.
- Grounding de píxel dentro del pipeline SPARROW: las cajas generadas se combinan con la expresión referencial y el token `[SEG]` para prompting de SAM2.
- Capacidad de actuar como proponedor de regiones para una cabeza de filtrado de selección de objeto referido.
- Detección guiada por grounding (entrenado con datos de grounding tipo GLEE/Groma en la etapa de pretraining).
- Salida a nivel de píxel en el sistema completo (la segmentación final la produce SAM2, no este checkpoint).
- Capacidad de procesamiento sobre secuencias de vídeo en el pipeline completo (el proponedor opera por fotograma).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades multilingües de texto.

## Casos de uso

- Reproducir el pipeline SPARROW completo: desplegar este checkpoint como `ddetr_sam2` y alimentar la cabeza de selección y SAM2 para obtener segmentación de píxel en vídeo guiada por lenguaje.
- Proponedor de regiones agnóstico a clases en vídeo: generar cajas candidatas por fotograma en pipelines de tracking o seguimiento de objetos cuando no se dispone de un detector específico de dominio.
- Anotación asistida de vídeo: usar las cajas propuestas como punto de partida para anotadores humanos o para preetiquetado en herramientas de segmentación semiautomática.
- Investigación en grounding referencial: sustituir la etapa de propuesta por alternativas y medir el efecto sobre métricas de grounding con el resto del pipeline fijado.
- Construcción de datos de entrenamiento: generar propuestas de caja sobre nuevos datasets para alimentar etapas posteriores de filtrado o anotación.
- Integración en modelos MLLM de vídeo con salida a nivel de píxel: servir como módulo de detección de base en arquitecturas al estilo de UniPixel-3B o VideoGLaMM, que ya lo reutilizan.
- Fine-tuning para nuevos dominios de detección: partir del checkpoint entrenado en `Detection Pretrain` para adaptarlo a categorías o dominios propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de detección ni comparativas numéricas para este checkpoint.

## Requisitos de hardware

- Repositorio de 2,0 GB; el checkpoint inferencial (`config.json` + `pytorch_model.bin`) es el componente que debe cargarse en memoria.
- No se ofrece en la información proporcionada la estimación exacta de VRAM; con un backbone Hiera-Large y un D-DETR es esperable un consumo de varios gigabytes, pero no hay dato verificado.
- GPU recomendadas: no disponible en la documentación del modelo.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; la carga en una GPU consumer dependerá del peso real del checkpoint (dato no publicado).
- Opciones de despliegue: inferencia mediante PyTorch; la integración documentada es como carpeta `ddetr_sam2` dentro del código de SPARROW. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de detección).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| SPARROW detection pretrain | Proponedor de cajas D-DETR | SAM2 Hiera-Large | no disponible | Apache 2.0 | Checkpoint de etapa 1 del pipeline SPARROW |
| Groma | Grounding visual general | no disponible | no disponible | no disponible | Receta de entrenamiento que inspira a SPARROW |
| GLEE | Grounding visual general | no disponible | no disponible | no disponible | Receta de entrenamiento que inspira a SPARROW |
| facebook/sam2-hiera-large | Segmentación promptable | Hiera-Large | no disponible | no disponible | Backbone base del que parte este modelo |

No se dispone de datos numéricos de rendimiento para establecer comparativas cuantitativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio de pretraining (etapa 1): no es un modelo de grounding completo por sí solo y requiere las etapas siguientes de SPARROW para producir segmentación de píxel.
- No produce cajas etiquetadas por clase: es un proponedor agnóstico a clases.
- La model card no documenta sesgos, idiomas, ni evaluación de robustez.
- No se publican métricas de rendimiento ni límites de dominio; no es posible valorar su fiabilidad fuera de los datos de entrenamiento.
- Los pesos se distribuyen en `pytorch_model.bin` (pickle de PyTorch), no en `safetensors`; conviene cargar desde fuentes confiables o convertir el formato antes de exponerlos.
- Modelo de muy bajo uso público (0 descargas, 0 likes en el momento de la consulta): no hay evidencia comunitaria de estabilidad en producción.
- Para reproducir el pipeline hay que descargar el checkpoint dentro de la carpeta esperada (`ddetr_sam2`), tal como indica el autor.
- Al depender de SAM2 Hiera-Large, las restricciones y requisitos de hardware de SAM2 se heredan sobre el backbone.

## Enlaces

- Hugging Face: https://huggingface.co/RISys-Lab/sparrow-det-pretrain
- Página del proyecto: https://risys-lab.github.io/SPARROW/
- Paper (arXiv): https://arxiv.org/abs/2603.12382
- Repositorio de código SPARROW: https://github.com/RISys-Lab/SPARROW
- Instrucciones de entrenamiento etapa 1: https://github.com/RISys-Lab/SPARROW/blob/main/README_STAGE1.md
- Dataset: https://huggingface.co/datasets/RISys-Lab/sparrow-dataset
- Modelo base: https://huggingface.co/facebook/sam2-hiera-large
- Groma: https://github.com/FoundationVision/Groma
- GLEE: https://github.com/FoundationVision/GLEE
