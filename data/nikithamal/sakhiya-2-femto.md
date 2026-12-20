# NikitHamal/sakhiya-2-femto

## Resumen

Sakhiya 2 Femto es un modelo de síntesis de voz (text-to-speech) en nepalí desarrollado por Nikit Hamal, diseñado como el nivel más pequeño de la familia Sakhiya. Con solo 38.126 parámetros, es un modelo neuronal de extremo a extremo en un único grafo que convierte texto nepalí en audio a 24.000 Hz en mono. Su relevancia radica en su huella mínima: los pesos ocupan entre 58,5 KB (GGUF Q8_0) y 326,9 KB (ONNX FP16), lo que permite desplegarlo en navegador, dispositivos de borde o CPU sin GPU.

El modelo se distribuye en tres formatos (ONNX FP16, ONNX INT8 y GGUF Q8_0) junto con un `config.json` que define los símbolos fonéticos, el hablante y la configuración de audio. Está pensado para escenarios donde el tamaño y la latencia importan más que la naturalidad absoluta, como interfaces web ligeras o sistemas embebidos con soporte de nepalí.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal de extremo a extremo en un único grafo (single-graph end-to-end neural TTS) |
| Parámetros totales | 38.126 (38K) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantización | FP16 (ONNX), INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v1.0 (`license: other`) |
| Formato de pesos | ONNX (`model.fp16.onnx`, `model.int8.onnx`), GGUF (`model.q8_0.gguf`), `config.json` |

## Arquitectura y entrenamiento

La model card describe el modelo como un TTS neuronal de extremo a extremo en un único grafo, sin detallar la topología interna (tipo de encoder/decoder, presencia de vocoder separado o mecanismos de atención). No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO.

Los datos técnicos disponibles se limitan a la tasa de muestreo de salida (24.000 Hz, mono), el rendimiento en un benchmark de 32 prompts en nepalí (WER cerrado del 17,78 % y CER del 4,73 %) y el factor de tiempo real en CPU con ONNX (0,006x), lo que indica una síntesis muy por encima de la velocidad de reproducción en tiempo real.

## Capacidades

- Síntesis de voz (text-to-speech) en nepalí a partir de texto con símbolos fonéticos definidos en `config.json`.
- Generación de audio a 24.000 Hz en mono.
- Ejecución en navegador mediante el SDK web de Sakhiya (`sakhiya.js`) y en servidor mediante ONNX Runtime (Python/C++) u `onnxruntime-web` (Node.js/navegador).
- Ejecución nativa en C++ o WebAssembly SIMD con el artefacto GGUF Q8_0.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.
- Capacidad multilingüe limitada al nepalí (`ne`).

## Casos de uso

- Interfaces web accesibles en nepalí: integración mediante `sakhiya.js` para leer en voz alta contenido de una página o formulario, con pesos INT8 de 93,5 KB que se cargan rápidamente en el navegador.
- Sistemas embebidos y dispositivos de borde: el GGUF Q8_0 de 58,5 KB permite ejecutar TTS en C++ o WebAssembly SIMD sin GPU, útil en kioscos o terminales con recursos muy limitados.
- Lectura de notificaciones y alertas en aplicaciones móviles o de escritorio: el factor de tiempo real de 0,006x en CPU garantiza respuestas casi instantáneas incluso en hardware modesto.
- Atención al cliente automatizada en nepalí: generación de respuestas habladas para menús telefónicos o asistentes de voz con latencia baja, aunque con la precisión limitada que refleja el WER del 17,78 %.
- Accesibilidad para personas con discapacidad visual: lectura de texto nepalí en pantalla mediante ONNX Runtime en servidor o en el propio navegador.
- Prototipado e investigación en TTS de bajos recursos: base ligera para experimentar con síntesis en nepalí y comparar cuantizaciones (FP16 frente a INT8 y Q8_0) en distintos entornos de despliegue.
- Locución de avisos en aplicaciones de transporte o comercio local: anuncios breves en nepalí generados en tiempo real en servidores CPU sin necesidad de GPU.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| WER cerrado | 17,78 % | Benchmark de 32 prompts en nepalí |
| CER cerrado | 4,73 % | Benchmark de 32 prompts en nepalí |
| Factor de tiempo real (CPU, ONNX) | 0,006x | Inferencia en CPU con ONNX Runtime |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; con pesos de 58,5 KB a 326,9 KB, el modelo cabe en memoria RAM/VRAM de cualquier dispositivo, incluidos microcontroladores con suficiente memoria.
- GPU recomendadas: no requiere GPU; funciona en CPU con ONNX Runtime. Cualquier GPU es sobrada para el modelo.
- Cabe en cualquier GPU de consumo (y en CPU sin GPU), dado su tamaño de 38K parámetros.
- Opciones de despliegue: ONNX Runtime (Python/C++), `onnxruntime-web` (Node.js/navegador), SDK web Sakhiya (`sakhiya.js`), ejecución nativa C++ o WebAssembly SIMD con GGUF Q8_0.
- Latencia y throughput: factor de tiempo real de 0,006x en CPU con ONNX, es decir, aproximadamente 166 veces más rápido que el tiempo real; no se proporcionan cifras de throughput en tokens o caracteres por segundo.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia de categoría, los sistemas TTS neuronales habituales (por ejemplo, familias VITS o FastSpeech) manejan decenas de millones de parámetros, frente a los 38K de Sakhiya 2 Femto, pero no se dispone de datos verificados de esos modelos en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sakhiya 2 Femto | 38.126 | no aplica (TTS) | Sakhiya Preview Model License v1.0 | Hugging Face, GitHub, demo web |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado solo en nepalí, no cubre otros idiomas ni acentos.
- Riesgo de alucinación: no aplica en el sentido textual, pero la precisión de síntesis es limitada (WER del 17,78 % y CER del 4,73 % en el benchmark de 32 prompts), por lo que pueden aparecer errores de pronunciación o inteligibilidad.
- Limitaciones de contexto o idioma: únicamente nepalí (`ne`); no hay soporte multilingüe ni de mezcla de idiomas.
- Restricciones de licencia: la Sakhiya Preview Model License v1.0 permite uso personal, educativo, de investigación y comercial con atribución obligatoria ("Voice by Sakhiya" más enlace a https://github.com/NikitHamal/Sakhiya). Prohíbe la redistribución de pesos modificados, el entrenamiento de otros modelos de voz con las salidas o los pesos, y la suplantación de identidad.
- Caveats para producción: el modelo es un nivel "Femto" de la familia, orientado a mínima huella más que a máxima calidad; el repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo aparece como 0.0 GB en los metadatos del Hub, por lo que conviene verificar la integridad de los archivos con `SHA256SUMS.txt` antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-femto
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
