# Sainath001/crosscrop_aaai27_weights

## Resumen

CrossCrop es una coleccion de 42 checkpoints fine-tuneados que respaldan los resultados del articulo "CrossCrop: Domain Generalization of Stomatal Instance Segmentation for Agricultural Plant Phenotyping", aceptado en la track AI for Social Impact de AAAI-27. El trabajo aborda la segmentacion de instancias de estomas (poros microscopicos de las hojas) en micrografias de cultivos agricolas, un problema central para la fenotipificacion vegetal de alto rendimiento y el estudio de la respuesta estomatica al estres hidrico.

El repositorio no contiene un unico modelo, sino siete componentes de segmentacion entrenados con distintos frameworks (Mask R-CNN y Cascade Mask R-CNN via Detectron2, YOLO26x-Seg con Ultralytics, RF-DETR-Seg XLarge, SAM 3, Grounding DINO Swin-B y SAM 2.1 Hiera-L), cada uno con sus seeds y recetas de aumento de datos. Todos se fine-tunearon sobre IS-Train (147 micrografias de maiz) con una unica clase `stomata` y se seleccionaron sobre IS-Valid.

La relevancia del trabajo reside en la evaluacion de generalizacion de dominio: ningun checkpoint ha visto imagenes del dominio objetivo, y se mide su comportamiento en dominios de adquisicion distintos (otros cultivos, otras condiciones de microscopia). El repositorio ocupa 86,2 GB y esta pensado como material reproducible de benchmark, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de siete componentes: Mask R-CNN, Cascade Mask R-CNN, YOLO26x-Seg, RF-DETR-Seg XLarge, SAM 3, Grounding DINO (Swin-B) y SAM 2.1 Hiera-L |
| Parametros totales | No disponible (varia por checkpoint; el repositorio no publica recuentos por componente) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision) |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en el formato nativo de cada framework |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades de lenguaje) |
| Licencia | `crosscrop-per-model-licences`: licencia distinta por checkpoint (CC-BY-SA-3.0 en pesos de Mask R-CNN y Cascade Mask R-CNN, Apache-2.0 en codigo y en RF-DETR-Seg-xl, GDINO y SAM 2.1, AGPL-3.0 en YOLO26x-Seg, SAM License en SAM 3) |
| Formato de pesos | `.pth` (Detectron2, Ultralytics, SAM), `model.safetensors` (Grounding DINO via Transformers), formatos nativos de RF-DETR y SAM 3 |

## Arquitectura y entrenamiento

El repositorio agrupa checkpoints por componente y por receta de aumento de datos. Las cuatro recetas son `native_aug` (aumento propio de cada framework, receta del articulo, 23 carpetas), `common_aug` (volteo horizontal y vertical con p=0,5, saturacion x U(0,3; 1,7) y valor x U(0,6; 1,4) compartidos, 7 carpetas), `no_aug` (sin aumento, 6 carpetas; Grounding DINO no tiene carpeta aqui porque su receta ya no usa aumento de imagen) y `other_aug` (receta del articulo con un cambio: aumento fotometrico anadido en Mask R-CNN, HSV eliminado en YOLO26x-Seg, color jitter y greyscale aleatorio eliminados en SAM 2.1, 6 carpetas).

Todos los componentes se fine-tunearon sobre IS-Train (147 micrografias de maiz) con una unica clase `stomata` y se seleccionaron sobre IS-Valid. Los checkpoints de los resultados principales corresponden a seed 42 (Mask R-CNN, Cascade Mask R-CNN, Grounding DINO), seed 0 (YOLO26x-Seg), seed 123 (SAM 3, SAM 2.1) y seed sin fijar en RF-DETR-Seg XLarge; el resto son seeds extra y ablaciones. Cada carpeta incluye el checkpoint byte a byte identico al que genero las predicciones del repositorio de dataset, el codigo y la configuracion de entrenamiento en `training/`, la licencia heredada y un `run_meta.json` con run id, receta, seed, archivo de pesos, bytes, SHA-256 y sistemas evaluados. `weights_index.csv` indexa todos los checkpoints con su SHA-256 completo. El sistema G-DINO+SAM 2.1 combina Grounding DINO (Swin-B) para deteccion de cajas con SAM 2.1 Hiera-L para segmentacion; el sistema GTbox-SAM2.1 usa cajas ground-truth con SAM 2.1.

## Capacidades

- Segmentacion de instancias de estomas en micrografias de hojas de maiz y de otros cultivos del benchmark CrossCrop.
- Segmentacion binaria de una unica clase (`stomata`), sin categorias adicionales.
- Deteccion de cajas (Grounding DINO Swin-B) y segmentacion promptable a partir de cajas (SAM 2.1 Hiera-L, SAM 3).
- Segmentacion end-to-end con Mask R-CNN, Cascade Mask R-CNN, YOLO26x-Seg y RF-DETR-Seg XLarge.
- Evaluacion de generalizacion de dominio: cada checkpoint se entreno sin ver imagenes del dominio objetivo.
- Test-time zoom como tecnica de inferencia (cambia la entrada, no los pesos); sus predicciones estan en el repositorio de dataset bajo `predictions/tta/zoom/`.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Fenotipificacion vegetal de alto rendimiento: contar y medir estomas en micrografias de hojas para estimar densidad estomatica e indice estomatico, indicadores de respuesta a estres hidrico y eficiencia en el uso del agua.
- Investigacion agronomica comparativa: usar los checkpoints como linea base reproducible para medir cuanto degrada la segmentacion al cambiar de cultivo o de protocolo de microscopia, gracias a la separacion explicita entre dominio de entrenamiento y dominios objetivo.
- Seleccion de arquitectura en pipelines de vision agricola: comparar Mask R-CNN, Cascade Mask R-CNN, YOLO26x-Seg, RF-DETR-Seg XLarge y la combinacion G-DINO+SAM 2.1 sobre el mismo conjunto de entrenamiento y las mismas seeds para decidir que familia conviene desplegar.
- Estudio de sensibilidad a aumentos de datos: las recetas `native_aug`, `common_aug`, `no_aug` y `other_aug` permiten aislar el efecto del aumento (volteos, cambios fotometricos, HSV, color jitter) sobre la generalizacion entre dominios.
- Analisis de sesgo de area: el articulo reporta el sesgo de area a nivel de dataset (B) de G-DINO+SAM 2.1 por dominio, util para calibrar umbrales fijos en sistemas de segmentacion promptable.
- Reproducibilidad de resultados AAAI-27: cada checkpoint incluye SHA-256, configuracion de entrenamiento y las predicciones asociadas en el repositorio de dataset, lo que permite reejecutar la evaluacion sin reentrenar.
- Docencia y formacion en segmentacion de instancias: el conjunto de siete frameworks con codigo de entrenamiento incluido sirve como material didactico de segmentacion con Detectron2, Ultralytics, `rfdetr`, SAM y Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el articulo de AAAI-27 y las figuras del paper, pero no incluye tablas con valores numericos (mAP, IoU, sesgo de area) en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repositorio completo ocupa 86,2 GB, pero el requisito de inferencia depende del componente concreto (Mask R-CNN y Cascade Mask R-CNN son los mas ligeros; SAM 3, SAM 2.1 Hiera-L y RF-DETR-Seg XLarge son los mas exigentes).
- GPU recomendadas: no especificadas por el autor. Por tamano de los componentes, SAM 2.1 Hiera-L, SAM 3 y RF-DETR-Seg XLarge requieren GPU con memoria amplia (A100, H100 o RTX 4090); Mask R-CNN, Cascade Mask R-CNN y YOLO26x-Seg pueden ejecutarse en GPU consumer de gama media-alta.
- Cabe en GPU consumer: probablemente si para Mask R-CNN, Cascade Mask R-CNN y YOLO26x-Seg; no confirmado para SAM 3, SAM 2.1 Hiera-L y RF-DETR-Seg XLarge.
- Opciones de despliegue: Detectron2 (Mask R-CNN, Cascade Mask R-CNN), Ultralytics (YOLO26x-Seg), `rfdetr` (RF-DETR-Seg XLarge), codigo oficial de SAM 3 y SAM 2, y Hugging Face Transformers (Grounding DINO). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrossCrop (este repositorio) | No disponible por componente | No aplica | Segmentacion de instancias de estomas, generalizacion de dominio | Por checkpoint (CC-BY-SA-3.0, Apache-2.0, AGPL-3.0, SAM License) | Hugging Face, 42 checkpoints |
| SAM 2.1 Hiera-L (base) | No disponible en la informacion | No aplica | Segmentacion promptable generica | Apache-2.0 | Codigo oficial de Meta |
| SAM 3 (base) | No disponible en la informacion | No aplica | Segmentacion promptable generica | SAM License | Codigo oficial |
| Grounding DINO Swin-B (base) | No disponible en la informacion | No aplica | Deteccion open-vocabulary | Apache-2.0 | Hugging Face Transformers |

La comparativa relevante no es frente a otros modelos de estomas publicados, sino frente a los modelos base sobre los que se construyen los componentes: los checkpoints de CrossCrop son versiones fine-tuneadas de esos modelos sobre IS-Train, y el articulo los evalua precisamente para medir la degradacion al transferir a dominios no vistos.

## Limitaciones y advertencias

- Entrenados con solo 147 micrografias de maiz y una unica clase (`stomata`); no segmentan otras estructuras vegetales ni otras clases.
- Riesgo de degradacion en dominios no vistos: el propio diseno del benchmark mide esa caida, y la model card reporta sesgo de area a nivel de dataset en G-DINO+SAM 2.1, lo que indica que las predicciones no estan calibradas de forma uniforme entre dominios.
- Licencia heterogenea por checkpoint: YOLO26x-Seg es AGPL-3.0, SAM 3 usa la SAM License, Mask R-CNN y Cascade Mask R-CNN usan CC-BY-SA-3.0 en pesos; es imprescindible revisar la licencia del checkpoint concreto antes de un uso comercial.
- Algunas entradas de la model card contienen marcadores `TODO` sin confirmar (URL de proceedings, DOI del dataset, id del repositorio de codigo), por lo que los enlaces institucionales pueden cambiar.
- El repositorio no incluye un unico modelo listo para produccion: es una coleccion de checkpoints de investigacion con estructura de carpetas por componente, seed y receta, lo que exige trabajo de integracion.
- No se publican requisitos de hardware, latencias ni throughput, por lo que el dimensionamiento de un despliegue real requiere medicion propia.
- No hay informacion sobre sesgos demograficos (no aplica) ni sobre robustez frente a artefactos de microscopia distintos de los del benchmark.

## Enlaces

- Repositorio de pesos: https://huggingface.co/Sainath001/crosscrop_aaai27_weights
- Dataset CrossCrop: https://huggingface.co/datasets/Sainath001/CrossCrop
- Pagina del proyecto: https://gummi001.github.io/CrossCrop/
- Codigo: https://github.com/gummi001/CrossCrop
- DOI del repositorio: https://doi.org/10.57967/hf/12407
- Articulo (referencia arXiv en tags): arxiv:2606.03748, arxiv:2511.09554, arxiv:2511.16719
- Licencias por checkpoint: https://huggingface.co/Sainath001/crosscrop_aaai27_weights#licences
