# thefynnbe/xenopus-stardist3d-nuclei

## Resumen

StarDist 3D Xenopus mucociliary epithelium nuclei es un modelo de segmentacion de instancias de nucleos en pilas confocales 3D de epitelio mucociliar de Xenopus, etiquetado con H2B-RFP. El modelo original es un VollSeg StarDist 3D desarrollado por V. Kapoor (Tolonen et al., Molecular Systems Biology, 2026) a partir del metodo StarDist de Weigert et al. (WACV 2020), y esta ficha corresponde a un reempaquetado para bioimage.io realizado por Fynn Beuttenmueller, con exportacion a ONNX y post-procesado StarDist.

La relevancia practica radica en que permite segmentar nucleos en imagenes de microscopia de fluorescencia en vivo de forma reproducible y ligera (4,79 MB), con entrada de tamano dinamico y salida de etiquetas de instancia directamente consumible en pipelines de analisis de bioimagenes. La arquitectura concreta de la red no se detalla en la informacion disponible, mas alla de que sigue el paradigma StarDist de poliedros star-convexos para deteccion y segmentacion 3D.

El paquete se distribuye como recurso bioimage.io compatible con `bioimageio.spec` (>= 0.5.12.0) y `bioimageio.core` (>= 0.11.0), bajo licencia BSD 3-Clause. No es un modelo de lenguaje: no tiene parametros en el sentido de un LLM ni ventana de contexto textual, por lo que las filas correspondientes de la tabla tecnica se indican como no disponibles o no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal StarDist 3D (poliedros star-convexos) sobre VollSeg; topologia interna no disponible |
| Parametros totales | no disponible (tamano de modelo 4,79 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del repositorio) |
| Licencia | BSD 3-Clause |
| Formato de pesos | ONNX (exportado desde Keras HDF5) |
| Entrada | Pila confocal 3D monocanal, ejes `batch, z, y, x, channel`; forma `None x min=8 step=4 x min=128 step=8 x min=128 step=8 x 1`; `float32` |
| Salida | Etiquetas de instancia de nucleos (`int32`), 0 = fondo, tras supresion de no maximos StarDist 3D |
| Tamano de vóxel esperado | ~2,0 x 0,69 x 0,69 um (z, y, x) |
| Libreria | bioimageio |

## Arquitectura y entrenamiento

El modelo sigue el enfoque StarDist para microscopia 3D: deteccion de objetos mediante poliedros star-convexos y segmentacion de instancias mediante supresion de no maximos. El paquete exporta los pesos a ONNX con entrada de tamano dinamico y aplica el post-procesado StarDist 3D para generar las etiquetas de instancia. La arquitectura interna de la red (capas, profundidad, canales) no se especifica en la informacion disponible.

Los datos de entrenamiento y el procedimiento de entrenamiento no estan documentados en la model card (aparecen como "missing"). El unico dato de entrenamiento disponible es el framework original, Keras HDF5. El modelo procede de un VollSeg StarDist 3D entrenado por V. Kapoor en el contexto del trabajo de Tolonen et al. (2026) sobre morfodinamica unicelular en la diferenciacion del epitelio mucociliar. Esta version concreta fue reempaquetada por un asistente de IA (Claude, Anthropic) por encargo de Fynn Beuttenmueller y no ha sido revisada por los autores originales.

## Capacidades

- Segmentacion de instancias de nucleos en pilas confocales 3D de fluorescencia (H2B-RFP).
- Entrada de tamano dinamico en los ejes z, y, x, con minimos y pasos definidos en la especificacion.
- Salida directa de etiquetas de instancia (`int32`) listas para analisis cuantitativo.
- Integracion con el ecosistema bioimage.io mediante `bioimageio.core` (Python) y la CLI de `bioimageio`.
- Ejecucion via ONNX, lo que facilita el despliegue en distintos entornos.
- No dispone de tool calling, modo thinking, capacidades de agentes ni procesamiento de lenguaje natural.

## Casos de uso

- Segmentacion de nucleos en imagenes confocales en vivo de epitelio mucociliar de Xenopus: el modelo recibe la pila 3D monocanal y devuelve etiquetas de instancia, adecuado por su entrenamiento especifico en este tipo de muestras y marcador H2B-RFP.
- Analisis de morfodinamica celular: permite contar y localizar nucleos a lo largo del tiempo para estudios de diferenciacion, aprovechando la salida de etiquetas por instancia.
- Pipelines reproducibles de bioimagenes: al estar empaquetado como recurso bioimage.io, se integra en flujos de `bioimageio.core` para procesar lotes de pilas con una identificacion de recurso estable.
- Control de calidad en adquisicion: la segmentacion rapida de nucleos puede usarse para verificar que las pilas confocales contienen celulas correctamente etiquetadas antes de experimentos costosos.
- Cuantificacion de densidad y distribucion espacial de nucleos: las etiquetas de instancia permiten calcular recuentos y posiciones en el volumen de la muestra.
- Prototipado en entornos con recursos limitados: el modelo pesa 4,79 MB y se exporta a ONNX, lo que facilita su ejecucion en estaciones de trabajo sin GPU de gran capacidad.
- Analisis comparativo entre condiciones experimentales: al aplicar el mismo modelo a distintas pilas, se obtienen etiquetas consistentes para comparar morfologia y numero de nucleos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo pesa 4,79 MB, por lo que la huella de memoria es pequena, pero no se especifica el consumo durante la inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamano del modelo es plausible que quepa en GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: `bioimageio.core` (Python, >= 0.11.0) y CLI de `bioimageio`; ejecucion via ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| thefynnbe/xenopus-stardist3d-nuclei | StarDist 3D (ONNX, bioimage.io) | 4,79 MB | BSD 3-Clause | Hugging Face (este repo) | Reempaquetado con entrada dinamica y post-procesado StarDist |
| KapoorLabs-Copenhagen/xenopus-stardist3d-nuclei-mari | VollSeg StarDist 3D original | no disponible | no disponible | Hugging Face | Modelo base del que deriva este paquete |
| StarDist 3D generico (Weigert et al., WACV 2020) | StarDist 3D | no disponible | no disponible | Publicacion y codigo | Metodo de referencia, no un modelo concreto entrenado para Xenopus |

## Limitaciones y advertencias

- Sesgos por protocolo de imagen: el modelo esta entrenado para pilas confocales de fluorescencia con marcador H2B-RFP y un tamano de voxel concreto (~2,0 x 0,69 x 0,69 um); puede degradarse con otras modalidades o escalas.
- Sesgo por tipo celular y especie: entrenado en epitelio mucociliar de Xenopus; la generalizacion a otros tejidos u organismos no esta validada.
- Riesgo de sobreconfianza: los resultados deben validarse en el conjunto de datos del usuario antes de usarlos en produccion.
- No apto para fines diagnosticos segun las advertencias de la model card.
- Restricciones de licencia: BSD 3-Clause permite uso comercial con atribucion y sin endoso; revisar las condiciones de la licencia original del modelo base.
- El paquete fue generado por un asistente de IA y no ha sido revisado por los autores originales, lo que anade un riesgo de empaquetado no verificado.
- Datos de entrenamiento no documentados, lo que limita la evaluacion de su dominio de aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/thefynnbe/xenopus-stardist3d-nuclei
- Modelo base: https://huggingface.co/KapoorLabs-Copenhagen/xenopus-stardist3d-nuclei-mari
- Repositorio VollSeg: https://github.com/Kapoorlabs-CAPED/KapoorLabs-VollSeg
- Paper Tolonen et al. (2026): https://www.doi.org/10.1038/s44320-026-00212-x
- Paper StarDist 3D (Weigert et al., WACV 2020): https://www.doi.org/10.1109/WACV45572.2020.9093435
- Documentacion bioimageio.core: https://bioimage-io.github.io/core-bioimage-io-python/latest/get-started
- Informes de compatibilidad bioimage.io: https://bioimage-io.github.io/collection/latest/compatibility/#compatibility-by-resource
- Perfil del autor original: https://github.com/kapoorlab
- Licencia BSD 3-Clause: https://spdx.org/licenses/BSD-3-Clause.html
