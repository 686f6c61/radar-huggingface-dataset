# tahamajs/qwen-2.5-0.5b-reap-moe-wikitext2

## Resumen

`qwen-2.5-0.5b-reap-moe-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` publicado por el autor tahamajs (Hoosha AI) dentro del proyecto NeuralOps "Qwen Attention Zoo". El modelo no es un entrenamiento desde cero: se ha aplicado una "cirugía" de atención sobre el modelo base, sustituyendo 18 de las 24 capas de atención del decoder de Qwen2.5-0.5B por un módulo propio denominado `REAPMoEAttention` (REAP-MoE: Robust Expert Allocation and Pruning Mixture of Experts Attention), manteniendo 6 capas de atención cuadrática original como anclas en los índices 3, 7, 11, 15, 19 y 23 (patrón híbrido 3:1).

Tras la sustitución, el modelo se somete a una destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), recuperando la perplejidad de 139,79 (baseline zero-shot post-cirugía) hasta 24,89 en validación, con 447 pasos de optimización en unos 180 segundos. El resultado es un modelo de 0,5 mil millones de parámetros con atención híbrida subcuadrática, licencia MIT y pesos en safetensors de 193,45 MB.

Su relevancia es fundamentalmente de investigación: sirve como banco de pruebas reproducible para evaluar si módulos de atención subcuadrática con enrutamiento tipo MoE pueden sustituir atención cuadrática en modelos pequeños sin degradar gravemente la perplejidad, y para estudiar técnicas de destilación capa a capa. No está pensado como modelo de producción generalista, sino como artefacto de experimentación en arquitecturas de atención y eficiencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal de Qwen2.5 con atención híbrida 3:1: 18/24 capas con `REAPMoEAttention` y 6/24 capas de atención cuadrática original (índices 3, 7, 11, 15, 19, 23) |
| Parametros totales | Aproximadamente 0,5 mil millones (heredados de Qwen2.5-0.5B); no se detalla el recuento exacto tras la cirugía |
| Parametros activos | No disponible (no se especifica el número de expertos activos por token) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento de destilación usó `seq_len=512` |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors de 193,45 MB, presumiblemente FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, solo pesos de atención) más `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder causal con 24 capas, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas KV (`head_dim=64`), es decir, GQA con ratio 7:1. Sobre esa base se aplica un adaptador (`QwenAttentionAdapter`) que transpanta el módulo `reap_moe` en 18 capas siguiendo el patrón `hybrid_3_1`, con expansión automática de cabezas KV cuando es necesario y un contrato de proyección de salida única (`Single-o_proj`). El módulo `REAPMoEAttention` declara soporte causal, bidireccional y cross-attention, pero no soporte nativo de GQA ni de RoPE (`supports_rope: N/A`), y se marca como operador de atención personalizado.

El entrenamiento consiste en una destilación de conocimiento en dos etapas sobre WikiText-2: la etapa 1 (alineamiento con backbone congelado) ejecuta 135 pasos en 54,1 segundos con `lm_head` desactivado y pérdida MSE + coseno capa a capa con peso 0,25; la etapa 2 (destilación de representaciones multicapa) ejecuta 312 pasos en 125,8 segundos con peso 0,50. El total son 447 pasos en 180,2 segundos con `seq_len=512`, `grad_accum=4` y `topk=64`, alcanzando un pico de VRAM de 16.196 MB en FP16 con autocast y parámetros maestros en FP32. La perplejidad causal pasa de 139,79 antes de la destilación a 24,89 al final, una delta de -114,90.

## Capacidades

- Generación de texto causal autorregresiva en inglés, heredada del modelo base Qwen2.5-0.5B.
- Atención híbrida con módulos subcuadráticos en la mayoría de capas, orientada a explorar eficiencia computacional.
- Soporte declarado del módulo de atención para modos causal, bidireccional y cross-attention (a nivel de operador, no necesariamente expuesto en el pipeline de generación).
- Capacidad conversacional básica heredada del modelo base (tag `conversational`).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, visión ni audio en la información disponible.
- Capacidades multilingües: solo inglés declarado; no se garantiza el comportamiento en otros idiomas.

## Casos de uso

- Investigación en atención subcuadrática: el modelo permite comparar directamente la perplejidad de un transformer con atención híbrida 3:1 frente al Qwen2.5-0.5B original sobre WikiText-2, usando la métrica publicada (24,89) como referencia reproducible.
- Estudio de destilación de conocimiento capa a capa: los detalles de las dos etapas (alineamiento con backbone congelado y destilación multicapa con pesos 0,25 y 0,50) sirven como receta reproducible para recuperar modelos tras cirugía arquitectónica.
- Benchmarking de módulos de atención en el registro NeuralOps: el checkpoint actúa como caso de prueba para validar nuevos operadores `reap_moe` y patrones híbridos antes de escalar a modelos mayores.
- Experimentos de eficiencia en GPU de consumo: con 0,5 mil millones de parámetros y pesos de 193,45 MB, cabe en tarjetas de gama media y permite iterar rápidamente sobre configuraciones de atención.
- Educación y divulgación técnica: ilustra de forma tangible qué es una cirugía de atención, cómo se aplica un adaptador GQA y cómo se mide la recuperación con perplejidad.
- Prototipado de generación de texto en inglés de bajo coste: para tareas simples de continuación de texto donde no se requiera calidad de producción, el modelo puede ejecutarse en CPU o GPU modesta.
- Reproducción de telemetría de entrenamiento: los archivos `training_metrics.json` y la tabla de telemetría permiten auditar pasos, tiempos y VRAM pico en un entorno controlado.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| qwen-2.5-0.5b-reap-moe-wikitext2 | Salesforce/wikitext (wikitext-2-raw-v1, validation) | Perplejidad | 24,89 | No |
| qwen-2.5-0.5b-reap-moe-wikitext2 (Stage 0, pre-KD) | wikitext-2-raw-v1 | Perplejidad | 139,79 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los valores de perplejidad son declarados por el autor y no están verificados por un tercero.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene unos 0,5 mil millones de parámetros; en FP16 requiere aproximadamente 1 GB de pesos más overhead de activaciones y KV cache. El pico de VRAM documentado durante el entrenamiento de destilación fue de 16.196 MB, pero corresponde al proceso de entrenamiento con `grad_accum=4` y parámetros maestros en FP32, no a inferencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en FP16; el entrenamiento documentado se ejecutó con un pico de 16 GB, lo que apunta a una GPU de gama alta (A100, H100 o similar) o a una configuración con optimizaciones de memoria.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se use el modelo base Qwen2.5-0.5B más los pesos de atención del repositorio.
- Opciones de despliegue: el repositorio usa la librería `neuralops` y el cargador `load_surgeried_model`; también se documenta una carga manual con `transformers` + `safetensors` aplicando `apply_qwen_attention_surgery`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El tiempo de entrenamiento de 180,2 segundos para 447 pasos con `seq_len=512` da una idea de la velocidad de optimización, pero no de la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-reap-moe-wikitext2 | ~0,5B | No disponible | 24,89 (validation, no verificado) | MIT | Hugging Face, librería `neuralops` |
| Qwen/Qwen2.5-0.5B (base) | ~0,5B | 32.768 tokens (según documentación pública de Qwen2.5, no incluida en la información proporcionada) | No disponible en esta ficha | Apache 2.0 (según Qwen, no incluido en la información proporcionada) | Hugging Face |
| Otros modelos de 0,5B con atención subcuadrática | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base es la más informativa: el checkpoint `reap_moe` sustituye 18 de 24 capas de atención y reporta una perplejidad de 24,89 tras destilación, pero no se proporciona la perplejidad del Qwen2.5-0.5B original en el mismo split para medir la brecha real. No se identifican en la información disponible otros modelos comparables de atención híbrida subcuadrática en el rango de 0,5B.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; el rendimiento en otros idiomas no está caracterizado.
- La perplejidad declarada (24,89) no está verificada (`verified: false`) y procede únicamente del autor; conviene reproducirla antes de usarla como referencia.
- El módulo `REAPMoEAttention` no soporta GQA nativo ni RoPE (`supports_rope: N/A`), lo que puede afectar a la extrapolación de contexto y a la calidad en secuencias largas; no se documenta la longitud de contexto efectiva.
- Los pesos publicados son solo de atención (`attention_weights.safetensors`); es obligatorio cargar el modelo base `Qwen/Qwen2.5-0.5B` y aplicar la cirugía con `apply_qwen_attention_surgery` antes de cargar el estado, por lo que el repositorio no es autocontenido.
- La librería `neuralops` y el script `scripts.benchmarks.qwen_zoo_train_mix` son dependencias externas; su disponibilidad, versionado y mantenimiento no están garantizados.
- El modelo no documenta soporte de tool calling, agentes ni modo thinking; no debe asumirse comportamiento de asistente avanzado.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de sesgo, toxicidad ni tasas de alucinación; al ser un modelo de 0,5B destilado sobre un corpus enciclopédico pequeño (WikiText-2), la cobertura factual es limitada.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (no incluida en la información proporcionada) que debe respetarse al redistribuir o desplegar el modelo combinado.
- El tamaño del repositorio (0,2 GB) y el número de descargas (93) y likes (0) indican que es un artefacto de investigación con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-reap-moe-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de resultados NeuralOps: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
