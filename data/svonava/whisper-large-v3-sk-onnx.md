# svonava/whisper-large-v3-sk-onnx

## Resumen

Whisper Large-v3 Slovak (ONNX) es una conversión al formato ONNX del modelo de reconocimiento automático del habla `NaiveNeuron/whisper-large-v3-sk`, un ajuste fino del Whisper large-v3 de OpenAI especializado en eslovaco. Lo publica el usuario svonava con el objetivo de habilitar la inferencia en navegador mediante Transformers.js y ONNX Runtime Web, algo que no existía en el repositorio original. El modelo base fue desarrollado por Erik Božík y Marek Šuppa (NaiveNeuron) y entrenado sobre SloPalSpeech, un corpus de 2.800 horas de discurso parlamentario eslovaco.

La relevancia de esta conversión radica en que empaqueta los pesos en variantes cuantizadas listas para WebGPU (`q4f16`) y para CPU/WASM (`uint8` en el codificador y `q4` en el decodificador), con los ficheros de pesos externos fragmentados por debajo de 256 MB para facilitar su carga desde el navegador. Además, conserva las capas de alineación de atención cruzada necesarias para generar marcas de tiempo a nivel de palabra.

Se trata de un modelo de la familia Whisper large-v3 (arquitectura transformer encoder-decoder, aproximadamente 1.550 millones de parámetros en su versión original) orientado exclusivamente al idioma eslovaco. Su licencia MIT y su formato ONNX lo hacen adecuado para aplicaciones web de transcripción que requieran privacidad, ya que el audio no necesita salir del dispositivo del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | no disponible (el modelo base Whisper large-v3 tiene aproximadamente 1.550 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v3 usa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | q4f16 (WebGPU), uint8 + q4 (WASM/CPU) |
| Idiomas soportados | eslovaco (sk) |
| Licencia | MIT |
| Formato de pesos | ONNX (con ficheros `.onnx_data` externos fragmentados) |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino de `openai/whisper-large-v3`, un transformer encoder-decoder diseñado para reconocimiento automático del habla. El ajuste se realizó sobre SloPalSpeech, un corpus de 2.800 horas de discurso parlamentario eslovaco descrito en el artículo arXiv:2509.19270. No se dispone de información detallada sobre la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

Esta conversión concreta no modifica los pesos del modelo original: se limita a exportarlos a ONNX y cuantizarlos. Se conservan las capas de alineación de atención cruzada en los índices `[7, 10, 12, 13, 16, 17, 19, 21, 24, 25]`, lo que permite generar marcas de tiempo a nivel de palabra. Los ficheros de pesos externos se fragmentan por debajo de 256 MB para su carga en navegador, y se ofrecen dos configuraciones: WebGPU (`q4f16` en codificador y decodificador) y WASM/CPU (`uint8` en codificador y `q4` en decodificador).

## Capacidades

- Reconocimiento automático del habla en eslovaco.
- Transcripción de audio con marcas de tiempo a nivel de palabra (`return_timestamps: "word"`).
- Inferencia en navegador mediante Transformers.js y ONNX Runtime Web.
- Ejecución acelerada por WebGPU o por CPU/WASM.
- Soporte de la tarea de transcripción (`task: "transcribe"`).
- No se documentan capacidades de traducción, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones en eslovaco dentro del navegador: al ejecutarse en WebGPU o WASM, el audio no abandona el dispositivo del usuario, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeo con marcas de tiempo por palabra: las capas de alineación conservadas permiten generar subtítulos sincronizados a nivel de palabra.
- Actas de sesiones parlamentarias: el modelo base se entrenó sobre discurso parlamentario eslovaco, por lo que encaja en la transcripción de debates y sesiones oficiales.
- Aplicaciones web de dictado: integrable en editores o formularios web mediante Transformers.js sin necesidad de backend de inferencia.
- Herramientas de accesibilidad: transcripción en tiempo real de audio para personas con discapacidad auditiva en páginas web.
- Procesamiento por lotes en el cliente: transcripción de archivos de audio locales en aplicaciones de escritorio basadas en web (Electron, Tauri) usando la variante WASM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los ficheros cuantizados suman aproximadamente 2,5 GB en el repositorio completo, pero cada configuración carga solo un subconjunto (codificador y decodificador de una precisión).
- GPU recomendadas: no disponible. La variante `q4f16` está pensada para WebGPU, por lo que requiere un navegador con soporte de WebGPU (Chrome/Edge recientes).
- GPU de consumo: no se especifican modelos concretos; al ser una conversión para navegador, el objetivo es ejecutarse en GPUs integradas o dedicadas con WebGPU.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web (WebGPU o WASM/CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| svonava/whisper-large-v3-sk-onnx | no disponible (base ~1.550 M) | no disponible | sk | MIT | ONNX |
| NaiveNeuron/whisper-large-v3-sk | no disponible (base ~1.550 M) | no disponible | sk | MIT | safetensors (presumible) |
| openai/whisper-large-v3 | ~1.550 M | ventanas de 30 s | multilingue | MIT | safetensors, etc. |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en eslovaco; no debe esperarse un buen rendimiento en otros idiomas.
- Al derivar de Whisper, puede presentar sesgos heredados del corpus de entrenamiento (discurso parlamentario), lo que puede afectar a la transcripción de registros coloquiales o acentos no representados.
- Riesgo de alucinación en pasajes de audio con ruido, silencios o habla solapada, comportamiento conocido en la familia Whisper.
- La cuantización a `q4f16`, `uint8` y `q4` puede degradar la precisión de la transcripción respecto a los pesos originales en precisión completa.
- El soporte de WebGPU depende del navegador y del dispositivo; en entornos sin WebGPU se recurre a WASM, con mayor latencia.
- Aunque la licencia es MIT, conviene verificar las condiciones de los pesos originales de OpenAI Whisper large-v3 antes de un uso comercial a gran escala.
- El repositorio tiene un uso muy bajo (50 descargas, 0 likes) y no se han publicado evaluaciones independientes de esta conversión concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/svonava/whisper-large-v3-sk-onnx
- Modelo base (ajuste fino eslovaco): https://huggingface.co/NaiveNeuron/whisper-large-v3-sk
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Artículo SloPalSpeech (arXiv:2509.19270): https://arxiv.org/abs/2509.19270
