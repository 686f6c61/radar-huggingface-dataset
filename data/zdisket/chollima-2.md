# ZDisket/Chollima-2

## Resumen

Chollima 2 es un modelo de síntesis de voz (text-to-speech) publicado por ZDisket como pesos pre-exportados para inferencia nativa en Vulkan 1.3 (GPU) y SIMD nativo (CPU). Se trata de un ajuste fino del modelo base Qwen3-TTS-12Hz-1.7B-Base, un transformer de 1.700 millones de parámetros que genera tokens de habla a 12 Hz, acoplado a un vocoder iSTFTNet3 entrenado específicamente para producir audio a 48 kHz.

El modelo incorpora 44 hablantes (33 del modelo MLP, 10 de TensorFlow 2 y un hablante "Announcer") con condicionamiento por 11 emociones más un parámetro continuo de energía mediante AdaRMSNorm. El checkpoint publicado corresponde a la época 2 (`checkpoint-best`). La propuesta diferencial no es tanto el modelo en sí como el formato de distribución: pesos ya empaquetados en binarios propietarios (`.bin`/`.tsv`) que eliminan la dependencia de PyTorch y permiten ejecutar TTS de alta calidad en hardware sin CUDA.

Es relevante para desarrolladores que necesitan desplegar TTS en entornos con GPU de consumo, portátiles o incluso CPU sin driver Vulkan, con un consumo de VRAM de 2,15 GiB en modo mixto INT8/FP16 y velocidades de hasta 10,16 veces tiempo real. El repositorio ocupa 7,8 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Talker de 28 capas) + Code Predictor (5 capas) + vocoder iSTFTNet3; derivado de Qwen3-TTS-12Hz-1.7B-Base |
| Parametros totales | 1.700 millones (modelo base); desglose exacto del fine-tune no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 completa; Mixed-B (INT8 por fila en lineales del Talker de 28 capas, resto en FP16); vocoder y decoder en FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la model card (el runtime vulkan-tts es MIT) |
| Formato de pesos | Binarios propietarios `.bin` + `.tsv` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3-TTS en su variante de 12 Hz y 1.700 millones de parámetros, organizada en tres componentes: un Talker transformer de 28 capas que modela los tokens de habla, un Code Predictor de 5 capas que refina la predicción de tokens acústicos y un vocoder iSTFTNet3 que convierte las características de 50 Hz (tras `upsample[1]`) en audio a 48 kHz. El condicionamiento de hablante y emoción se inyecta mediante AdaRMSNorm con un vector de 11 emociones discretas más un escalar continuo de energía, lo que permite control granular del estilo prosódico sin cambiar de hablante.

El ajuste fino se realizó sobre el checkpoint base de Qwen3-TTS y el resultado publicado corresponde a la época 2 (`checkpoint-best`). No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni los hiperparámetros del fine-tune. La innovación técnica destacable está en el empaquetado: los pesos se exportan a formatos binarios con tablas TSV de metadatos, y la cuantización Mixed-B aplica INT8 por fila solo a las matrices lineales del Talker, manteniendo en FP16 el Code Predictor, los embeddings, las cabezas LM y las proyecciones de condicionamiento para preservar fidelidad cercana a FP16.

## Capacidades

- Síntesis de voz a partir de texto con salida a 48 kHz mediante el vocoder iSTFTNet3 (o 24 kHz con el fallback BigVGAN integrado en el decoder).
- Selección entre 44 hablantes predefinidos (33 MLP, 10 TF2 y Announcer) mediante `--speaker`.
- Control de emoción entre 11 categorías discretas mediante `--emotion` (por ejemplo Happy, Angry).
- Control continuo de energía prosódica mediante `--energy` con valores como 0.85 o 0.9.
- Inferencia en GPU mediante Vulkan 1.3 sin necesidad de CUDA ni PyTorch.
- Inferencia en CPU con SIMD nativo (AVX-512 y AVX2) sin driver Vulkan.
- Conmutación explícita de vocoder entre iSTFTNet3 (48 kHz) y BigVGAN (24 kHz).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Doblaje y locución automatizada: el modelo permite generar voces con emoción y energía ajustables por parámetro, lo que facilita producir variantes de una misma línea para ajustar tono en postproducción sin regrabar.
- Audiolibros y narración larga: con 44 hablantes y control de energía se pueden asignar voces distintas a personajes y modular la intensidad narrativa; la velocidad de 10,16 veces tiempo real en GPU acelera la generación de horas de audio.
- Asistentes de voz embebidos: el modo CPU con AVX-512 (1,41 veces tiempo real en Mixed-B) permite integrar TTS en dispositivos sin GPU dedicada, como mini-PC o servidores sin acelerador.
- Prototipado de interfaces conversacionales: el consumo de 2,15 GiB de VRAM en Mixed-B cabe en GPUs de consumo, lo que abarata iterar sobre guiones y estilos antes de escalar a producción.
- Generación de avisos y anuncios: el hablante Announcer con emociones como Angry o Happy y energía alta está pensado para locuciones de avisos, megafonía o contenido promocional.
- Localización de contenido audiovisual: la posibilidad de cambiar hablante y emoción por línea facilita regenerar pistas de voz para distintas versiones de un mismo vídeo sin reentrenar.
- Pruebas de accesibilidad: generación rápida de audio para lectores de pantalla o contenido educativo con control de prosodia, ejecutable en hardware modesto.

## Benchmarks y rendimiento

| Backend | Precision | Velocidad (× tiempo real) | VRAM pico | RAM pico |
|---|---|---:|---:|---:|
| GPU NVIDIA (Vulkan 1.3) | Mixed-B (`--weights int8`) | 10,16× | 2,15 GiB | 1,06 GiB |
| GPU NVIDIA (Vulkan 1.3) | FP16 (`--weights fp16`) | 8,62× | 3,45 GiB | 1,06 GiB |
| CPU SIMD nativo (AVX-512) | Mixed-B (`--weights int8`) | 1,41× | — | 2,79 GiB |
| CPU SIMD nativo (AVX-512) | FP16 (`--weights fp16`) | 1,12× | — | 4,11 GiB |

Datos de calidad (MOS, similitud de hablante, WER) no disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 2,15 GiB en Mixed-B y 3,45 GiB en FP16 sobre GPU Vulkan 1.3.
- RAM estimada en CPU: 2,79 GiB en Mixed-B y 4,11 GiB en FP16 con AVX-512.
- GPU recomendadas: cualquier GPU con soporte Vulkan 1.3; el rendimiento publicado se midió en NVIDIA. No se especifica el modelo exacto de GPU empleado.
- Cabe en GPU de consumo: sí, con 2,15 GiB en Mixed-B es viable en GPUs de gama media y en portátiles con Vulkan 1.3.
- Opciones de despliegue: exclusivamente el runtime `qwen3-tts` del repositorio ZDisket/vulkan-tts. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato de pesos es propietario.
- Latencia y throughput: 10,16× tiempo real en GPU Mixed-B, 8,62× en GPU FP16, 1,41× en CPU AVX-512 Mixed-B y 1,12× en CPU AVX-512 FP16 (mediana en caliente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida de audio | Licencia | Formato de pesos | Despliegue |
|---|---|---|---|---|---|---|
| Chollima 2 | 1.700 M (base) | no disponible | 48 kHz (iSTFTNet3) / 24 kHz (BigVGAN) | no disponible | binario propietario | vulkan-tts (Vulkan/CPU SIMD) |
| Qwen3-TTS-12Hz-1.7B-Base | 1.700 M | no disponible | 24 kHz (integrado) | no disponible | safetensors (habitual en Qwen) | PyTorch/CUDA |
| Alternativas TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada en la model card; no se puede asumir uso comercial sin consultar al autor. El runtime vulkan-tts es MIT, pero eso no cubre los pesos.
- No se especifican los idiomas soportados; el ejemplo de uso está en inglés y no hay evidencia de cobertura multilingüe.
- El formato de pesos es propietario y solo lo carga el runtime `qwen3-tts`; no es compatible con ecosistemas estándar como PyTorch, vLLM o llama.cpp, lo que limita la portabilidad.
- Al ser un fine-tune sobre Qwen3-TTS, puede heredar sesgos prosódicos y de hablante del modelo base; no se documenta ninguna evaluación de sesgos.
- Riesgo de artefactos y alucinaciones acústicas (pronunciación incorrecta, ruidos) inherente a los modelos TTS; no se publican métricas de calidad objetivas.
- El repositorio no registra descargas ni likes, y el modelo se publicó con fecha futura (2026-12-09), lo que sugiere que no ha sido validado por la comunidad.
- El rendimiento medido corresponde a una GPU NVIDIA no especificada; en otras GPU o en CPU sin AVX-512 el throughput puede ser inferior al reportado.
- La longitud máxima de texto por inferencia y el comportamiento con entradas largas no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZDisket/Chollima-2
- Runtime y código fuente (MIT): https://github.com/ZDisket/vulkan-tts
