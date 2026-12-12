# pitcany/GLM-5.3-Flash-Maya-M-GGUF

## Resumen

GLM-5.3-Flash-Maya-M-GGUF es una cuantización en formato GGUF del modelo base zai-org/GLM-5.3-Flash, publicada por el usuario pitcany como espejo (mirror) de la build original de peasantsmith. El repositorio no contiene un modelo entrenado de cero, sino una conversión de pesos del modelo GLM-5.3-Flash de Z.ai a cuantización IQ2_S para su uso con el motor de inferencia Project Maya. El tamaño total del repositorio es de 117,1 GB, repartido entre tres ficheros GGUF de pesos (116,0 GB) y dos ficheros auxiliares de visión (1,1 GB).

La relevancia de esta publicación es doble. Por un lado, permite ejecutar una variante del modelo GLM-5.3-Flash en entornos donde el motor Project Maya está disponible, con una cuantización agresiva (IQ2_S) que reduce el peso respecto a los pesos originales en precisión completa. Por otro, la licencia MIT heredada del modelo base facilita su uso comercial, algo poco habitual en modelos de gran tamaño. No obstante, al tratarse de un mirror de un tercero y no de una publicación oficial de Z.ai, la información técnica disponible en la model card es mínima y remite al repositorio de origen para detalles de receta de construcción y resultados.

La model card no proporciona datos sobre arquitectura, número de parámetros, longitud de contexto ni idiomas soportados. Toda la información técnica de esta ficha que no aparezca explícitamente en la model card se marca como "no disponible", conforme a la política de no inventar datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_S (ficheros de pesos); F16 para el mmproj de visión |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base zai-org/GLM-5.3-Flash) |
| Formato de pesos | GGUF (3 shards de pesos + 2 ficheros de visión) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base GLM-5.3-Flash en la model card proporcionada. El repositorio es una cuantización, no un entrenamiento: los pesos se han convertido a formato GGUF con cuantización IQ2_S y se han dividido en tres ficheros de 00001 a 00003. Los ficheros de visión (mmproj-GLM-5.3-Flash-F16.gguf y GLM-5.3-Flash-vocab.gguf) sugieren que el modelo base incorpora capacidades multimodales de imagen, aunque la model card no detalla el mecanismo.

La build se ha realizado con el motor Project Maya, cuyo repositorio se enlaza en la model card. La model card indica que la receta de construcción, los otros tamaños de la familia Maya y los resultados están en el repositorio de origen peasantsmith/GLM-5.3-Flash-Maya-GGUF, no en este mirror. El drafter DFlash2 del repositorio fuente tiene una licencia distinta y no está incluido en este mirror, por lo que no se puede confirmar si el modelo soporta decodificación especulativa en esta build.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del repositorio indica uso orientado a diálogo.
- Procesamiento de visión: la presencia de ficheros mmproj y vocab en el directorio vision sugiere soporte de entrada de imágenes, aunque no se detalla en la model card.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que el modelo puede servirse a través de endpoints compatibles con la API de Hugging Face o motores de inferencia estándar.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o código: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue en entornos con Project Maya: el modelo está empaquetado específicamente para el motor Project Maya, por lo que su caso de uso principal es la inferencia con ese runtime. Se usaría cargando los tres shards IQ2_S y, si se requiere visión, los ficheros del directorio vision.
- Inferencia con requisitos de memoria reducidos: la cuantización IQ2_S reduce el peso respecto a precisión completa, lo que permite ejecutar el modelo en hardware con menos VRAM o RAM que la versión original. Es adecuado para experimentación en estaciones de trabajo con GPUs de gama alta pero no de数据中心.
- Archivado y redundancia de pesos: al ser un mirror byte a byte con SHA256SUMS verificables, sirve como copia de seguridad del build original para garantizar disponibilidad si el repositorio fuente desaparece.
- Investigación sobre cuantización extrema: investigadores que estudien el impacto de IQ2_S en la calidad de salida de modelos GLM pueden usar este repositorio como punto de partida, comparando con otras cuantizaciones del mismo modelo base.
- Evaluación de pipelines multimodales: si el modelo base confirma capacidades de visión, los ficheros mmproj permitirían probar tareas de descripción de imágenes o VQA en un entorno con Project Maya.
- Integración en servicios conversacionales: la etiqueta "conversational" y "endpoints_compatible" sugieren su uso en backends de chat, siempre que se valide previamente la calidad de la cuantización IQ2_S en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio de origen peasantsmith/GLM-5.3-Flash-Maya-GGUF para consultar los resultados, que no se incluyen en este mirror.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos IQ2_S ocupan 116,0 GB, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM combinada) para cargar el modelo completo, más overhead del runtime. Los ficheros de visión añaden 1,1 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Por el volumen de pesos, se requerirían GPUs con 80 GB o más (A100, H100) en configuración multi-GPU, o un sistema con suficiente RAM para offloading.
- ¿Cabe en GPU de consumo? No es probable con los 116 GB de pesos; se necesitaría offloading a RAM del sistema o almacenamiento, con la penalización de latencia correspondiente.
- Opciones de despliegue: Project Maya (motor indicado en la model card). No se confirma compatibilidad con llama.cpp, Ollama, vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no proporciona datos de parámetros, contexto ni rendimiento del modelo base, y no se han identificado en la información proporcionada modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Mirror no oficial: el repositorio es una copia de un tercero (peasantsmith) y no una publicación de Z.ai. La información técnica es mínima y remite al repositorio fuente.
- Cuantización IQ2_S: es una cuantización muy agresiva, con la consiguiente pérdida de calidad respecto a los pesos originales. No se han publicado evaluaciones de esa pérdida en este repositorio.
- Sin drafter DFlash2: el drafter de decodificación especulativa del repositorio fuente no está incluido por tener licencia distinta, lo que puede afectar al rendimiento si se esperaba usarlo.
- Idiomas no especificados: no se puede confirmar el soporte multilingüe ni la calidad en castellano.
- Licencia MIT: permite uso comercial, pero conviene verificar el fichero LICENSE incluido y las condiciones del modelo base zai-org/GLM-5.3-Flash.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Compatibilidad de runtime limitada: el empaquetado está orientado a Project Maya; otros motores pueden no cargar los ficheros correctamente.
- Fecha de creación futura (2026-12-11): la metadata del repositorio indica una fecha posterior a la actual, lo que puede indicar un error de registro o una publicación programada; conviene verificarlo antes de confiar en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pitcany/GLM-5.3-Flash-Maya-M-GGUF
- Repositorio de origen (build original): https://huggingface.co/peasantsmith/GLM-5.3-Flash-Maya-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Motor Project Maya: https://github.com/mw00/project-maya
