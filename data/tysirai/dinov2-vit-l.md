# tysirai/DINOv2-ViT-L

## Resumen

tysirai/DINOv2-ViT-L es un modelo alojado (`hosted`) publicado por TysirAI el 23 de diciembre de 2026, con la tarea declarada `medical/retina/embedding`. No es un modelo entrenado desde cero: empaqueta el codigo de inferencia y referencia los pesos originales de DINOv2 ViT-L/14 (checkpoint de `timm` `vit_large_patch14_dinov2.lvd142m`) desde su repositorio externo, de modo que el repo de TysirAI ocupa 0.0 GB y los pesos no se copian en el.

Su funcion es extraer un vector de caracteristicas de 1.024 dimensiones por imagen a partir de imagenes de retina, devolviendo el token de clase (CLS) tras la normalizacion final. La utilidad principal es servir de linea base: el propio autor indica que es un modelo que no ha visto ninguna imagen de retina, por lo que permite medir cuanto aporta el preentrenamiento en retina de los otros encoders de la familia TysirAI.

Su relevancia ahora es metodologica y de infraestructura: expone una interfaz muy simple (entrada `images`, salida `features` de forma `(B, F)`) con fidelidad verificada frente al checkpoint original de `timm` (diferencia de 0.0e+00 en 8 imagenes sinteticas de 256 x 320), bajo licencia Apache-2.0 y con la advertencia explicita de uso solo en investigacion, no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 (Vision Transformer, DINOv2), patch de 14, backbone de `timm` `vit_large_patch14_dinov2.lvd142m` |
| Parametros totales | no disponible en la informacion proporcionada (backbone ViT-L/14 de DINOv2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de 224 x 224 (la embedding posicional de 518 x 518 se interpola a 224 x 224 en cada llamada via `dynamic_img_size` de `timm`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: no publicos |
| Formato de pesos | safetensors (pesos originales referenciados en `timm/vit_large_patch14_dinov2.lvd142m`; el repo propio no almacena pesos) |
| Dimension de la salida | 1.024 (token de clase tras la ultima normalizacion) |
| Interfaz | entrada `images` (image); salida `features` como `Tensor(B, F)` |
| Libreria | `tysirai` |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer grande con patch de 14 píxeles (ViT-L/14) de la familia DINOv2 descrita por Oquab et al. (DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024). Se usa el checkpoint de `timm` entrenado sobre LVD-142M, un conjunto de imagenes naturales, en regimen de aprendizaje auto-supervisado sin etiquetas. La embedding posicional original de 518 x 518 se interpola dinamicamente al tamano de entrada utilizado (224 x 224 por defecto en el ejemplo), gracias a la opcion `dynamic_img_size` de `timm`.

No hay en la informacion disponible datos sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni sobre fases de ajuste fino con datos de retina. El dato clave es que este encoder no ha visto imagenes de retina: su papel en la coleccion es actuar como control o linea base frente a los encoders que si incorporan preentrenamiento de retina. La fidelidad numerica declarada frente al original `timm` es de 0.0e+00 en 8 imagenes sinteticas de 256 x 320 con la misma transformacion, y el conjunto de fidelidad fija `atol` 0.001 y `rtol` 0 para la salida `features`.

## Capacidades

- Extraccion de caracteristicas de imagen: devuelve un vector de 1.024 dimensiones por imagen (token CLS normalizado).
- Representaciones visuales de proposito general: al derivar de DINOv2, el espacio de caracteristicas es util para similitud, recuperacion, clasificacion lineal y agrupamiento.
- Procesamiento por lotes: la interfaz acepta tensores de forma `(B, 3, H, W)` y devuelve `(B, F)`.
- Resolucion ajustable por interpolacion de la embedding posicional (funcionalidad heredada de `timm`).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multimodal: la salida es exclusivamente un tensor de caracteristicas.
- No dispone de modo de «thinking» ni de ningun mecanismo de razonamiento explicito.

## Casos de uso

- Linea base en estudios de preentrenamiento de retina: ejecutar este encoder sobre el mismo conjunto de imagenes de retina que los encoders especializados y comparar distancias y rendimiento aguas abajo para cuantificar el beneficio del preentrenamiento especifico de dominio.
- Recuperacion de imagenes de fondo de ojo por similitud: indexar los vectores de 1.024 dimensiones de un archivo de retinografias y buscar vecinos mas cercanos para casos similares.
- Clasificacion lineal sobre caracteristicas congeladas: entrenar una regresion logistica sobre los `features` para tareas de investigacion (por ejemplo, deteccion de retinopatia en protocolos de validacion cruzada) y medir el margen frente a encoders especializados.
- Agrupamiento y analisis exploratorio de datasets medicos: agrupar retinografias sin etiquetas con k-means o UMAP sobre las caracteristicas para detectar duplicados, sesgos de adquisicion o subpoblaciones.
- Validacion de calidad de pipelines de extraccion: al reproducir el checkpoint original de `timm` con fidelidad 0.0e+00, sirve como referencia para comprobar que una instalacion de `timm` o un preprocesado concreto no introduce diferencias numericas.
- Evaluacion de sesgo de dominio en representaciones visuales: comparar la distribucion de caracteristicas de imagenes naturales y de retina para caracterizar el desplazamiento de dominio de un modelo no expuesto a retina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un ViT-L/14, los pesos en precision completa rondan los 1,2 GB, pero la informacion proporcionada no incluye cifras de memoria ni de cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada. El ejemplo de la model card ejecuta la inferencia directamente sobre tensor de imagen de PyTorch, sin requisitos de acelerador declarados.
- Cabeza en GPU de consumo: no disponible. No se especifica si el modelo esta pensado para tarjetas de consumo.
- Opciones de despliegue: el modelo se carga con `tysirai.load("hf://tysirai/DINOv2-ViT-L@v1")`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota de despliegue: los pesos se resuelven en tiempo de ejecucion desde el repositorio externo `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1cafbf45415e77074bb0cb42dba76c8684a`, por lo que la inferencia requiere acceso a `huggingface.co` y ese commit concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/DINOv2-ViT-L | no disponible (ViT-L/14) | imagen, 224 x 224 por defecto (interpolada desde 518) | sin benchmarks publicados; fidelidad 0.0e+00 frente a `timm` | Apache-2.0 | repo de TysirAI, pesos externos en `timm` |
| `timm/vit_large_patch14_dinov2.lvd142m` | no disponible en la informacion | imagen, `dynamic_img_size` | referencia original | Apache-2.0 | Hugging Face (`timm`) |
| Encoders de retina de la familia TysirAI | no disponible | no disponible | no disponible; comparados frente a esta linea base | Apache-2.0 (codigo y pesos) | Hugging Face (`tysirai`) |

Los unicos terminos de comparacion presentes en la informacion proporcionada son el checkpoint original de `timm`, del que este modelo deriva y al que iguala numericamente, y los encoders de retina de TysirAI, para los que este modelo actua como linea base sin exposicion a imagen de retina.

## Limitaciones y advertencias

- Uso solo en investigacion: el autor indica explicitamente «Research use only; not for diagnosis». No debe emplearse como salida diagnostica.
- No ha visto imagenes de retina: sus caracteristicas no estan adaptadas al dominio y su rendimiento en tareas de retina sera inferior al de encoders con preentrenamiento especifico.
- Sin benchmarks: no hay metricas publicadas en la informacion disponible que respalden el rendimiento aguas abajo.
- Dependencia de pesos externos: el repo no contiene los pesos; la inferencia depende de descargar el archivo de `timm/vit_large_patch14_dinov2.lvd142m` en un commit concreto, lo que anade un punto de fallo en produccion.
- Interpolacion de la embedding posicional: al interpolar de 518 x 518 a 224 x 224, las caracteristicas dependen del tamano de entrada y de la transformacion aplicada; las comparaciones deben usar el mismo preprocesado.
- Licencia: codigo y pesos bajo Apache-2.0, pero los datos de entrenamiento no son publicos, lo que limita el rastreo completo de linaje.
- Sin datos de idiomas ni componente de texto: no es utilizable para tareas que requieran entrada o salida textual.
- Riesgo de interpretacion clinica: al no tratarse de un encoder adaptado a retina ni validado en poblacion clinica, cualquier uso medico requiere validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L
- Checkpoint original de `timm`: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Paper de DINOv2: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024
- Codigo original: https://github.com/facebookresearch/dinov2
- Ejemplo de imagen de entrada (retina) y su licencia: https://github.com/tysirai/examples/blob/samples-v1/samples/retina/normal.jpg y https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Archivo de pesos referenciado: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
