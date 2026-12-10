# singletonstudio/LaMa-CoreML

## Resumen

LaMa-CoreML es la conversión a Core ML del modelo LaMa (Resolution-robust Large Mask Inpainting with Fourier Convolutions), una red neuronal diseñada especificamente para la tarea de inpainting de imagenes, es decir, rellenar de forma coherente las regiones enmascaradas de una imagen a partir del contexto circundante. El modelo original fue desarrollado por investigadores de Samsung AI Center y Yandex, y presentado en el congreso WACV 2022. Esta ficha corresponde a un espejo (mirror) publicado por singletonstudio del paquete Core ML generado por el autor de la conversión original (mlboydaisuke), con el objetivo de ofrecer una ubicación de descarga estable para la aplicacion Halo para iPhone, que lo utiliza como borrador de objetos con IA.

El modelo no es un modelo de lenguaje ni un transformer generativo de texto: es una red convolucional especializada en vision por computador, concretamente en image-to-image inpainting. Su innovacion principal es el uso de convoluciones de Fourier (FFC, Fast Fourier Convolutions) que le permiten operar con mascaras grandes y resoluciones variables sin reentrenar, manteniendo coherencia global en la reconstruccion. El paquete Core ML ocupa aproximadamente 0,2 GB y esta pensado para ejecucion en dispositivo (on-device) en el ecosistema Apple (iOS, iPadOS, macOS).

La relevancia de esta ficha radica en que documenta un artefacto de despliegue concreto (Core ML) de un modelo de investigacion ampliamente citado, con licencia Apache-2.0, lo que facilita su integracion en aplicaciones comerciales de edicion de imagen en plataformas Apple. No obstante, la informacion publica disponible es escasa: no hay datos de benchmarks, idiomas ni parametros detallados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional con convoluciones de Fourier (FFC), inpainting image-to-image |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (formato Core ML, posible cuantizacion interna no documentada) |
| Idiomas soportados | no disponible (no aplica, modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML package (`.mlpackage`) |

## Arquitectura y entrenamiento

LaMa se basa en una arquitectura de red convolucional completamente (fully convolutional) que incorpora Fast Fourier Convolutions (FFC) en su generador. Estas convoluciones operan en el dominio de la frecuencia, lo que proporciona un campo receptivo global sin necesidad de apilar muchas capas, permitiendo que el modelo rellene mascaras de gran tamano de forma coherente con el resto de la imagen. El modelo esta disenado para ser robusto a la resolucion: puede aplicarse a imagenes de distinto tamano sin reentrenamiento especifico. La arquitectura original combina un generador con FFC y un discriminador multi-escala durante el entrenamiento adversarial.

Los detalles concretos de entrenamiento (numero de tokens o imagenes, composicion del dataset, uso de RLHF/DPO o perdidas especificas) no estan documentados en la model card de este espejo. Se remite al paper original (WACV 2022) y al repositorio oficial para informacion detallada sobre el dataset de entrenamiento (el paper original reporta entrenamiento sobre Places y otros conjuntos de imagenes de escenas). Esta version Core ML es una conversion directa del modelo original, sin cambios arquitectonicos documentados.

## Capacidades

- Inpainting de imagenes: rellena regiones enmascaradas con contenido coherente basado en el contexto circundante.
- Eliminacion de objetos: elimina elementos no deseados de una imagen y reconstruye el fondo de forma plausible (funcion de "borrador IA").
- Robustez a mascaras grandes: gracias a las convoluciones de Fourier, mantiene coherencia global incluso con mascaras de gran extension.
- Robustez a resolucion: puede procesar imagenes de distintos tamanos sin reentrenamiento.
- Ejecucion on-device en plataformas Apple mediante Core ML (iOS, iPadOS, macOS).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general ni audio: su unica tarea es image-to-image inpainting.

## Casos de uso

- Borrador de objetos en apps moviles: integrado en la aplicacion Halo para iPhone, permite al usuario seleccionar un objeto de una foto y eliminarlo, reconstruyendo el fondo con el modelo. Es adecuado por su ejecucion on-device y su robustez ante mascaras grandes.
- Edicion fotografica de consumo: eliminacion de marcas de agua, personas no deseadas o elementos distractores en fotografias antes de compartirlas en redes, sin enviar la imagen a un servidor.
- Restauracion de fotografias antiguas: relleno de zonas danadas, rayones o manchas en escaneos, aprovechando la coherencia global que aportan las convoluciones de Fourier.
- Limpieza de imagenes para e-commerce: eliminacion de fondos no deseados, etiquetas o elementos de atrezo en fotos de producto, manteniendo la textura del fondo reconstruido.
- Preprocesado en pipelines de vision por computador: eliminacion de regiones problematicas (texto superpuesto, logos) antes de tareas de deteccion o segmentacion posteriores.
- Creacion de contenido y retoque rapido: relleno de huecos tras recortar o rotar una imagen, o extension de bordes (outpainting ligero) en flujos de edicion sencillos.
- Prototipado de investigacion en inpainting: uso del paquete Core ML como referencia para comparar con otras implementaciones (PyTorch, ONNX) en entornos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del espejo no incluye metricas (PSNR, FID, SSIM ni comparativas con otros metodos de inpainting), y la informacion proporcionada no contiene datos numericos de rendimiento. Se remite al paper original (WACV 2022) para resultados de evaluacion del modelo LaMa original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El paquete Core ML ocupa aproximadamente 0,2 GB, lo que sugiere un modelo ligero, pero no se documenta el pico de memoria en ejecucion.
- GPU recomendadas: al ser un paquete Core ML, esta pensado para la Neural Engine y GPU integradas de dispositivos Apple (iPhone, iPad, Mac con chip M-series). No se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en el contexto de hardware Apple (iPhone, iPad, Mac). No aplica a GPUs de escritorio NVIDIA/AMD en su formato actual.
- Opciones de despliegue: Core ML (framework nativo de Apple); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision en Core ML).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LaMa-CoreML (este) | no disponible | robusto a resolucion | Inpainting image-to-image | Apache-2.0 | Core ML (`.mlpackage`) |
| LaMa original (PyTorch) | no disponible | robusto a resolucion | Inpainting image-to-image | Apache-2.0 | GitHub (advimman/lama) |
| LaMa-CoreML original (mlboydaisuke) | no disponible | robusto a resolucion | Inpainting image-to-image | Apache-2.0 | Hugging Face (commit referenciado) |

No se dispone de datos de benchmarks ni de especificaciones de parametros para establecer una comparativa cuantitativa con alternativas como MAT, AOT-GAN o Stable Diffusion Inpainting. La comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un espejo (mirror) de un artefacto de conversion: no es un modelo entrenado por el autor del repositorio, sino una copia byte a byte de los ficheros del commit referenciado. Cualquier correccion o mejora debe buscarse en el repositorio original.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Su unico uso es inpainting de imagenes.
- La calidad del inpainting puede degradarse en regiones con estructura muy compleja (caras, texto, patrones repetitivos) o con mascaras que cubren la mayor parte de la imagen.
- Riesgo de artefactos y reconstrucciones poco plausibles en escenarios fuera de la distribucion de entrenamiento (imagenes medicas, satelitales, renders tecnicos).
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre datasets de escenas generales, puede reproducir sesgos de esos datos en la reconstruccion de contenido.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion y conservacion del aviso de licencia; no obstante, conviene verificar la licencia del modelo original y de los datos de entrenamiento antes de un despliegue comercial.
- Al ser un paquete Core ML, esta atado al ecosistema Apple; no es portable directamente a otros frameworks sin conversion adicional.
- La model card no documenta idiomas, benchmarks ni requisitos de hardware, lo que limita la evaluacion previa a produccion.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/singletonstudio/LaMa-CoreML
- Repositorio original del modelo y codigo: https://github.com/advimman/lama
- Conversion Core ML original: https://huggingface.co/mlboydaisuke/LaMa-CoreML
- Commit referenciado de la conversion: `5ed76e3799ab4cad31381750d29880c267477e18`
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper original (WACV 2022): no disponible en la informacion proporcionada (referenciado como "Resolution-robust Large Mask Inpainting with Fourier Convolutions", Suvorov et al.)
