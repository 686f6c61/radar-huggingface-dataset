# Retrieve0/Qwen3-ASR-1.7B-W4A16-Decoder

## Resumen

Qwen3-ASR-1.7B-W4A16-Decoder es una version cuantizada a INT4 de solo pesos del decodificador de texto del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba y empaquetado por el usuario Retrieve0 para su uso con TensorRT. El modelo base resuelve la transcripcion de audio a texto en multiples idiomas, y esta variante reduce el peso del decodificador para acelerar la inferencia en GPUs de consumo.

La relevancia de esta publicacion radica en su enfoque de despliegue: no es un checkpoint compatible con AutoAWQ, GPTQ o ExLlamaV3, sino un conjunto de pesos INT4 (dos valores por byte, escala FP16 cada 32 valores, simetrico sin puntos cero) que solo consume el runtime del proyecto Qwen3-ASR-TensorRT. El repositorio entrega el checkpoint FP16 plegado y el runtime lo empaqueta a INT4 al construir el decodificador, de modo que cargarlo con `transformers` estandar reproduce el modelo base sin cuantizar.

Con 2.038.052.480 parametros totales y un tamano de repositorio de 4,1 GB, la ficha se centra en una pieza de un pipeline ASR mas amplio que requiere un encoder TensorRT compatible. El modelo base esta bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para ASR (encoder-decoder); esta publicacion contiene el decodificador de texto cuantizado |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Prompt de hasta 512 tokens por defecto (~39 s de audio); KV cache configurable hasta 4096 slots (~5,2 minutos de audio) |
| Tipos de cuantizacion | INT4 weight-only (W4A16), empaquetado de dos valores por byte, escala FP16 por grupo de 32, simetrico sin puntos cero; calibracion tipo AWQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint FP16 plegado); empaquetado a INT4 en tiempo de carga por el runtime TensorRT |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B es un sistema de reconocimiento automatico del habla con arquitectura encoder-decoder: un encoder procesa las caracteristicas mel del audio y un decodificador de texto genera la transcripcion token a token. Esta publicacion aísla el decodificador y lo cuantiza a INT4 de solo pesos, manteniendo las activaciones en FP16 (W4A16). El empaquetado usa dos valores por byte a lo largo del eje de contraccion, con una escala FP16 por cada 32 valores, cuantizacion simetrica y sin puntos cero. El paso de decodificacion se ejecuta con kernels INT4 escritos a mano dentro del proyecto Qwen3-ASR-TensorRT.

La calibracion sigue el enfoque AWQ: se elige una escala por canal de entrada mediante busqueda en rejilla sobre el exponente AWQ y despues un factor de recorte por grupo que minimiza el error de salida de la capa; las escalas se pliegan en los pesos de normalizacion y proyeccion adyacentes. Se usaron 128 utterances de LibriSpeech `train-clean-100` y ninguna muestra de `test-clean`. El autor aclara que la calibracion cambia las estadisticas de cuantizacion y no constituye un fine-tuning. No se dispone de informacion sobre el volumen de datos de entrenamiento original ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Transcripcion de audio a texto (speech-to-text) mediante el pipeline ASR completo con encoder TensorRT compatible.
- Decodificacion autoregresiva de tokens de texto con kernels INT4 optimizados para GPU NVIDIA.
- Gestion de audio de duracion variable: prompts de hasta 512 tokens (~39 s) y cache KV escalable hasta unos 5,2 minutos de audio.
- Operacion en una sola pasada para archivos largos cuando tanto el encoder como el decodificador se configuran con los limites adecuados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes, vision o audio adicional: no aplicable a esta pieza (es un decodificador de texto para ASR).

## Casos de uso

- Transcripcion por lotes en GPU de consumo: con 175 ms de latencia mediana por utterance en una RTX 4060 Laptop, el modelo permite procesar corpus de audio en equipos de gama media sin depender de servidores.
- Servicio de transcripcion de baja latencia: el backend `tensorrt-w4a16` del repositorio expone `serve`, adecuado para APIs de dictado o subtitulado casi en tiempo real.
- Subtitulado de reuniones y clases: con cache KV de hasta 4096 slots (~5,2 minutos de audio) se pueden transcribir intervenciones largas en una sola pasada si se ajusta `--max-seq`.
- Procesamiento de audio en produccion con requisitos de memoria ajustados: el motor de prefill sin proyeccion de salida ocupa 2,69 GB, lo que permite convivir con otros procesos en tarjetas de 8 GB.
- Investigacion en cuantizacion de ASR: la publicacion incluye comparativas de WER y latencia frente a EXL3 y GGUF, util para estudiar el impacto de INT4 en calidad de transcripcion.
- Integracion en pipelines de transcripcion masiva: el formato INT4 empaquetado reduce el peso del decodificador y acelera el paso autoregresivo, lo que abarata el coste por hora de audio transcrito.
- Evaluacion comparativa de backends: el repositorio permite ejecutar `benchmark` con distintos backends sobre el mismo corpus para medir WER y latencia.

## Benchmarks y rendimiento

Datos del autor sobre 2.620 utterances de LibriSpeech `test-clean`, decodificacion greedy, en una RTX 4060 Laptop:

| Backend | WER del corpus | Latencia mediana |
|---|---:|---:|
| Official `qwen-asr` Transformers BF16 | 1,886% | 863,5 ms |
| EXL3 4 bpw, train-clean-100 | 1,944% | 208,1 ms |
| EXL3 4 bpw, legacy | 1,984% | 208,8 ms |
| W4A16 AWQ, grupo 32 | 1,988% | 175,0 ms |
| GGUF INT4 + Q4_K | 2,090% | 391,8 ms |

Segun el autor, este decodificador es 1,19x mas rapido que los dos decodificadores EXL3 4 bpw, 2,24x mas rapido que GGUF y 4,93x mas rapido que el backend oficial. Su WER queda 0,004 puntos por encima del EXL3 legacy y 0,044 por encima del calibrado; una diferencia de 20 ediciones en este corpus equivale a unos 0,02 puntos. Mediciones realizadas entre el 11 y el 14 de noviembre de 2026. El prefill con la proyeccion de salida fuera del motor baja de 222,0 ms a 20,6 ms y el motor pasa de 3,29 GB a 2,69 GB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con CUDA y TensorRT 11.4; no funciona en CPU ni en GPUs sin soporte CUDA.
- VRAM estimada: el motor de prefill ocupa 2,69 GB sin proyeccion de salida (3,29 GB con ella); la cache KV va de 84 MB (768 slots) a 448 MB (4096 slots).
- El checkpoint FP16 del repositorio ocupa 3,81 GB; la variante empaquetada INT4 ocupa 1,50 GB.
- Cabe en GPUs de consumo de 8 GB, como la RTX 4060 Laptop usada en las mediciones; en tarjetas de 8 GB el autor advierte que incluir la proyeccion de salida en el motor provoca relecturas de paginas de pesos y degrada el prefill.
- Despliegue: exclusivamente mediante el runtime del repositorio Qwen3-ASR-TensorRT (`transcribe`, `benchmark`, `serve`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 175,0 ms medianos por utterance en RTX 4060 Laptop; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (test-clean) | Latencia mediana | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-W4A16 (este) | 2,04 B | 512 tokens de prompt | 1,988% | 175,0 ms | Apache 2.0 | Hugging Face + TensorRT |
| Qwen3-ASR-1.7B EXL3 4 bpw | no disponible | no disponible | 1,944-1,984% | 208,1-208,8 ms | Apache 2.0 (base) | Hugging Face |
| Qwen3-ASR-1.7B GGUF INT4 Q4_K | no disponible | no disponible | 2,090% | 391,8 ms | Apache 2.0 (base) | Hugging Face |
| Qwen3-ASR-1.7B BF16 oficial | 2,04 B | no disponible | 1,886% | 863,5 ms | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un checkpoint compatible con AutoAWQ, GPTQ, ExLlamaV3, `transformers` ni vLLM como modelo cuantizado; solo el runtime del proyecto consume el layout INT4. Cargarlo con `transformers` reproduce el modelo base sin cuantizar.
- Requiere un encoder TensorRT compatible publicado por separado; sin el, el modelo no es utilizable de forma autonoma.
- Dependencia estricta de NVIDIA GPU, CUDA y TensorRT 11.4, lo que excluye entornos AMD, Apple Silicon y CPU.
- Limite de audio: el encoder admite 3600 frames mel (36 s) por defecto y el prompt 512 tokens (~39 s); los audios mas largos requieren reconstruir los motores con `--max-frames` y `--max-seq`.
- Riesgo de alucinacion inherente a los sistemas ASR, especialmente en audio ruidoso o con acentos no representados en la calibracion; no hay datos sobre sesgos por idioma o demografia.
- Idiomas soportados no disponibles en la informacion proporcionada, lo que impide garantizar cobertura multilingue.
- La calibracion se hizo solo con 128 utterances de LibriSpeech en ingles; el comportamiento en otros dominios o idiomas no esta documentado.
- Uso comercial permitido por la licencia Apache 2.0 del modelo base, pero conviene verificar las condiciones del codigo del repositorio Qwen3-ASR-TensorRT.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Retrieve0/Qwen3-ASR-1.7B-W4A16-Decoder
- Variante empaquetada INT4: https://huggingface.co/Retrieve0/Qwen3-ASR-1.7B-W4A16-Decoder-INT4
- Encoder TensorRT compatible: https://huggingface.co/Retrieve0/Qwen3-ASR-1.7B-TensorRT-Encoder
- Repositorio Qwen3-ASR-TensorRT: https://github.com/lost0427/Qwen3-ASR-TensorRT
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
