# Suarify/kecil-tts-sean-v0.1

## Resumen

kecil-tts-sean-v0.1 es un modelo de síntesis de voz (text-to-speech) en malayo (Bahasa Melayu) desarrollado por Suarify, publicado bajo el identificador `Suarify/kecil-tts-sean-v0.1` en Hugging Face. Se trata de la voz "Sean", empaquetada en el formato que esperan los cargadores de Kecil TTS, tanto en JavaScript (paquete npm `@suarify/kecil-tts`) como en Python.

El modelo emplea la arquitectura StyleTTS 2 (etiqueta `style_text_to_speech_2` en el repositorio) y se distribuye en formato ONNX cuantizado (`onnx/model_quantized.onnx`), con `config.json` y `tokenizer.json` para poder cargarse mediante `StyleTextToSpeech2Model.from_pretrained()`. Su relevancia radica en que cubre una combinación poco habitual: TTS de calidad para malayo empaquetado para inferencia en navegador y entornos ligeros mediante ONNX y transformers.js.

La entrada del grafo es una secuencia de identificadores de fonemas (`input_ids`, `int64 [1, T]`, con `T <= 402` y ceros en ambos extremos) junto a un parámetro de velocidad (`float32 [1]`). La salida es una forma de onda mono a 24 kHz. Es un lanzamiento temprano, sin métricas de similitud de hablante todavía medidas y con limitaciones declaradas en números, fechas, nombres propios y cambio de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (tag `style_text_to_speech_2`), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de fonemas con `T <= 402` (con ceros en ambos extremos) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`); no se detalla el esquema de cuantizacion |
| Idiomas soportados | malayo (ms / Bahasa Melayu, variante malasia) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con `config.json` y `tokenizer.json`) |

## Arquitectura y entrenamiento

El repositorio identifica el modelo con la arquitectura StyleTTS 2, un modelo de generación de voz con componente de estilo y representación fonética. El paquete entregado es la exportación ONNX del modelo cuantizado, preparada para ser consumida por `StyleTextToSpeech2Model.from_pretrained()` de la librería `transformers.js` y por el cargador de Kecil TTS.

El grafo ONNX declarado en la *model card* recibe `input_ids int64 [1, T]` (identificadores de fonemas, 0 en ambos extremos, `T <= 402`) y `speed float32 [1]`, y devuelve `waveform float32 [1, samples]` a 24 kHz en mono. El front-end de G2P debe usar la configuración `{"stress": false, "r": "r", "diph": "glide", "final_a": "a"}`, que coincide con la del front-end JavaScript del paquete `@suarify/kecil-tts`.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF/DPO ni innovaciones técnicas adicionales en la información proporcionada.

## Capacidades

- Síntesis de voz en malayo (variante malasia) a partir de texto escrito en Bahasa Melayu.
- Conversión de grafemas a fonemas (G2P) mediante la configuración indicada: `stress: false`, `r: "r"`, `diph: "glide"`, `final_a: "a"`.
- Control de velocidad de habla mediante la entrada `speed` (`float32 [1]`).
- Generación de audio mono a 24 kHz.
- Inferencia en navegador y entornos JavaScript mediante ONNX y `transformers.js`.
- Integración con el paquete `@suarify/kecil-tts` tanto con la API de alto nivel (`speak()`) como con el cargador directo (`KecilTTS.load()`).
- Carga en Python mediante `StyleTextToSpeech2Model.from_pretrained()`.
- No se declaran capacidades de clonación de voz (el hablante es fijo: "Sean"), tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Lectura de texto en voz alta en aplicaciones web en malayo: el modelo se integra con `@suarify/kecil-tts` y `transformers.js` y puede ejecutarse en el navegador sin servidor de voz dedicado, apropiado para artículos, noticias o interfaces accesibles en Bahasa Melayu.
- Asistentes de voz y chatbots en malayo: la API `speak()` devuelve un WAV a 24 kHz que puede reproducirse tras la respuesta textual de un asistente, con control de velocidad para adaptar el ritmo de locución.
- Sistemas de accesibilidad y lectura de pantalla: el tamaño reducido del paquete ONNX cuantizado y la licencia Apache 2.0 permiten incluirlo en aplicaciones de escritorio o web con verificación de texto mediante lectura auditiva.
- Aprendizaje de idiomas: se pueden generar locuciones de frases en malayo con vocabulario controlado (por ejemplo, "Saya pernah makan nasi lemak.") a velocidad reducida para práctica de comprensión auditiva.
- Prompts de voz para vídeo y prototipado de productos: generación rápida de narraciones en malayo para maquetas, demostraciones internas o vídeos explicativos, evitando el coste de una locución humana.
- Evaluación e investigación en TTS para lenguas de bajos recursos: el modelo sirve como punto de partida reentrenable bajo Apache 2.0, con métricas de partida declaradas (CER/WER sobre ASR) para comparar variantes posteriores.
- Integración en pipelines locales sin GPU: al ser ONNX cuantizado, puede ejecutarse en CPU dentro de un entorno Node.js o Python, adecuado para servicios de bajo volumen y despliegue en dispositivo.

## Benchmarks y rendimiento

Métricas declaradas en la *model card* sobre 60 filas apartadas (held-out), evaluadas con ASR (sin ASR), en fp32 sin cambio de voz (noVC):

| Evaluador (scorer) | CER | WER |
|---|---:|---:|
| Transducer E2E | 5,83 % | 14,26 % |
| CTC E2E | 7,28 % | 18,64 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MOS, similitud de hablante, MMLU, HumanEval) en la información disponible. La propia *model card* indica que la similitud de hablante "no está medida todavía".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete ONNX cuantizado está pensado para ejecución ligera, pero no se publica el tamaño exacto del fichero ni la huella de memoria.
- GPU recomendadas: no disponible. Al ser un modelo pequeño de TTS en ONNX, la inferencia en CPU es viable, aunque no hay datos de latencia.
- Cabe en GPU de consumo: no disponible de forma explícita; por su formato ONNX cuantizado y su uso declarado en entornos JavaScript/Node, es compatible con ejecución en CPU, lo que implica que puede ejecutarse sin GPU dedicada.
- Opciones de despliegue: `transformers.js` (navegador y Node), ONNX Runtime (JavaScript y Python), y `@suarify/kecil-tts` como cargador específico. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la *model card* no aporta cifras de rendimiento por token o segundo de audio.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto/entrada | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| kecil-tts-sean-v0.1 (Suarify) | TTS StyleTTS 2 en ONNX | no disponible | `T <= 402` fonemas | Apache 2.0 | malayo (ms) | Hugging Face + npm `@suarify/kecil-tts` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de nombres, métricas ni enlaces de modelos comparables de TTS en malayo o de StyleTTS 2 empaquetados en ONNX. La comparativa queda, por tanto, sin alternativas verificables.

## Limitaciones y advertencias

- Es un lanzamiento temprano (v0.1), con 93 descargas y 0 "likes" en el momento de la consulta; conviene tratarlo como experimental.
- Limitaciones declaradas por el autor: números, fechas, nombres, términos poco frecuentes y cambio de código (code-switching) presentan errores.
- Artefactos de calidad declarados: "mild word-tail/watery/robotic artifacts" (ligeros artefactos en final de palabra, sonido acuoso y robótico).
- No es adecuado para singlish ni manglish (variantes coloquiales de Singapur y Malasia); solo cubre malayo estándar de Malasia.
- La similitud de hablante no ha sido medida todavía.
- Riesgo de alucinación en TTS: no aplica como en modelos de lenguaje, pero sí existe riesgo de pronunciación incorrecta de entidades y números, con CER de 5,83 % y WER de 14,26 % en la evaluación declarada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la *model card* declara que el modelo y sus salidas se ofrecen "AS IS", sin garantía de ningún tipo y sin cobertura de responsabilidad por parte de Suarify.
- El límite de longitud de entrada (`T <= 402` fonemas) restringe la síntesis a fragmentos cortos; textos largos deben dividirse en segmentos.
- No se han documentado sesgos de género, acento o dialecto más allá de la variante malasia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-sean-v0.1
- Paquete npm `@suarify/kecil-tts`: https://www.npmjs.com/package/@suarify/kecil-tts
- Otros enlaces relevantes (papers, blogs, repos, demos): no disponibles en la información proporcionada.
