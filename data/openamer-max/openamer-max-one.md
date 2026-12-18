# openamer-max/openamer-max-one

## Resumen
OpenAmer-Max-One es un repositorio experimental de checkpoints fusionados (adapter merge) construidos sobre Qwen/Qwen3-0.6B, un modelo transformer denso de 596.049.920 parametros en float16. Lo publica el autor openamer-max como archivo de respaldo de tres iteraciones tempranas de merge (`v1`, `v3`, `v4`) del proyecto OpenAmer-Max, no como modelos recomendados para produccion.

El modelo resuelve, en la practica, la necesidad de preservar trazabilidad de experimentos de fusion de adaptadores: cada subcarpeta incluye un `OPENAMER_MERGE.json` con la procedencia exacta del adaptador fusionado y el tiempo de merge. Su relevancia actual es limitada: el propio autor advierte que un modelo de 0,6B no puede sustituir a un modelo de 35B para tareas de agentes, y que el modelo de produccion del proyecto es un `qwen4-35b-a3b` servido localmente con Ollama.

La licencia es Apache-2.0, heredada de Qwen/Qwen3-0.6B, y los idiomas declarados son aleman e ingles. No se publican resultados de benchmarks ni metricas de rendimiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en float16; safetensors) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-0.6B, un transformer causal denso de 596 millones de parametros en float16. Sobre esa base se fusionaron adaptadores LoRA/adapters en tres iteraciones registradas: `v1/` (adaptador `out_maxone2/adapter`, creado el 2026-11-17 a las 19:48, merge de 5,4 s), `v3/` (adaptador `out_maxone3/adapter`, 20:55, merge de 22,9 s) y `v4/` (adaptador `out_maxone4/adapter`, 21:05, merge de 9,9 s).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Cada subcarpeta contiene un checkpoint completo con `config.json`, `model.safetensors`, `tokenizer.json`, `chat_template.jinja`, `generation_config.json` y `OPENAMER_MERGE.json`.

## Capacidades
- Generacion de texto autoregresiva propia de un modelo causal de 0,6B.
- Soporte de plantilla de chat mediante `chat_template.jinja`.
- Capacidades multilingues limitadas a aleman e ingles segun los metadatos declarados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan modos especiales (thinking mode, vision, audio) en la informacion disponible.
- El autor indica explicitamente que estos checkpoints no estan pensados como modelos recomendados.

## Casos de uso
- Respaldo y trazabilidad de experimentos de merge: el repositorio sirve para conservar checkpoints que existian solo en un disco, con metadatos de procedencia en `OPENAMER_MERGE.json`, lo que permite reproducir o auditar cada iteracion.
- Pruebas de carga y despliegue en pipelines de transformers: al ser checkpoints safetensors completos con `config.json` y tokenizer, se pueden usar para validar scripts de carga con `subfolder` en entornos de desarrollo.
- Experimentacion educativa con fusion de adaptadores: util para estudiar como cambia un modelo de 0,6B tras fusionar adaptadores en distintas iteraciones (`v1`, `v3`, `v4`).
- Generacion de texto ligera en ingles o aleman para prototipos de bajo coste, siempre que no se requiera calidad de produccion.
- Base para comparativas internas de merge: permite medir diferencias cualitativas entre iteraciones de merge sobre la misma base Qwen3-0.6B.
- Integracion en entornos de investigacion con recursos muy limitados, donde un modelo de 0,6B en float16 (aproximadamente 1,2 GB de pesos) cabe en GPU consumer.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama numeros de benchmark para estos checkpoints y remite a `openamer-max/openamer-max-ultra-e2` para la evaluacion de la ejecucion E2 posterior.

## Requisitos de hardware
- VRAM estimada para inferencia en float16: aproximadamente 1,2 GB solo para pesos, mas memoria para el contexto y el runtime (estimacion basada en 596.049.920 parametros a 2 bytes por parametro).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (carga documentada con `AutoModelForCausalLM` y `subfolder`); no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenAmer-Max-One (v4) | 596.049.920 | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B | 596.049.920 | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| openamer-max/openamer-max-ultra-e2 | no disponible | no disponible | evaluacion E2 referenciada por el autor | no disponible | Hugging Face |

La comparativa principal es contra Qwen/Qwen3-0.6B, su modelo base, del que hereda arquitectura, tamano y licencia. La diferencia es la fusion de adaptadores en tres iteraciones experimentales. No se dispone de datos para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias
- El autor advierte que un modelo de 0,6B no puede sustituir de forma significativa a un modelo de 35B para trabajo de agentes.
- Los checkpoints son iteraciones tempranas de merge y no se recomiendan como modelos de produccion.
- No hay benchmarks publicados, por lo que no se puede acreditar calidad de generacion, razonamiento ni codigo.
- Riesgo de alucinacion propio de un modelo de 0,6B sin evaluacion publicada; no se documentan mitigaciones.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: solo se declaran aleman e ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor desaconseja su uso como modelo de produccion.
- El repositorio ocupa 3,6 GB por contener tres checkpoints completos, lo que puede complicar su descarga en entornos con ancho de banda limitado.
- El modelo de produccion del proyecto es un `qwen4-35b-a3b` servido con Ollama, no este repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/openamer-max/openamer-max-one
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Evaluacion E2 referenciada: https://huggingface.co/openamer-max/openamer-max-ultra-e2
