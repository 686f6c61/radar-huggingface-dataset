# TalasCloud/SFace-2021dec-FP32-ONNX

## Resumen

SFace 2021dec FP32 ONNX es un modelo de reconocimiento facial basado en embeddings, empaquetado en formato ONNX a precision FP32. No es un modelo de lenguaje ni un transformer generativo: se trata de una red convolucional entrenada para extraer representaciones vectoriales (embeddings) de rostros y calcular su similitud, de modo que dos imagenes de la misma persona produzcan vectores proximos en el espacio de representacion. El modelo procede del repositorio OpenCV Zoo, donde se distribuye como `face_recognition_sface_2021dec.onnx`, y esta pensado para usarse con la API `cv2.FaceRecognizerSF` de OpenCV.

El autor del repositorio (TalasCloud) no ha reentrenado ni modificado los pesos: la model card indica que el fichero ONNX se conserva byte a byte con su precision original, con un tamano de 38.696.353 bytes (38,70 MB) y un SHA-256 documentado para verificacion. La publicacion responde a la necesidad de disponer de un artefacto reproducible y verificable para pipelines de medios que ejecutan reconocimiento facial en hardware modesto (se cita como objetivo un sistema Windows con AMD Radeon RX 580 2048SP de 8 GB e Intel Xeon E5-2696 v3 con AVX2).

Su relevancia practica es acotada pero clara: permite incorporar comparacion de identidades faciales en aplicaciones de vision por computador sin depender de servicios externos, con una licencia Apache 2.0 y un binario de menos de 40 MB. No obstante, la informacion publicada sobre arquitectura interna, datos de entrenamiento y metricas de evaluacion es practicamente inexistente en la model card, por lo que esta ficha debe leerse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para extraccion de embeddings faciales (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32 (unica precision publicada en este repositorio) |
| Idiomas soportados | no disponible (no procesa texto; la model card esta redactada en ingles y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero `face_recognition_sface_2021dec.onnx`, 38.696.353 bytes) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo (numero de capas, tipo de backbone, funcion de perdida ni dimensionalidad exacta del embedding). Lo que si se sabe es que se trata de un modelo de reconocimiento facial del ecosistema OpenCV Zoo, disenado para producir un vector de caracteristicas por rostro y comparar identidades mediante una metrica de similitud coseno o L2, segun la configuracion de `FaceRecognizerSF`. El flujo tipico incluye deteccion del rostro, alineacion con puntos faciales y extraccion del embedding.

Tampoco se documentan en la model card el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos o funciones de perdida especificas (por ejemplo, margenes angulares tipo ArcFace). El autor se limita a declarar que los pesos son los originales de OpenCV Zoo, conservados sin modificacion. Cualquier afirmacion sobre el entrenamiento mas alla de esto seria especulativa y no debe asumirse.

## Capacidades

- Extraccion de embeddings faciales a partir de imagenes de rostro previamente detectadas y alineadas.
- Comparacion de identidad entre dos rostros mediante similitud de embeddings (verificacion 1:1).
- Busqueda de identidad en galeria mediante comparacion de embeddings (identificacion 1:N), implementable en el codigo de la aplicacion.
- Integracion nativa con OpenCV mediante `cv2.FaceRecognizerSF`, lo que facilita su uso en pipelines de vision existentes.
- Ejecucion en CPU y en GPU mediante los backends de OpenCV DNN y ONNX Runtime.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.
- No se documentan capacidades de deteccion o alineacion facial integradas; se asume que el usuario aporta un detector (por ejemplo, YuNet de OpenCV Zoo) antes de invocar el reconocedor.

## Casos de uso

- Control de acceso en aplicaciones internas: verificar la identidad de un empleado comparando el embedding de una captura en vivo con el embedding registrado previamente, usando similitud coseno y un umbral calibrado. El modelo es adecuado por su tamano reducido y su ejecucion en CPU.
- Organizacion automatica de fototecas: agrupar imagenes por persona detectando rostros, extrayendo embeddings y aplicando clustering sobre los vectores resultantes, sin enviar imagenes a servicios en la nube.
- Etiquetado de archivos multimedia en pipelines de postproduccion: el repositorio menciona explicitamente un pipeline de medios; el modelo puede asignar identificadores de persona a fotogramas o clips para facilitar busquedas posteriores.
- Moderacion y verificacion en plataformas de contenido generado por usuarios: comprobar que la cara subida en un perfil coincide con la de un documento de identidad en un flujo de verificacion KYC basico, siempre con supervision humana y cumplimiento del RGPD.
- Analitica de audiencia en entornos controlados: contar visitantes recurrentes o medir tiempos de permanencia en un espacio fisico, comparando embeddings contra una galeria temporal y respetando las bases legales aplicables.
- Pruebas de regresion en sistemas de vision: al ser un artefacto ONNX con hash publicado, sirve como referencia estable para validar que un pipeline de preprocesado (deteccion, alineacion, normalizacion) produce embeddings consistentes entre versiones.
- Prototipado e investigacion en entornos con hardware limitado: su tamano de 38,70 MB y su soporte en OpenCV permiten ejecutarlo en equipos de gama media, incluida la configuracion AMD Polaris y Xeon Haswell citada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (por ejemplo, accuracy en LFW, CFP-FP o MegaFace), ni latencias o throughput medidos. Tampoco se aportan curvas ROC ni umbrales de similitud recomendados.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el modelo en FP32 (38,70 MB de pesos); el consumo dominante proviene del detector facial y del preprocesado de imagen.
- GPU recomendadas: cualquier GPU compatible con OpenCV DNN u ONNX Runtime; el autor cita como sistema objetivo una AMD Radeon RX 580 2048SP de 8 GB, lo que indica que no requiere hardware de gama alta.
- CPU: funciona en CPU sin problema; el autor referencia un Intel Xeon E5-2696 v3 con AVX2 como plataforma validada.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o superiores; tambien en iGPU mediante OpenCV DNN.
- Opciones de despliegue: OpenCV (`cv2.FaceRecognizerSF` y `cv2.dnn`), ONNX Runtime, y cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SFace 2021dec FP32 ONNX (este) | Embeddings faciales | 38,70 MB | Apache 2.0 | Hugging Face y OpenCV Zoo | Pesos originales verificados por SHA-256 |
| Otros modelos de OpenCV Zoo (por ejemplo, variantes de reconocimiento facial del mismo repositorio) | Embeddings faciales | no disponible | Apache 2.0 | OpenCV Zoo | No se dispone de datos comparativos en la informacion proporcionada |
| Alternativas comerciales de reconocimiento facial | Embeddings faciales | no disponible | Propietaria | Servicios en la nube | No comparables en licencia ni en despliegue local |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con alternativas. Cualquier comparativa de precision seria especulativa.

## Limitaciones y advertencias

- Ausencia total de metricas publicadas: no hay datos de precision, falsos positivos ni robustez ante cambios de iluminacion, pose, edad u oclusion, lo que impide garantizar umbrales de decision sin una evaluacion propia.
- Sesgos potenciales desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos por etnia, genero o edad. Se recomienda auditar el modelo con datos representativos antes de usarlo en produccion.
- Riesgo de falsos positivos en verificacion 1:N: la comparacion de embeddings puede confundir identidades en galerias grandes; debe acompanarse de umbrales conservadores y revision humana.
- Restricciones legales y eticas: el reconocimiento facial esta sujeto al RGPD y a la normativa europea de IA; su uso en espacios publicos o para vigilancia requiere base legal y evaluacion de impacto.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el modelo; conviene conservar el aviso de licencia y verificar el hash del fichero.
- Dependencia de un detector y alineador externos: la calidad del embedding depende criticamente del recorte y la alineacion previos; un detector deficiente degrada el rendimiento.
- Modelo congelado: no admite ajuste fino documentado ni actualizaciones; la fecha de creacion del repositorio (2026) corresponde a la publicacion del artefacto, no a una nueva version de los pesos.
- Idiomas: no aplica, pero la documentacion esta en ingles y ruso, sin version en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TalasCloud/SFace-2021dec-FP32-ONNX
- Modelo original en OpenCV Zoo: https://github.com/opencv/opencv_zoo/tree/main/models/face_recognition_sface
- Pipeline de medios del autor: https://github.com/aktalascloud/koboldcpp-media-pipeline/releases/tag/v2026.11.17-r5
