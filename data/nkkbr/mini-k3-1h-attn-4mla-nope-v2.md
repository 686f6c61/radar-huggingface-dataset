# nkkbr/Mini-K3-1H-attn-4mla-nope-v2

## Resumen

Mini-K3-1H-attn-4mla-nope-v2 es un checkpoint de preentrenamiento de aproximadamente 1.000 millones de parametros logicos desarrollado por el usuario nkkbr. Forma parte de una familia de 20 arquitecturas comparadas de forma controlada, disenadas como proxies a pequena escala de la arquitectura Kimi-K3. El modelo conserva los operadores KDA (Kimi Delta Attention) y Gated MLA, los bloques de Attention Residuals, la mezcla Stable LatentMoE, las activaciones SiTU, las puertas de salida y el Quantile Balancing del diseno original, pero en esta variante concreta se eliminan por completo las capas KDA y se sustituyen por 13 capas Gated MLA con codificacion posicional NoPE.

La relevancia de este checkpoint es fundamentalmente investigadora: se trata de un experimento de ablacion arquitectonica que permite aislar el efecto de sustituir atencion lineal recurrente por atencion MLA pura, manteniendo identicas las condiciones de inicializacion, el orden del dataset y la receta de optimizacion. Los 20 modelos de la familia comparten semillas y parametros con el mismo nombre y forma, de modo que las diferencias de rendimiento son atribuibles al cambio arquitectonico y no a ruido de entrenamiento.

El modelo se entreno sobre 16.000 millones de tokens con una longitud de secuencia de 8.192 tokens y no ha recibido ninguna fase de post-entrenamiento (ni SFT ni RLHF/DPO). Por tanto, no es un asistente conversacional: es una base cruda para estudiar dinamicas de preentrenamiento, eficiencia de atencion y comportamiento de enrutamiento MoE a escala de mil millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE; 13 capas Gated MLA (0 capas KDA), Attention Residuals, activaciones SiTU |
| Parametros totales | 981.692.224 |
| Parametros activos | 318.467.904 por token |
| Longitud de contexto | 8.192 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, con estados de control en FP32) |

## Arquitectura y entrenamiento

El modelo es un decoder-only de 13 capas con anchura oculta de 1024, 12 cabezas de atencion y anchura de cabeza de 128. La variante concreta sustituye todas las capas KDA del diseno Kimi-K3 por capas Gated MLA con modo posicional NoPE y puerta de salida activada. La capa MoE emplea 64 expertos enrutados y 2 expertos compartidos, con top-k igual a 4 y anchura oculta de 512 por experto; la primera capa es densa. Los bloques de Attention Residual tienen tamano 4. El vocabulario es de 163.840 tokens, con BOS en 163.584, EOS de generacion en 163.586 y PAD en 163.839.

El entrenamiento consumio exactamente 16.000 millones de tokens objetivo validos en 24.415 pasos de optimizador, con secuencia de 8.192 tokens y dtype BF16 (estados KDA, convolucion, normalizacion y router en FP32). Se uso Muon por cabeza para las matrices Q/K/V expandidas, Muon para el resto de matrices y AdamW para vectores y embeddings, con weight decay 0.1, QK-Clip por cabeza, decaimiento coseno, 1 % de warmup lineal y Quantile Balancing online con histograma de 1.000 bins. El enrutador selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas. Los documentos empaquetados estan aislados con mascara causal bloqueada por documento. No se aplico post-entrenamiento.

## Capacidades

- Generacion de texto autoregresiva a nivel de preentrenamiento (continuacion de secuencias, modelado de lenguaje).
- Razonamiento y conocimiento factual limitados por escala y por ausencia de post-entrenamiento.
- Codigo y matematicas: capacidad emergente no evaluada; no hay benchmarks publicados.
- Tool calling / function calling: no soportado de forma nativa.
- Agentes y razonamiento multi-paso: no soportado; el modelo no ha sido alineado para seguir instrucciones.
- Capacidades multilingues: no documentadas; el vocabulario de 163.840 tokens sugiere cobertura amplia, pero no hay evaluacion.
- Capacidades especiales: ninguna (sin vision, audio ni modo thinking). Es un checkpoint de investigacion arquitectonica.

## Casos de uso

- Ablacion arquitectonica controlada: comparar esta variante (13 capas MLA, 0 KDA) contra las otras 19 arquitecturas de la familia para cuantificar el coste o beneficio de prescindir de atencion lineal recurrente. Es el uso principal para el que se diseno el checkpoint.
- Estudio de eficiencia de atencion: medir throughput y uso de memoria de MLA pura frente a configuraciones hibridas KDA/MLA a igualdad de parametros logicos y activos, usando el codigo standalone incluido (`modeling_mini_k3.py`).
- Investigacion de enrutamiento MoE: analizar el comportamiento del router con Quantile Balancing y 64 expertos enrutados a escala de 1B, incluyendo balanceo de carga y especializacion de expertos.
- Reproducibilidad de recetas de entrenamiento: el repositorio incluye manifiestos JSON con revisiones de fuentes, cuotas de tokens y hashes de schedule, lo que permite replicar el preentrenamiento y auditar la comparabilidad entre variantes.
- Base para experimentos de post-entrenamiento a pequena escala: partir de este checkpoint para probar SFT o DPO en un modelo de ~1B con contexto de 8K, aunque sin garantias de calidad.
- Docencia y divulgacion tecnica: ilustrar el impacto de decisiones de diseno (NoPE frente a posiciones explicitas, MLA frente a KDA) en un modelo que cabe en una sola GPU.
- Pruebas de infraestructura: validar pipelines de carga, sharding y evaluacion de NLL/perplejidad con un modelo de 981M parametros y pesos safetensors de 16,1 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo durante el entrenamiento en W&B y en las metricas JSONL de la ejecucion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB para pesos (981M parametros), mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB con contexto de 8K.
- VRAM estimada en FP32: aproximadamente 4 GB solo de pesos, 6-8 GB con contexto completo.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 son suficientes. El modelo cabe holgadamente en consumer GPU.
- Despliegue: el repositorio incluye codigo PyTorch standalone (`modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py`, `smoke_test.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles. No se han publicado mediciones de hardware benchmark en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-attn-4mla-nope-v2 | 981M totales / 318M activos | 8.192 | 13 capas Gated MLA, MoE 64+2, NoPE | no disponible | Hugging Face (20 descargas) |
| Otras variantes de la familia Mini-K3-1H | ~981M logicos | 8.192 | Hibridas KDA/MLA, distintas granularidades de decaimiento y convolucion | no disponible | Hugging Face (mismo autor) |
| Kimi-K3 (modelo de referencia) | no disponible | no disponible | KDA + Gated MLA a escala completa | no disponible | no disponible |

La comparacion mas directa es contra las otras 19 variantes del mismo experimento, que comparten inicializacion, dataset y receta. Frente a modelos de ~1B de proposito general (por ejemplo, familias tipo Llama o Qwen de ese tamano), la diferencia clave es que este checkpoint no ha pasado por post-entrenamiento y no esta pensado para uso conversacional. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento puro: no sigue instrucciones, no es un asistente y no debe desplegarse en produccion orientada a usuarios.
- Las salidas pueden ser inexactas, sesgadas, inseguras o repetitivas, segun advierte la propia model card.
- No se han publicado evaluaciones downstream; se desconoce su calidad real en tareas concretas.
- Los rankings arquitectonicos a esta escala y con longitud de entrenamiento de 8K necesitan confirmacion antes de extrapolarse a Kimi-K3 completo.
- La licencia no esta disponible, lo que impide determinar si el uso comercial esta permitido. Los datasets de origen conservan sus propias licencias y el repositorio no redistribuye su texto.
- El estado del optimizador no se publica, lo que limita la reanudacion exacta del entrenamiento.
- No hay cuantizaciones oficiales ni soporte en frameworks de inferencia de alto rendimiento; el uso requiere el codigo PyTorch incluido.
- El modelo tiene solo 20 descargas y 0 likes, por lo que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-attn-4mla-nope-v2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
