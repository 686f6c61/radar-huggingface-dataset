# tahamajs/qwen-2.5-0.5b-triton-cosformer-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-triton-cosformer-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirurgicamente 18 de las 24 capas de atencion del decodificador por el modulo `TritonCosformerAttention` (atencion lineal subcuadratica acelerada con Triton), manteniendo 6 capas de atencion cuadratica completa como anclas. Lo publica el autor `tahamajs` (Hoosha AI) dentro del proyecto NeuralOps Attention Zoo, una iniciativa de investigacion sobre atencion subcuadratica y cirugia modular de arquitecturas.

El interes del modelo es metodologico mas que de producto: demuestra que es posible reemplazar bloques de atencion de un transformer preentrenado por atencion lineal y recuperar calidad mediante destilacion de conocimiento en dos etapas. El autor reporta una perplejidad en WikiText-2 de 49,52 tras la destilacion, frente a 2349,58 en el estado inmediatamente posterior a la cirugia (sin entrenamiento). El checkpoint ocupa unos 0,1 GB e incluye unicamente los pesos de atencion (`attention_weights.safetensors`, 84,16 MB), no el modelo completo.

Es relevante ahora porque ilustra una via practica para reducir el coste cuadratico de la atencion en modelos pequenos (0,5B parametros, contexto de 32K en el modelo base Qwen2.5), un area activa de investigacion en eficiencia de inferencia y entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con atencion hibrida 3:1: 18/24 capas con `TritonCosformerAttention` (atencion lineal cosformer) y 6/24 capas con atencion cuadratica completa (indices 3, 7, 11, 15, 19, 23) |
| Parametros totales | 0,5B (heredados de Qwen2.5-0.5B; el repo solo contiene pesos de atencion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta hasta 32K tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones GGUF ni otras) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 84,16 MB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` y aplica una "cirugia" de atencion con patron `hybrid_3_1`: cada bloque de 4 capas contiene 3 capas con atencion cosformer lineal y 1 capa con atencion cuadratica estandar, lo que deja 18 capas lineales y 6 anclas cuadraticas. La sustitucion se realiza mediante `QwenAttentionAdapter`, que mapea las proyecciones de `Qwen2Attention` (14 cabezas de consulta, 2 cabezas KV, `head_dim=64`, `hidden_size=896`) con expansion automatica 7x de cabezas KV y el contrato de bypass de una sola `o_proj`. El modulo `TritonCosformerAttention` soporta atencion causal, bidireccional y cruzada, pero no GQA nativo.

El entrenamiento consiste en una destilacion de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`). La etapa 1 (alineacion con backbone congelado, `lm_head` omitido) ejecuta 144 pasos en 54,3 s con perdida MSE y coseno sobre estados ocultos por capa (peso 0,25). La etapa 2 (destilacion de representaciones multicapa) ejecuta 330 pasos en 125,6 s (peso 0,50). En total, 474 pasos y 180,1 s con `seq_len=512`, `grad_accum=4` y `topk=64`, con un pico de VRAM de 11.689 MB en FP16 autocast con parametros maestros del estudiante en FP32. La perplejidad causal pasa de 2349,58 (post-cirugia sin entrenar) a 49,52 tras la destilacion.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Razonamiento y conversacion basicos heredados de Qwen2.5-0.5B, aunque degradados por el proceso de cirugia y destilacion sobre un dataset reducido.
- Soporte de atencion causal, bidireccional y cruzada en el modulo cosformer.
- Atencion lineal subcuadratica en 18 de las 24 capas, con coste O(n) en lugar de O(n^2) respecto a la longitud de secuencia.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion en atencion lineal: el checkpoint sirve como referencia reproducible para comparar atencion cosformer frente a atencion cuadratica en un transformer preentrenado, cargando los pesos de atencion sobre Qwen2.5-0.5B con `apply_qwen_attention_surgery`.
- Experimentos de destilacion de conocimiento: el par de metricas pre/post destilacion (2349,58 -> 49,52) y la telemetria de las dos etapas permiten evaluar tecnicas de alineacion de representaciones en modelos pequenos.
- Prototipado de infraestructura Triton: el modulo `TritonCosformerAttention` es un caso de estudio para desarrollar y depurar kernels de atencion lineal con autograd completo y soporte de mascaras.
- Benchmarking de eficiencia: util para medir latencia y memoria de atencion subcuadratica frente a atencion estandar en secuencias largas sobre GPUs consumer.
- Educacion y divulgacion: ejemplo compacto (0,1 GB) de cirugia modular de arquitecturas y del contrato de adaptadores de atencion.
- Base para fine-tuning posterior: al estar bajo licencia MIT y sobre Qwen2.5-0.5B, puede servir de punto de partida para tareas en ingles de generacion de texto donde el coste de atencion sea critico.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Perplejidad causal (post-destilacion) | WikiText-2 (`wikitext-2-raw-v1`), validation | 49,52 |
| Perplejidad causal (post-cirugia, sin entrenar) | WikiText-2 (`wikitext-2-raw-v1`), validation | 2349,58 |
| Delta de perplejidad | WikiText-2 | -2300,06 |
| Pasos de optimizacion totales | - | 474 (180,1 s) |
| Pico de VRAM en entrenamiento | - | 11.689 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-0.5B en FP16 ocupa aproximadamente 1 GB de pesos; el repo aporta 84,16 MB de pesos de atencion. Con overhead de activaciones y KV cache, el uso realista en FP16 ronda 1,5-2 GB para secuencias moderadas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el kernel Triton requiere GPU NVIDIA compatible con Triton (Ampere o superior recomendable, p. ej. RTX 3090, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente cualquier GPU NVIDIA moderna (RTX 3060 en adelante) y en GPUs integradas solo si se ejecuta en CPU (no soportado por el kernel Triton).
- Opciones de despliegue: el autor documenta carga via `neuralops.hub.load_surgeried_model` y via `transformers` + `apply_qwen_attention_surgery`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modulo de atencion es personalizado y no esta integrado en esas herramientas.
- Latencia y throughput estimados: no disponibles. El autor solo reporta tiempos de entrenamiento (180,1 s para 474 pasos con `seq_len=512`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-triton-cosformer-wikitext2` | 0,5B | No disponible | 49,52 (declarada) | MIT | Hugging Face (84 descargas) |
| `Qwen/Qwen2.5-0.5B` (base) | 0,5B | 32K | No disponible en la informacion | Apache 2.0 (Qwen) | Hugging Face |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,5B | 32K | No disponible en la informacion | Apache 2.0 (Qwen) | Hugging Face |
| `meta-llama/Llama-3.2-1B` | 1,2B | 128K | No disponible en la informacion | Llama 3.2 Community | Hugging Face |

La comparativa directa con el modelo base no es posible con los datos proporcionados: el autor no publica la perplejidad de Qwen2.5-0.5B original en WikiText-2, por lo que no se puede cuantificar la perdida de calidad atribuible a la sustitucion de atencion.

## Limitaciones y advertencias

- El checkpoint contiene solo pesos de atencion; no es un modelo autocontenido y requiere cargar Qwen2.5-0.5B y aplicar la cirugia con `apply_qwen_attention_surgery`. Sin ese paso, los pesos no son utilizables.
- La destilacion se realizo exclusivamente sobre WikiText-2, un corpus enciclopedico en ingles; el rendimiento fuera de ese dominio no esta medido y es probable que sea inferior.
- Solo se declara soporte de ingles; el comportamiento multilingue no esta evaluado.
- El modulo `TritonCosformerAttention` no soporta GQA nativo; el adaptador realiza expansion 7x de cabezas KV, lo que puede incrementar el coste de memoria frente al modelo base.
- Los resultados de perplejidad estan marcados como `verified: false`; no han sido reproducidos de forma independiente.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un modelo de 0,5B destilado sobre un dataset reducido, cabe esperar degradacion en tareas de razonamiento y generacion abierta.
- La licencia MIT aplica al checkpoint, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0); conviene verificar la compatibilidad en uso comercial.
- El kernel Triton requiere GPU NVIDIA; no hay soporte documentado para CPU ni para aceleradores no NVIDIA.
- El repositorio tiene 84 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-triton-cosformer-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
