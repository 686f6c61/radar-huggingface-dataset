# quacklater/PrimeTTS

## Resumen

PrimeTTS es un sistema de síntesis de voz (text-to-speech) orientado a inferencia en dispositivo, desarrollado originalmente por el autor Luigi y redistribuido aquí como espejo por quacklater para la aplicación Quack Later. Resuelve un problema concreto: generar voz en mandarín de Taiwán e inglés, incluyendo mezcla de idiomas sin enrutamiento explícito, en hardware de bajos recursos como una Jetson Nano de primera generación o un teléfono. La familia incluye varias variantes; la más capaz es v2.1, basada en MB-iSTFT-VITS con 37,9 millones de parámetros en el generador, 16 kHz y tres voces seleccionables mediante un identificador entero.

El modelo integra un frontend que normaliza entidades (números de teléfono, correos, direcciones, precios, fechas, porcentajes) y convierte texto a fonemas con tonos, de modo que el usuario no necesita preprocesar el texto. La variante v1, mucho más pequeña (unos 5 millones de parámetros), emplea una arquitectura tipo FastSpeech con refinador de tono y vocoder Snake-HiFiGAN, y está pensada para CPU pura.

Es relevante ahora porque demuestra que es posible obtener calidad de voz aceptable (CER de 0,059 en la variante v2.1) con un modelo de menos de 40 millones de parámetros y licencia Apache-2.0, lo que facilita su integración en productos comerciales de atención al cliente, navegación o telefonía sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MB-iSTFT-VITS (v2.1); FastSpeech + Snake-HiFiGAN (v1) |
| Parámetros totales | 268.098.176 (repo completo, safetensors); 37,9 M en generador v2.1; ~5 M en v1 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo) |
| Tipos de cuantización | fp32 (recomendado en ARM); int8 estático y dinámico disponibles pero no aceleran en Cortex-A57 |
| Idiomas soportados | zh (mandarín de Taiwán), en; mezcla de códigos zh-en |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime), GGUF (ggml-CUDA), safetensors en el repo |

## Arquitectura y entrenamiento

La variante v2.1 emplea MB-iSTFT-VITS, un modelo generativo de extremo a extremo que combina un codificador VAE, un flujo normalizador y una cabeza adversarial multi-banda iSTFT. Es una arquitectura convolucional pura, sin LSTM, con acondicionamiento de hablante mediante `gin_channels=256` y selección de voz por un entero `sid` (0 = Xinran femenina, 1 = Anchen masculina, 2 = Bowen masculina). La variante v1 sigue un esquema FastSpeech sin atención: Conv-FFN con compuertas depthwise, regulador de longitud con duraciones externas, BiGRU y postnet, más un refinador de tono de 97K parámetros que convierte el tono por fonema en contorno F0 por trama; la ablación de este refinador incrementa el CER relativo en chino un 18 %. El vocoder es Snake-HiFiGAN.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo base es owensong/Inflect-Nano-v1, sobre el que se ha hecho fine-tuning. La innovación destacable es el frontend unificado que maneja chino, inglés y mezcla de códigos en una sola pasada, junto con la normalización de entidades y la generación de fonemas con tonos (bopomofo vía g2pw y g2p_en).

## Capacidades

- Generación de voz en mandarín de Taiwán e inglés, con soporte de mezcla de códigos sin enrutamiento de idioma.
- Tres voces seleccionables en v2.1 (Xinran, Anchen, Bowen); una voz en v1.
- Lectura correcta de entidades: números de teléfono, correos electrónicos, direcciones, precios, fechas, temperaturas, porcentajes y números de serie.
- Control de velocidad mediante `length_scale` y de variabilidad mediante `noise_scale`.
- Inferencia en CPU pura (onnxruntime) y en GPU de bajo consumo (ggml-CUDA).
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo puramente de síntesis.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Atención al cliente telefónica: el modelo lee respuestas generadas por un LLM y pronuncia correctamente números de teléfono, precios y direcciones, lo que reduce errores en centros de contacto con presupuesto de CPU.
- Navegación GPS en vehículo: con v1 a 8 kHz y RTF 0,35 en una Jetson Nano, puede sintetizar indicaciones en tiempo real sin GPU dedicada.
- Anuncios de transporte público: la ventana de contexto no aplica, pero la capacidad de mezclar chino e inglés permite anunciar paradas y destinos bilingües con una sola pasada.
- Asistentes de voz en aplicaciones móviles: el tamaño reducido (117 MB en fp32 para v2.1) permite empaquetar el modelo en una app sin conexión.
- Lectura de notificaciones y correos: la normalización de entidades integrada convierte correos y fechas en habla inteligible sin preprocesado adicional.
- Sistemas de megafonía en comercios: v1 en CPU permite generar avisos promocionales con una voz juvenil femenina en mandarín de Taiwán a bajo coste.
- Pruebas de accesibilidad: generación de audio para lectores de pantalla en dispositivos con recursos limitados, usando la variante v1 a 16 kHz.

## Benchmarks y rendimiento

Calidad medida como CER normalizado por X-ASR sobre 36 frases reservadas (zh, mezcla y en):

| Variante | Voz | CER |
|---|---|---|
| v2 | Xinran | 0,027 |
| v2.1 | Xinran (sid 0) | 0,059 |
| v2.1 | Anchen (sid 1) | 0,069 |
| v2.1 | Bowen (sid 2) | 0,066 |
| V2 Lite | Xinran | 0,041 |
| v1 | femenina zh-TW | 0,11–0,15 |

Rendimiento en Jetson Nano gen-1 (Tegra X1, Cortex-A57):

| Nivel | Runtime | Precisión | RTF |
|---|---|---|---|
| GPU | RapidSpeech.cpp ggml-CUDA, 1 hilo CPU | fp32 | 0,42 |
| CPU | onnxruntime, 4 hilos | fp32 | 0,52 |
| CPU | onnxruntime, 2 hilos | fp32 | 0,77 |
| CPU (v1, 8 kHz) | onnxruntime, 1 hilo | fp32 | 0,35 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el modelo v2.1 en fp32 ocupa aproximadamente 117 MB, por lo que cabe en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: Jetson Nano (probado), cualquier GPU NVIDIA con soporte CUDA; no se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX con más de 1 GB de VRAM; también en CPU sin GPU.
- Opciones de despliegue: onnxruntime (CPU), RapidSpeech.cpp con ggml-CUDA (GPU), y formatos GGUF para entornos ggml.
- Latencia y throughput: RTF 0,42 en GPU Jetson Nano y 0,52 en CPU de 4 hilos, lo que supone entre 1,9 y 2,4 veces tiempo real. En hardware de escritorio la latencia será considerablemente menor, aunque no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrimeTTS v2.1 | 37,9 M | no aplica | zh-TW, en | Apache-2.0 | Hugging Face |
| PrimeTTS v1 | ~5 M | no aplica | zh-TW | Apache-2.0 | Hugging Face |
| Inflect-Nano-v1 (base) | no disponible | no aplica | zh, en | no disponible | Hugging Face |
| VITS estándar | ~20-40 M típico | no aplica | multilingüe | varía | múltiples repositorios |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada; la comparación se limita a parámetros, idiomas y licencia.

## Limitaciones y advertencias

- El CER de 0,059 en v2.1 implica que aproximadamente una de cada diecisiete palabras puede reconocerse incorrectamente en la evaluación automática, lo que puede afectar a nombres propios o términos poco frecuentes.
- Las voces Anchen y Bowen presentan un ligero acento según la model card, lo que puede ser perceptible en contextos formales.
- La cuantización int8 no acelera la inferencia en Cortex-A57 y el int8 estático altera la voz; en ARM conviene usar fp32.
- El modelo está especializado en mandarín de Taiwán e inglés; no se garantiza un rendimiento adecuado en otros dialectos chinos ni en castellano.
- No se detalla el proceso de entrenamiento ni la composición del dataset, por lo que no es posible evaluar sesgos de género, acento o contenido.
- La licencia Apache-2.0 permite uso comercial, pero el espejo indica que todos los créditos pertenecen a los autores originales; conviene verificar la procedencia antes de redistribuir.
- El repositorio incluye variantes legacy a 24 kHz que no deben usarse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quacklater/PrimeTTS
- Modelo original: https://huggingface.co/Luigi/PrimeTTS
- Modelo base: https://huggingface.co/owensong/Inflect-Nano-v1
- Demo en vivo: https://huggingface.co/spaces/Luigi/PrimeTTS-vs-Inflect-Nano-v1
