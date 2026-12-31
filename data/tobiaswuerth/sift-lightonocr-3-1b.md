# tobiaswuerth/sift-lightonocr-3-1b

## Resumen

`tobiaswuerth/sift-lightonocr-3-1b` es un empaquetado en formato ONNX del modelo de OCR y vision-lenguaje `lightonai/LightOnOCR-3-1B` (revision `23d544085c886bbdace647bcfab91203299417e2`), realizado por el packer del motor de busqueda local [sift](https://github.com/tobiaswuerth/sift). No es un modelo nuevo: los pesos no se han reentrenado, sino que se han exportado los grafos de vision y decodificador a ONNX para su ejecucion con ONNX Runtime.

La funcion del paquete es actuar como "describing model" del lector de paginas de sift: describe con texto lo que muestra una imagen de una pagina. El repositorio publica dos conjuntos de grafos, `graphs.cpu/` con pesos en 32 bits y `graphs.gpu/` con pesos en 16 bits, junto con `package.json` (receta de carga), `tokenizer.json`, `reference.json` (salida de referencia para validar la carga) y un identificador de contenido (`7bcbd289266342d51853379821d45c83104b3c40806520f07781a0be98417778`).

Es relevante para desarrolladores que quieran integrar un pipeline OCR multimodal en local sin depender de frameworks de Python pesados: el paquete se distribuye como grafos ONNX con checksum verificable y se ejecuta directamente sobre ONNX Runtime en CPU o GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + decoder autorregresivo), exportado a grafos ONNX |
| Parametros totales | 1B (segun el nombre del modelo base `LightOnOCR-3-1B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (`graphs.cpu/`) y FP16 (`graphs.gpu/`); no se documentan formatos de cuantizacion entera como INT8 o INT4 |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos separados por componente: `sight/`, `decoder.onnx`, `seat`, `fold`, `stack`, `blank`) y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base `lightonai/LightOnOCR-3-1B` es un modelo image-text-to-text orientado a OCR y descripcion de paginas. En este repositorio, el packer de sift ha separado la parte de vision (`sight/`, que convierte una imagen en la representacion que consume el decodificador) del decodificador (`decoder.onnx`, que genera un token por paso), y ha expuesto el estado de cada imagen mediante operaciones auxiliares (`seat`, `fold`, `stack`, `blank`) para permitir el procesamiento por lotes de varias imagenes con su estado entrando y saliendo de los grafos.

No se han realizado pasos adicionales de entrenamiento, ajuste fino ni RLHF/DPO: los pesos proceden tal cual del fichero publicado por el autor original. La unica transformacion aplicada es la exportacion a ONNX y, para los grafos de GPU, la conversion de pesos a 16 bits. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni innovaciones tecnicas del modelo base.

## Capacidades

- Descripcion en texto del contenido visual de una pagina o imagen (tarea de "describing" del lector de paginas de sift).
- Reconocimiento OCR: extraccion de texto presente en imagenes, segun el pipeline `image-text-to-text`.
- Generacion autorregresiva token a token mediante `decoder.onnx`.
- Procesamiento de imagenes con estado gestionado explicitamente (`seat`, `fold`, `stack`, `blank`), lo que facilita el trabajo con varias imagenes.
- Ejecucion en CPU con grafos FP32 y en GPU con grafos FP16 sobre ONNX Runtime.
- Verificacion de integridad de la carga mediante checksums y `reference.json`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, audio, vision adicional): no disponibles.

## Casos de uso

- Indexacion local de documentos escaneados: el paquete se integra en sift para describir cada pagina de un PDF o imagen y alimentar el indice de busqueda local, ejecutandose en CPU con los grafos FP32 sin necesidad de GPU.
- OCR en entornos sin conectividad: al distribuirse como grafos ONNX con ONNX Runtime, permite extraer texto de imagenes en maquinas aisladas, con verificacion de integridad por checksum antes de ejecutar.
- Despliegue en servidores con GPU moderada: los grafos FP16 (`graphs.gpu/`) reducen el peso del modelo y aprovechan aceleracion GPU para procesar lotes de imagenes mediante las operaciones de estado (`seat`, `fold`, `stack`).
- Digitalizacion de archivo historico: descripcion automatica del contenido de paginas escaneadas para generar metadatos de busqueda y facilitar la recuperacion documental.
- Validacion de pipelines de OCR: `reference.json` contiene el texto de una imagen de prueba tal como lo producen los grafos FP32, lo que permite comprobar que una instalacion de ONNX Runtime reproduce la salida esperada antes de pasar a produccion.
- Integracion en aplicaciones de escritorio o embebidas: al no requerir un servidor de inferencia Python, el paquete puede incrustarse en herramientas locales que necesiten describir imagenes o extraer texto sin salir del dispositivo.
- Procesamiento por lotes de capturas o digitalizaciones: el diseno del decodificador como "un paso sobre muchas imagenes" con estado entrante y saliente favorece el procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 6,0 GB e incluye tanto grafos FP32 como FP16; los grafos FP16 reducen aproximadamente a la mitad el peso respecto a los FP32 del modelo de 1B.
- GPU recomendadas: no disponibles; la model card solo indica que `graphs.gpu/` esta pensado para GPU y `graphs.cpu/` para CPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano del modelo (1B) y existencia de grafos FP16, es plausible en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (unico runtime mencionado), con carga gestionada por sift y verificacion por checksum y `reference.json`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `tobiaswuerth/sift-lightonocr-3-1b` | 1B | no disponible | ONNX (FP32/FP16) | Apache-2.0 | Empaquetado para sift, sin reentrenamiento |
| `lightonai/LightOnOCR-3-1B` | 1B | no disponible | pesos originales (no disponible en la informacion) | Apache-2.0 | Modelo base original |
| Otros modelos OCR/VLM de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo generativo de texto a partir de imagenes, existe riesgo inherente de describir contenido no presente, aunque no hay evaluacion publicada en esta ficha.
- Limitaciones de contexto o idioma: no se declaran idiomas ni longitud de contexto; no hay datos para afirmar cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio no incluye `LICENSE` ni `NOTICE` originales del autor base; el empaquetador anade su propio `LICENSE` (texto de la licencia) y `NOTICE` con el publicador, la revision y los cambios realizados.
- El repositorio no esta afiliado ni respaldado por el publicador del modelo original (`lightonai`).
- Es un empaquetado, no un modelo nuevo: cualquier limitacion del modelo base se hereda.
- Las operaciones de estado (`seat`, `fold`, `stack`, `blank`) y el formato `package.json` son especificos de sift; integrarlo fuera de sift requiere interpretar esa receta.
- El paquete esta identificado por un hash de contenido concreto (`7bcbd289266342d51853379821d45c83104b3c40806520f07781a0be98417778`); cambios en el repositorio invalidarian esa verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tobiaswuerth/sift-lightonocr-3-1b
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-1B
- Repositorio sift: https://github.com/tobiaswuerth/sift
