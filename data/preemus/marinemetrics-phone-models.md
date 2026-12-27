# Preemus/marinemetrics-phone-models

## Resumen

MarineMetrics phone models es un conjunto de ficheros ONNX derivados del modelo de vision-lenguaje BioCLIP 2.5 Huge (imageomics/bioclip-2.5-vith14), publicado por el usuario Preemus. Su objetivo es permitir la identificacion de especies de peces de Hawaii directamente en el telefono movil, sin enviar fotografias a ningun servidor. El paquete incluye la parte de imagen de BioCLIP cuantizada a 8 bits junto con vectores de referencia ya calculados para 508 especies de peces de Hawaii.

El modelo resuelve un problema de clasificacion de imagenes zero-shot: dada una foto recortada de un pez, se obtiene un vector de imagen que se compara por similitud coseno con los 508 vectores de especies precalculados, devolviendo un ranking de nombres cientificos. La relevancia actual radica en que demuestra un flujo de despliegue en dispositivo (on-device) reproducible y verificable, con ficheros versionados por etiquetas y comprobacion de integridad SHA-256.

El repositorio ocupa 0,6 GB y la pieza principal es image_int8.onnx (639.806.186 bytes). Los pesos no se han reentrenado: son una conversion cuantizada del modelo base, publicada bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder transformer ViT-H/14 (parte de imagen de BioCLIP 2.5 Huge) |
| Parametros totales | No disponible (el repositorio solo publica el fichero cuantizado de 639.806.186 bytes) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada de 224 x 224 px) |
| Tipos de cuantizacion | Peso de 8 bits (int8) para el encoder de imagen; vectores de especie en 16 bits (f16) |
| Idiomas soportados | No disponible (la salida son nombres cientificos y comunes en anglais/cientifico de las 508 especies) |
| Licencia | MIT |
| Formato de pesos | ONNX (image_int8.onnx), vectores en hawaii.f16, metadatos en hawaii.json y preprocess.json |

Otros datos del paquete:

- `image_int8.onnx`: 639.806.186 bytes, parte de imagen con pesos de 8 bits.
- `hawaii.f16`: 1.040.384 bytes, matriz de 508 x 1024 vectores de especie en 16 bits.
- `hawaii.json`: 45.625 bytes, nombre cientifico, nombre comun y familia en el mismo orden.
- `preprocess.json`: 273 bytes, tamano de imagen, media y desviacion estandar.
- Modelo base: imageomics/bioclip-2.5-vith14 (relacion: quantized).

## Arquitectura y entrenamiento

La arquitectura corresponde a un encoder de vision de tipo Vision Transformer con patch de 14 (ViT-H/14) procedente de BioCLIP 2.5 Huge, un modelo de aprendizaje contrastivo jerarquico para biologia. El repositorio no entrena ningun modelo nuevo: realiza una conversion a ONNX con cuantizacion de pesos a 8 bits del encoder de imagen y precalcula los vectores de texto de 508 especies de peces de Hawaii.

El entrenamiento original de BioCLIP 2.5 se describe en la model card como aprendizaje contrastivo jerarquico a escala (BioCLIP 2: Emergent Properties from Scaling Hierarchical Contrastive Learning, NeurIPS 2025) y el modelo se construye con OpenCLIP. No se dispone en la informacion proporcionada del numero de tokens, composicion del dataset, ni del uso de RLHF o DPO. La lista de especies se selecciona a partir de observaciones de grado de investigacion en Hawaii registradas en iNaturalist.

No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; la innovacion practica es el flujo de despliegue: ficheros versionados por etiquetas (v1, v2, ...), comprobacion de tamano y SHA-256 en cada descarga y ejecucion local sin envio de datos.

## Capacidades

- Clasificacion zero-shot de imagenes: recibe una foto RGB recortada del pez, redimensionada por el lado corto a 224 px y recorte central de 224 x 224, y devuelve un vector de imagen.
- Identificacion de especies mediante similitud coseno frente a 508 vectores de especies de peces de Hawaii.
- Devuelve ranking ordenado de especies; la model card reporta que la primera sugerencia acierta el 68 % de las veces y entre las cinco primeras el 91 %.
- Salida con nombre cientifico, nombre comun y familia, presentes en hawaii.json en el mismo orden que los vectores.
- Ejecucion local en telefono movil mediante ONNX, sin conectividad requerida para la inferencia.
- Verificacion de integridad de ficheros (tamano y SHA-256) en la descarga de cada etiqueta de version.
- No dispone de tool calling, ni de capacidades de agente, ni de generacion de texto libre, ni de razonamiento multimodal conversacional.

## Casos de uso

- Identificacion de peces en campo sin cobertura: una app movil carga image_int8.onnx y hawaii.f16 y calcula la similitud coseno localmente, de modo que un buceador o pescador puede obtener sugerencias de especie sin enviar fotos a ningun servidor.
- Censos ciudadanos en Hawaii: validacion asistida de observaciones de iNaturalist, proponiendo especies candidatas al usuario antes de la revision manual, lo que puede acelerar el etiquetado de fotos de peces.
- Biologia marina educativa: aplicaciones de aula que muestran las cinco especies mas probables y sus familias para ensenar taxonomia de ictiofauna local.
- Investigacion en camara trampa submarina: procesado por lotes de imagenes capturadas por estaciones de camaras, calculando vectores y comparandolos contra los 508 perfiles para filtrar eventos y centrar la revision humana en candidatos.
- Monitorizacion de biodiversidad con privacidad: despliegue en dispositivos de bajo consumo donde no se permite subir imagenes a la nube, ejecutando inferencia ONNX de 8 bits localmente.
- Prototipo de control de especies invasoras: alerta temprana en la app cuando la especie candidata coincide con una lista de especies invasoras predefinida, con la debida confirmacion humana.
- Evaluacion de calidad de modelos en dispositivo: comparar resultados de la version int8 ONNX frente al modelo base para decidir si la cuantizacion es aceptable en un producto.

## Benchmarks y rendimiento

Rendimiento reportado por el autor sobre 1.396 fotos de 491 especies de Hawaii procedentes de iNaturalist y revisadas manualmente, eligiendo entre los 508 nombres:

| Metrica | Valor |
|---|---|
| Primera sugerencia correcta | 68 % |
| Correcta entre las cinco primeras | 91 % |

Nota del autor: algunas de estas fotos pueden estar tambien en los datos de entrenamiento del modelo original, por lo que fotos nuevas pueden puntuar mas bajo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es de clasificacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ONNX pesa 639,8 MB y los vectores 1,04 MB; en el telefono no se requiere VRAM, sino memoria de trabajo suficiente para cargar aproximadamente 0,6 GB de pesos int8.
- GPU recomendadas: no disponible en la informacion proporcionada; por arquitectura ViT-H/14 y cuantizacion int8, es esperable que funcione en GPU de consumo (por ejemplo, RTX 4090 o superiores) y en aceleradores de movil con soporte ONNX, pero la informacion no especifica valores medidos.
- Cabe en consumer GPU: si, dado el tamano del fichero ONNX, aunque no se aportan cifras de latencia ni throughput.
- Opciones de despliegue: ONNX Runtime (la libreria declarada es onnx); el flujo descrito es la descarga de ficheros versionados desde etiquetas y la ejecucion local en la app movil.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarineMetrics phone models (este) | 0,6 GB en ONNX int8 (solo encoder de imagen) | Entrada 224 x 224 px | 68 % top-1 y 91 % top-5 sobre 1.396 fotos de Hawaii | MIT | Hugging Face: Preemus/marinemetrics-phone-models |
| BioCLIP 2.5 Huge (imageomics/bioclip-2.5-vith14) | No disponible | No disponible | No disponible, es el modelo base del cual se cuantiza | MIT | Hugging Face: imageomics/bioclip-2.5-vith14 |
| Otros modelos de clasificacion zero-shot de imagenes (p. ej. CLIP o OpenCLIP) | No aplica a este caso; no disponible | Variable | No disponible para peces de Hawaii | Variable | No disponible en la informacion |

La comparacion principal es entre este paquete cuantizado para movil y su modelo base BioCLIP 2.5 Huge: el paquete reduce el peso a 0,6 GB y anade vectores y metadatos de 508 especies de Hawaii, pero no se proporcionan cifras comparativas de rendimiento entre ambos.

## Limitaciones y advertencias

- Sesgo geografico y taxonomico: el sistema solo conoce 508 especies de peces de Hawaii; un pez de fuera de esa lista recibe igualmente el nombre mas parecido de la lista, lo que puede producir etiquetas erroneas.
- Riesgo de alucinacion de etiquetas: el modelo no dice "no lo se"; siempre devuelve el nombre mas cercano, por lo que el resultado debe tratarse como sugerencia para confirmacion humana.
- Sesgo de evaluacion: parte de las fotos de la evaluacion pueden estar en los datos de entrenamiento del modelo original; las cifras de 68 % y 91 % pueden sobreestimar el rendimiento en fotos nuevas.
- Dependencia de un recorte previo: la entrada debe ser una foto RGB recortada al pez, con el lado corto a 224 px y recorte central 224 x 224; un recorte deficiente degradara la identificacion.
- Idioma: la salida son nombres cientificos y comunes; no hay soporte verificado de nombres en castellano ni otros idiomas.
- Restricciones de licencia: MIT, igual que el modelo base, permite uso comercial con atribucion; se recomienda citar a los autores de BioCLIP 2.5 y BioCLIP 2.
- Fiabilidad de versiones: las etiquetas publicadas (v1, v2, ...) no se modifican; la app debe comprobar tamano y SHA-256 de cada fichero para evitar corrupcion o manipulacion.
- Sin datos sobre latencia, consumo de bateria o rendimiento en dispositivos concretos, elementos clave antes de un despliegue en produccion en moviles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Preemus/marinemetrics-phone-models
- Modelo base BioCLIP 2.5 Huge: https://huggingface.co/imageomics/bioclip-2.5-vith14
- DOI de BioCLIP 2.5 Huge, Gu et al. (2026): https://doi.org/10.57967/hf/10131
- BioCLIP 2: Emergent Properties from Scaling Hierarchical Contrastive Learning (NeurIPS 2025), Gu et al.
- OpenCLIP: https://github.com/mlfoundations/open_clip
- iNaturalist: https://www.inaturalist.org
