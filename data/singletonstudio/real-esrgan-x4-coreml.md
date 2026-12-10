# singletonstudio/Real-ESRGAN-x4-CoreML

## Resumen

Real-ESRGAN x4 Core ML es la conversión al formato Core ML del modelo Real-ESRGAN, una red de superresolución de imágenes de un solo paso que reconstruye detalles en imágenes degradadas del mundo real. El modelo original fue desarrollado por Xintao Wang, Liangbin Xie, Chao Dong y Ying Shan, y presentado en el paper "Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data" (ICCVW 2021). Esta ficha concreta corresponde a un espejo publicado por singletonstudio del paquete Core ML que usa la aplicación Halo para iPhone como herramienta de escalado con IA.

Se trata de un modelo de imagen a imagen (image-to-image) empaquetado como `.mlpackage`, pensado para ejecutarse en el dispositivo (on-device) en el ecosistema Apple mediante Core ML. El repositorio no incluye pesos en safetensors ni GGUF, sino el paquete Core ML ya convertido, con un tamaño de 0,1 GB. La licencia es BSD-3-Clause, permisiva para uso comercial con atribución.

La relevancia de esta entrada es fundamentalmente práctica: ofrece una ubicación de descarga estable para integraciones en apps iOS, no una nueva versión del modelo. No hay métricas propias, datos de entrenamiento nuevos ni variantes publicadas en este repositorio; toda la información técnica remite al proyecto original y a la conversión Core ML de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de superresolución basada en RRDB (Real-ESRGAN), conversión a Core ML; detalles de capas no disponibles en la información proporcionada |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | no disponible; se distribuye como paquete Core ML (`.mlpackage`) |
| Idiomas soportados | no aplica (modelo de imagen); no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | Core ML `.mlpackage` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Real-ESRGAN, una red de superresolución ciega para imágenes del mundo real. Su enfoque, descrito en el paper de ICCVW 2021, consiste en entrenar con datos sintéticos puros que simulan degradaciones realistas (desenfoque, ruido, compresión JPEG, artefactos de reescalado) para generalizar mejor ante imágenes degradadas fuera de laboratorio. La arquitectura del modelo original se basa en bloques RRDB (Residual-in-Residual Dense Block) con una etapa de escalado x4. El repositorio no detalla la composición exacta del dataset de entrenamiento ni el número de tokens o imágenes utilizadas.

Esta entrada no contiene información sobre el proceso de entrenamiento, fine-tuning, RLHF/DPO ni innovaciones adicionales más allá de la conversión a Core ML. El paquete se describe como byte-idéntico (verificado por sha256) al publicado en el repositorio de conversión de mlboydaisuke en el commit `f1693203d7a0770ca7055cedfcbefb5260ee0561`, por lo que las características técnicas son las de esa conversión, no las de una variante nueva.

## Capacidades

- Superresolución de imágenes con factor de escalado x4 (image-to-image).
- Reconstrucción de detalles en imágenes degradadas del mundo real (ruido, desenfoque, compresión).
- Ejecución on-device en el ecosistema Apple mediante Core ML.
- Integración en apps iOS/macOS a través de Core ML.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del escalado de imagen.

## Casos de uso

- Escalado de fotos en apps iOS: integración del `.mlpackage` en una app para aumentar la resolución de imágenes capturadas por el usuario, aprovechando la ejecución on-device de Core ML para evitar subir datos a servidores.
- Restauración de imágenes antiguas o de baja calidad: el modelo está entrenado con degradaciones sintéticas realistas, por lo que puede recuperar detalle en fotos con ruido o compresión JPEG.
- Preprocesado en pipelines de visión por computador: aumentar la resolución de imágenes de entrada antes de pasarlas a un detector o clasificador, siempre que el coste computacional adicional sea aceptable.
- Mejora de miniaturas y material gráfico en apps de contenido: escalar imágenes pequeñas a x4 para su visualización en pantallas de alta densidad.
- Procesamiento por lotes en macOS: usar Core ML en un Mac para escalar lotes de imágenes de forma local, sin dependencia de servicios en la nube.
- Prototipado rápido en el ecosistema Apple: al estar ya convertido a Core ML, permite validar la calidad de Real-ESRGAN en una app antes de invertir en una conversión propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de PSNR, SSIM, LPIPS ni comparativas con otros modelos; los resultados de referencia deben consultarse en el paper original de Real-ESRGAN.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un paquete Core ML, el consumo depende del dispositivo Apple y de la implementación.
- GPU recomendadas: no disponible; el modelo está orientado a hardware Apple (Neural Engine, GPU integrada) mediante Core ML.
- Compatibilidad con GPU de consumo: no aplica en el sentido de NVIDIA/AMD; requiere hardware Apple compatible con Core ML.
- Opciones de despliegue: Core ML (framework nativo de Apple); no se distribuye en formatos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Escalado | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-ESRGAN x4 (este repo) | Superresolución | x4 | Core ML | BSD-3-Clause | Hugging Face (espejo) |
| Real-ESRGAN original | Superresolución | x4 | PyTorch | BSD-3-Clause | GitHub oficial |
| Conversión Core ML de mlboydaisuke | Superresolución | x4 | Core ML | BSD-3-Clause | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la diferencia principal es el formato de despliegue y el mantenimiento del repositorio.

## Limitaciones y advertencias

- El repositorio es un espejo, no el proyecto original; no hay garantía de mantenimiento ni de actualizaciones más allá de la copia del commit indicado.
- No se documentan sesgos específicos, pero como modelo de superresolución puede amplificar artefactos o inventar detalles en imágenes muy degradadas.
- Riesgo de alucinación visual: la red puede generar texturas plausibles pero inexistentes, lo que es problemático en contextos forenses o médicos.
- Limitación de idioma no aplica, pero el modelo no procesa texto ni otros dominios.
- La licencia BSD-3-Clause permite uso comercial con atribución; debe conservarse el aviso de copyright y la licencia.
- Para producción en iOS conviene validar el rendimiento real en el dispositivo objetivo, ya que no se publican latencias ni consumo energético.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/singletonstudio/Real-ESRGAN-x4-CoreML
- Repositorio original de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Conversión Core ML de referencia: https://huggingface.co/mlboydaisuke/Real-ESRGAN-x4-CoreML
- Licencia BSD-3-Clause: https://opensource.org/license/bsd-3-clause
