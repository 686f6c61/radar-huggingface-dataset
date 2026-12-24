# viliusl/minipaint-models

## Resumen

`viliusl/minipaint-models` es un repositorio contenedor publicado en Hugging Face que reúne tres modelos ONNX empleados por las funciones de IA del editor de imágenes miniPaint. No es un modelo entrenado por el autor: cada fichero procede de un proyecto distinto y se aloja aquí para garantizar URLs estables y descarga directa desde el navegador con ONNX Runtime Web (WebGPU o WASM). El repositorio ocupa unos 0,1 GB en total.

Los tres componentes cubren tareas de visión bien diferenciadas: eliminación de fondo con IS-Net en versión cuantizada a 8 bits (44 MB), inpainting y borrado de objetos con MI-GAN 512 (30 MB) y reescalado x4 con Real-ESRGAN general x4v3 en pesos de 16 bits (2,5 MB). Todos son modelos convolutional o U-Net clásicos, no transformers de lenguaje, y se ejecutan íntegramente en cliente, sin subir la imagen a ningún servidor.

Su relevancia es práctica: permite a desarrolladores web integrar segmentación, restauración y superresolución en el navegador con ONNX Runtime Web, sin GPU dedicada y con licencias permisivas compatibles con uso comercial (Apache-2.0, MIT y BSD-3-Clause según el fichero).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de tres redes convolucionales ONNX: IS-Net (U-Net de segmentación dicotómica), MI-GAN 512 (inpainting) y Real-ESRGAN general x4v3 (superresolución) |
| Parametros totales | No disponible (el repositorio no publica recuento de parámetros); tamanos de fichero: 44 MB (IS-Net int8), 30 MB (MI-GAN) y 2,5 MB (Real-ESRGAN) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de imagen); entrada IS-Net 1024x1024, MI-GAN y Real-ESRGAN admiten cualquier resolución |
| Tipos de cuantizacion | Pesos int8 en IS-Net (`model_quantized.onnx`) y pesos de 16 bits en Real-ESRGAN; MI-GAN en su formato ONNX original |
| Idiomas soportados | No aplica (modelos de imagen, sin componentes de texto) |
| Licencia | Mixta: Apache-2.0 (IS-Net original), MIT (conversión ONNX e int8 de IS-Net y MI-GAN), BSD-3-Clause (Real-ESRGAN) |
| Formato de pesos | ONNX (`model_quantized.onnx`, `migan.onnx`, `realesr-general-x4v3.onnx`) |

Metadatos del repositorio: ID `viliusl/minipaint-models`, pipeline declarado `image-segmentation`, librería `onnx`, 0 descargas y 0 likes en el momento de la consulta, creado el 16 de diciembre de 2026 y actualizado el mismo día.

## Arquitectura y entrenamiento

El repositorio agrupa tres arquitecturas independientes, cada una con su propio origen. IS-Net (Highly Accurate Dichotomous Image Segmentation, ECCV 2022) es una U-Net de segmentación de sujeto entrenada por Xuebin Qin et al.; la versión incluida usa pesos cuantizados a 8 bits obtenidos por `xrds/isnet-general-onnx-int8` a partir de la conversión ONNX de `imgly/isnet-general-onnx`. Espera una imagen RGB de 1024x1024 normalizada como `(valor - 128) / 256` y devuelve en la salida `output` un mapa de probabilidad 0-1 del sujeto.

MI-GAN 512 (ICCV 2023, Sargsyan et al., Picsart AI Research) es una red de inpainting ligera diseñada para dispositivos móviles, entrenada sobre Places2, con preprocesado y postprocesado incluidos en el propio grafo ONNX. Recibe la imagen en uint8 RGB y una máscara uint8 (0 = rellenar, 255 = conocido) de cualquier tamaño, y devuelve `result` en uint8 RGB del mismo tamaño sin modificar los píxeles conocidos. Real-ESRGAN general x4v3 (ICCV Workshops 2021, Xintao Wang et al.) es una red de superresolución ciega entrenada con datos sintéticos puros; la versión ONNX incluida lleva pesos de 16 bits, acepta RGB en rango 0-1 de cualquier tamaño y produce una salida `output` cuatro veces mayor. No se dispone de datos de RLHF, DPO ni número de tokens, al no tratarse de modelos de lenguaje.

## Capacidades

- Eliminación de fondo y segmentación de sujeto en primer plano con IS-Net, sobre entradas de 1024x1024 con normalización fija.
- Generación de máscaras de probabilidad (0-1) reutilizables para composición, recorte o canal alfa.
- Inpainting y borrado de objetos con MI-GAN, respetando los píxeles marcados como conocidos en la máscara.
- Superresolución x4 con Real-ESRGAN general x4v3 sobre imágenes de cualquier tamaño en rango 0-1.
- Inferencia 100 % local en navegador mediante ONNX Runtime Web con backend WebGPU o WASM; las imágenes no se envían a servidores.
- Soporte de tamaños arbitrarios en MI-GAN y Real-ESRGAN (IS-Net requiere redimensionar a 1024x1024).
- No incluye generación de texto, razonamiento, código, tool calling, capacidades de agentes ni procesamiento de audio o vídeo.

## Casos de uso

- Eliminación de fondo en un editor web: cargar una imagen en un canvas, redimensionarla a 1024x1024, ejecutar `model_quantized.onnx` en WASM o WebGPU y aplicar la máscara resultante como canal alfa; el coste de 44 MB permite carga bajo demanda sin backend.
- Herramienta de borrado de objetos en el navegador: el usuario pinta una máscara y MI-GAN rellena la zona marcada sin modificar el resto de píxeles, con un modelo de 30 MB apto para dispositivos móviles.
- Restauración de fotografías o capturas de baja resolución: aplicar Real-ESRGAN x4 (2,5 MB) antes de imprimir o exportar, al ser un modelo lo bastante pequeño para ejecutarse en cliente en segundos.
- Procesado por lotes en aplicaciones de privacidad estricta (salud, documentos, fotografía personal): al no salir las imágenes del navegador, se evita el cumplimiento de transferencias a terceros.
- Integración en pipelines de diseño gráfico: combinar segmentación de IS-Net para aislar producto y MI-GAN para limpiar fondos o marcas de agua antes de componer una imagen final.
- Prototipado rápido de funciones de IA en editores libres: los tres ONNX actúan como referencia reproducible con licencias permisivas y checksums SHA-256 publicados en la model card.
- Automatización de miniaturas de catálogo: recorte de fondo y reescalado x4 en una misma sesión de navegador sin infraestructura GPU servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad (IoU, FID, PSNR) ni tiempos de inferencia para ninguno de los tres ficheros.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica; por el tamaño de los ficheros (44 MB, 30 MB y 2,5 MB) son modelos de huella mínima, aptos para ejecución en memoria de CPU o GPU integrada.
- GPU recomendadas: no se especifican; el backend WebGPU de ONNX Runtime Web permite acelerar en GPU consumer recientes, y el backend WASM funciona sin GPU.
- Cabe en GPU consumer: sí, cualquiera de los tres, incluidos portátiles y móviles con WebGPU o WASM, dado que el modelo mayor pesa 44 MB.
- Opciones de despliegue: ONNX Runtime Web (WebGPU o WASM) en navegador; en servidor puede usarse cualquier runtime compatible con ONNX (ONNX Runtime, etc.), no se documenta soporte específico de vLLM, llama.cpp u Ollama, que no aplican a modelos de imagen.
- Latencia y throughput: no disponibles; no se publican tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del fichero | Resolucion / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `model_quantized.onnx` (IS-Net int8 de este repo) | Segmentacion de sujeto | 44 MB | Fija 1024x1024 RGB | Apache-2.0 / MIT | Hugging Face |
| `imgly/isnet-general-onnx` | Segmentacion de sujeto | No disponible | 1024x1024 RGB | MIT | Hugging Face |
| `migan.onnx` (MI-GAN 512 de este repo) | Inpainting | 30 MB | Cualquier tamano | MIT | Hugging Face |
| `andraniksargsyan/migan` | Inpainting | No disponible | Cualquier tamano | MIT | Hugging Face |
| `realesr-general-x4v3.onnx` (Real-ESRGAN x4v3) | Superresolucion x4 | 2,5 MB | Cualquier tamano, RGB 0-1 | BSD-3-Clause | Hugging Face y repo miniPaint |
| U2Net / BiRefNet (alternativas de segmentacion) | Segmentacion de sujeto | No disponible en esta ficha | Variable | Segun version | No disponible en la informacion consultada |

Los tres ficheros de este repositorio son, en la practica, copias sin modificar de otros proyectos (salvo la cuantizacion int8 de IS-Net), por lo que la comparativa se reduce a los mismos modelos en sus repositorios de origen.

## Limitaciones y advertencias

- No es un modelo entrenado por `viliusl`: el autor solo lo aloja; los créditos y la responsabilidad de calidad corresponden a los autores originales.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin indicios de uso o mantenimiento por la comunidad.
- Licencia mixta archivo a archivo: cualquier uso comercial debe comprobar la licencia aplicable (Apache-2.0, MIT o BSD-3-Clause) y conservar los ficheros de licencia correspondientes.
- IS-Net exige entradas exactas de 1024x1024 con normalización `(valor - 128) / 256`; un preprocesado distinto degrada la máscara.
- La cuantizacion int8 de IS-Net introduce pérdida de precisión frente a los pesos originales; la model card no cuantifica el impacto.
- MI-GAN está entrenado sobre Places2 y su relleno puede ser incoherente en escenas fuera de esa distribución o con máscaras muy grandes.
- Real-ESRGAN puede inventar texturas y detalles no presentes en la imagen original, riesgo relevante en contextos forenses o médicos.
- No se declaran sesgos, idiomas ni limitaciones adicionales; al ser modelos de imagen, no aplica sesgo lingüístico pero sí posibles sesgos visuales heredados de los datasets de entrenamiento (Places2 en MI-GAN), no documentados aquí.
- No se publican latencias ni uso de memoria, por lo que el rendimiento en dispositivos concretos debe medirse en el propio navegador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/viliusl/minipaint-models
- Proyecto miniPaint (editor de imágenes en navegador): https://github.com/viliusle/miniPaint
- IS-Net original: https://github.com/xuebinqin/DIS
- Conversión ONNX de IS-Net: https://huggingface.co/imgly/isnet-general-onnx
- Versión int8 de IS-Net: https://huggingface.co/xrds/isnet-general-onnx-int8
- Repositorio original de MI-GAN: https://github.com/Picsart-AI-Research/MI-GAN
- Copia de MI-GAN en ONNX: https://huggingface.co/andraniksargsyan/migan
- Real-ESRGAN original: https://github.com/xinntao/Real-ESRGAN
