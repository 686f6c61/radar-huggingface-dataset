# okkkk3/halo-frugal-ministral3-8b-grpo-v2

## Resumen

Halo-Frugal · Ministral 3 8B GRPO v2 es un ajuste fino del modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` (familia Mistral 3, 8B parametros) desarrollado por el usuario okkkk3 en el marco de la competicion White Circle Halo (`ft-mistral`). El modelo esta especializado en responder preguntas sobre documentacion tecnica (HTTPX, Click, pytest y Caddy) mediante el uso de las herramientas `search_docs` y `open_page` contra un indice local de documentacion, citando la pagina fuente o declinando responder cuando falta evidencia.

La relevancia del modelo radica en su entrenamiento con GRPO (Group Relative Policy Optimization) sobre un SFT previo con LoRA, lo que produce una mejora sustancial en la abstencion correcta (del 0,00% al 95,83%) y en la precision de citas (del 13,56% al 42,82%) respecto al modelo base. Requiere un entorno de herramientas especifico para funcionar; no es un modelo generalista autonomo.

El modelo se distribuye en formato safetensors con licencia Apache-2.0, pero el corpus documental indexado tiene terminos propios que deben revisarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3, derivado de Ministral-3-8B-Instruct-2512-BF16) |
| Parametros totales | 8B (segun el nombre del modelo base; alcance no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos BF16 en safetensors) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 (modelo); los documentos indexados tienen terminos separados |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16` (commit `fb3313d27dd71163eb24636a1845883489b542f2`) y se entrena en dos fases. Primero se aplica un ajuste fino supervisado (SFT) con adaptadores LoRA sobre 2.009 trazas de documentacion y 100 ejemplos sin herramientas de `HuggingFaceH4/ultrachat_200k` (fichero `train/ministral3_sft_v1.jsonl`), fusionando el checkpoint 130. Despues se ejecuta GRPO online sobre 2.138 prompts de `train/train_scaled_v5.jsonl`, seleccionando el checkpoint 50 sobre 91 preguntas de validacion.

El entrenamiento se realizo con Halo 1.3.0 (semilla 42), SFT en Modal y GRPO en Hugging Face Jobs, con verificacion de trayectorias por White Circle (8 respuestas marcadas del base y 2 del entrenado en las 91 preguntas de validacion). Los adaptadores son solo de lenguaje (no se entrena vision). El dataset de evaluacion es `okkkk3/halo-frugal-open-docs` (snapshot `21630b28a8480b4e64c64f0cc2cd7273b8bb21b9`).

## Capacidades

- Generacion de texto en ingles orientada a preguntas sobre documentacion tecnica (HTTPX, Click, pytest, Caddy).
- Uso de herramientas: invoca `search_docs` y `open_page` contra un indice local de documentacion.
- Abstencion correcta: declina responder cuando la evidencia no esta en la documentacion indexada.
- Citas de pagina fuente con precision medida.
- Razonamiento multi-hop dentro del corpus documental.
- Resolucion de problemas (troubleshooting) sobre la documentacion indexada.
- No soporta vision, audio ni otros dominios fuera del entorno de herramientas para el que fue entrenado.

## Casos de uso

- Asistente de documentacion interna: el modelo consulta un indice local con `search_docs` y `open_page` para responder preguntas tecnicas sobre librerias como HTTPX o pytest, citando la pagina exacta y declinando cuando no hay evidencia. Adecuado por su 95,83% de abstencion correcta.
- Soporte tecnico de nivel 1 sobre manuales: integrado en un pipeline que exponga las herramientas de busqueda, reduce las respuestas inventadas al declinar en lugar de alucinar.
- Generacion de respuestas con trazabilidad: su 42,82% de precision de citas permite construir respuestas auditables con enlaces a la seccion fuente.
- Troubleshooting guiado: para diagnosticar errores documentados (12,90% en la metrica de troubleshooting), util como primer nivel antes de escalar a un ingeniero.
- Evaluacion comparativa de tecnicas de RL: sirve como referencia reproducible (codigo `reproduce_public_eval.py` y `reproduce_training.py`) para estudiar el efecto de GRPO sobre SFT con LoRA.
- Filtrado de consultas fuera de dominio: por su alta tasa de abstencion correcta, puede usarse como clasificador previo que descarte preguntas no cubiertas por el corpus antes de enviarlas a un modelo generalista.
- Investigacion en competiciones de agentes: base para experimentos en el marco White Circle Halo sobre tool-use y verificacion de trayectorias.

## Benchmarks y rendimiento

Resultados sobre el holdout abierto de 113 preguntas (HTTPX, Click, pytest, Caddy), media de 3 semillas, una H100 por ejecucion:

| Metrica | Base | GRPO v2 |
|---|---:|---:|
| Selection-3 | 0,24% | 46,70% |
| Media de las cinco metricas | 3,50% | 39,17% |
| Exact parameter | 0,00% | 11,43% |
| Multi-hop | 0,72% | 32,85% |
| Abstencion correcta | 0,00% | 95,83% |
| Precision de citas | 13,56% | 42,82% |
| Troubleshooting | 3,23% | 12,90% |
| Tokens generados | 25.780,7 | 22.185,7 |
| Llamadas a herramientas | 363,0 | 310,0 |
| Llamadas malformadas | 0,0 | 0,0 |
| Limites de turno alcanzados | 36,7 | 5,0 |
| Segundos transcurridos | 654,0 | 460,0 |

Rerun publico con semilla 0 en Modal H100:

| Metrica | Base guardado | Base rerun | GRPO guardado | GRPO rerun |
|---|---:|---:|---:|---:|
| Selection-3 | 0,00% | 0,00% | 47,11% | 45,66% |
| Media de las cinco metricas | 3,15% | 3,52% | 39,38% | 38,55% |

El multi-hop del modelo entrenado paso de 34,06% a 29,71% en el rerun; la causa de la variacion no esta resuelta. En comparacion SFT vs GRPO (semilla 0, cuatro rondas de herramientas), Selection-3 subio de 43,26% a 46,38%. En el split reservado previo de 80 preguntas (evidencia secundaria), Selection-3 paso de 4,17% a 60,91%. En GSM8K sin herramientas la precision cayo del 84% al 79% (y del 92% al 85% en un seguimiento congelado).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repo (17,9 GB) y el formato BF16 de un modelo de 8B, la inferencia en BF16 requiere aproximadamente 16-18 GB de VRAM, y en cuantizacion 4 bits alrededor de 5-6 GB (estimacion orientativa, no publicada).
- GPU recomendadas: el autor documenta evaluacion en una H100 y entrenamiento en dos H200.
- GPU de consumo: compatible con RTX 4090 (24 GB) en BF16 o con cuantizacion en tarjetas de 8-12 GB, siempre que se implemente el entorno de herramientas.
- Opciones de despliegue: no disponibles en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles; el autor reporta 460 segundos para 113 preguntas con el modelo entrenado frente a 654 segundos del base en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-Frugal Ministral 3 8B GRPO v2 | 8B | no disponible | Selection-3 46,70% | Apache-2.0 | Hugging Face (34 descargas) |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | no disponible | Selection-3 0,24% | Apache-2.0 | Hugging Face |
| Halo-Frugal Ministral 3 8B SFT (checkpoint 130) | 8B | no disponible | Selection-3 43,26% | Apache-2.0 | no disponible como repo independiente |

No hay datos de benchmarks comparativos con otros modelos de la misma categoria fuera de la familia Ministral 3.

## Limitaciones y advertencias

- Requiere el entorno de herramientas (`search_docs`, `open_page`) y el indice local; sin el no funciona como modelo autonomo.
- Las respuestas exactas de parametros siguen siendo poco fiables (11,43% en exact parameter).
- Las comillas pueden disparar falsos rechazos: en un test sintetico rechazo 21 de 24 prompts con comillas frente a 0 de 24 sin comillas, pese a abrir la pagina objetivo.
- Emite marcadores de herramienta en respuestas de chat ordinarias: 7 de 20 en un seguimiento congelado.
- Degradacion en tareas generales: GSM8K cayo del 84% al 79% (y del 92% al 85% en el seguimiento).
- Solo ingles; no se reporta soporte multilingue.
- Variacion no resuelta entre ejecuciones (multi-hop de 34,06% a 29,71% en el rerun).
- Licencia Apache-2.0 para el modelo, pero los documentos indexados tienen terminos propios que deben revisarse antes de uso comercial.
- El modelo base es Ministral 3 8B, cuya arquitectura y contexto no se detallan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/okkkk3/halo-frugal-ministral3-8b-grpo-v2
- Dataset: https://huggingface.co/datasets/okkkk3/halo-frugal-open-docs
- Inventario de licencias del dataset: https://huggingface.co/datasets/okkkk3/halo-frugal-open-docs#source-license--attribution-inventory
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Pesos entrenados (commit citado): https://huggingface.co/okkkk3/halo-frugal-ministral3-8b-grpo-v2/tree/6208871bfb5e12a2a6f58bd029e75e7786bada67
