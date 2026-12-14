# NTRanch/MiniCPM5-15B-A2.5B-TFQ-2.00

## Resumen

MiniCPM5-15B-A2.5B-TFQ-2.00 es un checkpoint cuantizado del modelo base openbmb/MiniCPM5-15B-A2.5B, publicado originalmente por TensorFold bajo su esquema TensorFold Quantization (TFQ) en version 2.00. Este repositorio concreto, alojado por NTRanch, es un espejo sin modificaciones (mirror) del checkpoint original, con verificación sha256 de que cada archivo de pesos es idéntico byte a byte al del repositorio de origen. El propósito declarado es el archivo y la posibilidad de volver a descargar el modelo si el repositorio original deja de estar disponible.

El modelo base es un Mixture of Experts (MoE) de OpenBMB, identificado en los metadatos como minicpm5_moe, con 15B parámetros totales y 2.5B parámetros activos por token según la nomenclatura del nombre. La cuantización TFQ 2.00 reduce el tamaño del repositorio a 6.2 GB, lo que sugiere una compresión agresiva respecto a los pesos originales en precisión completa (el recuento de parámetros de los pesos almacenados en el Hub es de 1.328.077.024, coherente con un checkpoint cuantizado de bajo bit-width). La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligatorias de atribución.

La relevancia de esta ficha es doble: por un lado documenta una variante cuantizada de un MoE de la familia MiniCPM5 orientada a despliegue con requisitos de memoria reducidos; por otro, advierte de que se trata de un espejo de archivo con cero descargas y cero likes en el momento de la consulta, sin model card técnica propia más allá de la declaración de mirror. No se dispone de información publicada sobre benchmarks, idiomas o detalles de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (minicpm5_moe), transformer con capas MoE |
| Parametros totales | 15B (según nombre del modelo base); recuento de pesos almacenados en el Hub: 1.328.077.024 |
| Parametros activos | 2.5B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ 2.00 (TensorFold Quantization), esquema propietario del publicador original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6.2 GB |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Tipo de publicacion | Mirror sin modificaciones del checkpoint TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.00 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un Mixture of Experts de la familia MiniCPM5, con 15B parámetros totales y 2.5B activos por token, según la nomenclatura del identificador. Esto implica que en cada paso de inferencia solo se activa una fracción de los expertos, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamaño total. No se dispone en la información proporcionada de detalles sobre el número de expertos, la estrategia de enrutamiento (top-k), la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO.

La innovación técnica documentada en este repositorio es la cuantización TFQ 2.00 aplicada por TensorFold sobre los pesos del modelo base. El esquema TFQ (TensorFold Quantization) es propietario del publicador original y no se detalla en la model card del mirror: no se especifica el bit-width efectivo, el tipo de granularidad (por tensor, por canal o por grupo) ni las técnicas de compensación de error empleadas. El resultado es un checkpoint de 6.2 GB en safetensors, verificado byte a byte contra el repositorio de origen mediante hashes LFS sha256. Este repositorio no añade ningún entrenamiento ni ajuste adicional: es un espejo de archivo.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base openbmb/MiniCPM5-15B-A2.5B, sin documentación específica en este mirror.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución con memoria reducida: al ser una cuantización TFQ 2.00 de 6.2 GB, permite cargar el modelo en entornos con menos VRAM que la versión en precisión completa, siempre que el runtime soporte el esquema TFQ.

## Casos de uso

- Archivo y preservación de modelos: el caso de uso principal y declarado de este repositorio es servir como copia de seguridad del checkpoint TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.00, permitiendo volver a descargar los pesos byte-idénticos si el repositorio original desaparece. Adecuado por la verificación sha256 incluida.
- Despliegue en entornos con VRAM limitada: al ocupar 6.2 GB en safetensors, el checkpoint puede cargarse en GPUs de consumo con 8-12 GB si el runtime soporta TFQ 2.00, reduciendo el coste de infraestructura frente al modelo en precisión completa.
- Investigación sobre cuantización: útil para estudiar el impacto del esquema TFQ 2.00 en la calidad de un MoE de 15B/2.5B activos, comparando salidas contra el modelo base sin cuantizar en tareas controladas.
- Evaluación de MoE con activación dispersa: el modelo permite medir el throughput real de un MoE con 2.5B parámetros activos en hardware modesto, útil para dimensionar pipelines de inferencia.
- Pruebas de compatibilidad de runtimes: sirve para validar si un motor de inferencia concreto (vLLM, llama.cpp u otros) reconoce y ejecuta correctamente pesos TFQ 2.00 sobre arquitectura minicpm5_moe.
- Reproducibilidad de experimentos: al ser un mirror verificado, garantiza que un experimento publicado que referencie este checkpoint pueda replicarse con exactamente los mismos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 6.2 GB solo para los pesos; con overhead de runtime y caché KV, se recomienda un mínimo de 8-10 GB de VRAM para contexto corto, y más si el contexto es largo (longitud de contexto no disponible).
- GPU recomendadas: no hay datos específicos publicados para este checkpoint; por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A10, L4 y superiores, siempre que el runtime soporte TFQ 2.00.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más, condicionado al soporte del esquema de cuantización por parte del motor de inferencia.
- Opciones de despliegue: no disponible; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI. El formato safetensors con cuantización TFQ propietaria puede requerir herramientas específicas de TensorFold.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-TFQ-2.00 (este) | 15B | 2.5B | no disponible | Apache 2.0 | Mirror en HF, 0 descargas |
| openbmb/MiniCPM5-15B-A2.5B | 15B | 2.5B | no disponible | Apache 2.0 (heredada) | Repositorio original de OpenBMB |
| TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.00 | 15B | 2.5B | no disponible | Apache 2.0 | Repositorio original de la cuantización |

La comparativa se limita a las tres variantes del mismo modelo base porque la información proporcionada no incluye datos de rendimiento que permitan contrastar con arquitecturas alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un mirror de archivo: no aporta mejoras, correcciones ni documentación técnica propia; cualquier problema del checkpoint original se hereda sin cambios.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación por parte de la comunidad.
- El esquema TFQ 2.00 es propietario de TensorFold y no se documenta en este repositorio: bit-width, granularidad y compatibilidad con motores de inferencia son desconocidos.
- No se declaran idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingüe o ventanas largas sin probarlo empíricamente.
- Riesgo de degradación por cuantización: al no haber benchmarks publicados, no puede descartarse pérdida de calidad en razonamiento, código o matemáticas respecto al modelo base sin cuantizar.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen para este checkpoint.
- Sesgos: no documentados; se heredan los del modelo base de OpenBMB, que no se detallan en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene verificar que el fichero LICENSE incluido en el repositorio cubra tanto los pesos del modelo base como la cuantización.
- Fecha de creación futura en los metadatos (2026-12-13): conviene tratar las fechas del Hub con cautela al planificar dependencias.

## Enlaces

- Repositorio del mirror: https://huggingface.co/NTRanch/MiniCPM5-15B-A2.5B-TFQ-2.00
- Repositorio original de la cuantización: https://huggingface.co/TensorFold/MiniCPM5-15B-A2.5B-TFQ-2.00
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
