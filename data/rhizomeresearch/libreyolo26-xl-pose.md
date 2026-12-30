# RhizomeResearch/libreyolo26-xl-pose

## Resumen

`RhizomeResearch/libreyolo26-xl-pose` es una conversión a JAX/Equinox del modelo de estimación de keypoints (pose) LibreYOLO26xl-pose, publicada por RhizomeResearch dentro de la biblioteca Meristax, un conjunto de modelos multimodales escritos en JAX. El modelo original pertenece a la familia LibreYOLO26, desarrollada por Xuban Ceccon, que combina un backbone HGNetv2 con cabezas específicas por tarea; en este caso, la tarea es la detección de puntos clave sobre imágenes.

El checkpoint contiene 60.594.693 parámetros almacenados en safetensors (unos 242,5 MB, con un repositorio de 0,2 GB) y espera entradas RGB de 3 × 640 × 640 en float32, con letterboxing aplicado y valores en el rango [0, 1]. La conversión preserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables del modelo original, y el autor documenta una diferencia máxima absoluta de 0,00312 y una diferencia media absoluta de 0,000116 frente a la implementación PyTorch de referencia, lo que permite validar la fidelidad numérica de la conversión.

Su relevancia ahora es doble: por un lado, ofrece una implementación de visión por computador basada en JAX/Equinox, un ecosistema menos poblado que PyTorch para modelos de detección y pose; por otro, publica pesos bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de investigación. No obstante, el repositorio no incluye model card con resultados de benchmarks ni idiomas soportados, y el número de descargas y likes es cero en el momento de la consulta, por lo que se trata de una publicación muy reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26 (backbone HGNetv2 + cuello CSP-PAFPN + cabeza específica de pose); conversión a JAX/Equinox |
| Parametros totales | 60.594.693 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors con el layout de Meristax |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de LibreYOLO26) |
| Formato de pesos | safetensors (entrada 3 × 640 × 640, float32) |

## Arquitectura y entrenamiento

LibreYOLO26 empareja un backbone HGNetv2 con un cuello CSP-PAFPN y cabezas específicas por tarea. En las tareas densas, el modelo emplea NMS por clase. La familia original cubre detección COCO, segmentación de instancias, pose, detección orientada DOTA, clasificación en ImageNet y preentrenamiento en Objects365. La conversión de RhizomeResearch traslada los pesos al layout de parámetros de Meristax en JAX/Equinox y conserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables. Esta conversión no utiliza GPU ni accelerator durante la carga: Meristax construye el modelo sin asignar pesos aleatorios y verifica cada archivo descargado contra su digest SHA-256.

El entrenamiento del modelo base (LibreYOLO26xl-pose) está documentado únicamente en el paper de Zenodo referenciado por el autor; la información disponible no detalla el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, ya que no se trata de un modelo de lenguaje. La conversión se validó comparando las salidas frente a la implementación upstream en PyTorch, con un error máximo absoluto de 0,00312 y un error medio absoluto de 0,000116; el `config.json` incluye un registro de validación con replay en doble precisión de la cabeza y diferencias en float32 junto a la deriva de fusión de PyTorch.

## Capacidades

- Detección de puntos clave (keypoint detection) sobre imágenes RGB de 3 × 640 × 640 con letterboxing.
- Salidas densas con NMS por clase, heredadas de la arquitectura LibreYOLO26.
- Inferencia sobre un único ejemplo no batcheado; el batching se realiza con `jax.vmap`.
- Carga directa en otra precisión o dispositivo mediante los argumentos `dtype=` y `device=`.
- Verificación de integridad de los pesos mediante SHA-256 durante la carga.
- No dispone de capacidades de generación de texto, tool calling, agentes, multilingüismo ni modos de razonamiento.

## Casos de uso

- Estimación de pose humana en aplicaciones de análisis deportivo: el modelo predice puntos clave por persona sobre imágenes de 640 × 640, lo que permite calcular ángulos articulares y trayectorias de movimiento en vídeo frame a frame.
- Control de calidad ergonómico en entornos industriales: se usa para detectar posturas de operarios y activar alertas cuando se superan umbrales de inclinación o alcance, aprovechando la cabeza de pose y el NMS por clase.
- Investigación en visión por computador con JAX: al estar implementado en Equinox y validado numéricamente frente a PyTorch, sirve como referencia para estudiar diferencias de precisión entre frameworks y para integrarse en pipelines de entrenamiento diferenciables en JAX.
- Prototipado de aplicaciones de realidad aumentada o animación: los keypoints estimados pueden alimentar rigs esqueléticos simplificados en demos interactivas, dado el tamaño de 242,5 MB del checkpoint y la carga verificada por SHA-256.
- Evaluación de robustez de conversiones de modelos: el registro de validación incluido en `config.json` (replay en doble precisión, diferencias en float32 y deriva de fusión) permite auditar la fidelidad de la conversión como caso de estudio metodológico.
- Integración en servicios de inferencia sobre aceleradores: los argumentos `dtype=` y `device=` de Meristax permiten cargar los pesos directamente en un acelerador JAX, útil para desplegar servicios de pose en backend con TPU o GPU sin reescribir el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de validación numérica documentado es la comparación frente a la implementación PyTorch de referencia: error máximo absoluto de 0,00312 y error medio absoluto de 0,000116.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 60,59 millones de parámetros en float32 (unos 242,5 MB de pesos) el requisito de memoria es moderado, aunque las activaciones a 640 × 640 y el cuello CSP-PAFPN elevan el consumo real.
- GPU recomendadas: no disponibles en la documentación; al ser un modelo JAX/Equinox es compatible con aceleradores soportados por JAX (GPU NVIDIA con CUDA, TPU), aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, pero no hay confirmación oficial en la información disponible.
- Opciones de despliegue: Meristax (`meristax.from_pretrained` o `meristax.vision.models.libreyolo26_xl_pose`); no se mencionan llama.cpp, Ollama, vLLM ni TGI, que no aplican a un modelo de visión JAX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-xl-pose | 60.594.693 | no aplica (visión) | Validación numérica frente a PyTorch: error máx. 0,00312 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| LibreYOLO/LibreYOLO26xl-pose (upstream) | no disponible en la información | no aplica (visión) | Referencia de la conversión | Apache 2.0 | Hugging Face |
| Otros modelos de pose (p. ej. familias YOLO de pose) | no disponible | no aplica (visión) | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo upstream, del que esta publicación es una conversión fiel a JAX/Equinox. No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otras familias de estimación de pose.

## Limitaciones y advertencias

- No se han publicado benchmarks ni métricas de precisión (AP, OKS) en la información disponible, por lo que el rendimiento real en tareas de pose no está verificado.
- Alucinación: al ser un modelo de visión para keypoints, el riesgo se manifiesta como detecciones espurias o puntos clave mal localizados; no se documentan umbrales de confianza recomendados.
- Sesgos conocidos: no disponibles; el modelo hereda los posibles sesgos de los datos de entrenamiento de LibreYOLO26, sobre los que no hay información.
- Limitaciones de idioma: no aplica directamente, pero no se especifican idiomas ni regiones de datos.
- Restricciones de licencia: Apache 2.0 heredada de LibreYOLO26; los términos pueden cambiar upstream, por lo que conviene consultar la versión vigente antes de uso comercial. No es una publicación oficial de los autores originales y no implica su respaldo.
- Requisito de compatibilidad: es necesario usar Meristax con soporte de LibreYOLO26; la carga está pensada para un único ejemplo no batcheado y requiere `jax.vmap` para lotes.
- Repositorio sin tracción: 0 descargas y 0 likes en la fecha de consulta, sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-xl-pose
- Upstream en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-pose
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25725781
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Apache 2.0 de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
