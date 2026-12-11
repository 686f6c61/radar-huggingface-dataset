# TriusAI/blacksmith-2-small

## Resumen

Blacksmith-2-small es un modelo de lenguaje denso de tipo decoder-only desarrollado por TriusAI, entrenado desde cero sobre un corpus web multilingue. Con 125,8 millones de parametros, se posiciona en la gama de modelos pequenos orientados a experimentacion y despliegue ligero, no a tareas que requieran conocimiento factual o razonamiento complejo. Emplea una arquitectura transformer estandar con 12 capas, dimension oculta de 768, SwiGLU y atencion con query grouping (GQA), con un contexto maximo de 4096 tokens.

El modelo ha pasado por un pipeline de entrenamiento por etapas que incluye preentrenamiento con un vocabulario de 65k tokens, trasplante de vocabulario a uno nuevo de 32.750 tokens (TriusLD-32k), annealing, mid-training conversacional y SFT con mascara de asistente. Los pesos se distribuyen en formato estandar Llama, lo que permite cargarlos con transformers, vLLM o convertirlos a GGUF para llama.cpp.

Su relevancia es fundamentalmente practica para quienes investigan modelos de escala reducida, tokenizadores multilingues o pipelines de conversion y cuantizacion. El propio autor advierte que el modelo no alcanza nivel de benchmark: MMLU ronda el 23 % (por debajo del azar del 25 %), BoolQ predice constantemente "no" y la recuperacion en contexto largo es nula. Es, por tanto, una base multilingue real con formato de chat, no un asistente fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama layout) |
| Parametros totales | 125.820.672 |
| Parametros activos | No aplica (denso; ruta MoE deshabilitada) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M (GGUF); bfloat16 en transformers |
| Idiomas soportados | 58 idiomas (calidad desigual) |
| Licencia | Apache-2.0 (pesos y codigo); tokenizador TriusLD-32k tambien Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp) |

Detalles adicionales de arquitectura: 12 capas, d=768, SwiGLU con dimension intermedia 2048, GQA con 12 cabezas de query y 4 de KV (head_dim 64), RMSNorm con epsilon 1e-6, RoPE half-split con theta 10000, embeddings no atados y sin sesgos. Tokenizador TriusLD-32k de 32.750 tokens en formato HF `tokenizers`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con disposicion de pesos compatible con Llama, lo que facilita su carga directa mediante `LlamaForCausalLM`. La conversion desde el checkpoint nativo (`release/blacksmith-v2-32k`, un dict de `torch.save`) se realizo mediante un mapa de renombrado y una `LlamaConfig`, y se verifico comparando logits en la ultima posicion y continuaciones greedy de 60 tokens entre el cargador nativo y `LlamaForCausalLM` sobre tres prompts, con una diferencia maxima de logit de 0.0000 y continuaciones identicas en 3 de 3 casos.

El entrenamiento siguio un pipeline por etapas documentado en `docs/TRAINING_RECORD.md`: preentrenamiento con vocabulario de 65k (370.000 pasos, 16.400 millones de tokens), trasplante de vocabulario al nuevo de 32k, annealing (3.000 pasos), mid-training conversacional (13.200 pasos), SFT con mascara de asistente (26.000 pasos) y escalones de contexto largo a 2048 y 4096 tokens (1.200 pasos cada uno). No se mencionan etapas de RLHF o DPO. Una innovacion destacable es la conversion a GGUF: el pre-tokenizador BPE byte-level del tokenizador (ByteLevel con regex GPT-2) no figura en la tabla de reconocimiento de llama.cpp, por lo que la conversion registra su hash de configuracion como pre-tokenizador `gpt-2`, logrando que la tokenizacion del GGUF coincida exactamente con la del tokenizador de HF.

## Capacidades

- Generacion de texto autoregresiva en 58 idiomas, con calidad notablemente superior en idiomas mayoritarios (ingles, chino) frente a los de cola.
- Formato de chat mediante tokens especiales: `<|bos|><|user|>{texto}<|end|><|assistant|>{respuesta}<|end|>`, con `<|system|>...<|end|>` opcional al inicio. No es una plantilla de chat registrada, sino tokens especiales planos.
- Respuestas con estructura de lista, aunque semanticamente pobres segun el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: 58 idiomas declarados, con calidad desigual.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia en transformers, vLLM y llama.cpp (via GGUF con plantilla de chat embebida).

## Casos de uso

- Investigacion sobre tokenizadores multilingues: el modelo incorpora el tokenizador TriusLD-32k con 32.750 tokens y pre-tokenizador BPE byte-level, util para estudiar el efecto del trasplante de vocabulario y la compatibilidad con llama.cpp.
- Pruebas de pipelines de conversion y cuantizacion: al distribuir pesos en safetensors y GGUF (f16, Q8_0, Q4_K_M) con verificacion de equivalencia de logits, sirve como caso de prueba reproducible para validar herramientas de conversion HF a GGUF.
- Prototipado de interfaces conversacionales: permite montar un chat basico con el formato de tokens especiales para validar front-ends o sistemas de gestion de turnos antes de migrar a un modelo mayor.
- Despliegue en entornos con recursos minimos: los GGUF de 78 a 241 MiB permiten ejecutar inferencia en CPU o GPU de gama baja, util para demos, entornos embebidos o pruebas de latencia.
- Evaluacion comparativa de modelos pequenos: sus resultados en lm-evaluation-harness (MMLU 22,6, HellaSwag 30,2, GSM8K 1,8) sirven como linea base documentada para investigacion sobre escalado y entrenamiento.
- Educacion y docencia: permite ilustrar de forma tangible las limitaciones de un modelo de 126M parametros (prediccion constante en BoolQ, fallo en recuperacion en contexto largo) en cursos de NLP.
- Generacion de texto libre en ingles o chino a corto contexto: con perplejidad de 4,057 y 6,048 respectivamente en ventanas de 1024 tokens, puede emplearse para tareas de continuacion de texto sin requisitos de exactitud.

## Benchmarks y rendimiento

Resultados en `lm-evaluation-harness` (pase rapido de 500 ejemplos, primeros N):

| Tarea | Metrica | Valor |
|---|---|---|
| arc_challenge | acc / acc_norm | 19,4 / 23,8 |
| hellaswag | acc / acc_norm | 30,2 / 29,8 |
| mmlu | acc | 22,6 |
| truthfulqa_mc2 | acc | 51,5 |
| winogrande | acc | 49,6 |
| gsm8k | exact (strict / flexible) | 1,8 / 2,0 |
| arc_easy | acc / acc_norm | 27,2 / 28,8 |
| piqa | acc / acc_norm | 56,6 / 52,4 |
| openbookqa | acc / acc_norm | 14,2 / 25,0 |
| boolq | acc | 37,0 |
| lambada_openai | acc / perplexity | 3,4 / 4919 |

Referencias de azar: 25 % en tareas de cuatro opciones, 50 % en piqa, winogrande y truthfulqa; la linea base mayoritaria de boolq es 62 %. El autor senala que BoolQ es un predictor constante de "no" (37,0 coincide con la tasa de la clase "no") y que MMLU queda por debajo del azar.

Modelado de lenguaje crudo, 58 idiomas, 16 ventanas de 1024 tokens por idioma (media ponderada por tokens; menor es mejor):

| Longitud de evaluacion | Media ponderada | Ingles | Chino (simplificado) |
|---|---|---|---|
| 1024 | 3,887 | 4,057 | 6,048 |
| 2048 | 3,921 | 4,076 | 6,059 |
| 4096 | 4,336 | 4,570 | 6,400 |

WikiText-2: 1,666 bits/byte con ventanas de 1024 y 1,919 con ventanas de 4096 (mismos pesos; la diferencia refleja la penalizacion por posiciones largas).

Calidad de cuantizacion GGUF: Q8_0 presenta perplejidad 58,73 frente a 58,72 de f16 sobre una muestra de 100 KB en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,25 GB de pesos mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 1 GB o mas.
- VRAM en GGUF: f16 241 MiB, Q8_0 129 MiB, Q4_K_M 78 MiB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en todas las gamas actuales.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), vLLM, llama.cpp (`llama-cli` con los GGUF incluidos), text-generation-inference (tag `text-generation-inference` en el repo) y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TriusAI/blacksmith-2-small | 125,8M | 4096 | Apache-2.0 | MMLU 22,6; sin recuperacion en contexto largo |
| Modelos de ~125M de la familia GPT-2 (referencia) | ~124M | 1024 | MIT | Sin datos comparativos en la informacion disponible |
| Modelos de ~135M tipo SmolLM (referencia) | ~135M | 2048 | Apache-2.0 | Sin datos comparativos en la informacion disponible |

No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa rigurosa. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sin conocimiento ni razonamiento a nivel de benchmark: MMLU (22,6) queda por debajo del azar (25 %).
- Sin recuperacion en contexto largo: prueba de aguja 0 de 9 en ventanas de 1024 a 4096 tokens.
- Mala calibracion en eleccion forzada: respuestas constantes (BoolQ predice siempre "no"; 37,0 coincide con la tasa de esa clase).
- Respuestas de chat con forma de lista pero semanticamente pobres; el cierre con `<|end|>` es poco fiable en prompts abiertos.
- Calidad multilingue desigual: los idiomas de cola son mucho peores que los mayoritarios.
- Sin ajuste de seguridad (no safety tuning): no debe usarse en produccion orientada a usuarios sin capas adicionales de moderacion.
- Perplejidad elevada para su tamano: 1,666 bits/byte en WikiText-2, aproximadamente el doble de la entropia de un modelo sano de esta escala.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor desaconseja explicitamente su uso mas alla de experimentacion dada la falta de capacidades.
- El tokenizador requiere un registro especifico en llama.cpp para que la tokenizacion GGUF coincida con la de HF; sin ese paso, la tokenizacion puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/TriusAI/blacksmith-2-small
- Documentacion de entrenamiento: `docs/TRAINING_RECORD.md` (incluido en el repositorio)
- Script de conversion: `code/convert_to_hf_llama.py` (incluido en el repositorio)
- Script de verificacion: `code/verify_hf_llama.py` (incluido en el repositorio)
- Ejemplo de transformers: `code/example_transformers.py` (incluido en el repositorio)
- Pesos GGUF: carpeta `gguf/` del repositorio (f16, Q8_0, Q4_K_M)
- Licencia y avisos del tokenizador: `LICENSE` y `NOTICE` (incluidos en el repositorio)
