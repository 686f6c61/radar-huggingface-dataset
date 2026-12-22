# OpenVINO/face-reidentification-retail-0095-int8-ov

## Resumen

`face-reidentification-retail-0095-int8-ov` es un modelo de extraccion de caracteristicas faciales (re-identificacion y verificacion de rostros) desarrollado originalmente por Intel dentro del Open Model Zoo y redistribuido en el repositorio de Hugging Face de OpenVINO. Su funcion es convertir un recorte de rostro de 128x128 pixeles en un vector de embedding de 256 dimensiones que permite comparar identidades mediante similitud coseno.

Esta version concreta es la conversion del modelo original a formato OpenVINO IR (Intermediate Representation) y su cuantizacion post-entrenamiento a INT8 mediante NNCF 3.4.0, con un preset MIXED y un conjunto de calibracion de 300 imagenes faciales alineadas procedentes de LFW. El resultado son dos ficheros (`face-reidentification-retail-0095.xml` y `.bin`) listos para inferencia en CPU, GPU o NPU de Intel con OpenVINO Runtime 2026.5.0 o superior.

Su relevancia practica radica en que es una pieza ligera y cuantizada para pipelines de vision por computador en produccion: no genera texto ni razona, sino que actua como extractor de embeddings dentro de un sistema mayor de deteccion facial, alineacion y comparacion 1:1 o 1:N.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de extraccion de caracteristicas (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1x3x128x128 BGR) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, cuantizacion post-entrenamiento con NNCF, preset MIXED) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`) |
| Entrada | Tensor `1x3x128x128` en formato BGR, rango 0-255, NCHW float32 |
| Salida | Embedding de 256 dimensiones (comparar con similitud coseno tras normalizacion L2) |
| Libreria | openvino |
| Pipeline | image-feature-extraction |
| Compatibilidad | OpenVINO 2026.5.0 o superior |

## Arquitectura y entrenamiento

El modelo es una red convolucional de Intel pensada para extraer una representacion identitaria compacta de un rostro. La informacion disponible no detalla el numero de capas, el backbone convolucional concreto ni el numero de parametros. La salida es un vector de 256 dimensiones sobre el que se aplica normalizacion L2 y similitud coseno para decidir si dos recortes corresponden a la misma persona.

El proceso de entrenamiento original (dataset, numero de imagenes, funcion de perdida, si hubo metric learning con tripletas o similar) no se documenta en la informacion proporcionada; la model card remite a la ficha del modelo original en Open Model Zoo. Lo que si se documenta es el proceso de cuantizacion: se parte del IR FP32 oficial de Open Model Zoo 2023.0 y se aplica `nncf.quantize` (NNCF 3.4.0) con preset MIXED, calibrando con 300 imagenes faciales alineadas de LFW, cuantizando pesos y activaciones a INT8.

## Capacidades

- Extraccion de embeddings faciales de 256 dimensiones a partir de recortes de 128x128 pixeles en BGR.
- Verificacion facial 1:1 (misma persona o distinta) mediante similitud coseno entre embeddings normalizados.
- Re-identificacion facial 1:N mediante comparacion contra una galeria de embeddings.
- Ejecucion en CPU, GPU y NPU de Intel a traves de OpenVINO Runtime.
- Inferencia de baja latencia gracias a la cuantizacion INT8.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un extractor de caracteristicas de imagen.

## Casos de uso

- Control de acceso en edificios: se detecta el rostro con un modelo como `face-detection-0206`, se alinea con cinco puntos de referencia y se compara el embedding resultante contra la galeria de empleados autorizados mediante similitud coseno.
- Verificacion de identidad en onboarding digital: se compara la selfie del usuario con la fotografia del documento de identidad, usando el embedding de 256 dimensiones como representacion compacta para el emparejamiento 1:1.
- Deduplicacion de galerias fotograficas: se calculan embeddings de todos los rostros detectados en un archivo de imagenes y se agrupan por similitud coseno para eliminar fotos repetidas de la misma persona.
- Analitica de afluencia en comercio minorista: se cuenta el numero de visitantes unicos agrupando detecciones por embedding, sin almacenar imagenes, solo vectores normalizados.
- Sistemas de videovigilancia en el borde: al ser un modelo INT8 y ejecutarse en NPU o GPU integrada de Intel, permite re-identificar personas entre camaras en dispositivos con recursos limitados.
- Etiquetado asistido de conjuntos de datos: se generan embeddings de caras de un dataset para proponer agrupaciones de identidad que un anotador humano revisa y confirma.
- Deteccion de suplantacion en examenes o procesos remotos: se compara en tiempo real el embedding del rostro en camara con el de referencia registrado al inicio de la sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explicita; por el formato INT8 y la entrada de 128x128, el modelo es muy ligero y cabe holgadamente en memoria de cualquier dispositivo moderno.
- GPU recomendadas: no se especifican modelos concretos; la model card indica compatibilidad con dispositivos CPU, GPU y NPU de Intel a traves de OpenVINO Runtime.
- Cabe en GPU de consumo: si, al ser un modelo cuantizado a INT8 de un extractor facial, es adecuado para GPU integradas de Intel y para CPU de portatiles.
- Opciones de despliegue: OpenVINO Runtime 2026.5.0 o superior (Python, C++ u otros bindings), con seleccion de dispositivo `CPU`, `GPU` o `NPU`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| face-reidentification-retail-0095-int8-ov | no disponible | no aplica (vision) | no disponible | Apache 2.0 | Hugging Face / Open Model Zoo |
| face-reidentification-retail-0095 (FP32 IR original) | no disponible | no aplica (vision) | no disponible | Apache 2.0 | Open Model Zoo |
| Alternativas de reconocimiento facial (ArcFace, FaceNet, etc.) | no disponible en la informacion proporcionada | no aplica | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento ni de especificaciones de modelos alternativos equivalentes.

## Limitaciones y advertencias

- La model card remite a la ficha del modelo original en Open Model Zoo para las limitaciones detalladas; no se enumeran en la informacion disponible.
- El ejemplo de uso emplea recortes directos del detector; para mejores resultados es necesario alinear los rostros con cinco puntos de referencia (ojos, punta de nariz y comisuras de la boca) antes de la inferencia.
- La cuantizacion INT8 puede introducir una ligera perdida de precision frente al modelo FP32 original; no se documenta la magnitud de esa perdida.
- El modelo esta pensado para verificacion/re-identificacion facial; su uso en aplicaciones de vigilancia o biometria debe cumplir la normativa aplicable (RGPD, AI Act) y las politicas de derechos humanos de Intel.
- No es un modelo linguistico: no procesa texto ni mantiene conversaciones.
- La licencia Apache 2.0 permite uso comercial, pero el uso debe respetar la declaracion de Intel sobre impactos en derechos humanos incluida en la model card.
- Requiere OpenVINO 2026.5.0 o superior; versiones anteriores no son compatibles con el IR proporcionado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/face-reidentification-retail-0095-int8-ov
- Modelo original en Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo/blob/c46b2497349e59b86cbed4ea91da43787792ac13/models/intel/face-reidentification-retail-0095/README.md
- Licencia del Open Model Zoo: https://github.com/openvinotoolkit/open_model_zoo/blob/c46b2497349e59b86cbed4ea91da43787792ac13/LICENSE
- Documentacion de OpenVINO: https://docs.openvino.ai/
- Repositorio de OpenVINO: https://github.com/openvinotoolkit/openvino
- Guia de optimizacion de modelos de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/quantizing-models-post-training.html
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Repositorio NNCF: https://github.com/openvinotoolkit/nncf
- Pesos FP32 originales: https://storage.openvinotoolkit.org/repositories/open_model_zoo/2023.0/models_bin/1/face-reidentification-retail-0095/
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
