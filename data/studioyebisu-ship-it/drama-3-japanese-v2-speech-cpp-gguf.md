# StudioYebisu-ship-it/Drama-3-Japanese-v2-speech-cpp-gguf

## Resumen
Drama-3-Japanese-v2-speech-cpp-gguf es un paquete de pesos cuantizados en formato GGUF del modelo de síntesis de voz Aratako/Drama-3-Japanese-v2, preparado por StudioYebisu-ship-it para el runtime speech.cpp. El modelo base es un sistema text-to-speech en japones con capacidad de clonación de voz y diseño de voz mediante etiquetas de prompt, y esta cuantización permite ejecutarlo en hardware de consumo con requisitos de VRAM sensiblemente menores que la versión de referencia en PyTorch.

El paquete incluye cuatro variantes: un archivo Q4_K híbrido estándar compatible con speech.cpp v0.20.2 sin parches, y tres archivos experimentales PRQ (PRQ3_G16, PRQ3 y PRQ2_G16) basados en la técnica NVIDIA PRQ (arXiv:2612.11878) y en los PRs de llama.cpp #34992, #35003 y #35008. Los pesos completos del modelo base suman 35.774.407.697 parámetros, y el repo ocupa 71,6 GB en total.

La relevancia de esta ficha radica en que documenta una comparativa cuantitativa de calidad (CER medido con Whisper) y rendimiento (RTFx, TTFA, VRAM pico) entre las cuatro variantes, lo que permite elegir el equilibrio adecuado entre huella de memoria y fidelidad de síntesis para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Drama-3-Japanese-v2; el paquete GGUF no detalla la arquitectura interna, aunque los metadatos de nombres de archivo sugieren un MoE con 35B totales y ~3B activos) |
| Parametros totales | 35.774.407.697 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (ftype=14), PRQ3_G16 (ftype=35), PRQ3 (ftype=34), PRQ2_G16 (ftype=32); matrices densas en Q8_0 o F16, pesos de codec en F16, normas y pesos de router en F32 |
| Idiomas soportados | japones (ja) |
| Licencia | Fish Audio Community License 1.0 (los parches de speech.cpp y ggml son MIT) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base Aratako/Drama-3-Japanese-v2 es un sistema text-to-speech construido con tecnología de Fish Audio y distribuido bajo la Fish Audio Community License 1.0. La nomenclatura de los archivos cuantizados (Drama-35B-A3B) indica un diseño de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque la model card del paquete GGUF no detalla la arquitectura interna ni los datos de entrenamiento del modelo base.

La innovación técnica principal de este paquete es la aplicación de cuantización PRQ (Post-Training Quantization with Rotation and Quantization, según arXiv:2612.11878) sobre los pesos de expertos, reduciendo el bits-per-weight de 4,50 en Q4_K hasta 2,50 en PRQ2_G16. Todos los archivos comparten calibración imatrix en japones v2, matrices densas en Q8_0 (o F16 cuando la dimensión interna no es divisible por 32), pesos de codec en F16 con weight_norm plegado, y normas y pesos de router en F32. Los archivos PRQ requieren speech.cpp v0.20.2 con los parches de llama.cpp #34992, #35003 y #35008 aplicados.

## Capacidades
- Síntesis de voz (text-to-speech) en japones con salida en WAV PCM de 44,1 kHz y 16 bits.
- Diseño de voz mediante etiquetas de prompt del tipo `[voice: ...]` y `[style: ...]`, que permiten especificar características de timbre y estilo de habla.
- Clonación de voz a partir de archivos de referencia (por ejemplo, `speaker_v2_demo.voice.gguf`).
- Control de prosodia y énfasis mediante etiquetas de prompt con alcance limitado.
- Inferencia determinista con semilla fija y parámetros de muestreo configurables (`--temperature`, `--top-p`, `--top-k`, `--max-seconds`).
- Ejecución en GPU CUDA y en CPU (fallback), con opción `--experts-on-cpu`.
- No se documentan capacidades de visión, audio de entrada arbitrario, tool calling ni razonamiento multi-paso.

## Casos de uso
- Síntesis de narración en japones para audiolibros y contenido editorial: el modelo acepta etiquetas de estilo y voz para mantener un timbre consistente a lo largo de capítulos largos, y la variante PRQ3_G16 ofrece un CER medio de 0,0041 en las cinco prompts de benchmark con 20,40 GiB de VRAM pico.
- Diseño de voces para personajes en videojuegos o animación: las etiquetas `[voice: ...]` y `[style: ...]` permiten describir timbre y tono en lenguaje natural, lo que facilita generar voces diferenciadas sin grabar locuciones.
- Clonación de voz para doblaje y localización: a partir de un archivo de voz de referencia (`speaker_v2_demo.voice.gguf`), el modelo reproduce el timbre del hablante, útil para doblar contenido en japones manteniendo la identidad vocal.
- Generación de avisos y locuciones para sistemas de atención al cliente: la variante Q4_K funciona con speech.cpp v0.20.2 sin parches, con TTFA de 0,875 a 1,052 s tras el calentamiento, adecuada para respuestas de voz en tiempo casi real.
- Prototipado en estaciones de trabajo con GPU de consumo: PRQ2_G16 ocupa 13,32 GiB en disco y 16,05 GiB de VRAM pico, lo que permite ejecutar el modelo en tarjetas de 24 GB como la RTX 4090.
- Evaluación de calidad de cuantizaciones en pipelines de investigación: el paquete incluye muestras de audio y métricas CER por prompt, lo que sirve como referencia reproducible para comparar técnicas de cuantización (Q4_K frente a PRQ).
- Despliegue en entornos sin GPU: las pruebas de humo en CPU con Q4_K (RTFx 0,3x, TTFA 1,073 s) y PRQ3_G16 (RTFx 0,1x, TTFA 4,705 s) demuestran viabilidad para generación offline no interactiva.

## Benchmarks y rendimiento
Todas las ejecuciones se realizaron en una GPU RTX PRO 6000 Blackwell Max-Q Workstation Edition (`CUDA0`, `--experts-on-cpu=false`, `--seed 42`, `--temperature 0.7`, `--top-p 0.7`, `--top-k 30`, `--max-seconds 30`), con ASR automático mediante `kotoba-tech/kotoba-whisper-v2.0-faster` sobre cinco prompts en japones.

| Variante | Formato de expertos | bpw | Tamano archivo | VRAM pico (delta) | RTFx extremo a extremo | RTFx generacion en proceso | TTFA (tras calentamiento) | CER medio (5 prompts) | Completados |
|---|---|---|---|---|---|---|---|---|---|
| Referencia (PyTorch) | FP8 residente, dequant BF16 | 8,0 / 16,0 | n/a | 43,05 GiB | 0,248x | n/a | n/a | 0,0082 | 5/5 |
| Q4_K | Q4_K (ftype=14) | 4,50 | 20,82 GiB (22,36 GB) | 23,54 GiB | 0,370x | 0,8x a 0,9x (0,5x prompt 1) | 0,875 s a 1,052 s | 0,0082 | 5/5 |
| PRQ3_G16 | PRQ3_G16 (ftype=35) | 3,50 | 17,07 GiB (18,33 GB) | 20,40 GiB | 0,422x | 1,0x (0,4x prompt 5) | 0,718 s a 0,806 s (2,191 s prompt 5) | 0,0041 | 5/5 |
| PRQ3 | PRQ3 (ftype=34) | 3,0625 | 15,43 GiB (16,57 GB) | 18,15 GiB | 0,434x | 0,7x a 1,0x | 0,826 s a 1,737 s | 0,0248 | 4/5 |
| PRQ2_G16 | PRQ2_G16 (ftype=32) | 2,50 | 13,32 GiB (14,31 GB) | 16,05 GiB | 0,415x | 0,7x a 0,9x | 0,798 s a 1,792 s | 0,0082 | 5/5 |

Notas de los benchmarks:
- El RTFx extremo a extremo incluye entre 7 y 11 s de carga del modelo por subproceso; PRQ3 tuvo un valor atípico de carga en frío de 32,44 s en la prompt 1.
- En `03_narration_emphasis`, Whisper transcribió homófonos incorrectos en BF16, Q4_K, PRQ3 y PRQ2_G16 (CER 0,0408); PRQ3_G16 acertó, lo que explica su CER medio inferior.
- En `02_scoped_whisper_tags`, PRQ3 omitió el `"もう"` inicial y alcanzó `--max-seconds 30` con 23,31 s de silencio final (CER 0,0833), coincidiendo con la nota del modelo base sobre no detenerse ocasionalmente.
- En `02_scoped_whisper_tags`, PRQ3_G16 rindió más bajo (-32,29 dBFS RMS activo, peak_abs 0,129) que BF16 (-16,35 dBFS), Q4_K (-18,54 dBFS) y PRQ2_G16 (-19,07 dBFS).
- En `05_kanji_prosody`, PRQ2_G16 rindió más alto (-12,17 dBFS, peak_abs 0,938, sin clipping) que BF16 (-24,08 dBFS).
- Pruebas de humo en CPU con `"テストです。今日もいい天気ですね。"`: Q4_K generó 3,90 s de audio en 15,332 s (RTFx 0,3x, TTFA 1,073 s, -17,12 dBFS RMS); PRQ3_G16 generó 3,34 s en 29,698 s (RTFx 0,1x, TTFA 4,705 s, -14,76 dBFS RMS). Ambas con CER 0,000 y sin clipping.

## Requisitos de hardware
- VRAM pico estimada (delta sobre el runtime): 23,54 GiB para Q4_K, 20,40 GiB para PRQ3_G16, 18,15 GiB para PRQ3 y 16,05 GiB para PRQ2_G16; la referencia PyTorch requiere 43,05 GiB.
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q (usada en los benchmarks); para Q4_K y PRQ3_G16 se necesita una GPU con al menos 24 GB de VRAM (RTX 4090, RTX A6000, L40S); PRQ2_G16 cabe en 16 GB (RTX 4080, RTX A4000 16 GB).
- Cabe en GPU de consumo: PRQ2_G16 en RTX 4090 (24 GB) y en tarjetas de 16 GB; Q4_K y PRQ3_G16 en RTX 4090 con margen ajustado.
- Opciones de despliegue: speech.cpp v0.20.2 o superior (Q4_K sin parches; las variantes PRQ requieren los parches de llama.cpp #34992, #35003 y #35008); modo CPU disponible con `--experts-on-cpu` o ejecución completa en CPU.
- Latencia y throughput: TTFA tras calentamiento de 0,718 a 0,806 s en PRQ3_G16 y de 0,875 a 1,052 s en Q4_K; RTFx en proceso de 0,7x a 1,0x en GPU y de 0,1x a 0,3x en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3-Japanese-v2-speech-cpp-gguf (este paquete) | 35,774 B totales | no disponible | CER medio 0,0041 a 0,0248; RTFx 0,37x a 0,43x extremo a extremo | Fish Audio Community License 1.0 | Hugging Face, GGUF para speech.cpp |
| Aratako/Drama-3-Japanese-v2 (referencia PyTorch) | 35,774 B totales | no disponible | CER medio 0,0082; RTFx 0,248x; 43,05 GiB VRAM | Fish Audio Community License 1.0 | Hugging Face, pesos PyTorch |
| Modelos TTS japoneses alternativos (p. ej. kotoba-whisper no es TTS; no se dispone de comparativa directa en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye comparativas con otros modelos TTS de la misma categoria, por lo que la unica comparacion disponible es frente al modelo base de referencia en PyTorch, que este paquete supera en huella de memoria (hasta 27 GiB menos en PRQ2_G16) y en velocidad extremo a extremo (0,37x a 0,43x frente a 0,248x).

## Limitaciones y advertencias
- La licencia Fish Audio Community License 1.0 impone restricciones de uso comercial que deben revisarse antes de desplegar el modelo en produccion; los parches de speech.cpp y ggml son MIT.
- El modelo solo soporta japones; no hay capacidades multilingues documentadas.
- La variante PRQ3 es experimental: fallo en una de las cinco prompts de benchmark al no detenerse en EOS y alcanzar `--max-seconds 30` con 23,31 s de silencio final.
- PRQ3_G16 puede renderizar audio notablemente más silencioso (-32,29 dBFS frente a -16,35 dBFS en BF16) en ciertas prompts; se recomienda normalizar la salida o revisar el volumen antes de publicar.
- PRQ2_G16 puede renderizar audio más alto (-12,17 dBFS, peak_abs 0,938) que la referencia; aunque no hubo clipping en las pruebas, conviene validar la ganancia en produccion.
- El CER medido con Whisper no evalúa naturalidad, similitud de voz ni fidelidad emocional; el autor recomienda escuchar las muestras antes de elegir variante.
- Las variantes PRQ requieren speech.cpp v0.20.2 parcheado con tres PRs de llama.cpp, lo que incrementa la complejidad de despliegue frente a Q4_K.
- El rendimiento en CPU es bajo (RTFx 0,1x a 0,3x), por lo que no es adecuado para generacion interactiva sin GPU.
- La model card no documenta sesgos conocidos ni tasas de alucinacion del modelo base; no hay datos disponibles al respecto.

## Enlaces
- Hugging Face: https://huggingface.co/StudioYebisu-ship-it/Drama-3-Japanese-v2-speech-cpp-gguf
- Modelo base: https://huggingface.co/Aratako/Drama-3-Japanese-v2
- Paper NVIDIA PRQ: https://arxiv.org/abs/2612.11878
- PRs de llama.cpp referenciados: #34992, #35003, #35008
- Muestras de audio: https://huggingface.co/StudioYebisu-ship-it/Drama-3-Japanese-v2-speech-cpp-gguf/resolve/main/samples/BF16_01_voice_design_ja.wav (y archivos equivalentes por variante en la carpeta `samples/`)
- Licencia: archivo `LICENSE` en el repositorio (Fish Audio Community License 1.0) y `LICENSE-SPEECH-CPP` / `NOTICE` para los parches MIT
