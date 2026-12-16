# Xylolabs/whisper-small-Tenstorrent-Tensix

## Resumen

whisper-small-Tenstorrent-Tensix es una conversión cuantizada de openai/whisper-small (244 millones de parámetros) empaquetada específicamente para las NPU Tensix de Tenstorrent, en concreto el chip Blackhole. El modelo realiza reconocimiento automático del habla (ASR) y ha sido producido por Xylolabs mediante cuantización en bloque de punto flotante (block-floating-point, `bfloat8_b`) de las proyecciones lineales del encoder y el decoder, manteniendo embeddings, convoluciones y normalizaciones en `bf16`.

Su relevancia radica en que demuestra la viabilidad de ejecutar Whisper small en hardware de inferencia alternativo a GPU con un consumo medido de 41,9 W y un factor de tiempo real (RTF) de 0,0239 en ventana caliente de 30 segundos, manteniendo un WER de 2,54 % en LibriSpeech test-clean. El paquete ocupa 302,2 MB en disco y se distribuye en formato de tiles Tensix empaquetados, no como safetensors estándar utilizable en PyTorch.

La ficha se basa exclusivamente en la información publicada en la model card; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder con convoluciones de preprocesado), cuantizado en `bfloat8_b` para lineales |
| Parametros totales | 244 M (heredados de openai/whisper-small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper small) |
| Tipos de cuantizacion | Block-floating-point `bfloat8_b` en lineales de encoder y decoder; `bf16` en embeddings, convoluciones y normalizaciones |
| Idiomas soportados | No disponible en la model card; la evaluación publicada es en inglés (greedy English) |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (`bfp8-packed/`), no safetensors estándar; el repo declara tag safetensors pero el contenido descrito son tiles empaquetados |
| Tamano del paquete | 302,2 MB (empaquetado) |
| Hardware objetivo | Tenstorrent Blackhole (probado en p300c, TT-QuietBox 2) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder de 244 M de parámetros diseñado para ASR, con una etapa convolucional inicial que convierte el espectrograma de audio en secuencias de tokens y un decoder autorregresivo que genera transcripciones. Xylolabs no reentrena el modelo: aplica una cuantización post-entrenamiento en bloque de punto flotante (`bfloat8_b`) a las proyecciones lineales del encoder y del decoder, dejando en `bf16` los embeddings de tokens (con pesos atados), las convoluciones y las capas de normalización.

Los pesos resultantes se empaquetan en tiles Tensix compatibles con tt-metal y TT-NN 0.83.0, y se ejecutan mediante el runner `tensix-runner` con kernels de `tensix-kernels`. La model card indica que la ejecución trazada (`--trace --kernels`) produce una coincidencia exacta de tokens entre modo eager y modo trazado en la ventana de prueba. No se detallan datos de entrenamiento, composición del dataset ni procesos de RLHF/DPO, ya que el modelo hereda el entrenamiento del checkpoint base de OpenAI.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con decodificación greedy.
- Transcripción de clips de hasta 30 segundos, ventana estándar de Whisper small.
- Ejecución sobre NPU Tensix (Blackhole) mediante tt-metal/TT-NN y `tensix-runner`.
- Inferencia en modo trazado (`--trace`) con kernels precompilados para reducir overhead.
- Cuantización `bfloat8_b` en lineales con precisión mantenida (WER 2,54 % en LibriSpeech test-clean).
- No se documentan capacidades de traducción, detección de idioma, timestamps, tool calling ni agentes en la información disponible.
- No se documenta soporte multilingüe verificado; la única evaluación publicada es en inglés.

## Casos de uso

- Transcripción offline en dispositivos con NPU Tenstorrent: el modelo procesa audio en tiempo real con RTF de 0,0239 en ventana caliente, adecuado para pipelines de transcripción en servidores con Blackhole donde no se quiera depender de GPU.
- Procesamiento por lotes de datasets de audio: con 40 clips de LibriSpeech (362 s de audio) resueltos en 13,63 s de tiempo total, es viable transcribir corpus completos en un solo chip.
- Evaluación de hardware alternativo: sirve como referencia para comparar latencia, consumo (41,9 W) y precisión frente a ejecuciones en GPU o CPU del mismo Whisper small.
- Integración en sistemas de bajo consumo: el límite de 180 W de la placa y el consumo medido de 41,9 W permiten desplegar ASR en entornos con restricciones térmicas o energéticas.
- Investigación en cuantización block-floating-point: el paquete permite reproducir experimentos de cuantización `bfloat8_b` sobre un modelo ASR conocido y comparar WER frente al checkpoint original.
- Prototipado de pipelines de voz en TT-QuietBox 2: la ejecución con `tensix-runner transcribe` facilita validar transcripción de archivos WAV antes de integrar el modelo en una aplicación mayor.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en un chip Blackhole p300c (límite de placa 180 W), con `tensix-runner` `b4c11bd`, `tensix-kernels` `02d7470` y TT-NN 0.83.0:

| Metrica | Valor |
|---|---|
| Warm 30 s RTF | 0,0239 (0,716 s para 93 tokens) |
| 40-clip LibriSpeech RTF | 0,0377 (13,63 s para 362,0 s de audio) |
| LibriSpeech test-clean WER | 2,54 % (945 palabras, greedy English) |
| Consumo | 41,9 W |
| Chips utilizados | 1 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con el checkpoint original sin cuantizar.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole, probado en un chip p300c dentro de TT-QuietBox 2.
- Consumo medido: 41,9 W sobre un límite de placa de 180 W.
- VRAM: no disponible; el modelo no se ejecuta en GPU con este paquete, sino en memoria de la NPU Tensix.
- GPU recomendadas: no aplica al paquete empaquetado; para ejecutar el checkpoint base openai/whisper-small en GPU se requiere hardware estándar, pero no está cubierto por esta ficha.
- Cabe en GPU consumer: no aplica; el formato de tiles Tensix no es cargable en CUDA.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,0239 en ventana caliente de 30 s y RTF 0,0377 en lote de 40 clips; 13,63 s de tiempo total para 362 s de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-Tenstorrent-Tensix | 244 M | No disponible (ventana 30 s) | WER 2,54 % LibriSpeech test-clean | MIT | Hugging Face, paquete Tensix |
| openai/whisper-small (base) | 244 M | Ventana 30 s | No disponible en esta ficha | MIT | Hugging Face, safetensors |
| Otras conversiones cuantizadas de Whisper small | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el checkpoint base openai/whisper-small, del que este modelo es una conversión cuantizada; no se han publicado en la información disponible resultados del base sin cuantizar para contrastar el WER.

## Limitaciones y advertencias

- El paquete está empaquetado para Tensix y no es directamente cargable en PyTorch, CUDA ni en runtimes estándar de Hugging Face.
- La evaluación publicada se limita a inglés y a LibriSpeech test-clean; no hay datos de otros idiomas ni de audio con ruido o acentos.
- No se documenta detección de idioma, timestamps ni traducción; el uso queda restringido a transcripción en inglés con decodificación greedy.
- El proyecto es una iniciativa comunitaria independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La cuantización `bfloat8_b` puede degradar la precisión en dominios distintos al evaluado; no hay datos de WER fuera de LibriSpeech test-clean.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La licencia MIT permite uso comercial, pero las modificaciones deben reflejarse según el archivo `NOTICE` incluido (Copyright 2026 Jiyong Youn y Xylolabs Inc.).
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento con audio de baja calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-small-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq (assets referenciados en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
