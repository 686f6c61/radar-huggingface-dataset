# Svenofm/image-cloner-vast

## Resumen

Image Cloner es un repositorio de Hugging Face publicado por el usuario Svenofm que no contiene pesos de un modelo en sentido estricto, sino un pipeline de generacion y clonacion de imagenes empaquetado como imagen de contenedor para despliegue en GPUs alquiladas (RunPod y similares). El flujo combina Qwen-Image 2512 en cuantizacion GGUF Q4, un adaptador DiffSynth-Canny para control estructural, un LoRA de tipo Lightning para acelerar la inferencia y, como paso final, un detalle de rostros mediante Z-Image-Turbo. La base declarada es el repositorio `aiorbust/synthid-bypasser`, con ComfyUI v0.7.0 y Torch cu124.

El objetivo declarado es clonar o reproducir imagenes de entrada aplicando control de bordes (Canny) sobre un modelo de difusion de gran tamano, con un refinado posterior de caras. No se trata de un modelo entrenado por el autor, sino de una orquestacion de modelos de terceros dentro de una plantilla de ComfyUI preconfigurada.

La relevancia es limitada desde el punto de vista de la investigacion: el repositorio tiene 0 descargas, 0 likes, un tamano de 0.0 GB (es decir, no aloja pesos) y no publica model card tecnica, licencia ni resultados. Su interes es practico para quien quiera replicar un entorno de generacion de imagenes controlado por bordes en una GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de difusion basado en Qwen-Image 2512 con LoRA Lightning y adaptador DiffSynth-Canny; detalle facial con Z-Image-Turbo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | GGUF Q4 para el modelo base |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no aloja pesos; el contenedor descarga modelos de terceros (29 GB segun la model card) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Describe una imagen de sistema con ComfyUI v0.7.0 y Torch cu124 sobre la que se monta un grafo de generacion de imagenes: Qwen-Image 2512 cuantizado a GGUF Q4 como modelo de difusion principal, DiffSynth-Canny como controlador estructural a partir de mapas de bordes, un LoRA Lightning para reducir el numero de pasos de muestreo y Z-Image-Turbo como refinador de detalle facial en una segunda etapa. La base es el repositorio `aiorbust/synthid-bypasser`, que segun la model card corresponde a la misma imagen usada en RunPod.

No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO, porque el autor no entrena modelos. Tampoco se documentan innovaciones tecnicas propias mas alla de la combinacion del pipeline y del script de aprovisionamiento que descarga unos 29 GB de modelos y escribe un fichero de estado (`/workspace/IMAGE_CLONER_STATUS.txt`) cuando el entorno esta listo.

## Capacidades

- Generacion de imagenes a partir de un modelo de difusion de gran tamano (Qwen-Image 2512) en cuantizacion Q4.
- Clonacion o reproduccion de imagenes de referencia mediante control Canny (DiffSynth-Canny), que impone la estructura de bordes de la entrada.
- Aceleracion del muestreo mediante LoRA Lightning, pensada para reducir pasos de inferencia.
- Refinado de rostros en una segunda etapa con Z-Image-Turbo.
- Ejecucion por lotes: el workflow de ComfyUI se encola una vez por cada imagen presente en `/workspace/ComfyUI/input/inputspics`.
- Interfaz web de ComfyUI expuesta en el puerto 8188.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje; es exclusivamente un pipeline de imagen.
- Capacidades multilingues: no aplica.

## Casos de uso

- Prototipado de clonacion de imagenes con control de bordes: subir una imagen de referencia a la carpeta de entrada y lanzar el workflow para obtener una variante que conserva la estructura original, util para explorar variaciones de estilo sin perder la composicion.
- Generacion de variantes de producto: a partir de una foto con fondo neutro, usar Canny para mantener la silueta del objeto y generar distintas ambientaciones o materiales.
- Restauracion o mejora de retratos: el paso final con Z-Image-Turbo permite regenerar detalle facial en imagenes de baja resolucion manteniendo el encuadre original.
- Creacion de material para ilustracion y concept art: el pipeline permite iterar rapidamente sobre bocetos lineales, ya que el control Canny respeta el trazo de entrada.
- Evaluacion comparativa de modelos de difusion: al estar empaquetado como imagen reproducible con versiones fijas (ComfyUI v0.7.0, Torch cu124), sirve para comparar Qwen-Image Q4 frente a otras alternativas en igualdad de condiciones de hardware.
- Docencia y formacion en pipelines de difusion: el entorno preconfigurado evita el montaje manual de nodos y dependencias, lo que facilita demostrar el flujo Canny + LoRA + refinador en una sola sesion.
- Automatizacion por lotes en la nube: al ejecutarse sobre una instancia alquilada, se puede lanzar un conjunto de imagenes y recoger los resultados en `/workspace/ComfyUI/output/Image-Cloner/` para su posterior procesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU recomendada por el autor: RTX 4090 con 24 GB de VRAM.
- RAM minima indicada: 48 GB.
- Disco: 120 GB (la descarga de modelos ocupa unos 29 GB).
- GPU no soportadas: RTX 5090 y familia 50xx, porque la imagen no incluye soporte para Blackwell.
- Tiempo de aprovisionamiento: entre 5 y 15 minutos hasta que el fichero de estado indica "BEREIT".
- Despliegue: instancia GPU alquilada (RunPod u otra equivalente) con la imagen preconstruida; acceso a ComfyUI por el puerto externo 8188.
- VRAM estimada para otras configuraciones: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no publica parametros, licencia ni resultados que permitan una comparacion rigurosa con alternativas como FLUX.1, SDXL o el propio Qwen-Image sin cuantizar.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni documentacion tecnica: la model card es una guia de uso en aleman, no una ficha de modelo.
- No se declara licencia, lo que impide conocer las condiciones de uso comercial del pipeline y de los modelos de terceros que descarga.
- ComfyUI se expone sin autenticacion; el propio autor advierte que la instancia debe detenerse o eliminarse tras su uso.
- La cuantizacion GGUF Q4 del modelo base puede degradar la calidad respecto a los pesos completos; no se documenta el impacto.
- El pipeline depende de la descarga de unos 29 GB de modelos de terceros cuyas licencias no se detallan.
- El nombre del repositorio base (`synthid-bypasser`) sugiere un proposito de evadir marcas de agua; conviene verificar implicaciones legales y eticas antes de cualquier uso.
- No hay soporte para GPUs Blackwell (serie 50xx).
- Riesgo de alucinacion visual y de artefactos propios de la difusion, especialmente en rostros y texto dentro de la imagen; no se documentan mitigaciones.
- Ausencia total de metricas, evaluaciones o casos verificables: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Svenofm/image-cloner-vast
- Repositorio base citado por el autor: https://huggingface.co/aiorbust/synthid-bypasser
- ComfyUI (proyecto usado en el pipeline): https://github.com/comfyanonymous/ComfyUI
- DiffSynth-Studio (adaptador Canny): https://github.com/modelscope/DiffSynth-Studio
- Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
