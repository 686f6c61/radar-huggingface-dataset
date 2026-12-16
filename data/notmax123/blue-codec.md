# notmax123/blue-codec

## Resumen

BlueCodec es un autoencoder de audio para voz a 44,1 kHz desarrollado por notmax123 como componente del sistema BlueTTS BlueV3. Convierte audio en latentes continuos de 24 dimensiones a 86,13 Hz y los reconstruye de vuelta a audio, es decir, actúa como el espacio latente sobre el que se entrena el modelo de text-to-speech BlueV3. No es un modelo TTS por sí mismo, sino el códec que define y decodifica ese espacio latente.

El modelo tiene 50.897.481 parámetros repartidos entre un encoder de unos 25,6 millones (stem Conv1d, 10 bloques ConvNeXt y proyección a 24 canales) y un decoder de unos 25,3 millones (stem Conv1d causal, 10 bloques ConvNeXt dilatados causales y cabeza de vocoder). A diferencia de DAC, EnCodec, Mimi o SNAC, no utiliza cuantización vectorial residual: trabaja con latentes continuos sin cuantizar, por lo que no tiene tasa de bits asociada.

Su relevancia actual radica en que ofrece una alternativa de espacio latente continuo de alta fidelidad (STOI de 0,980, el mejor de la comparativa publicada) para pipelines de TTS con flow matching, con una licencia OpenRAIL-M en los pesos y código MIT en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional (Conv1d + ConvNeXt), encoder no causal y decoder causal dilatado |
| Parametros totales | 50.897.481 (~50,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto; entrada de audio a 44,1 kHz) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Multilingue (el modelo es independiente del idioma; el tag indica multilingual) |
| Licencia | OpenRAIL-M (pesos); MIT (codigo) |
| Formato de pesos | safetensors (un unico `model.safetensors` con encoder y decoder; config en metadatos `bluecodec_config`) |

## Arquitectura y entrenamiento

El encoder recibe un espectrograma de 1253 canales (1025 log-lineales y 228 log-mel, FFT 2048, hop 512) y lo procesa mediante un stem Conv1d seguido de 10 bloques ConvNeXt y una proyección a 24 canales. El decoder es causal: stem Conv1d causal, 10 bloques ConvNeXt dilatados causales y una cabeza de vocoder que reconstruye la señal. El latente resultante tiene 24 canales a 44100/512 = 86,13 Hz, equivalentes a 2067 valores por segundo.

Los pesos publicados corresponden a los pesos EMA en el paso 380k de entrenamiento. La model card no detalla el número de tokens de audio, la composición del dataset ni si se empleó entrenamiento adversario o pérdidas específicas más allá de la reconstrucción. El decoder es un fine-tune del vocoder Supertonic-3 de Supertone Inc. (licencia BigScience OpenRAIL-M), mientras que el encoder no contiene pesos de Supertone. Existe un tag `v3.0.0` con versiones anteriores (códec de 1,5M pasos y encoders de septiembre de 2026).

## Capacidades

- Codificación de audio de voz a 44,1 kHz en latentes continuos de 24 canales a 86,13 Hz.
- Decodificación de latentes de vuelta a audio con decoder causal.
- Reconstrucción de alta fidelidad: STOI 0,980, SIM 0,984, PESQ 3,57 y MOS 3,22 según la tabla del autor.
- Latentes continuos sin cuantizar, adecuados como espacio latente para modelos generativos (flow matching) como BlueV3.
- Independencia del idioma: procesa señal de audio, no texto.
- No incluye tool calling, function calling, capacidades de agente ni razonamiento textual: es exclusivamente un códec de audio.
- No es un modelo text-to-speech; la generación de voz requiere BlueV3 u otro modelo entrenado en este espacio latente.

## Casos de uso

- Espacio latente para TTS con flow matching: BlueV3 se entrenó en este espacio latente y sus estadísticas y voces solo son válidas con este códec; cualquier despliegue de BlueV3 requiere BlueCodec para codificar referencias y decodificar la salida.
- Reconstrucción de voz de alta fidelidad: codificar y decodificar grabaciones a 44,1 kHz para tareas de resíntesis, limpieza o transformación en el dominio latente, aprovechando un STOI de 0,980.
- Edición y manipulación en espacio latente: al ser latentes continuos de 24 canales a 86,13 Hz, permiten interpolación, mezcla o filtrado en el dominio latente antes de decodificar, sin las discontinuidades de un RVQ.
- Investigación en códecs neuronales: sirve como línea base continua frente a códecs con cuantización vectorial (DAC, EnCodec, Mimi, SNAC) en estudios comparativos de reconstrucción.
- Integración en pipelines de voz con modelos generativos: al tener un decoder causal, puede emplearse en generación de audio en streaming si el resto del pipeline lo permite.
- Evaluación de calidad de audio: el modelo y su conjunto de métricas (PESQ, STOI, Mel, SIM, MOS) permiten montar protocolos de evaluación reproducibles sobre el conjunto McGill TSP usado por el autor.
- Conversión de formato de audio a representación latente compacta: 2067 valores por segundo frente a 44.100 muestras por segundo de PCM, útil para almacenamiento o transmisión interna en sistemas de voz.

## Benchmarks y rendimiento

Resultados de reconstrucción publicados por el autor sobre 200 enunciados de 24 hablantes del McGill TSP (intervalos de confianza del 95 %: ±0,15 PESQ, ±0,006 STOI, ±0,04 Mel, ±0,013 SIM, ±0,07 MOS):

| Codec | Latente | Tasa | PESQ ↑ | STOI ↑ | Mel ↓ | SIM ↑ | MOS ↑ |
|---|---|---|---|---|---|---|---|
| Blue codec (44,1 kHz) | continuo, 24 ch | 86,13 Hz (2067 val/s) | 3,57 | **0,980** | 1,338 | 0,984 | 3,22 |
| DAC (44,1 kHz) | RVQ, 9 × 1024 | 86,13 Hz, 7,75 kbps | **3,91** | 0,975 | **0,842** | **0,988** | 3,19 |
| EnCodec (24 kHz) | RVQ, 8 × 1024 | 75 Hz, 6 kbps | 2,63 | 0,943 | 1,655 | 0,968 | 2,96 |
| EnCodec (48 kHz) | RVQ, 4 × 1024 | 150 Hz, 6 kbps | 2,06 | 0,909 | 1,375 | 0,952 | 2,67 |
| Mimi (24 kHz) | RVQ, 8 × 2048 | 12,5 Hz, 1,1 kbps | 2,35 | 0,923 | 1,889 | 0,946 | 3,07 |
| SNAC (44,1 kHz) | RVQ multi-escala, 4 × 4096 | 14/29/58/116 Hz, 2,6 kbps | 2,79 | 0,935 | 1,130 | 0,958 | 3,13 |
| WavTokenizer large-speech (24 kHz) | VQ único, 4096 | 75 Hz, 0,9 kbps | 2,63 | 0,933 | 1,580 | 0,947 | 3,24 |
| VibeVoice acoustic tokenizer (24 kHz) | continuo, 64 ch | 7,5 Hz (480 val/s) | 3,53 | 0,973 | 1,321 | 0,984 | **3,25** |
| ACE-Step 1.5 VAE (48 kHz, música) | continuo, 64 ch | 25 Hz (1600 val/s) | 3,25 | 0,965 | 1,031 | 0,982 | 3,12 |

BlueCodec obtiene el mejor STOI por un margen pequeño, queda por detrás de DAC en PESQ, distancia Mel y similitud de hablante, y su distancia Mel es la sexta de los doce sistemas comparados. MOS es una estimación sin referencia (DNSMOS P.835), con 3,19 para las grabaciones sin codificar.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,2 GB y los pesos suman ~50,9 M de parámetros; en fp32 son unos 204 MB de pesos y en fp16/bf16 unos 102 MB. Con buffers de activación el consumo típico de inferencia se sitúa en el rango de 1-2 GB de VRAM para audio de duración moderada, aunque el autor no publica cifras exactas.
- GPU recomendadas: no hay requisitos publicados; por tamaño, cualquier GPU con 2 GB o más de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: el paquete oficial es `bluecodec` (instalable desde `git+https://github.com/maxmelichov/blue-codec.git`) con `BlueCodec.from_pretrained("notmax123/blue-codec")`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que en general no aplican a un códec de audio.
- Latencia y throughput: no disponibles en la información proporcionada.
- Existe una demo en navegador en https://bluetts.com.

## Comparativa con modelos similares

| Modelo | Parametros | Latente | Tasa | STOI | PESQ | Licencia |
|---|---|---|---|---|---|---|
| BlueCodec | 50,9 M | continuo, 24 ch | 86,13 Hz | 0,980 | 3,57 | OpenRAIL-M (pesos), MIT (código) |
| DAC (44,1 kHz) | No disponible | RVQ, 9 × 1024 | 86,13 Hz, 7,75 kbps | 0,975 | 3,91 | MIT |
| EnCodec (24 kHz) | No disponible | RVQ, 8 × 1024 | 75 Hz, 6 kbps | 0,943 | 2,63 | MIT |
| Mimi (24 kHz) | No disponible | RVQ, 8 × 2048 | 12,5 Hz, 1,1 kbps | 0,923 | 2,35 | CC BY 4.0 |
| SNAC (44,1 kHz) | No disponible | RVQ multi-escala, 4 × 4096 | 2,6 kbps | 0,935 | 2,79 | MIT |
| VibeVoice tokenizer (24 kHz) | No disponible | continuo, 64 ch | 7,5 Hz | 0,973 | 3,53 | MIT |

BlueCodec destaca en inteligibilidad (STOI) y en tasa de latente continua (2067 valores/s frente a 480 de VibeVoice), pero DAC sigue siendo mejor en PESQ, distancia Mel y similitud de hablante. En licencia, BlueCodec es más restrictivo (OpenRAIL-M) que DAC, EnCodec, SNAC o VibeVoice (MIT).

## Limitaciones y advertencias

- No es un modelo TTS: no genera voz a partir de texto; debe combinarse con BlueV3 u otro modelo entrenado en este espacio latente.
- Los latentes y voces de BlueV3 solo son válidos con este códec; mezclar con otros códecs invalida el pipeline.
- Licencia OpenRAIL-M en los pesos (derivados del vocoder Supertonic-3 de Supertone Inc.), con restricciones de uso; el código es MIT. Verificar las restricciones de uso antes de explotación comercial.
- El decoder es causal, lo que puede introducir diferencias de calidad respecto a un decoder no causal en tareas de reconstrucción offline.
- Riesgo de artefactos en audio fuera de dominio (música, ruido, habla no limpia): la evaluación publicada se limita a 200 enunciados de habla limpia del McGill TSP.
- El conjunto de evaluación es pequeño (24 hablantes, 8-9 enunciados cada uno) y los intervalos de confianza del 95 % son notables en PESQ (±0,15) y MOS (±0,07).
- No hay tasas de bits ni cuantización: el almacenamiento o transmisión de latentes requiere 2067 valores por segundo, más que un códec RVQ de baja tasa.
- No se documentan sesgos específicos, pero al ser un códec entrenado sobre datos de habla, su calidad puede degradarse en acentos o idiomas poco representados.
- No se publican requisitos de hardware, latencias ni throughput; las cifras de VRAM son estimaciones basadas en el tamaño de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/notmax123/blue-codec
- Demo en navegador: https://bluetts.com
- Repositorio de código (MIT): https://github.com/maxmelichov/blue-codec
- Repositorio BlueTTS: https://github.com/maxmelichov/BlueTTS
- Modelo BlueV3: https://huggingface.co/notmax123/BlueV3
- Modelo BlueV3 ONNX: https://huggingface.co/notmax123/BlueV3-onnx
- Licencia OpenRAIL-M: https://huggingface.co/notmax123/blue-codec/blob/main/LICENSE.OpenRAIL-M
- Vocoder base Supertonic-3: https://huggingface.co/Supertone/supertonic-3
