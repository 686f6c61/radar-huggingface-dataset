# Retrieve0/Qwen3-ASR-0.6B-EXL3-Decoder

## Resumen

Qwen3-ASR-0.6B-EXL3-Decoder es una versión cuantizada en formato ExLlamaV3 (EXL3) del decodificador de texto del modelo de reconocimiento automático del habla Qwen3-ASR-0.6B, publicado originalmente por el equipo Qwen de Alibaba. El repositorio lo mantiene el usuario Retrieve0 y no constituye un modelo nuevo, sino una conversión de los pesos del decodificador a 3 y 4 bits por peso (bpw) para su uso con el runtime ExLlamaV3. El modelo base resuelve la transcripción de audio a texto y esta variante busca reducir el coste de memoria y la latencia del decodificador en GPUs NVIDIA.

La relevancia de esta publicación está en su enfoque de despliegue: el decodificador EXL3 se combina con un encoder TensorRT independiente (publicado en otro repositorio del mismo autor) dentro del proyecto Qwen3-ASR-TensorRT, lo que permite una transcripción completa con una latencia muy inferior a la del backend oficial de Transformers. El autor reporta que las variantes EXL3 son entre 2,9 y 3,1 veces más rápidas que un GGUF Q4_K y unas 8,1 veces más rápidas que el backend `qwen-asr` de Transformers, con una degradación de WER moderada.

Se trata de un modelo pequeño (0,6 mil millones de parámetros en el modelo base) con licencia Apache-2.0, orientado a desarrolladores que necesitan ASR de baja latencia en producción y que aceptan la dependencia de ExLlamaV3, CUDA y TensorRT. La información pública disponible sobre el modelo base (idiomas, contexto, datos de entrenamiento) es limitada en esta ficha, por lo que varios campos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto de un modelo ASR (base Qwen3-ASR); pesos en formato EXL3 cargados por ExLlamaV3 |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3 bpw y 4 bpw (variantes legacy y calibradas con train-clean-100) |
| Idiomas soportados | no disponible en la informacion proporcionada; la model card menciona uso para ingles y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), con tokenizer, configuracion de modelo, generacion y cuantizacion |

## Arquitectura y entrenamiento

El repositorio contiene únicamente los pesos cuantizados del decodificador de texto del modelo Qwen3-ASR-0.6B. La arquitectura subyacente es la del decodificador del modelo base Qwen3-ASR, que se combina con un encoder de audio separado (publicado como TensorRT Encoder) para formar el pipeline completo de reconocimiento del habla. La cuantización EXL3 reduce los pesos a 3 o 4 bits por peso, lo que disminuye el uso de VRAM y acelera la inferencia en GPUs NVIDIA mediante el runtime ExLlamaV3 1.6.6.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La model card sí detalla el proceso de calibración de la cuantización: las variantes legacy se cuantizaron con los datos de calibración por defecto de ExLlamaV3 (250 filas de 2.048 tokens), mientras que las variantes `train-clean-100` se calibraron con 200 filas empaquetadas de 2.048 tokens construidas a partir de 1.603 pares de audio y transcripción de LibriSpeech `train-clean-100`, sin usar muestras de `test-clean`. El autor aclara que la calibración no es fine-tuning, sino un ajuste de las estadísticas de cuantización.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante el pipeline encoder TensorRT + decodificador EXL3.
- Soporte de selección de idioma en la interfaz de línea de comandos (el ejemplo de uso emplea `--language Chinese`).
- Cuantización a 3 y 4 bpw con dos conjuntos de calibración distintos (legacy y train-clean-100).
- Integración con el runtime ExLlamaV3 y con el proyecto Qwen3-ASR-TensorRT para la transcripción completa.
- Compatibilidad con Windows (probado) y con Linux (sujeto a versiones compatibles de CUDA, TensorRT, PyTorch y ExLlamaV3).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de audio en tiempo casi real: el decodificador EXL3 con el encoder TensorRT alcanza una latencia mediana de 96,83 ms en la variante 4 bpw calibrada, adecuada para subtitulado o dictado interactivo.
- Procesamiento por lotes de corpus de voz en inglés: la variante `train-clean-100` está calibrada específicamente para habla leída estilo LibriSpeech y obtiene 2,3419 % de WER en `test-clean`, útil para transcripción masiva de audiolibros o datasets.
- Despliegue en GPUs de consumo: al tratarse de un modelo de 0,6 mil millones de parámetros cuantizado a 3-4 bpw, el decodificador ocupa poco espacio y puede ejecutarse en GPUs NVIDIA de gama media, reduciendo el coste de infraestructura.
- Integración en pipelines de CI/CD de evaluación ASR: el repositorio permite reproducir mediciones de WER y latencia sobre LibriSpeech `test-clean` con un comando único, útil para comparar configuraciones de cuantización.
- Servicio de transcripción multilingüe: la CLI admite selección de idioma, lo que permite ofrecer transcripción en chino e inglés (según los ejemplos de la model card) en aplicaciones de notas de voz o atención al cliente.
- Prototipado de productos de voz en Windows: el soporte probado en Windows y la instalación con `uv sync` facilitan entornos de desarrollo locales para aplicaciones de escritorio con ASR.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre las 2.620 utterances de LibriSpeech `test-clean` (mediciones del 2026-11-10, medianas de dos pasadas):

| Configuracion | WER (%) | Latencia mediana (ms) | Notas |
|---|---|---|---|
| EXL3 3 bpw calibrado (train-clean-100) | 2,5527 | 98,32 | Mejor que legacy 3 bpw |
| EXL3 3 bpw legacy | 2,8784 | 103,43 | Calibracion por defecto ExLlamaV3 |
| EXL3 4 bpw calibrado (train-clean-100) | 2,3419 | 96,83 | Mejor WER de las variantes EXL3 |
| EXL3 4 bpw legacy | 2,4228 | 96,65 | Calibracion por defecto ExLlamaV3 |
| GGUF Q4_K | no disponible | no disponible | El autor indica que EXL3 es 2,9-3,1x mas rapido |
| Backend oficial `qwen-asr` (Transformers) | 2,3212 | 787,12 | Aproximadamente 8,1x mas lento que la mejor variante EXL3 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que se trata de un modelo ASR.

## Requisitos de hardware

- GPU NVIDIA con CUDA; el autor no especifica un mínimo de VRAM, pero el decodificador de 0,6 mil millones de parámetros a 3-4 bpw ocupa del orden de 0,3-0,5 GB, más el encoder TensorRT y el runtime.
- Entorno de referencia: PyTorch 2.10.0, CUDA 12.8, Python 3.10-3.13, ExLlamaV3 1.6.6.
- Windows probado y soportado; Linux debería funcionar con paquetes compatibles de CUDA, TensorRT, PyTorch y ExLlamaV3.
- Despliegue mediante el repositorio Qwen3-ASR-TensorRT (integración encoder/decoder); no se documentan opciones con vLLM, llama.cpp, Ollama o TGI para estos pesos EXL3.
- Latencia mediana reportada de 96,83-103,43 ms por utterance en `test-clean` según variante; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (LibriSpeech test-clean) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-EXL3-Decoder (4 bpw calibrado) | 0,6 B | no disponible | 2,3419 % | Apache-2.0 | safetensors EXL3 |
| Qwen3-ASR-0.6B (backend oficial Transformers) | 0,6 B | no disponible | 2,3212 % | Apache-2.0 | safetensors |
| Qwen3-ASR-0.6B GGUF Q4_K | 0,6 B | no disponible | no disponible | Apache-2.0 (derivada) | GGUF |

No se dispone en la información proporcionada de comparaciones con otros modelos ASR de la misma categoría (por ejemplo, Whisper u otros), por lo que la comparativa se limita a las variantes del propio modelo base.

## Limitaciones y advertencias

- Las variantes `train-clean-100` están calibradas para habla leída en inglés estilo LibriSpeech; para audio general y ASR en chino el autor recomienda las variantes legacy.
- La calibración no es fine-tuning: no mejora las capacidades del modelo base, solo ajusta las estadísticas de cuantización.
- El WER medido (2,34-2,88 %) corresponde a LibriSpeech `test-clean`, un corpus de habla limpia; el rendimiento en audio ruidoso, acentos o dominios distintos no está documentado.
- Requiere GPU NVIDIA con CUDA, ExLlamaV3 1.6.6 y TensorRT; no es un modelo portable a CPU ni a otros runtimes sin conversión.
- Dependencia de un encoder TensorRT separado y de un repositorio de integración concreto, lo que limita la interoperabilidad con otros stacks.
- La licencia Apache-2.0 permite uso comercial, pero deben mantenerse la atribución y la licencia del modelo base Qwen3-ASR, y respetarse las licencias de ExLlamaV3 y del runtime.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma del modelo base en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Retrieve0/Qwen3-ASR-0.6B-EXL3-Decoder
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Encoder TensorRT: https://huggingface.co/Retrieve0/Qwen3-ASR-0.6B-TensorRT-Encoder
- Repositorio Qwen3-ASR-TensorRT: https://github.com/lost0427/Qwen3-ASR-TensorRT
- Variante 3 bpw calibrada: https://huggingface.co/Retrieve0/Qwen3-ASR-0.6B-EXL3-Decoder/tree/main/decoder-exl3-3bpw-train-clean-100
- Variante 4 bpw calibrada: https://huggingface.co/Retrieve0/Qwen3-ASR-0.6B-EXL3-Decoder/tree/main/decoder-exl3-4bpw-train-clean-100
