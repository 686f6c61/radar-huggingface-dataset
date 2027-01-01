# opoku-kwame/minigpt-110m-sft

## Resumen

MiniGPT 110M SFT es un modelo de lenguaje causal de tipo decoder-only, entrenado desde cero por Ernest Asante (publicado en Hugging Face bajo el usuario `opoku-kwame`). Con 110.471.616 parámetros y embeddings atados, está disenado como pieza educativa y de investigacion para ilustrar el ciclo completo de entrenamiento: preentrenamiento base sobre un subconjunto de `fineweb-edu` y posterior ajuste supervisado (SFT) con conversaciones de instrucciones de Nemotron.

El modelo emplea una arquitectura Transformer compacta con 23 bloques, Pre-RMSNorm, atencion de consulta agrupada (GQA, 9 cabezas Q por 3 KV, `d_head = 64`), RoPE con `theta = 10,000` y FFN SwiGLU de dimension 1,792. Su ventana de contexto es de solo 512 tokens y el vocabulario es de 32.768 tokens BPE a nivel de byte.

Su relevancia practica reside en el bajo coste de despliegue: se distribuye en formato ONNX cuantizado dinamicamente a QUInt8 (130,2 MB) para inferencia en navegador mediante `onnxruntime-web/wasm`, y como checkpoint PyTorch completo de 421 MB. Todo el proyecto se ha entrenado en hardware modesto (Apple M1 de 16 GB y GPUs de Kaggle), lo que lo convierte en una referencia reproducible y didactica más que en un asistente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) con Pre-RMSNorm, GQA, RoPE y SwiGLU |
| Parametros totales | 110.471.616 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | QUInt8 dinamica (ONNX); checkpoint PyTorch sin cuantizar (FP32/FP16 segun el `.pt`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`minigpt_sft_q8.onnx`), PyTorch (`best_sft_model.pt`), tokenizer JSON y `model_meta.json` |

## Arquitectura y entrenamiento

El modelo consta de 23 bloques decoder con Pre-RMSNorm (`epsilon = 1e-5`), anchura de modelo 576, FFN SwiGLU de 1.792 y sin sesgos lineales. La atencion usa Grouped-Query Attention con 9 cabezas de query y 3 de key/value, `d_head = 64`. La codificacion posicional es RoPE con `theta = 10,000` y reinicio de posicion en el token `<|bos|>`. El vocabulario es de 32.768 tokens mediante BPE a nivel de byte y la longitud de contexto maxima es de 512 tokens.

El entrenamiento se dividio en dos fases. La primera, de preentrenamiento base, uso `HuggingFaceFW/fineweb-edu` (`sample/10BT`) con una cache de 5.000 millones de tokens y deduplicacion BLAKE2b; se inicio en un Apple M1 de 16 GB y se retomo en GPUs de Kaggle, alcanzando una loss de validacion base de 3,5061 en el paso 134.450. La segunda, de ajuste supervisado (SFT), uso `nvidia/Nemotron-SFT-Instruction-Following-Chat-v3` (30.000 conversaciones de entrenamiento y 1.500 de validacion) con mascara de perdida sobre las respuestas del asistente, alcancando loss de validacion de 2,6353 en el paso 7.500 tras 2 epocas. El optimizador del base combino Muon (momentum 0,95, weight decay 0,1) y AdamW con WSD a 6e-4; el de SFT fue AdamW con betas `(0.9, 0.95)` y WSD a 3e-5.

## Capacidades

- Generacion de texto autoregresiva con una ventana de contexto de 512 tokens.
- Avance SFT orientado a seguir instrucciones conversacionales en ingles.
- Formato de chat con tokens especiales de rol (8 tokens reservados/speciales en el tokenizer).
- Inferencia en navegador via ONNX Runtime Web/WASM con el modelo QUInt8 (devuelve logits del ultimo token `[1, 32768]`).
- Preentrenamiento y SFT reproducibles desde el codigo del autor.
- No dispone de tool calling, agentes, modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Educacion y formacion: sirve como ejemplo de extremo a extremo de un LLM decoder-only (tokenizacion BPE a nivel de byte, GQA, RoPE, SwiGLU, Muon/AdamW, SFT con mascara en las respuestas) para cursos y practicas.
- Inferencia en navegador: el ONNX QUInt8 (130,2 MB) puede cargarse con `onnxruntime-web/wasm` para demos interactivas sin backend, usado en demostradores de generacion de texto local.
- Experimentos de investigacion reproducibles: su bajo coste permite replicar variantes de arquitectura (por ejemplo, cambiar cabezas KV o anchura) en hardware de consumo y comparar curvas de loss.
- Prototipado de razonadores de chat: util para testear integraciones de tokens de rol y plantillas de chat sobre un modelo pequeno antes de llevarlas a modelos mayores.
- Benchmarking de pipelines cuantizados: sirve para validar rondas de cuantizacion dinamica QUInt8 en ONNX frente al checkpoint PyTorch completo.
- Generacion de texto muy acotada en ingles: plantillas y completados cortos (hasta 512 tokens) en entornos embebidos donde no es viable un modelo de mayor tamano.

## Benchmarks y rendimiento

El autor solo reporta las losses de validacion de entrenamiento:

| Metrica | Valor |
|---|---|
| Loss de validacion base (step 134.450) | 3,5061 |
| Loss de validacion SFT (step 7.500) | 2,6353 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Checkpoint ONNX QUInt8: 130,2 MB, apto para inferencia CPU y navegador via WASM.
- Checkpoint PyTorch completo: 421 MB; en FP32 ocupa aproximadamente 0,44 GB en pesos (110M x 4 bytes), mas el overhead de activaciones y cache de KV.
- Cache de KV con 9 bloques? No: 23 bloques, 3 cabezas KV por bloque, `d_head = 64`, 512 tokens; aproximadamente `23 x 2 (K/V) x 3 x 64 x 512 x 2 bytes` ≈ 9 MB en FP16, muy reducido.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, incluso APU) y en CPU moderna; tambien en Apple M1 como durante el entrenamiento.
- Opciones de despliegue: ONNX Runtime Web/WASM (recomendado por el autor), ONNX Runtime Python, PyTorch (`transformers` o carga directa con el codigo del repo). `vLLM`, `llama.cpp` u Ollama no se documentan en la ficha; serian viables solo convirtiendo pesos y tokenizer a GGUF/formatos compatibles, lo que no esta disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| MiniGPT 110M SFT (este) | 110,5 M | 512 | Apache 2.0 | Ingles | HF + ONNX + repo GitHub |
| GPT-2 (124M, OpenAI) | 124 M | 1.024 | MIT (según version) | Ingles | HF, ampliamente distribuido |
| SmolLM-135M (HuggingFaceTB) | 135 M | 2.048 | Apache 2.0 | Ingles/multilingue limitado | HF |
| Pythia-160M (EleutherAI) | 160 M | 2.048 | Apache 2.0 | Ingles | HF |

MiniGPT 110M destaca por su enfoque didactico y por la exportacion ONNX cuantizada para navegador; los modelos comparados tienen mayor contexto y, en el caso de SmolLM, entrenamiento con datasets mas amplios. No hay benchmarks publicados de este modelo para comparar rendimiento empirico.

## Limitaciones y advertencias

- Modelo educativo de 110M: aritmetica, memoria factual y razonamiento multi-paso muestran limitaciones claras.
- Riesgo alto de alucinacion; las salidas no deben tratarse como hechos verificados.
- Contexto muy corto (512 tokens), limitando conversaciones largas y recuperacion de informacion extensa.
- Solo ingles; no se ha entrenado ni evaluado en castellano ni otros idiomas.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo no esta disenado para asistencia fiable en produccion.
- Sin tool calling ni integracion con agentes; cualquier flujo de ese tipo requeriria envoltorios externos.
- No hay evaluaciones de seguridad ni de sesgos publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opoku-kwame/minigpt-110m-sft
- Repositorio GitHub del autor: https://github.com/Ernest-Asante/miniGPT-110M-Parameter
