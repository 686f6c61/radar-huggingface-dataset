# remixerdec/Inflect-Nano-v2-GGUF

## Resumen

Inflect-Nano-v2-GGUF es la versión cuantizada en formato GGUF del modelo de síntesis de voz Inflect-Nano-v2, desarrollado originalmente por Owen Song (owensong) y convertida por el usuario remixerdec para el runtime C++/GGML NanoVoice.cpp. Se trata de un modelo text-to-speech (TTS) de voz fija en inglés que genera audio a 24 kHz en mono directamente desde texto, con un presupuesto de apenas 3.966.721 parámetros desplegables (unos 3,96 millones). Su propuesta principal es ofrecer síntesis completa de texto a forma de onda en local con una huella mínima, apta para dispositivos de borde como un ESP32.

La relevancia de esta versión GGUF radica en que permite ejecutar el modelo en CPU sin dependencias de Python ni de frameworks pesados, mediante el runtime NanoVoice.cpp basado en GGML. El repositorio incluye tres cuantizaciones (FP16, Q8_0 y Q4_0) con tamaños que van de 7,94 MB a 2,50 MB, además de un léxico (`lexicon.bin`) generado con el frontend eSpeak v2. El modelo base está publicado bajo licencia Apache-2.0 y el pipeline declarado en el Hub es text-to-speech, con idioma inglés únicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech), con predictor de duración |
| Parametros totales | 3.966.721 (3,96 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | FP16, Q8_0, Q4_0 (Q4_0 con predictor de duración en Q8_0) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería ggml) |
| Frecuencia de salida | 24 kHz mono |
| Tamano de los ficheros | FP16: 7,94 MB; Q8_0: 4,44 MB; Q4_0: 2,50 MB |
| Modelo base | owensong/Inflect-Nano-v2 |
| Runtime | NanoVoice.cpp (C++/GGML) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una familia de modelos TTS end-to-end que combina un codificador de texto, un predictor de duración y un decodificador generativo que produce la forma de onda directamente. En esta versión cuantizada, la variante Q4_0 mantiene el predictor de duración en Q8_0 para preservar la calidad temporal del habla. El modelo base declara 3.966.721 parámetros desplegables y un tamaño de 15,97 MB en FP32.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El modelo se describe como TTS de voz fija en inglés con semillas deterministas, manejo de texto largo e inferencia en CPU o CUDA. El frontend de texto utiliza eSpeak en su versión v2, y el léxico incluido (`lexicon.bin`) se generó a partir de la lista de palabras `cmudict.bin` de la v1 mediante el script `compile-v2-lexicon.py`.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a 24 kHz en mono, directamente de texto a forma de onda.
- Voz fija (no se documenta clonación de voz ni selección de hablante).
- Semillas deterministas: la generación es reproducible con un seed dado.
- Control de velocidad (`--speed`) y de variación (`--variation`) en la inferencia.
- Manejo de texto largo.
- Inferencia en CPU o CUDA.
- Ejecución en dispositivos de borde: el modelo está pensado para edge-AI, con mención explícita a ESP32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni multilingüismo más allá del inglés.

## Casos de uso

- Asistentes de voz en dispositivos de borde: el modelo cabe en 2,50 MB en Q4_0 y puede ejecutarse en CPU o en un ESP32, lo que permite integrar avisos hablados en microcontroladores con memoria muy limitada. En ESP32, el arranque en frío hasta una palabra hablada ronda los 26 segundos, por lo que es adecuado para mensajes cortos y no para conversación fluida.
- Señalización y avisos en sistemas embebidos: frases predefinidas como instrucciones de seguridad, estados de dispositivo o alertas pueden sintetizarse localmente sin conexión a la nube, reduciendo latencia de red y dependencias externas.
- Prototipado rápido de interfaces de voz: al ser un GGUF pequeño con runtime C++ sin Python, permite a desarrolladores incorporar TTS en aplicaciones de escritorio o scripts de línea de comandos con una integración mínima.
- Generación de audio para pruebas y desarrollo: con semillas deterministas y control de variación, el modelo sirve para generar clips reproducibles en tests automatizados de pipelines de audio o en la validación de sistemas que consumen voz sintetizada.
- Aplicaciones de accesibilidad sin conexión: lectura de texto en inglés en entornos sin conectividad, como dispositivos portátiles o sistemas empotrados, gracias a su huella reducida y a la inferencia local en CPU.
- Educación y demostraciones de TTS en edge-AI: el modelo es un ejemplo práctico de síntesis de voz completa por debajo de 4 millones de parámetros, útil para experimentos docentes sobre cuantización GGUF y despliegue en hardware restringido.
- Integración en herramientas de línea de comandos: el binario `nanovoice` acepta texto y parámetros (`--speed`, `--variation`, `--seed`) y produce un WAV, lo que facilita su uso en scripts de generación de audio por lotes.

## Benchmarks y rendimiento

La model card declara la métrica WER (word error rate) en los metadatos, pero no se han publicado resultados numéricos de benchmarks en la información disponible. No se dispone de cifras de MMLU, HumanEval, GSM8K ni de métricas TTS concretas (MOS, WER, RTF) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo pesa entre 2,50 MB (Q4_0) y 7,94 MB (FP16), por lo que la memoria necesaria es mínima y cabe en RAM de sistema o en memoria de microcontroladores.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona inferencia en CPU o CUDA, sin detallar GPUs recomendadas.
- Cabe en GPU de consumo: sí, con enorme margen, dado el tamaño de menos de 8 MB en FP16; también en CPU y en dispositivos de borde como ESP32.
- Opciones de despliegue: runtime NanoVoice.cpp (C++/GGML), compilado con `./tools/build.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo TTS y no un LLM.
- Latencia y throughput estimados: en ESP32, aproximadamente 26 segundos desde arranque en frío hasta una palabra hablada. No se proporcionan cifras de latencia o throughput para CPU de escritorio o GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inflect-Nano-v2-GGUF | 3,96 M | no aplica (TTS) | WER declarado sin cifra publicada | Apache-2.0 | GGUF en Hugging Face, runtime NanoVoice.cpp |
| Inflect-Micro-v2 | 9,36 M | no aplica (TTS) | no disponible | no disponible en la información | Hugging Face (owensong/Inflect-Micro-v2) |
| Inflect-Nano-v1-GGUF | no disponible | no aplica (TTS) | no disponible | no disponible en la información | GGUF en Hugging Face, con backend Griffin-Lim para ESP32 |

La comparativa se limita a los modelos de la misma familia Inflect mencionados en la información proporcionada. No se dispone de datos de otros modelos TTS comparables (como Piper, Coqui o VITS estándar) en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Voz fija: no se documenta clonación ni selección de hablante.
- En ESP32 la latencia es alta (unos 26 segundos en frío para una palabra), lo que limita su uso a mensajes cortos y no a diálogo en tiempo real.
- No se han publicado cifras numéricas de benchmarks (WER, MOS) en la información disponible, por lo que la calidad objetiva no puede verificarse con datos.
- El riesgo de alucinación no aplica en el sentido de un LLM, pero sí existe riesgo de pronunciación incorrecta de palabras fuera del léxico o de nombres propios, dado el uso de eSpeak y `lexicon.bin`.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el runtime tienen autores distintos (owensong y remixerdec); conviene revisar las condiciones de ambos.
- El repositorio figura con tamaño 0.0 GB en los metadatos del Hub, lo que puede indicar que los ficheros no están contabilizados o que el dato no es fiable; verificar los ficheros reales antes de desplegar.
- La model card indica `inference: false` en los metadatos, por lo que no se ofrece inferencia gestionada en el Hub; el despliegue requiere compilar el runtime localmente.
- El léxico incluido se generó a partir de la lista de palabras de la v1 con el frontend eSpeak v2; palabras no cubiertas por el léxico podrían degradar la pronunciación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/remixerdec/Inflect-Nano-v2-GGUF
- Modelo base: https://huggingface.co/owensong/Inflect-Nano-v2
- Runtime NanoVoice.cpp: https://github.com/remixer-dec/NanoVoice.cpp
- Script de léxico: https://github.com/remixer-dec/NanoVoice.cpp/blob/master/tools/compile-v2-lexicon.py
- Inflect-Nano-v1-GGUF: https://huggingface.co/remixerdec/Inflect-Nano-v1-GGUF
- Léxico v1 (cmudict.bin): https://huggingface.co/remixerdec/Inflect-Nano-v1-GGUF/blob/main/cmudict.bin
- Inflect-Micro-v2: https://huggingface.co/owensong/Inflect-Micro-v2
- Playground: https://huggingface.co/spaces/owensong/Inflect-v2
- GitHub de Inflect: https://github.com/owenawsong/Inflect
- Documentación de evaluación: https://huggingface.co/owensong/Inflect-Nano-v2/blob/main/docs/EVALUATION.md
- Documentación de exportaciones: https://huggingface.co/owensong/Inflect-Nano-v2/blob/main/docs/EXPORTS.md
- Comunidad (Telegram): https://t.me/genaimon
- Discord de Inflect: https://discord.gg/CVJYedvzvp
