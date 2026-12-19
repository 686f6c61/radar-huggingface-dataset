# qualcomm/Real-ESRGAN-x4plus

## Resumen

Real-ESRGAN-x4plus es un modelo de superresolucion de imagenes que escala una imagen de entrada por un factor de 4 con perdida minima de calidad. Esta ficha corresponde a la version distribuida por Qualcomm en su catalogo AI Hub Models, un repositorio de checkpoints pre-exportados y optimizados para ejecutarse en dispositivos con aceleracion NPU de Qualcomm (Snapdragon, Dragonwing y QCS). El modelo original es un derivado de la arquitectura Real-ESRGAN-x4plus, la variante mas grande y potente frente a Real-ESRGAN-general-x4v3.

La relevancia de esta publicacion radica en que no se trata de un checkpoint generico de PyTorch, sino de un paquete de despliegue en produccion para edge: incluye exportaciones en ONNX, QNN_DLC y TFLite, en precision float y cuantizacion w8a8, con tiempos de inferencia medidos sobre NPU para una entrada de 128x128. El modelo tiene 16,7 millones de parametros, ocupa 63,9 MB en float y 16,7 MB en w8a8, y resuelve el problema de reescalado de imagenes en movil, IoT y computacion de borde sin depender de GPU de servidor.

El repositorio de Hugging Face pesa 6,9 GB porque agrupa todos los artefactos exportados y sus dependencias, no porque el modelo en si sea grande. La licencia es BSD-3-Clause, lo que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de superresolucion (derivada de Real-ESRGAN-x4plus, generador RRDB) |
| Parametros totales | 16,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (libreria), ONNX, QNN_DLC, TFLite |
| Resolucion de entrada | 128x128 |
| Factor de escala | x4 |
| Tamano del modelo (float) | 63,9 MB |
| Tamano del modelo (w8a8) | 16,7 MB |
| Runtime / SDK | QAIRT 2.51, ONNX Runtime 1.30.0 |
| Unidad de computo principal | NPU |

## Arquitectura y entrenamiento

Real-ESRGAN-x4plus es una red de superresolucion basada en bloques RRDB (Residual in Residual Dense Block), la misma familia arquitectonica que ESRGAN y Real-ESRGAN. El modelo toma una imagen de baja resolucion y genera una version x4 mediante un generador convolucional profundo; en el entrenamiento original de Real-ESRGAN se emplea un esquema de degradacion sintetica realista (ruido, desenfoque, compresion JPEG, reescalados sucesivos) para que el modelo generalice a imagenes del mundo real y no solo a pares limpios de alta/baja resolucion. La variante x4plus es la version grande, con mayor capacidad que la general-x4v3.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de vision de este tipo). La innovacion destacable de esta publicacion concreta de Qualcomm no esta en la arquitectura, sino en el pipeline de despliegue: exportacion a ONNX, QNN_DLC y TFLite, compilacion con Qualcomm AI Hub Workbench, y cuantizacion w8a8 que reduce el tamano del modelo de 63,9 MB a 16,7 MB y acelera la inferencia entre 2 y 3 veces en NPU.

## Capacidades

- Superresolucion de imagenes con factor de escala x4 sobre entradas de 128x128.
- Restauracion de imagenes degradadas: reduce ruido, desenfoque y artefactos de compresion gracias al esquema de degradacion realista del entrenamiento original.
- Inferencia en dispositivo (edge) acelerada por NPU de Qualcomm, sin necesidad de GPU de servidor.
- Ejecucion en movil, PC con Snapdragon X Elite/X2 Elite y plataformas IoT/Dragonwing.
- Doble precision: float para maxima calidad y w8a8 para maximo rendimiento y menor huella de memoria.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente image-to-image.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Mejora de fotos en galerias de movil: al ejecutarse en NPU con 8,6-38 ms por tile de 128x128 en chips Snapdragon 8 Elite, el modelo puede reescalar miniaturas y fotos antiguas al vuelo dentro de la app de galeria sin consumir bateria de forma apreciable.
- Restauracion de imagenes medicas o de satelite de baja resolucion en dispositivos de campo: la cuantizacion w8a8 (16,7 MB) permite desplegar el modelo en equipos con memoria limitada y sin conectividad, procesando capturas locales antes de enviarlas.
- Reescalado de contenido para streaming o videollamada en movil: con latencias de 22-38 ms en los Snapdragon mas recientes, es viable aplicar superresolucion a frames de video en tiempo real a 30 fps en resoluciones moderadas.
- Digitalizacion de documentos y fotos impresas: el modelo recupera detalle en escaneos de baja calidad, util en apps de escaneo domestico o archivo historico.
- Pipeline de preprocesado en vision por computador: como paso previo a modelos de deteccion o segmentacion que rinden mejor con imagenes de mayor resolucion, ejecutandose en el mismo SoC Qualcomm.
- Realce de contenido generado o comprimido en redes sociales: recuperar calidad de imagenes reenviadas y recomprimidas multiples veces, donde el entrenamiento con degradaciones realistas de Real-ESRGAN ofrece ventaja frente a superresolucion clasica.
- Integracion en camaras de vigilancia o drones con SoC Dragonwing/QCS: mejora de fotogramas antes de la inferencia de analitica, con consumo de memoria de 1-11 MB en los chips Dragonwing IQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS) en la informacion disponible. Si se proporcionan metricas de rendimiento de inferencia por dispositivo:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 22,436 | 7 - 331 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 24,745 | 1 - 337 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 25,693 | 5 - 339 | NPU |
| Snapdragon X2 Elite | ONNX | float | 35,02 | 8 - 8 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 38,063 | 10 - 336 | NPU |
| Snapdragon X Elite | ONNX | float | 65,251 | 38 - 38 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 116,883 | 3 - 720 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 8,629 | 2 - 465 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 9,593 | 3 - 3 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a8 | 12,354 | 6 - 462 | NPU |
| Snapdragon X Elite | ONNX | w8a8 | 23,542 | 21 - 21 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 37,783 | 2 - 741 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a8 | 21,4 | 1 - 6 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 121,358 | 1 - 5 | NPU |

La cuantizacion w8a8 reduce el tiempo de inferencia aproximadamente 2,5-3 veces respecto a float en los chips comparables (por ejemplo, 25,693 ms frente a 8,629 ms en Snapdragon 8 Elite Gen 5 For Galaxy).

## Requisitos de hardware

- Inferencia en NPU de Qualcomm: el modelo esta optimizado para Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, Snapdragon X Elite y X2 Elite, y plataformas Dragonwing (IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS6490, QCS8450, QCS8550).
- Memoria pico observada: entre 1 MB y 741 MB segun chipset y precision; en w8a8 tipicamente 1-21 MB en Dragonwing y 21-465 MB en moviles.
- Tamano en disco: 63,9 MB en float, 16,7 MB en w8a8.
- No requiere GPU de servidor; no se proporcionan requisitos para A100, H100 o RTX 4090 porque el objetivo es despliegue en dispositivo.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC) y TFLite, con artefactos pre-exportados descargables; tambien es posible exportar configuraciones personalizadas con la libreria qai_hub_models.
- Latencia: 8,6-38 ms por tile de 128x128 en chips moviles de gama alta en w8a8; 22-65 ms en float; 121 ms en el chipset mas antiguo (8 Gen 1 / QCS6490) en w8a8.
- Throughput estimado: no disponible de forma explicita, pero a partir de las latencias por tile se puede procesar una imagen de 1024x1024 (64 tiles) en aproximadamente 0,6-2,5 s en chips de gama alta.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Real-ESRGAN-x4plus (Qualcomm) | 16,7 M | x4 | BSD-3-Clause | Edge NPU Qualcomm, exportado a ONNX/QNN/TFLite | Hugging Face y Qualcomm AI Hub |
| Real-ESRGAN-x4plus (original, xinntao) | 16,7 M | x4 | BSD-3-Clause | Checkpoint PyTorch de referencia | GitHub xinntao/Real-ESRGAN |
| Real-ESRGAN-general-x4v3 | no disponible | x4 | BSD-3-Clause | Variante ligera para proposito general | GitHub xinntao/Real-ESRGAN |
| Real-ESRGAN-x2plus | no disponible | x2 | BSD-3-Clause | Variante de escala x2 | GitHub xinntao/Real-ESRGAN |

La diferencia clave de la version de Qualcomm frente al checkpoint original es el empaquetado para despliegue en dispositivo: artefactos compilados para NPU, cuantizacion w8a8 y metricas de latencia por chipset. La calidad de imagen es la misma que la del modelo original, ya que los pesos derivan de el.

## Limitaciones y advertencias

- Es un modelo de superresolucion, no un modelo de lenguaje: no procesa texto, no tiene contexto ni capacidades de razonamiento.
- La entrada esta fijada a 128x128 en los artefactos pre-exportados; para imagenes mayores hay que trocear en tiles y recomponer, lo que puede introducir costuras si no se solapan los parches.
- La cuantizacion w8a8 introduce una perdida de calidad frente a float que no se cuantifica en la informacion disponible; para uso profesional de imagen conviene validar PSNR/SSIM en el caso concreto.
- La licencia BSD-3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la clausula de no endoso; conviene revisar la atribucion al autor original (Xintao Wang y colaboradores) y a Qualcomm.
- El modelo puede generar artefactos o alucinaciones visuales en imagenes muy degradadas o fuera de distribucion (texturas sinteticas, texto pequeno), un riesgo conocido de los modelos generativos de superresolucion.
- Los artefactos estan atados a versiones concretas de QAIRT 2.51 y ONNX Runtime 1.30.0; cambiar de SDK puede requerir reexportar.
- El repositorio de 6,9 GB incluye todos los formatos y precisiones; descargar solo el artefacto necesario para evitar consumo innecesario de disco.
- No hay datos publicados sobre sesgos del dataset de entrenamiento ni sobre el rendimiento en dominios especificos (medico, satelite, documentos).

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Real-ESRGAN-x4plus
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/real_esrgan_x4plus
- Repositorio qai_hub_models en GitHub: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/real_esrgan_x4plus
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion original Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Paper Real-ESRGAN (arXiv:2107.10833): https://arxiv.org/abs/2107.10833
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
