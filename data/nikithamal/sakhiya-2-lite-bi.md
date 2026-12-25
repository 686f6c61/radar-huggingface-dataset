# NikitHamal/sakhiya-2-lite-bi

## Resumen

Sakhiya 2 Lite Bilingual (`ne` + `en`) es un modelo de síntesis de voz (text-to-speech) ultraligero desarrollado por Nikit Hamal, diseñado para generar voz en nepalí, inglés y combinaciones de ambos idiomas (code-switching) a 24 kHz en mono. Con tan solo 1,0 M de parámetros, el modelo combina un encoder-decoder neuronal con el sintetizador source-filter ligero `LayaSF`, lo que permite ejecutarlo en CPU con un consumo de memoria mínimo (1,14 MB en ONNX INT8 y 1,09 MiB en GGUF Q8_0).

El modelo resuelve un problema concreto: la síntesis de voz de calidad razonable para nepalí, un idioma con escasa representación en el ecosistema TTS open source, manteniendo un tamaño lo suficientemente reducido como para integrarse en lectores de pantalla, aplicaciones móviles o entornos sin GPU. Su formato en ONNX y GGUF facilita el despliegue tanto con ONNX Runtime como con runtimes nativos basados en llama.cpp/GGML.

Es relevante ahora porque demuestra que es posible ofrecer TTS bilingüe con code-switching en un modelo de ~1 M de parámetros, algo poco habitual en la categoría, y porque publica pesos en cuantización INT8 y Q8_0 listos para producción en entornos con recursos muy limitados. El repositorio principal, el demo en vivo y la guía de integración están disponibles públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neural encoder-decoder + sintetizador `LayaSF` source-filter |
| Parametros totales | 1,0 M (997.411 segun la model card; 998.597 segun los metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, procesa texto por fonemas) |
| Tipos de cuantizacion | INT8 (ONNX) y Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) e inglés (`en`), incluyendo code-switching |
| Licencia | Sakhiya Preview Model License v1.0 (`license: other`) |
| Formato de pesos | ONNX (`laya_enc.int8.onnx`, `laya_dec.int8.onnx`) y GGUF (`model.q8_0.gguf`) |
| Frecuencia de muestreo | 24.000 Hz, mono |
| Tamaño de pesos | 1,14 MB ONNX INT8 (0,45 MB encoder + 0,69 MB decoder); 1,09 MiB GGUF Q8_0 |

## Arquitectura y entrenamiento

La arquitectura consta de dos componentes diferenciados. Por un lado, un encoder-decoder neuronal bilingüe que se encarga de mapear los fonemas y la prosodia del texto de entrada a parámetros acústicos; según la model card, el encoder procesa fonemas y prosodia y el decoder recupera parámetros acústicos. Por otro lado, el sintetizador `LayaSF`, un módulo source-filter que convierte esos parámetros acústicos en la señal de voz final a 24 kHz. Los parámetros DSP de `LayaSF` y la tabla de símbolos fonémicos bilingüe se almacenan en `config.json`, lo que indica que parte del pipeline es determinista y configurable.

No se han publicado datos sobre el conjunto de entrenamiento (número de horas, composición del dataset, técnicas de alineamiento o si se empleó algún tipo de ajuste por refuerzo o destilación). Tampoco se documenta el proceso de cuantización más allá de los formatos publicados (INT8 para ONNX y Q8_0 para GGUF). La innovación técnica destacable es la combinación de un backbone neuronal mínimo con un sintetizador source-filter explícito, lo que reduce drásticamente el número de parámetros necesarios frente a arquitecturas puramente neuronales de extremo a extremo.

## Capacidades

- Síntesis de voz en nepalí (`ne`) e inglés (`en`) a partir de texto.
- Soporte de code-switching nepalí-inglés dentro de una misma locución, algo poco común en modelos TTS ligeros.
- Generación de audio a 24 kHz en mono, formato adecuado para lectores de pantalla y aplicaciones de voz.
- Inferencia en CPU con requisitos de memoria mínimos gracias a los formatos INT8 (ONNX) y Q8_0 (GGUF).
- Uso de una tabla de fonemas bilingüe y parámetros DSP configurables mediante `config.json`, lo que permite ajustar el pipeline source-filter.
- No se documentan capacidades de clonación de voz, control de emociones, tool calling, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- **Lectores de pantalla para nepalí**: el modelo sintetiza texto nepalí e inglés a 24 kHz con un consumo de memoria de ~1 MB, lo que permite integrarlo en lectores de pantalla ligeros y en dispositivos de bajo coste sin GPU.
- **Aplicaciones móviles offline de accesibilidad**: su tamaño en INT8 (1,14 MB) y el soporte de ONNX Runtime posibilitan empaquetar el TTS dentro de apps móviles que funcionen sin conexión en zonas con conectividad limitada, un escenario frecuente en Nepal.
- **Locuciones bilingües con code-switching**: en contextos donde el texto mezcla nepalí e inglés (documentación técnica, avisos administrativos, interfaces de usuario), el modelo puede leer frases mixtas sin cambiar de motor TTS.
- **Integración en pipelines de atención al cliente**: el modelo puede servir como capa de vocalización de respuestas de texto generadas por un LLM, siempre que el texto esté en nepalí o inglés, y ejecutándose en el mismo servidor CPU que el resto del stack.
- **Generación de audiolibros y contenidos educativos en nepalí**: el bajo coste de inferencia en CPU permite procesar grandes volúmenes de texto para producir audiolibros o materiales didácticos a 24 kHz sin depender de GPUs dedicadas.
- **Prototipado y demos de voz**: la disponibilidad de un demo en vivo y una guía de integración en el repositorio facilita probar el modelo en prototipos web o en aplicaciones de investigación que necesiten una voz nepalí/inglesa sin infraestructura pesada.
- **Sistemas embebidos y dispositivos IoT con altavoz**: el tamaño de ~1 MB y la ejecución en CPU permiten incorporar síntesis de voz en dispositivos embebidos que emitan avisos o instrucciones en nepalí e inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no aplica en sentido estricto; los pesos ocupan 1,14 MB (ONNX INT8) o 1,09 MiB (GGUF Q8_0), por lo que la inferencia puede ejecutarse íntegramente en CPU con un consumo de RAM del orden de unos pocos MB adicionales para buffers y el pipeline DSP.
- **GPU recomendadas**: no se especifican; el diseño está orientado a CPU. Cualquier GPU moderna podría ejecutarlo, pero no aporta ventajas claras por el tamaño reducido del modelo.
- **¿Cabe en GPU de consumo?**: sí, con enorme margen; cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada.
- **Opciones de despliegue**: ONNX Runtime para los ficheros `laya_enc.int8.onnx` y `laya_dec.int8.onnx`; runtime nativo para `model.q8_0.gguf` (segun la model card, "native runtime"); el repositorio `NikitHamal/Sakhiya` incluye una guía de integración (`INTEGRATION.md`).
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas con otros modelos TTS. A continuación se ofrece una comparación cualitativa basada únicamente en la información disponible:

| Modelo | Parametros | Idiomas | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Sakhiya 2 Lite Bilingual | ~1,0 M | Nepalí, inglés (code-switching) | ONNX INT8, GGUF Q8_0 | Sakhiya Preview Model License v1.0 | Publicado en HF |
| Alternativas TTS ligeras open source | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables de la misma categoría (TTS ultraligero bilingüe nepalí-inglés).

## Limitaciones y advertencias

- **Licencia restrictiva**: la Sakhiya Preview Model License v1.0 permite uso personal, educativo, de investigación y comercial con atribución obligatoria ("Voice by Sakhiya" más enlace a https://github.com/NikitHamal/Sakhiya). Prohíbe redistribuir pesos modificados, entrenar otros modelos de voz con las salidas o los pesos, y suplantar identidades.
- **Alcance lingüístico limitado**: solo cubre nepalí e inglés; no se documenta soporte para otros idiomas ni para acentos o dialectos específicos.
- **Riesgo de alucinación acústica**: al ser un modelo TTS de ~1 M de parámetros, no se documenta evaluación de inteligibilidad ni de naturalidad; en producción conviene validar la calidad subjetiva (MOS) con audios reales.
- **Sin benchmarks publicados**: no hay métricas objetivas (MOS, WER, RTF) que permitan estimar el rendimiento frente a alternativas.
- **Datos de entrenamiento no disponibles**: se desconoce la procedencia del corpus, lo que dificulta evaluar sesgos de voz, cobertura fonética y posibles problemas de derechos.
- **Modelo en estado "preview"**: la licencia lleva el sufijo "Preview", lo que sugiere que la versión publicada puede cambiar o no recibir soporte a largo plazo.
- **Repo recién creado**: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repositorio figura como 0.0 GB en los metadatos del Hub, por lo que conviene verificar la integridad de los ficheros con `SHA256SUMS.txt` antes de desplegarlo.
- **Dependencia del pipeline DSP**: parte del comportamiento depende de los parámetros de `LayaSF` en `config.json`, por lo que una configuración incorrecta puede degradar la calidad del audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-lite-bi
- Repositorio en GitHub: https://github.com/NikitHamal/Sakhiya
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
