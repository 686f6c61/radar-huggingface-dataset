# skillsafeai/kokoro-82m-onnx-webgpu-nostft

## Resumen

Kokoro-82M ONNX WebGPU (sin STFT) es una variante del modelo de síntesis de voz Kokoro-82M de hexgrad, publicada por skillsafeai. Se trata de una conversión a ONNX del modelo original en precisión fp32, en la que el grafo se corta justo antes de la iSTFT (en `decoder.generator.conv_post`). Los pesos no se modifican respecto al modelo base; el cambio es estructural y responde a un fallo concreto de onnxruntime-web 1.27 en WebGPU.

El problema que resuelve es específico: en esa versión de onnxruntime-web con backend WebGPU, la cola iSTFT del grafo completo (ConvTranspose/ScatterND) devuelve ceros para todas las muestras a partir de aproximadamente la muestra 65.528, es decir, unos 2,7 segundos a 24 kHz. Eso obligaba a los llamadores a alimentar frases cortas, lo que aplanaba la prosodia de forma audible. Al cortar el grafo y trasladar la iSTFT al código del llamador, se evita el fallo.

El modelo es relevante para desarrolladores que quieran ejecutar TTS de calidad en el navegador mediante WebGPU sin depender de servidores. Incluye además una carpeta `int8/` con pesos cuantizados simétricamente por canal de salida que reducen el cuerpo de Kokoro de 325 MB a 83 MB, manteniendo la matemática en la precisión original mediante nodos `DequantizeLinear`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (modelo TTS de hexgrad), exportado a ONNX con el grafo cortado antes de la iSTFT |
| Parametros totales | 82M (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada `input_ids` int64 [1, n]) |
| Tipos de cuantizacion | fp32 (principal), fp16 e int8 simétrica por canal de salida en `int8/` |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`), más `istft_basis.json` para la iSTFT en el llamador |

## Arquitectura y entrenamiento

El modelo base Kokoro-82M es un sistema de síntesis de voz de 82 millones de parámetros desarrollado por hexgrad. Esta variante no reentrena ni modifica los pesos: parte del `onnx/model.onnx` en fp32 de `onnx-community/Kokoro-82M-v1.0-ONNX` en la revisión `1939ad2a` y corta el grafo en `decoder.generator.conv_post`. Las entradas son `input_ids` (int64, [1, n]), `style` (float32, [1, 256]) y `speed` (float32, [1]), idénticas a las del modelo original. La salida es `spec_phase` (float32, [1, 22, frames]).

La innovación técnica es la externalización de la iSTFT: el llamador debe reconstruir la forma de onda a partir de `spec_phase` con n_fft 20 y hop 5, usando `istft_basis.json` (base inversa de 22x20). El procedimiento indicado calcula magnitud como `exp(x[0:11])` y fase como `sin(x[11:22])`, aplica una convolución transpuesta 1D con stride 5, normaliza solo la primera ventana y recorta 10 muestras en cada extremo multiplicando por 4. El autor indica que el resultado coincide con la forma de onda del grafo completo con un error máximo absoluto de 6e-7 en CPU.

La carpeta `int8/` contiene copias con pesos int8 simétricos, una escala por canal de salida, cada uno seguido de un nodo `DequantizeLinear` que devuelve el tipo original (fp16 en los grafos fp16, lo que eleva el opset de 17 a 19). El grafo, las entradas y las salidas no cambian y la matemática se ejecuta en la precisión original. No se detallan datos de entrenamiento, composición del dataset ni procesos de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto tokenizado, con control de velocidad mediante la entrada `speed`.
- Control de estilo y prosodia mediante el vector `style` de 256 dimensiones.
- Generación de habla con reconstrucción de forma de onda en el cliente a partir de espectrograma magnitud-fase.
- Ejecución en navegador mediante onnxruntime-web con backend WebGPU.
- Variante int8 para reducir el tamaño de descarga inicial manteniendo la precisión de cálculo original.
- Soporte de frases largas gracias a la eliminación del fallo de iSTFT que limitaba la salida a unos 2,7 segundos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones web: el modelo se ejecuta en el navegador con WebGPU y evita enviar texto a un servidor, lo que resulta adecuado para contenidos privados o sensibles.
- Accesibilidad: narración de artículos, documentos y formularios para usuarios con discapacidad visual, con control de velocidad mediante la entrada `speed`.
- Asistentes conversacionales en el cliente: al no truncar la salida a 2,7 segundos, permite frases completas y una prosodia más natural en respuestas multi-frase.
- Aprendizaje de idiomas: reproducción de frases con velocidad ajustable para práctica de pronunciación, siempre que se confirme el idioma soportado por las voces del modelo base.
- Prototipado rápido de interfaces de voz: la variante int8 de 83 MB reduce el coste de primera descarga en demos y entornos de desarrollo.
- Generación de audio offline en aplicaciones de escritorio o PWA: el formato ONNX permite despliegue con onnxruntime en distintos entornos sin dependencia de la nube.
- Integración en pipelines de contenido: generación por lotes de locuciones para vídeos o podcasts cortos, con la iSTFT ejecutada en el proceso del llamador.

## Benchmarks y rendimiento

El autor publica mediciones comparativas entre la variante int8 y el original, realizadas en onnxruntime-web 1.27 WebGPU sobre GPU de Apple:

| Metrica | Original | int8 |
|---|---|---|
| Tamano del cuerpo de Kokoro | 325 MB | 83 MB |
| UTMOS (18 clips: 6 frases x 3 voces) | 4,387 | 4,385 |
| WER con Whisper base.en | 4,2 % | 5,8 % |
| Velocidad | referencia | misma velocidad |

El autor atribuye la diferencia de WER a ruido de transcripción, mayoritariamente en la línea que ambas versiones fallan. También se incluyen datos de DreamShaper 8 LCM (no relacionados con este modelo): reducción de 2,16 GB a 1,03 GB, PSNR de 20 a 31 dB frente al original y 2,53 s por imagen frente a 2,08 s. No se han publicado resultados de benchmarks estándar de TTS (por ejemplo, MMLU, HumanEval o GSM8K no aplican) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el cuerpo del modelo ocupa 325 MB en fp32 y 83 MB en int8, por lo que la huella de memoria es reducida.
- GPU recomendadas: el autor ha medido sobre GPU de Apple con WebGPU; no se especifican modelos concretos de NVIDIA o AMD.
- Cabe en GPU de consumo: sí, por el tamaño reducido del modelo (82M de parámetros), aunque no se detallan modelos concretos.
- Opciones de despliegue: onnxruntime-web con backend WebGPU (entorno medido); también es plausible onnxruntime nativo, pero no se documenta en la model card.
- Latencia y throughput: no se publican cifras absolutas; solo se indica que la variante int8 mantiene la misma velocidad que la original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| skillsafeai/kokoro-82m-onnx-webgpu-nostft | 82M | no disponible | Apache-2.0 | ONNX | Grafo cortado antes de iSTFT; variante int8 |
| onnx-community/Kokoro-82M-v1.0-ONNX | 82M | no disponible | Apache-2.0 | ONNX | Grafo completo; falla en WebGPU más allá de ~2,7 s según el autor |
| hexgrad/Kokoro-82M | 82M | no disponible | Apache-2.0 | safetensors (PyTorch) | Modelo base original |
| Alternativas TTS de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- El modelo requiere que el llamador implemente la iSTFT; sin ese paso no se obtiene forma de onda, solo `spec_phase`.
- El fallo que motiva la variante es específico de onnxruntime-web 1.27 con WebGPU; en otras versiones o backends el comportamiento puede diferir y no está documentado.
- La model card no detalla los idiomas soportados ni las voces disponibles; es necesario consultar el modelo base para confirmarlo.
- La cuantización int8 introduce una degradación medible: WER de 5,8 % frente a 4,2 % en la evaluación del autor, aunque con UTMOS prácticamente idéntico.
- No se documentan sesgos, riesgo de alucinación ni evaluación de calidad en idiomas distintos del evaluado.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las voces utilizadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente y poco validada por la comunidad.
- No hay información sobre latencia absoluta ni throughput en hardware distinto de la GPU de Apple empleada en las mediciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skillsafeai/kokoro-82m-onnx-webgpu-nostft
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Exportación ONNX de referencia: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Repositorio de la aplicación del autor (mencionado en la model card): skillsafe-app, ruta `dev/local-character/slim/` (sin URL pública en la información disponible)
