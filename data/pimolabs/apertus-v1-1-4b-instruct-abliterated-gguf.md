# pimolabs/Apertus-v1.1-4B-Instruct-abliterated-GGUF

## Resumen

Apertus-v1.1-4B-Instruct-abliterated-GGUF es la conversion a formato GGUF de un derivado de investigacion del modelo Apertus v1.1 4B Instruct de Swiss AI, publicado por pimolabs. El objetivo principal es ofrecer una version cuantizada y ejecutable localmente (Ollama, llama.cpp) del modelo base, ademas de aplicar una edicion de pesos de tipo "abliterated" que reduce la tasa de rechazos del modelo original. Es un modelo de generacion de texto conversacional con formato de chat integrado en el propio archivo GGUF.

El modelo cuenta con 3.825.361.920 parametros (segun los metadatos del Hub), lo que lo situa en la categoria de 4B, con un tamano de repositorio de 2.4 GB. La publicacion es reciente (26 de diciembre de 2026) y esta pensada para investigacion, con licencia Apache 2.0, lo que facilita la experimentacion y el despliegue sin restricciones comerciales estrictas, aunque el proyecto original impone una politica de uso aceptable.

Su relevancia radica en que permite ejecutar en hardware modesto una variante del modelo Apertus con capacidad conversacional, plantilla de chat embebida y comportamiento de rechazo reducido, util para estudios sobre alineacion y seguridad, pero con advertencias explicitas sobre la naturaleza no oficial y no verificada de sus salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 3.825.361.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se referencia Q4_K_M en el ejemplo de Ollama) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo base Apertus v1.1 4B Instruct en la informacion disponible. Se trata de una conversion GGUF del modelo derivado de pimolabs, que a su vez procede del checkpoint Transformers de Swiss AI. La conversion y la cuantizacion se realizaron con llama.cpp b13721, y el GGUF embebe la plantilla de chat de Apertus. La edicion de pesos tipo "abliterated" se aplico en la version de investigacion del modelo base, y la model card indica que las mediciones de benchmarks y de rechazos del modelo padre se realizaron por separado con el checkpoint Transformers.

No se especifican datos de entrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. El modelo es un derivado no oficial y no se ofrecen innovaciones tecnicas adicionales documentadas.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Capacidad de recuerdo factual y aritmetica basica (verificada en pruebas de humo por el autor del conversion).
- Plantilla de chat integrada en el GGUF.
- Capacidad de ejecucion local con Ollama y llama.cpp.
- Comportamiento de rechazo reducido (atributo de la variante abliterated), orientada a investigacion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Ejecucion local en portatiles o estaciones de trabajo sin GPU: al ser un GGUF cuantizado en Q4_K_M de menos de 2.4 GB, se puede ejecutar en CPU con Ollama y llama.cpp, adecuado para prototipos de chatbot offline sin infraestructura en la nube.
- Investigacion sobre alineacion y tasas de rechazo: la variante abliterated permite estudiar como cambia la tasa de negativas del modelo original frente a peticiones benignas o ambiguas, siempre en entorno de laboratorio.
- Pruebas de generacion conversacional en pipelines de desarrollo: el formato GGUF con plantilla de chat embebida se integra rapidamente en scripts de evaluacion y pruebas de regresion.
- Generacion de texto en entornos con restricciones de conectividad: el modelo se descarga una vez (2.4 GB) y funciona de forma completamente off-line, util para entornos air-gapped de investigacion.
- Prototipado de asistentes de chat de bajo coste: la ventana de contexto no esta documentada, por lo que se limita su uso a conversaciones cortas y no a contextos largos.
- Evaluacion comparativa de tecnicas de cuantizacion: la conversion con llama.cpp b13721 sirve como caso de estudio para medir el impacto de Q4_K_M en calidad frente al checkpoint Transformers original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones del modelo padre se realizaron por separado con el checkpoint Transformers y no se incluyen tablas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa parte de los 2.4 GB del repositorio; cabe en GPU de consumo con 4-6 GB de VRAM o menos si se ejecuta solo en CPU.
- GPU recomendadas: no hay recomendacion oficial. Por tamano, GPUs de consumo como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: si, previsiblemente en modelos con 6 GB o mas de VRAM con la cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama (verificado por el autor en 0.40.26 para Windows, ruta CPU), llama.cpp (conversion con b13721).
- Latencia y throughput: no disponibles. El autor indica que la ejecucion con CUDA se agoto durante la evaluacion de prompt en su entorno; como solucion propone iniciar el servidor Ollama con `CUDA_VISIBLE_DEVICES=-1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Apertus-v1.1-4B-Instruct-abliterated-GGUF (este) | 3.83B | no disponible | Apache 2.0 | GGUF | Derivado no oficial, abliterated |
| swiss-ai/Apertus-v1.1-4B-Instruct | no disponible | no disponible | no disponible | Transformers | Modelo base original |
| pimolabs/Apertus-v1.1-4B-Instruct-abliterated | no disponible | no disponible | no disponible | no disponible | Checkpoint de investigacion del que deriva este GGUF |

No se dispone de datos de benchmarks para comparar el rendimiento frente a los modelos base.

## Limitaciones y advertencias

- Es un derivado no oficial; el autor recomienda tratar las salidas como no verificadas y aplicar salvaguardas adecuadas.
- La edicion abliterated reduce la tasa de rechazos, lo que puede incrementar el riesgo de respuestas inapropiadas o no alineadas.
- Riesgo de alucinacion: no se documenta, pero al tratarse de un modelo de 4B cuantizado y sin benchmarks publicados, se recomienda verificacion humana en produccion.
- La longitud de contexto y los idiomas soportados no estan disponibles, lo que limita su uso en aplicaciones que requieran ventanas largas o multilinguismo.
- Riesgo operativo: el autor reporta un timeout en la ruta CUDA bajo su entorno de pruebas, con need de desactivar CUDA como solucion.
- Licencia Apache 2.0, pero la politica de uso aceptable del proyecto original de Swiss AI se mantiene aplicable.
- Uso previsto para investigacion; no se recomienda su despliegue en produccion sin evaluacion adicional.

## Enlaces

- [Hugging Face: pimolabs/Apertus-v1.1-4B-Instruct-abliterated-GGUF](https://huggingface.co/pimolabs/Apertus-v1.1-4B-Instruct-abliterated-GGUF)
- [Modelo base de investigacion: pimolabs/Apertus-v1.1-4B-Instruct-abliterated](https://huggingface.co/pimolabs/Apertus-v1.1-4B-Instruct-abliterated)
- [Modelo original: swiss-ai/Apertus-v1.1-4B-Instruct](https://huggingface.co/swiss-ai/Apertus-v1.1-4B-Instruct)
