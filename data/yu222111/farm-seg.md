# Yu222111/Farm-seg

## Resumen

ETTerra-ITS (ETTerra-V2), publicado en el repositorio `Yu222111/Farm-seg`, es un modelo de segmentacion de tierras agricolas orientado a teledeteccion que combina informacion a nivel de pixel, borde y objeto. El autor lo presenta como una solucion "synergistic pixel-, edge-, and object-level farmland extraction" con pesos convergidos y resultados declarados de 92,15 % mIoU en FarmSeg-VL, 82,91 % mIoU en AI4Boundaries y 86,40 % mIoU / 84,51 % IoU_fg en FGFD.

El repositorio no contiene solo pesos: incluye pesos de inicializacion de backbone (Swin Base y RetinaNet ResNet50-FPNv2), caches de embeddings de texto SigLIP generados con lo que el autor denomina "Qwen3.8-27B", archivos `.tar` con los datasets FGFD, AI4Boundaries y FarmSeg-VL con particiones train/val/test, y un notebook de Colab para A100 con un motor de sensibilidad de parametros y ablacion de modulos. El tamano total del repositorio es de 1,9 GB y la licencia es MIT.

Es relevante porque aborda una tarea concreta de teledeteccion (extraccion de parcelas agricolas) con un diseno multimodal vision-lenguaje y publica conjuntamente datos, caches y codigo de evaluacion, lo que facilita la reproducibilidad. No obstante, el modelo tiene 0 descargas y 0 likes, la model card es muy escueta y no se documentan arquitectura completa, parametros totales, contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card cita backbones Swin Base y RetinaNet ResNet50-FPNv2, y un componente vision-lenguaje con embeddings SigLIP; no se detalla la arquitectura completa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) para backbones; formato de los checkpoints convergidos no especificado |

## Arquitectura y entrenamiento

La model card describe un enfoque de extraccion de tierras agricolas que combina tres niveles de informacion: pixel, borde y objeto. El repositorio incluye pesos de inicializacion de dos backbones: `swin_base_patch4_window7_224.pth` (Swin Transformer Base con ventana de 7 y resolucion 224) y `retinanet_resnet50_fpn_v2_coco-5905b1c5.pth` (RetinaNet con ResNet50-FPNv2 preentrenado en COCO). El componente de lenguaje se apoya en caches de embeddings de texto SigLIP, generados con un modelo que el autor etiqueta como "Qwen3.8-27B", almacenados sin perdida para los conjuntos `fgfd`, `ai4` y `farm`.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El repositorio si incluye un notebook de Colab para A100 con un motor de sensibilidad de parametros (6 valores por parametro) y ablacion ortogonal de modulos, con reanudacion automatica de checkpoints en la nube (`colab_results/`), lo que sugiere que el autor realizo estudios controlados de ablacion, aunque los resultados no se transcriben en la model card.

## Capacidades

- Segmentacion de tierras agricolas a nivel de pixel, borde y objeto en imagenes de teledeteccion.
- Extraccion de parcelas agricolas con evaluacion mediante mIoU e IoU_fg.
- Procesamiento multimodal vision-lenguaje: uso de embeddings de texto SigLIP como guia o condicionamiento.
- Evaluacion en tres benchmarks: FarmSeg-VL, AI4Boundaries y FGFD.
- Ejecucion de estudios de sensibilidad de parametros y ablacion de modulos mediante el notebook incluido.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, tool calling, agentes ni multilingue.

## Casos de uso

- Monitorizacion agricola por satelite: el modelo segmenta parcelas agricolas en imagenes de teledeteccion, permitiendo calcular superficies cultivadas y detectar cambios en el uso del suelo a partir de las mascaras de pixel y objeto.
- Inventario catastral y subvenciones agrarias: la extraccion a nivel de objeto facilita delimitar parcelas individuales para verificar declaraciones de superficie en sistemas de ayuda al sector primario.
- Seguimiento de cambios en el uso del suelo: al comparar segmentaciones de la misma zona en distintas fechas se pueden identificar rotaciones de cultivos, abandono de parcelas o expansion agricola.
- Planificacion de recursos hidricos: la delimitacion de parcelas y su clasificacion permiten estimar superficies de regadio y apoyar la asignacion de agua en cuencas agricolas.
- Evaluacion de impacto ambiental: la segmentacion de tierras agricolas frente a zonas naturales sirve para cuantificar la presion sobre ecosistemas y elaborar informes de ocupacion del suelo.
- Investigacion en teledeteccion y vision por computador: el repositorio incluye datasets con particiones train/val/test y caches de embeddings, lo que permite reproducir experimentos, comparar metodos y realizar ablaciones controladas sobre A100.
- Validacion de modelos de segmentacion en produccion: los checkpoints convergidos y las tablas de resumen `benchmark_1217` permiten usar el modelo como referencia (baseline) frente a nuevos desarrollos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los mIoU declarados por el autor en la model card:

| Benchmark | Metrica | Valor |
|---|---|---|
| FarmSeg-VL | mIoU | 92,15 % |
| AI4Boundaries | mIoU | 82,91 % |
| FGFD | mIoU | 86,40 % |
| FGFD | IoU_fg | 84,51 % |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos, ni metricas adicionales (precisión, recall, F1, latencia).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (1,9 GB) incluye pesos, datasets y caches, por lo que no permite derivar directamente la VRAM necesaria.
- GPU recomendadas: el autor proporciona un notebook especificamente disenado para Google Colab con A100, lo que indica que una A100 (40 o 80 GB) es el entorno de referencia para entrenamiento y ablaciones.
- Encaje en GPU de consumo: no disponible. Los backbones Swin Base y RetinaNet ResNet50-FPNv2 son de tamano moderado y podrian ejecutarse en GPUs de consumo, pero no se confirma en la documentacion.
- Opciones de despliegue: no se documentan exportaciones a formatos de inferencia (ONNX, TensorRT, GGUF, vLLM, TGI, llama.cpp, Ollama). El unico flujo documentado es PyTorch con el notebook de Colab.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de segmentacion de tierras agricolas en teledeteccion (parametros, contexto, rendimiento, licencia y disponibilidad). Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- La model card es muy breve y no documenta arquitectura completa, numero de parametros, datos de entrenamiento ni proceso de entrenamiento, lo que dificulta evaluar el modelo con rigor.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin evidencia de adopcion ni validacion externa.
- Los resultados de mIoU son declarados por el autor y no se acompanan de comparativas ni de detalles del protocolo de evaluacion en la informacion disponible.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma o contexto.
- La licencia MIT permite uso comercial, pero al no especificarse las condiciones de los datasets incluidos (FGFD, AI4Boundaries, FarmSeg-VL) conviene verificar sus licencias originales antes de reutilizarlos en produccion.
- El modelo esta especializado en segmentacion de tierras agricolas en teledeteccion; no debe asumirse su utilidad en otras tareas de vision o lenguaje.
- La referencia a "Qwen3.8-27B" para generar los embeddings SigLIP no se acompana de enlaces ni version concreta, lo que limita la reproducibilidad de los caches.
- No se documentan formatos de despliegue en produccion ni requisitos de hardware mas alla del notebook para A100.

## Enlaces

- Hugging Face: https://huggingface.co/Yu222111/Farm-seg
- No se han encontrado en la informacion disponible otros enlaces (papers, blogs, repositorios o demos) adicionales al repositorio de Hugging Face.
