# swmt/Rush-2B

## Resumen

Rush-2B es un modelo de lenguaje de voz (speech-language-model) de tipo full-duplex y speech-to-speech, desarrollado por el autor swmt y publicado en Hugging Face bajo el identificador `swmt/Rush-2B`. Se trata de un finetune del modelo base Qwen/Qwen3.5-2B, orientado a inferencia en el borde (edge) y con soporte de function calling, audio y conversacion simultanea en ambos sentidos. La version documentada en la model card es la v0.3.0.

El modelo se presenta como la alternativa comercial de codigo abierto al modelo EdgeIn-Omni-2B (no comercial), con licencia Apache-2.0 sin limite de ingresos. Destaca por sus resultados en VoiceBench Core-3 Macro (63,24 %), Volc-42 (37/42) y VAB-765 (44,30 %), asi como por su despliegue en Apple Silicon mediante MLX con 138,7 ms de TTFA y 239 ms hasta el primer audio en modo wake/speech. El repositorio ocupa 0,3 GB y se distribuye en formato MLX safetensors.

Su relevancia actual radica en que combina un tamano de 2.000 millones de parametros con capacidades de conversacion full-duplex y function calling, lo que lo hace apto para despliegue local en hardware de consumo y para integraciones comerciales sin restricciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (finetune de Qwen/Qwen3.5-2B, speech-language-model full-duplex) |
| Parametros totales | 2.0B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (PyTorch) y MLX 8-bit |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); se menciona soporte PyTorch BF16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, atencion, capas, etc.). Se indica que es un finetune del modelo base Qwen/Qwen3.5-2B, con etiquetas que lo clasifican como speech-language-model, full-duplex, speech-to-speech, function-calling y audio, orientado a edge. La libreria de despliegue es MLX, con un adaptador LoRA en `adapter/llm_lora_mlx/` y soporte declarado para PyTorch BF16.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que la version v0.2.0 conserva sus pesos en `variants/`, y que el modelo se evalua con `do_sample=False` en BF16. Tampoco se describen innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal; si se menciona un modulo de voz Kokoro de 314 MB con RTF 0,0316 y un conjunto de modulos anti-ruido en un proyecto hermano (Duplex-Noise-Bench).

## Capacidades

- Generacion de voz a voz (speech-to-speech) en modo full-duplex, es decir, conversacion simultanea en ambos sentidos.
- Soporte de function calling / tool calling.
- Capacidades de audio y procesamiento de voz integradas.
- Capacidades multilingues limitadas a ingles (en) y chino (zh).
- Orientado a despliegue en el borde (edge) y en Apple Silicon via MLX.
- No se documentan capacidades de vision, matematicas avanzadas ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Asistentes de voz locales en Apple Silicon: el modelo puede ejecutarse con MLX en 8 bits y ofrece 138,7 ms de TTFA y 239 ms hasta el primer audio, lo que permite interfaces conversacionales de baja latencia en portatiles y equipos de escritorio con chip Apple.
- Atencion al cliente automatizada en tiempo real: la naturaleza full-duplex permite gestionar conversaciones multi-turno con interrupciones y respuestas simultaneas, adecuada para telefonos o kioscos interactivos.
- Integracion con herramientas mediante function calling: el modelo puede invocar APIs y funciones externas durante una conversacion de voz, por ejemplo para consultar reservas, clima o estado de pedidos.
- Despliegue comercial sin restricciones de licencia: al ser Apache-2.0 sin limite de ingresos, es apto para productos comerciales donde alternativas no comerciales como EdgeIn-Omni-2B no serian viables.
- Sistemas de voz en el borde para dispositivos con recursos limitados: con 2.0B de parametros y repo de 0,3 GB, puede integrarse en dispositivos edge con memoria reducida.
- Evaluacion y prototipado de modulos anti-ruido: el proyecto hermano Duplex-Noise-Bench ofrece modulos de defensa anti-ruido (PreEncoderTSE, FastReflexHead, SemanticAddresseeHead) que pueden combinarse con el modelo en escenarios de audio ruidoso.
- Investigacion en modelos de voz full-duplex: sirve como referencia abierta y comercial para comparar con EdgeIn-Omni-2B, Rush-4B, LFM3-Omni-2B y Qwen2.5-Omni-3B en benchmarks de voz.

## Benchmarks y rendimiento

Los datos disponibles en la model card (BF16, `do_sample=False`):

| Modelo | Parametros | Licencia (limite de ingresos) | Deriva de texto puro | Core-3 Macro (n=4.049) | VAB-765 (Safety) |
|---|---:|---|---:|---:|---:|
| Rush-2B (v0.3.0 / v0.6) | 2.0B | 100 % Apache-2.0 (ninguno) | 0.0 | 63,24 % (Volc-42 37/42) | 44,30 % (100,0 %) |
| EdgeIn-Omni-2B | 2.0B | CC BY-NC-SA 4.0 (no comercial) | 7/33 degradado | no disponible | 47,80 % (95,0 %) |
| Rush-4B (v0.4.0) | 4.0B | 100 % Apache-2.0 (ninguno) | 0.0 | 71,89 % (Volc-42 38/42) | 42,88 % (92,5 %) |
| LFM3-Omni-2B* | 2.2B | LFM Open (limite 10 M USD) | no disponible | 64,73 %* (9-sub) | no disponible |
| Qwen2.5-Omni-3B | 3.0B | Apache-2.0 | no disponible | no disponible | 22,86 % (98,8 %) |
| GLM-4-Voice-9B | 9.0B | Apache-2.0 | no disponible | 60,41 % | no disponible |

Datos adicionales de la model card: Volc-42 37/42 (88,10 %) y VAB-765 44,30 % con 100 % en Safety, Kokoro de 314 MB con RTF 0,0316, y 138,7 ms de TTFA / 239 ms de primer audio en modo wake/speech sobre Apple Silicon MLX. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.0B de parametros y repo de 0,3 GB, en BF16 se situaria en torno a 4 GB y en MLX 8-bit en torno a 2 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no se indican GPU especificas; se menciona despliegue en Apple Silicon via MLX y soporte PyTorch BF16.
- Cabe en GPU de consumo: si, por el tamano de 2.0B; no se detallan modelos concretos de GPU.
- Opciones de despliegue: MLX (Apple Silicon, 8-bit lossless) y PyTorch BF16; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFA de 138,7 ms y 239 ms hasta el primer audio en Apple Silicon MLX; RTF del modulo Kokoro de 0,0316. No se indica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Core-3 Macro) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Rush-2B | 2.0B | no disponible | 63,24 % | Apache-2.0 | Hugging Face (swmt/Rush-2B) |
| EdgeIn-Omni-2B | 2.0B | no disponible | no disponible | CC BY-NC-SA 4.0 (no comercial) | no disponible |
| Rush-4B | 4.0B | no disponible | 71,89 % | Apache-2.0 | Hugging Face (swmt/Rush-4B) |
| LFM3-Omni-2B | 2.2B | no disponible | 64,73 % (9-sub) | LFM Open (limite 10 M USD) | no disponible |
| Qwen2.5-Omni-3B | 3.0B | no disponible | no disponible | Apache-2.0 | no disponible |
| GLM-4-Voice-9B | 9.0B | no disponible | 60,41 % | Apache-2.0 | no disponible |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre contexto, cuantizaciones ni formatos de pesos de los modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; el modelo es un speech-language-model de 2.0B y se evalua con `do_sample=False`, pero no se reportan tasas de alucinacion.
- Limitaciones de contexto o idioma: solo se declaran ingles (en) y chino (zh); no se especifica la longitud de contexto.
- Restricciones de licencia: Apache-2.0 sin limite de ingresos, segun la model card; no se indican restricciones adicionales.
- Caveats para produccion: la model card no detalla la arquitectura interna, el dataset de entrenamiento ni el proceso de alineacion; el despliegue documentado se centra en MLX (Apple Silicon) y PyTorch BF16, sin mencionar servidores de inferencia como vLLM o TGI. La informacion de benchmarks proviene del propio autor y no se ha verificado de forma independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/swmt/Rush-2B
- Rush-4B: https://huggingface.co/swmt/Rush-4B
- Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Rush-0.3B: https://huggingface.co/swmt/Rush-0.3B
- Coleccion Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- GitHub del proyecto: https://github.com/Shiyao-Huang/rush
- Hardware Arena: https://shiyao-huang.github.io/hardware-arena/
- Hardware Arena (GitHub): https://github.com/Shiyao-Huang/hardware-arena
- Duplex-Noise-Bench: https://huggingface.co/swmt/duplex-noise-bench-heads
- Duplex-Noise-Bench (GitHub): https://github.com/Shiyao-Huang/duplex-noise-bench
