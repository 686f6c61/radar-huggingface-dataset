# vaultpls/LFM3-1.7B-Looped-Distilled

## Resumen

LFM3-1.7B-Looped-Distilled es un checkpoint base de 1.972.198.656 parametros derivado de LiquidAI/LFM3-1.7B-Base, publicado por el usuario vaultpls. Aplica un bucle de profundidad estatico sobre las capas 8-11 (ejecutadas dos veces, con las copias ocupando las posiciones 12-15 y las normas post-atencion y post-FFW escaladas por 0.5), lo que da como resultado un grafo plano de 28 capas. Sobre ese bucle se entreno un puente de reentrada de rango 64 (0,26M de parametros, no distribuido) que despues se destilo en el bloque bucleado mediante LoRA de rango 64 en las capas 12-15, con solo 10,7M de parametros entrenables (0,525% del modelo).

La relevancia del artefacto es de ingenieria: el resultado es un modelo LFM3 estandar de 28 capas que corre en llama.cpp sin parches, sin modulo puente en tiempo de ejecucion y sin sampler personalizado, conservando el comportamiento de completado crudo del modelo base. La destilacion se hizo exclusivamente sobre ventanas de wikitext-train (250 ventanas de 1024 tokens, 500 pasos), sin datos de instrucciones ni de GSM8K para el estudiante.

Es un checkpoint base, no ajustado por instrucciones: no hay RLHF ni DPO. La model card es inusualmente honesta sobre la potencia estadistica de sus evaluaciones, y senala que la unica ganancia solida es ARC-Challenge (+6,4 pp, McNemar p = 1.0e-5), mientras que ARC-Easy queda plano y GSM8K vuelve al nivel del base sin significacion con n=80.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM3 (liquid) con bucle de profundidad estatico: 24 capas base, capas 8-11 ejecutadas dos veces (28 capas efectivas), alpha=0.5 |
| Parametros totales | 1.972.198.656 (1,97B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (valor usado en el ejemplo de `llama-server` de la model card) |
| Tipos de cuantizacion | Q8_0 publicada (2,0 GB); GGUF F16 usado como paso intermedio de exportacion; otras cuantizaciones no disponibles |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (identificador `lfm1.0`, `license: other`) |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de LFM3-1.7B-Base, de 24 capas. El bucle se construye duplicando las capas 8-11 en las posiciones 12-15 y multiplicando por 0.5 los ocho pesos `post_attention_norm` / `post_ffw_norm` correspondientes a las capas 8-15, un bucle amortiguado de dos pasadas con alpha=0.5. Sobre esa estructura se entreno un profesor: un puente de reentrada de rango 64 con inicializacion a cero que lee la salida de la capa 7 y escribe en la capa 12 con compuerta tanh, 0,26M de parametros, 500 pasos sobre una mezcla alterna de wikitext-train y GSM8K-chat con AdamW, lr 1e-3 con warmup y coseno, batch de 2 x 1024 tokens.

La destilacion traslada ese profesor al bloque bucleado con LoRA de rango 64 (alpha=128, dropout 0) aplicado a `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj`, `out_proj`, `w1`, `w2` y `w3` de las capas 12-15. La funcion de perdida combina entropia cruzada con un MSE normalizado (peso 1.0) contra los estados ocultos finales del profesor, sobre 250 ventanas de 1024 tokens de wikitext-train, 500 pasos, lr 3e-4 con schedule coseno, batch 2 x 1024, bf16 y gradient checkpointing en una unica RTX 4070 de 12 GB. Las matrices `B` de LoRA del resto de capas son exactamente cero, de modo que las capas 0-11 y 16-27 no llevan cambio entrenado. Los pesos se fusionan y se exportan a GGUF F16 y luego a Q8_0 con llama.cpp; el GGUF declara `lfm3.block_count = 28` y 335 tensores, con el bloque copiado repetido una vez y sin tensor de puente en tiempo de ejecucion.

## Capacidades

- Generacion de texto autoregresiva y completado crudo de prompts, con el comportamiento de `/v1/completions` preservado respecto al modelo base.
- Razonamiento basico de opcion multiple y resolucion de problemas aritmeticos de varios pasos, con mejoria medida en ARC-Challenge y paridad en GSM8K frente al base.
- Respuesta a prompts en formato de chat: la plantilla de chat funciona, aunque el modelo no ha recibido RLHF ni DPO.
- Cobertura multilingue en 16 idiomas: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl.
- Sin soporte entrenado de tool calling ni de function calling.
- Sin soporte entrenado de agentes ni de razonamiento multi-paso con herramientas.
- Sin modo thinking explicito, vision ni audio.
- Bucle de profundidad fijo en dos pasadas con alpha=0.5; no hay conteo de bucle adaptativo.

## Casos de uso

- Evaluacion de tecnicas de bucle de profundidad: sirve como referencia reproducible para comparar un bucle estatico con y sin destilacion del puente, ya que el autor publica el modelo intermedio LFM3-1.7B-Looped y las cifras pareadas por item.
- Prototipado de inferencia en llama.cpp sin parches: al ser un grafo LFM3 estandar de 28 capas, se puede desplegar con `llama-server` y `--jinja` directamente, sin sampler personalizado ni codigo de puente, lo que simplifica la integracion en pipelines existentes.
- Completado de texto a gran escala sobre corpus ingles: con perplejidad de 13,72 en wikitext-test (Q8_0, chunks de 1024 tokens) y 17,5k tok/s de prefill en una RTX 4070, es adecuado para tareas de continuacion de texto y puntuacion de secuencias en ese dominio.
- Generacion aumentada por recuperacion en ingles: la ventana de 131.072 tokens permite inyectar documentacion extensa como contexto en tareas de respuesta extractiva, siempre que se acepte que no hay ajuste por instrucciones.
- Experimentacion academica con destilacion de profesores pequenos: los scripts de entrenamiento estan en `scripts/` y el autor documenta hiperparametros completos (rango de LoRA, alpha, pasos, learning rate, composicion del corpus), lo que facilita replicar el montaje en una unica GPU de 12 GB.
- Evaluacion comparativa de modelos base de ~2B en tareas de razonamiento: util como punto de control en tablas de ARC-Easy, ARC-Challenge y GSM8K con protocolo 5-shot greedy, dado que el autor publica los emparejamientos y los valores p.
- Analisis de sesgos y cobertura linguistica en modelos multilingues de pequeno tamano: los 16 idiomas declarados permiten sondear el comportamiento del base en lenguas de recursos medios sin el coste de un modelo mayor.

## Benchmarks y rendimiento

Resultados publicados en la model card: 5-shot, greedy, mismo harness y tokenizer, comparaciones pareadas por item. ARC con n=1000; GSM8K con n=80.

| Modelo | ARC-Easy | ARC-Challenge | GSM8K | wiki PPL (Q8_0) |
|---|---:|---:|---:|---:|
| LFM3-1.7B-Base | 60,8 | 30,0 | 67,5 | 18,42 |
| Bucle estatico [8-11]x2, alpha=0.5 | 69,2 | 34,1 | 61,3 | 17,92 |
| **Este modelo (destilacion solo wiki)** | **69,8** | **40,5** | **67,5** | **13,72** |

Comparaciones pareadas frente al bucle estatico:

| Tarea | Victorias / derrotas | p (McNemar exacto) | Lectura |
|---|---:|---:|---|
| ARC-Challenge | 136 / 72 | 1,0e-5 | Ganancia solida (+6,4 pp) |
| ARC-Easy | 93 / 87 | 0,71 | Empate |
| GSM8K | 9 / 4 | 0,27 | Sin potencia estadistica (n=80) |

La perplejidad se midio con `llama-perplexity` sobre `wikitext-test.txt`, chunks de 1024 tokens, en Q8_0. El autor advierte que la mejora de perplejidad es en parte in-domain, porque el corpus de destilacion es wikitext-train. Una variante 50/50 wikitext/GSM8K alcanzo GSM8K 75,0 pero degradaba los completados crudos, motivo por el que no es el fichero publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB para el fichero Q8_0 publicado; el checkpoint bf16 en safetensors ocupa alrededor de 4 GB de pesos.
- GPU recomendadas: RTX 4070 (12 GB) es la referencia medida por el autor; cualquier GPU con 4 GB o mas de VRAM libre puede ejecutar la cuantizacion Q8_0. Para bf16 completo conviene disponer de 8 GB o mas.
- Cabe en GPU de consumo: si, en la RTX 4070 y en tarjetas de gama media con al menos 4-6 GB de VRAM para Q8_0.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `--jinja`), Ollama a partir del GGUF, y Transformers con `trust_remote_code=True` y `torch_dtype="bfloat16"`.
- Latencia y throughput medidos: en RTX 4070 con Q8_0, aproximadamente 180 tok/s de decodificacion y 17,5k tok/s de prefill, con `-ngl 99` y contexto configurado a 131.072.
- El GGUF no requiere una build parcheada de llama.cpp: es un grafo LFM3 estandar de 28 bloques.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ARC-Challenge | GSM8K | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| LFM3-1.7B-Looped-Distilled | 1,97B | 131.072 | 40,5 | 67,5 | LFM Open License v1.0 | safetensors + GGUF Q8_0 |
| LFM3-1.7B-Base | 1,97B (24 capas) | no disponible en la informacion proporcionada | 30,0 | 67,5 | LFM Open License v1.0 | checkpoint base de LiquidAI |
| LFM3-1.7B-Looped | 1,97B (28 capas, con puente) | no disponible en la informacion proporcionada | 34,1 (bucle estatico) | 61,3 (bucle estatico) | no disponible en la informacion proporcionada | requiere sampler y modulo puente |

La comparacion con modelos de otros fabricantes en el rango de ~2B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no se entreno uso de herramientas ni agencia multi-paso larga. Responde a prompts de chat, pero sin garantias de seguir instrucciones complejas.
- El bucle es fijo en dos pasadas con alpha=0.5; no existe conteo de bucle adaptativo ni mecanismo para variar la profundidad en inferencia.
- La unica ganancia estadisticamente solida es ARC-Challenge. GSM8K con n=80 carece de potencia y la comparacion pareada (9/4, p=0,27) no permite concluir mejora.
- La mejora de perplejidad en wikitext (13,72 frente a 18,42 del base) es parcialmente in-domain, porque el corpus de destilacion son ventanas de wikitext-train.
- Hereda la cobertura linguistica y los sesgos del modelo base LFM3-1.7B-Base, incluidos los sesgos presentes en wikitext-train.
- Riesgo de alucinacion propio de un modelo base de 1,97B sin alineamiento: no hay RLHF ni DPO que lo mitiguen.
- La licencia es LFM Open License v1.0, no una licencia permisiva tipo Apache o MIT; es necesario revisar sus terminos antes de uso comercial. El repositorio incluye `LICENSE` y `NOTICE` con el aviso de modificacion.
- Requiere `trust_remote_code=True` en Transformers por el codigo personalizado de LFM3 (`modeling_lfm3.py`).
- Los scripts de entrenamiento en `scripts/` contienen rutas locales del autor y necesitan ajustes para una ejecucion desde cero.
- El puente profesor no se distribuye; su efecto solo existe en los pesos fusionados de las capas 12-15, por lo que no es posible reproducir la separacion profesor/estudiante sin reentrenar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vaultpls/LFM3-1.7B-Looped-Distilled
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Modelo intermedio con puente: https://huggingface.co/vaultpls/LFM3-1.7B-Looped
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
- Paper de referencia 1: arxiv:2605.23872 (recogido en los tags del repositorio)
- Paper de referencia 2: arxiv:2608.11233 (recogido en los tags del repositorio)
