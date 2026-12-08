# opoeci6/vblis-anime-characters

## Resumen

vblis-anime-characters es un paquete de artefactos derivado de SmilingWolf/wd-vit-tagger-v3, publicado por el usuario opoeci6 para su aplicacion de busqueda local de imagenes VBLIS. No es un modelo de lenguaje ni un modelo generativo: es un extractor de caracteristicas visuales (vision transformer) recortado y cuantizado, acompanado de una cabeza de clasificacion lineal con 2.751 filas correspondientes a personajes de anime etiquetados en Danbooru, junto con un banco de 2.617 descriptores negativos y un fichero JSON con nombres y series.

El modelo base es un ViT de SmilingWolf entrenado para etiquetado de imagenes de anime (tagger), y este derivado elimina la capa final original para exponer un vector de 768 dimensiones por imagen de 448 x 448 pixeles. Sobre ese vector se aplica una sigmoide con los pesos de las filas de personajes, de modo que la puntuacion de cada personaje es `sigmoid(weight @ description + bias)`. El umbral operativo que usa VBLIS es 0,85.

Su relevancia es acotada pero concreta: permite reconocer aproximadamente 2.750 personajes populares de anime en local, sin enviar imagenes a ningun servicio externo, con un consumo de descarga de unos 181 MB y un repo total de 0,4 GB. La licencia Apache-2.0 facilita su redistribucion e integracion comercial, aunque las limitaciones temporales (catalogo cerrado a febrero de 2024) y de dominio (solo dibujos, no fotos) condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) derivado de SmilingWolf/wd-vit-tagger-v3, recortado tras el global average pool |
| Parametros totales | no disponible (el repo pesa 0,4 GB; los pesos se distribuyen en `vit.safetensors` en media precision y `vit.onnx`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 448 x 448 x 3) |
| Tipos de cuantizacion | pesos en half precision (safetensors) y grafo ONNX equivalente; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es linguistico); los nombres de personaje estan en ingles y chino simplificado parcial |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (timm), ONNX, NPZ (cabeza y negativos), JSON (metadatos) |

## Arquitectura y entrenamiento

La arquitectura es un vision transformer heredado de wd-vit-tagger-v3. Este derivado conserva el cuerpo del ViT y elimina la capa de clasificacion original; el resultado es un extractor que transforma una imagen de 448 x 448 en un vector de 768 numeros. El fichero `vit.onnx` corta el grafo tras el global average pool, con entrada `input` de forma N x 448 x 448 x 3 en orden BGR con valores 0-255 y salida `description` de forma N x 768. El fichero `vit.safetensors` mantiene los nombres de parametro de timm para uso en PyTorch.

Sobre ese vector se anade una cabeza lineal (`head.npz`) con 2.751 filas correspondientes a personajes y sus ids de etiqueta de Danbooru; la puntuacion de cada personaje se calcula como `sigmoid(weight @ description + bias)`. Ademas se incluye `negatives.npz` con 2.617 descriptores de imagenes de Danbooru usados como contraejemplos cuando VBLIS aprende un personaje nuevo a partir de imagenes del usuario. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO; al no ser un modelo generativo, esas tecnicas no aplican de la forma habitual.

## Capacidades

- Extraccion de caracteristicas visuales: convierte una imagen de 448 x 448 en un vector de 768 dimensiones.
- Reconocimiento de personajes de anime: 2.751 personajes etiquetados, con puntuacion por sigmoide y umbral operativo de 0,85.
- Busqueda local de imagenes por personaje dentro de la aplicacion VBLIS.
- Aprendizaje de personajes nuevos por parte del usuario: el banco de negativos permite ajustar un personaje a partir de unas pocas imagenes propias.
- Metadatos asociados: nombres en ingles, chino simplificado parcial, nombres alternativos de busqueda y serie de cada personaje (`characters.json`).
- Verificacion de integridad: la app comprueba SHA-256 de cada fichero descargado.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni generacion de texto, ni vision generalista fuera del dominio de dibujos de anime.

## Casos de uso

- Busqueda local de imagenes por personaje: dentro de VBLIS, el usuario activa "Find pictures by character" y el modelo puntua cada imagen contra los 2.751 personajes, devolviendo las que superan 0,85; todo ocurre en el equipo del usuario, sin subir imagenes.
- Organizacion de bibliotecas personales de fanart: catalogacion automatica de carpetas con miles de imagenes por personaje y serie, usando `characters.json` para agrupar y etiquetar.
- Etiquetado previo a entrenamiento de modelos propios: el vector de 768 dimensiones sirve como embedding para agrupar o filtrar imagenes antes de un fine-tuning.
- Aprendizaje de personajes no listados: el usuario muestra unas pocas imagenes de un personaje nuevo y VBLIS usa `negatives.npz` como contraejemplos para aprender un clasificador adicional.
- Filtrado en pipelines de curacion de datasets: descartar o separar imagenes por personaje antes de alimentar otros sistemas, con umbral ajustable.
- Moderacion o control de contenido en comunidades de fanart: deteccion de presencia de personajes concretos para politicas de publicacion, siempre que el contenido sea dibujo y no fotografia.
- Integracion en herramientas de escritorio: al exponerse como ONNX con entrada y salida bien definidas, puede embeberse en aplicaciones locales en C++, Python o via ONNX Runtime sin dependencia de la nube.

## Benchmarks y rendimiento

La model card reporta una evaluacion propia sobre 826 imagenes no vistas durante el entrenamiento: con umbral 0,85, el modelo encontro el 82% de los personajes listados y acerto el 97% de las veces. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje.

| Metrica | Valor | Condiciones |
|---|---|---|
| Recall de personajes listados | 82% | 826 imagenes no vistas, umbral 0,85 |
| Precision | 97% | 826 imagenes no vistas, umbral 0,85 |
| Tamano de descarga en VBLIS | ~181 MB | ficheros que descarga la app |
| Tamano del repo | 0,4 GB | total en Hugging Face |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,4 GB) y los pesos en half precision, el modelo cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el modelo es lo bastante pequeno para ejecutarse en GPUs integradas o incluso en CPU via ONNX Runtime.
- Cabe en GPU de consumo: si, incluidas GTX 1060, RTX 2060, RTX 3060 y superiores; tambien en Apple Silicon mediante ONNX Runtime o Core ML si se convierte.
- Opciones de despliegue: ONNX Runtime (via `vit.onnx`), PyTorch con timm (via `vit.safetensors`), y la propia aplicacion VBLIS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opoeci6/vblis-anime-characters | ViT recortado + cabeza lineal de personajes | no disponible (repo 0,4 GB) | 448 x 448 x 3 | Apache-2.0 | Hugging Face |
| SmilingWolf/wd-vit-tagger-v3 | ViT tagger de anime | no disponible | 448 x 448 x 3 | Apache-2.0 | Hugging Face |
| SmilingWolf/wd-vit-large-tagger-v3 | ViT tagger de anime (variante large) | no disponible | 448 x 448 x 3 | Apache-2.0 | Hugging Face |

La diferencia principal frente al modelo base es que este derivado elimina la cabeza original y la sustituye por una cabeza de 2.751 personajes, ademas de anadir negativos y metadatos para la app VBLIS. Frente a la variante large del tagger, este derivado prioriza tamano reducido y despliegue local. No se dispone de datos de rendimiento comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Catalogo cerrado a febrero de 2024: personajes nuevos o poco populares no aparecen; el usuario puede anadirlos manualmente en VBLIS.
- Entrenado solo con dibujos: no se espera un comportamiento sensato con fotografias, incluido cosplay.
- Los nombres en chino simplificado proceden en parte de Wikidata y Danbooru y en parte estan escritos a mano; pueden contener errores.
- El umbral de 0,85 es una decision operativa de VBLIS; con otros umbrales cambian precision y recall, y no se documentan curvas completas.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No se documentan sesgos especificos mas alla de los derivados del dataset de Danbooru y de la seleccion de personajes populares.
- Riesgo de falsos positivos en personajes visualmente similares o en estilos de dibujo alejados del dataset de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar `NOTICE` para conocer fuentes y cambios respecto al modelo base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opoeci6/vblis-anime-characters
- Modelo base: https://huggingface.co/SmilingWolf/wd-vit-tagger-v3
- Repositorio de la aplicacion VBLIS: https://github.com/opoeci6/VBLIS-vlm-based-local-image-search
