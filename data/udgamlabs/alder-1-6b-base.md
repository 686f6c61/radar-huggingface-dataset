# udgamlabs/alder-1.6b-base

## Resumen

Alder-1.6B-Base es un modelo de lenguaje de tipo base (preentrenado, sin ajuste conversacional) desarrollado por Udgam Labs, un laboratorio fundado por Jitesh K Prasad. Se trata de un transformer denso de 1.590.731.520 parámetros entrenado desde cero sobre 25.400 millones de tokens, con una longitud de contexto de 2.048 tokens en esta etapa base. El modelo se distribuye con licencia Apache-2.0 y pesos en safetensors, y su exportación es compatible de forma nativa con la clase `Qwen3ForCausalLM` de Transformers, sin necesidad de `trust_remote_code`.

La relevancia de este modelo reside en su carácter de entrenamiento abierto y reproducible: el autor publica los 41 checkpoints (33 de preentrenamiento y 8 de postentrenamiento), el código de entrenamiento, el harness de evaluación y un registro de gasto. Esto lo convierte en un caso de estudio útil para investigadores interesados en el coste real y las curvas de entrenamiento de un modelo de escala ~1.6B. El modelo base alcanza 0,6720 bits por byte en un panel retenido de cinco materias.

No obstante, conviene subrayar que se trata de un modelo base: no está ajustado para seguir instrucciones ni para conversar, y sus resultados en benchmarks de conocimiento (MMLU 24,34%) son bajos en comparación con modelos ajustados del mismo tamaño. Su utilidad principal es como punto de partida para fine-tuning o como objeto de estudio, no como asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (export nativo `Qwen3ForCausalLM`) |
| Parametros totales | 1.590.731.520 (1,59B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens en etapa base (extendida a 32.768 en postentrenamiento) |
| Tipos de cuantizacion | safetensors bf16 en el repo base; la suite GGUF del ecosistema incluye F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M; MLX 8-bit y 4-bit |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16); GGUF y MLX disponibles en repos del ecosistema |

## Arquitectura y entrenamiento

El modelo es un transformer denso con 24 capas, `hidden_size=2304`, 18 cabezas de consulta y 6 de clave/valor (GQA con ratio 3:1), `head_dim=128`, FFN SwiGLU de dimensión 6144, RMSNorm con QK-Norm y embeddings no atados. En la etapa base usa RoPE con base 10.000 y contexto de 2.048 tokens; el postentrenamiento del modelo final extiende el contexto a 32.768 con base RoPE de 2.000.000. El tokenizador es `gpt2-ctl16`, un BPE de GPT-2 ampliado con 16 tokens de control reservados y vocabulario de 50.273 entradas, entrenado con BOS alineado (`<|endoftext|>`, ID 50256, en posición 0).

El entrenamiento se realizó desde cero sobre 25.400 millones de tokens, alcanzando el checkpoint `step_012100`. El autor publica el informe técnico con la arquitectura completa, ablaciones y fallos, además de un registro de gasto (703 dólares de entrenamiento, 980 dólares en total). La exportación a `Qwen3ForCausalLM` es una conversión matemática sin pérdida (diferencia máxima de logits inferior a 1e-3 en fp32 y mismo argmax). No se detalla en la información disponible la composición exacta del dataset ni si hubo fases de RLHF o DPO en esta variante base.

## Capacidades

- Generación de texto autoregresiva en inglés, propia de un modelo base preentrenado.
- Continuación de texto y prompting de tipo few-shot mediante BOS alineado.
- Razonamiento básico y conocimiento factual limitado (MMLU 24,34% en 5-shot).
- Capacidad incipiente de razonamiento matemático (GSM8K 3,3% sin herramientas en el modelo final).
- No incluye ajuste para seguir instrucciones ni formato conversacional en esta variante base.
- No dispone de tool calling, function calling ni capacidades de agente de forma nativa.
- No soporta visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación sobre entrenamiento desde cero: el modelo sirve como referencia reproducible para estudiar curvas de pérdida, asignación de cómputo y decisiones de arquitectura a escala ~1.6B, gracias a la publicación de los 41 checkpoints y el código.
- Punto de partida para fine-tuning supervisado: al ser un base model con licencia Apache-2.0, puede ajustarse para tareas específicas de clasificación, extracción o generación en dominios concretos.
- Evaluación de técnicas de extensión de contexto: la diferencia entre la etapa base (2.048 tokens) y el postentrenamiento (32.768) permite estudiar el impacto del cambio de base RoPE.
- Docencia y formación: su tamaño reducido y su export nativo a `Qwen3ForCausalLM` facilitan explicar el pipeline completo de preentrenamiento, tokenización y evaluación en cursos de IA.
- Experimentos de cuantización: la suite GGUF (F16 a Q3_K_M) y las variantes MLX 8-bit y 4-bit permiten comparar degradación de calidad frente a tamaño en hardware de consumo.
- Pruebas de inferencia en navegador o en Apple Silicon: el runner WebAssembly y las variantes MLX (85,8 tok/s en 8-bit con 1,6 GB) habilitan demos locales sin GPU dedicada.
- Base para modelos conversacionales: el modelo final `alder-1.6b` del mismo autor demuestra el uso del base como sustrato para postentrenamiento conversacional.

## Benchmarks y rendimiento

Resultados del modelo base (`step_012100`, 25.4B tokens) medidos con `add_bos_token=True` sobre 32.169 ítems de opción múltiple:

| Benchmark | Metrica | Alder-1.6B-Base | Alder-1.6B (final) |
|---|---|---:|---:|
| ARC-Easy (0-shot, n=2.376) | acc / acc_norm | 65,15% / 58,16% | 65,15% / 60,40% |
| ARC-Challenge (0-shot, n=1.172) | acc / acc_norm | 30,97% / 33,28% | 32,08% / 35,58% |
| HellaSwag (0-shot, n=10.042) | acc / acc_norm | 39,61% / 51,46% | 39,66% / 51,53% |
| WinoGrande (0-shot xl, n=1.267) | acc | 56,75% | 56,99% |
| BoolQ (0-shot, n=3.270) | acc | 62,63% | 59,02% |
| MMLU (5-shot, n=14.042) | acc | 24,34% | 26,38% |
| Panel retenido de 5 materias | bits per byte | 0,6720 bpb | no disponible |

Comparativa con modelos abiertos de 1,1B a 1,9B (cifras de pares tomadas de publicaciones de sus autores):

| Modelo | Parametros | Tokens preentrenamiento | ARC-E | HellaSwag | WinoGrande | MMLU | GSM8K |
|---|---:|---:|---:|---:|---:|---:|---:|
| Alder-1.6B | 1,59B | 25,4B | 65,2% | 51,5% | 57,0% | 26,4% | 3,3% |
| nanochat d32 | 1,9B | ~38B | ~68-73% | no disponible | no disponible | ~40-43% | ~13-20% |
| Pythia-1.4B | 1,4B | 300B | 54-57% | 52,0% | 57,4% | ~31,5% | no disponible |
| OLMo-1B | 1,2B | 2,0T | 57-60% | 56-62% | 56-63% | ~32,2% | no disponible |
| TinyLlama-1.1B | 1,1B | 3,0T | 55,3% | 59,2% | 59,1% | ~32,8% | no disponible |
| SmolLM2-1.7B-Instruct | 1,7B | 11,0T | ~60+ | 66,1% | 59,4% | ~48,8% | 48,2% |
| Qwen2.5-1.5B-Instruct | 1,5B | 18,0T | ~75+ | ~75,0% | 65,0% | 60,9% | ~50,8% |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3,2 GB de pesos más memoria de activaciones y caché KV, en torno a 4-6 GB en total según longitud de secuencia.
- Cuantización Q8_0: alrededor de 1,7 GB; Q4_K_M: alrededor de 1 GB; MLX 4-bit: 854 MB.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060/4060, RTX 4090) para bf16; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 y superiores; también en Apple Silicon vía MLX (85,8 tok/s en 8-bit, 1,79 GB de RAM pico).
- Opciones de despliegue: Transformers (bf16), llama.cpp y Ollama (suite GGUF con Modelfile), MLX en Apple Silicon, TGI (compatible con `Qwen3ForCausalLM`), y runner WebAssembly en navegador.
- Latencia y throughput: no se proporcionan cifras de latencia más allá de los 85,8 tok/s en MLX 8-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Alder-1.6B-Base | 1,59B | 2.048 (base) / 32.768 (final) | 24,34% | Apache-2.0 | HF, GGUF, MLX, checkpoints |
| Pythia-1.4B | 1,4B | 2.048 | ~31,5% | Apache-2.0 | HF |
| OLMo-1B | 1,2B | 2.048 | ~32,2% | Apache-2.0 | HF |
| TinyLlama-1.1B | 1,1B | 2.048 | ~32,8% | Apache-2.0 | HF, GGUF |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | 60,9% | Apache-2.0 | HF, GGUF, múltiples runtimes |

Alder-1.6B-Base se sitúa por debajo de sus pares en MMLU y en benchmarks de conocimiento, aunque con un coste de entrenamiento mucho menor (25,4B tokens frente a 300B-18T de los comparados). La comparación debe interpretarse con cautela: los pares más capaces están ajustados para instrucciones y entrenados con órdenes de magnitud más de cómputo.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones de forma fiable; requiere prompting few-shot y ajuste posterior para tareas concretas.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto, dado su bajo rendimiento en MMLU y su limitado volumen de entrenamiento.
- Contexto base de solo 2.048 tokens; la ventana de 32.768 corresponde al modelo final postentrenado, no a esta variante.
- Soporte únicamente en inglés según la model card; no se garantiza calidad en otros idiomas.
- Sesgos conocidos: no se documentan análisis específicos de sesgo en la información disponible; al entrenarse sobre datos web, es probable que herede sesgos de esa fuente.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre idoneidad para producción.
- El tokenizador requiere anteponer BOS (`<|endoftext|>`) al prompt del modelo base para un comportamiento correcto.
- No dispone de tool calling, agentes ni multimodalidad; no debe evaluarse con expectativas de asistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/alder-1.6b-base
- Modelo final conversacional: https://huggingface.co/udgamlabs/alder-1.6b
- Suite GGUF: https://huggingface.co/udgamlabs/alder-1.6b-GGUF
- MLX 8-bit: https://huggingface.co/udgamlabs/alder-1.6b-mlx-8bit
- MLX 4-bit: https://huggingface.co/udgamlabs/alder-1.6b-mlx-4bit
- Checkpoints: https://huggingface.co/udgamlabs/alder-1.6b-checkpoints
- Repositorio de código: https://github.com/udgamlabs/alder
- Página del modelo y demo en navegador: https://udgamlabs.com/models/alder
- Informe técnico: https://udgamlabs.com/research/alder
- Blog en lenguaje llano: https://udgamlabs.com/blog/alder
- Registro de entrenamiento en vivo: https://udgamlabs.com/live/alder
- Web del autor: https://udgamlabs.com
- Perfil del fundador: https://jiteshkprasad.com
