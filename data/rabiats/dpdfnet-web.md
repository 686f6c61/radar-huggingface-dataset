# RabiatS/dpdfnet-web

## Resumen
RabiatS/dpdfnet-web es una copia recortada de Ceva-IP/DPDFNet específicamente preparada para su ejecución en navegador mediante transformers.js. El modelo original, DPDFNet-2 48 kHz HR, es un modelo de audio-to-audio desarrollado por Daniel Rika, Nino Sapir e Ido Gus (Ceva) orientado a tareas de realce y procesado de audio, publicado bajo licencia Apache 2.0.

El repositorio no incluye los pesos completos, sino únicamente el subconjunto de ficheros (ONNX) que carga la demo web alojada en rabiatsadiq.com/lab. Los pesos en sí no han sido modificados respecto al modelo base. Su relevancia reside en que permite desplegar el modelo íntegramente en cliente, sin backend, gracias a transformers.js y al formato ONNX.

Este es un repositorio auxiliar de distribución, no un entrenamiento nuevo: cualquier decisión de producción debería basarse en la documentación del modelo original Ceva-IP/DPDFNet.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de procesado de audio (DPDFNet); detalles de capas no disponibles en la información proporcionada |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de audio-to-audio, no de texto) |
| Tipos de cuantizacion | Variantes ONNX; detalles de precisión (fp32/fp16/int8) no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, compatible con transformers.js |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo. Según los metadatos, se trata de un modelo de la familia DPDFNet entrenado por Ceva para tareas de audio a audio. Este repositorio redistribuye los ficheros ONNX de la variante DPDFNet-2 a 48 kHz en calidad alta (HR) para su uso en el navegador.

No se dispone de información pública sobre datos de entrenamiento, número de tokens o muestras, composición del dataset, ni sobre el uso de técnicas de ajuste (RLHF/DPO). Tampoco se documenta ninguna innovación técnica específica más allá de su exportación a ONNX para inferencia cliente.

## Capacidades
- Procesado de audio a audio (pipeline audio-to-audio).
- Ejecución en navegador mediante transformers.js y ONNX Runtime Web.
- Inferencia en cliente sin requerir backend.
- No disponible: capacidad de generación de texto, código o razonamiento.
- No disponible: soporte de tool calling o function calling.
- No disponible: soporte de agentes o razonamiento multi-paso.
- No disponible: capacidades multilingües.
- No disponible: capacidades de visión o audio-texto.

## Casos de uso
- Realce de audio en el navegador: integración en una aplicación web que capture audio del micrófono y aplique el modelo en cliente gracias a ONNX Runtime Web, sin enviar datos a un servidor.
- Prototipos de procesado de audio offline: uso en demos estáticas o aplicaciones de página única donde se desea evitar dependencias de backend.
- Investigación y evaluación rápida: carga del modelo en un notebook o página para comparar la salida de DPDFNet con otras técnicas de procesado antes de adoptarlo en producción.
- Integración en herramientas web para creadores: filtrado o mejora de grabaciones directamente en el navegador antes de su descarga.
- Educación y divulgación: ejemplo ejecutable de cómo distribuir un modelo de audio pequeño en formato ONNX y ejecutarlo con transformers.js.
- Despliegue de bajo coste: servir la demo desde un CDN estático, sin infraestructura de inferencia, delegando el cómputo al dispositivo del usuario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; al ejecutarse en navegador, el rendimiento depende de la GPU y de la implementación de ONNX Runtime Web (WebGPU/WASM).
- Compatibilidad con GPU de consumo: probable en equipos con WebGPU, pero no hay datos medidos en la información disponible.
- Opciones de despliegue: transformers.js en navegador (vía ONNX Runtime Web); otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| RabiatS/dpdfnet-web | No disponible | N/A (audio) | No disponible | Apache 2.0 | Hugging Face | Copia recortada para web |
| Ceva-IP/DPDFNet | No disponible | N/A (audio) | No disponible | Apache 2.0 | Hugging Face | Modelo base original |
| Otras alternativas de audio-to-audio | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de información suficiente para una comparativa cuantitativa |

## Limitaciones y advertencias
- Se trata de una copia parcial de Ceva-IP/DPDFNet: faltan ficheros respecto al repositorio original y puede no ser suficiente para otros usos distintos de la demo web para la que fue recortada.
- No se documentan sesgos ni riesgos específicos de alucinación; el modelo no genera texto, pero los resultados de audio pueden degradarse ante entradas fuera de dominio.
- No hay información sobre idiomas, dominio de entrenamiento ni límites de calidad del audio de entrada.
- Aunque la licencia es Apache 2.0, conviene verificar los términos en el repositorio original y conservar la atribución a los autores del modelo.
- No hay datos de benchmarks ni de rendimiento medido; no se debe asumir calidad ni latencia concretas en producción sin evaluación propia.
- Este repositorio depende de transformers.js y ONNX: cualquier cambio en el modelo base u ONNX Runtime puede afectar la compatibilidad.
- La información de la model card es escasa; cualquier uso crítico debería validarse contra Ceva-IP/DPDFNet.

## Enlaces
- Hugging Face: https://huggingface.co/RabiatS/dpdfnet-web
- Modelo base: https://huggingface.co/Ceva-IP/DPDFNet
- Repositorio en GitHub: https://github.com/ceva-ip/DPDFNet
- Demo web: https://www.rabiatsadiq.com/lab/dpdfnet/
