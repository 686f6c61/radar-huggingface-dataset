# ranvier-labs/Kokoro-82M-safetensors

## Resumen

Kokoro-82M-safetensors es una redistribución del modelo de síntesis de voz Kokoro-82M desarrollado originalmente por hexgrad, publicada por el usuario ranvier-labs. Se trata de un reempaquetado de los pesos originales desde el formato de serialización de PyTorch (pickles `.pth`) a SafeTensors, sin modificar ningún tensor, valor ni tipo de dato (float32 en todos los casos). El modelo base es un sistema de text-to-speech de arquitectura compacta con aproximadamente 81,7 millones de parámetros, lo que lo sitúa en la gama ultraligera de modelos TTS.

La relevancia de esta ficha radica en dos aspectos. Por un lado, Kokoro-82M es un modelo TTS que ha ganado tracción en la comunidad por su relación calidad-tamaño, y esta versión en SafeTensors elimina la dependencia de `torch.load` sobre pickles, lo que reduce la superficie de ataque al cargar pesos de terceros y facilita la integración con pipelines que exigen formatos de pesos seguros. Por otro lado, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y la información disponible se limita estrictamente a la model card del reempaquetado: no se documentan arquitectura interna, datos de entrenamiento, idiomas soportados ni benchmarks.

El modelo se distribuye bajo licencia Apache-2.0, heredada del modelo original, y el repositorio ocupa 0,4 GB. No se dispone de información sobre el pipeline de entrenamiento ni sobre las capacidades multilingües más allá de lo que indique el modelo base, que no se detalla en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS; el reempaquetado conserva los módulos `bert`, `bert_encoder`, `predictor`, `text_encoder` y `decoder`) |
| Parametros totales | 81.763.410 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en float32) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (`model.safetensors`, 548 tensores; voces en `voices/<nombre>.safetensors`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de la estructura de módulos que aparece en el state dict: `bert`, `bert_encoder`, `predictor`, `text_encoder` y `decoder`. Esta organización sugiere un pipeline TTS con un codificador textual de inspiración BERT, un predictor de duración/prosodia y un decodificador de audio, pero no se confirma en la documentación proporcionada. El reempaquetado no altera la arquitectura: se limita a renombrar las claves eliminando el prefijo `module.` y a convertir los tensores de pickles a SafeTensors manteniendo los dtypes originales (float32).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo original. El checkpoint de origen es `kokoro-v1_0.pth` (SHA-256 `496dba118d1a58f5f3db2efc88dbdc216e0483fc89fe6e47ee1f2c53f18ad1e4`), correspondiente al commit `f3ff3571791e39611d31c381e3a41a3af07b4987` del repositorio `hexgrad/Kokoro-82M`. Cualquier detalle de entrenamiento debe consultarse en la model card del modelo base, no incluida en la información proporcionada.

## Capacidades

- Síntesis de voz a partir de texto (pipeline `text-to-speech`), con pesos y voces empaquetados en SafeTensors.
- Carga de voces individuales como un tensor `voice` de forma `[510, 1, 256]` desde `voices/<nombre>.safetensors`.
- Compatibilidad con el ecosistema SafeTensors mediante `safetensors.torch.load_file`, lo que permite reconstruir los state dicts por módulo.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio de entrada ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades especiales adicionales (clonación de voz, control de estilo, emoción) más allá de la síntesis con voces predefinidas.

## Casos de uso

- Lectura de artículos y documentos en aplicaciones de accesibilidad: el modelo puede convertir texto a voz con un footprint de 0,4 GB, adecuado para ejecutarse en dispositivos con recursos limitados y para integrarse en lectores de pantalla o asistentes de lectura.
- Generación de audiolibros y pódcast automatizados: al ser un modelo TTS ligero, permite sintetizar pasajes largos por lotes sin requerir GPUs de gran capacidad, siempre que se validen los idiomas y voces disponibles en el modelo base.
- Integración en pipelines de CI/CD para pruebas de regresión de audio: el formato SafeTensors y la estructura determinista de claves facilitan la carga programática y la comparación de salidas en tests automatizados.
- Asistentes de voz embebidos en aplicaciones de escritorio o móviles: los 81,7 M de parámetros y el tamaño de repositorio de 0,4 GB permiten despliegues en entornos con memoria limitada, previa verificación de latencia y calidad.
- Prototipado rápido de interfaces conversacionales: la carga mediante `safetensors.torch.load_file` y la separación de voces en ficheros independientes simplifican el cambio de locutor en demos y pruebas de concepto.
- Servicios de narración bajo demanda en entornos con requisitos de seguridad de la cadena de suministro: al evitar pickles de PyTorch, se reduce el riesgo asociado a la deserialización de pesos de terceros, lo que encaja en políticas que exigen formatos de pesos auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño de los pesos en float32 (81,7 M de parámetros, aproximadamente 0,33 GB solo en pesos), se puede estimar un consumo de VRAM en el rango de 1 a 2 GB incluyendo activaciones y buffers, pero esta cifra no está confirmada en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo es candidato a ejecutarse en GPUs consumer, pero no se documenta compatibilidad ni rendimiento con modelos concretos (A100, H100, RTX 4090, etc.).
- ¿Cabe en GPU consumer? Por el número de parámetros es plausible, pero no se confirma en la documentación disponible.
- Opciones de despliegue: no se documentan en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI; estos motores están orientados a modelos de lenguaje y no necesariamente soportan TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparativa con alternativas TTS de tamaño similar requeriría datos de benchmarks y especificaciones que no se incluyen en la model card del reempaquetado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kokoro-82M-safetensors (este) | 81,7 M | No disponible | Apache-2.0 | Hugging Face |
| Alternativas TTS comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La información disponible es exclusivamente la model card del reempaquetado; no se documentan sesgos, tasas de alucinación ni limitaciones de idioma del modelo base.
- Al ser un modelo TTS, el riesgo principal no es la alucinación factual sino la pronunciación incorrecta, la prosodia anómala o la generación de audio inteligible pero erróneo en textos con nombres propios, siglas o dominios especializados.
- No se confirman los idiomas soportados; cualquier uso en producción multilingüe debe validarse contra el modelo base antes de desplegarse.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la model card original de `hexgrad/Kokoro-82M` por si existen condiciones adicionales sobre las voces o los datos de entrenamiento.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de mantenimiento ni de validación comunitaria de la integridad del reempaquetado más allá del hash del checkpoint de origen indicado.
- El uso de SafeTensors reduce el riesgo de ejecución de código arbitrario al cargar pesos, pero no elimina la necesidad de auditar el código de inferencia que acompaña al modelo.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que las estimaciones de despliegue deben realizarse empíricamente.

## Enlaces

- Repositorio del reempaquetado: https://huggingface.co/ranvier-labs/Kokoro-82M-safetensors
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Commit del modelo base referenciado: `f3ff3571791e39611d31c381e3a41a3af07b4987`
- Documentación de SafeTensors: no disponible en la información proporcionada
- Paper, blog o demo del modelo base: no disponibles en la información proporcionada
