# prasanna513/ministral-3-14b-tender-gym-grpo

## Resumen

`prasanna513/ministral-3-14b-tender-gym-grpo` es un ajuste fino (post-entrenamiento) del modelo `mistralai/Ministral-3-14B-Reasoning-2512` de Mistral AI, publicado por el usuario `prasanna513` como entrada para la competicion White Circle Halo (pista `ft-mistral`). El modelo esta especializado en la investigacion de fraude en contratacion publica (ofertas de cobertura y compras fraccionadas) mediante el uso de herramientas de solo lectura sobre SQLite (`run_sql`) y busqueda de texto completo (`search_text`) en entornos multi-turno del denominado Verran Tender Gym.

El entrenamiento combina dos fases: un ajuste supervisado (SFT) con LoRA sobre 301 investigaciones multi-turno correctamente resueltas, seguido de un refuerzo por politica (GRPO) en entorno online con 1.152 episodios multi-turno y funcion de perdida DAPO. El resultado es un modelo conversacional con capacidad de razonamiento y vision (pipeline `image-text-to-text`), que mejora de forma sustancial las metricas de deteccion de fraude respecto al modelo base.

Es relevante porque demuestra un caso practico de post-entrenamiento con RL sobre agentes que interactuan con herramientas y bases de datos, con mejoras de 7x a 10x en F2 segun la model card, y porque el modelo base es abierto (licencia Apache 2.0) y de tamano medio (14B), lo que facilita su despliegue en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, segun tag `mistral3`); no se detalla si es denso o MoE |
| Parametros totales | 14B (indicado en el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en safetensors; la model card menciona BF16 para el modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-14B-Reasoning-2512` (14B, BF16) y se post-entrena en dos etapas. La primera es un ajuste supervisado con LoRA (`r=64`, `alpha=128`) de 5 epocas (180 pasos) sobre 301 investigaciones multi-turno calificadas como correctas del dataset `narangankit86/verran-tender-gym-data`, con la perdida aplicada solo sobre el lenguaje. La segunda etapa es un GRPO en entorno online (Halo 1.3.1) de 24 pasos y 1.152 episodios multi-turno, con SGLang 0.5.22 para la generacion, paridad de sincronizacion de pesos de 0.000 nats y perdida DAPO bajo una matriz de costes asimetrica denominada `evidence-3.4`.

El modelo opera como un agente conversacional que ejecuta llamadas a herramientas de solo lectura (`run_sql` sobre SQLite y `search_text` de texto completo) dentro de un entorno de simulacion de licitaciones. La evaluacion se realiza con un juez externo (`Qwen/Qwen3.8-27B-FP8`) sobre 12 mundos de test disjuntos y 3 semillas. No se detalla en la informacion disponible la composicion completa del dataset de entrenamiento ni si hubo tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional multi-turno.
- Uso de herramientas: llamadas a `run_sql` (consultas SQLite de solo lectura) y `search_text` (busqueda de texto completo).
- Razonamiento multi-paso y comportamiento de agente dentro de un entorno de simulacion.
- Capacidad de vision: el pipeline declarado es `image-text-to-text`, aunque no se detallan tareas de vision concretas.
- Deteccion e investigacion de fraude en contratacion publica: ofertas de cobertura y compras fraccionadas.
- Capacidades multilingues: no disponibles (no se declaran idiomas en la ficha).

## Casos de uso

- Auditoria de contratacion publica: el modelo puede investigar expedientes mediante consultas SQL y busquedas de texto para detectar patrones de ofertas de cobertura entre licitadores, usando su entrenamiento especifico en el dominio.
- Deteccion de compras fraccionadas: analiza historicos de adjudicaciones para identificar divisiones artificiales de contratos por debajo de umbrales legales, con una recall reportada del 88,5% en la model card.
- Asistente de cumplimiento para organismos publicos: gestiona conversaciones multi-turno con un auditor, ejecutando consultas de solo lectura sobre la base de datos de licitaciones y justificando cada hallazgo.
- Investigacion asistida en entornos de datos estructurados: sirve como agente general para explorar bases SQLite y ficheros de texto con herramientas acotadas y trazabilidad de evidencias.
- Evaluacion de modelos de agentes: util como referencia para comparar estrategias de post-entrenamiento (SFT + GRPO) en tareas de investigacion con herramientas.
- Prototipado de pipelines de revision de gasto publico: integrable en flujos de revision previa a la adjudicacion para priorizar expedientes sospechosos.
- Analisis de documentos con componente visual: al declarar pipeline `image-text-to-text`, puede emplearse en tareas que combinen texto e imagenes, aunque no se documentan casos concretos.

## Benchmarks y rendimiento

Resultados de la model card en el conjunto de test retenido (12 mundos disjuntos, juez `Qwen/Qwen3.8-27B-FP8`):

| Metrica | Base Ministral-3-14B-Reasoning-2512 | Stage 1 SFT (seed 1) | Stage 2 Env GRPO (media 3 semillas) |
|---|---:|---:|---:|
| F2 (mezcla natural 21,7%) | 0,0907 | 0,5530 | 0,6573 (7,25x) |
| F2 @ 5% fraude | 0,0426 | — | 0,3817 (8,96x) |
| F2 @ 1% fraude | 0,0113 | — | 0,1201 (10,63x) |
| F1 | 0,0783 | 0,4570 | 0,5527 |
| Precision (mezcla 21,7%) | 0,0637 | 0,3530 | 0,4370 |
| Recall | 10,1% | 64,4% | 75,3% |
| Tasa de falsas alarmas | 40,9% | 32,7% | 26,9% |
| Nota media (-3 a +1) | -0,6063 | -0,1090 | +0,0153 |
| Recall de ofertas de cobertura | 3,5% (5/144) | 54,2% (26/48) | 62,8% (86/137) |
| Recall de compras fraccionadas | 17,4% (23/132) | 76,2% (32/42) | 88,5% (115/130) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un modelo de 14B en BF16 requiere aproximadamente 28 GB de VRAM solo para pesos, mas memoria para el contexto y el estado de la cache KV; en cuantizacion de 8 bits, alrededor de 14-16 GB; en 4 bits, alrededor de 8-10 GB. Estas cifras son estimaciones genericas y no estan confirmadas por la model card.
- GPU recomendadas: no especificadas. Por tamano, un modelo de 14B en BF16 encaja en A100 40/80 GB, H100 y L40S; en consumer, una RTX 4090 (24 GB) solo admitiria cuantizaciones de 8 bits o inferiores.
- Cabe en consumer GPU: previsiblemente si, con cuantizacion de 4-8 bits en GPUs de 16-24 GB, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: la model card menciona `transformers` y SGLang 0.5.22 para la fase de RL; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `prasanna513/ministral-3-14b-tender-gym-grpo` | 14B | no disponible | F2 0,6573 (mezcla 21,7%) | Apache 2.0 | Hugging Face (22 descargas, 0 likes) |
| `mistralai/Ministral-3-14B-Reasoning-2512` (base) | 14B | no disponible | F2 0,0907 (mezcla 21,7%) | Apache 2.0 (segun el modelo ajustado) | Hugging Face |
| `Qwen/Qwen3.8-27B-FP8` | 27B | no disponible | Usado como juez en la evaluacion; no hay resultados comparativos en la misma tarea | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos especializados en la misma tarea de fraude en contratacion publica para una comparativa directa.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a investigacion de fraude en contratacion publica dentro de un entorno concreto (Verran Tender Gym); su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: como modelo conversacional con razonamiento, puede generar justificaciones o hallazgos no respaldados por las consultas ejecutadas; la model card no reporta tasas de alucinacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no declarados; no se garantiza cobertura multilingue.
- Contexto: no se especifica la longitud de contexto, lo que limita planificar despliegues con conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento (`narangankit86/verran-tender-gym-data`), cuya licencia no se detalla.
- Caveat de evaluacion: las metricas provienen de un juez externo (`Qwen/Qwen3.8-27B-FP8`) y de mundos de test simulados; la transferencia a datos reales de contratacion no esta validada.
- Repositorio con muy baja adopcion (22 descargas, 0 likes) y sin revision comunitaria; el tamano del repo (55,8 GB) sugiere pesos en precision completa o multiples artefactos, lo que exige espacio de almacenamiento considerable.
- El alcance del recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prasanna513/ministral-3-14b-tender-gym-grpo
- Writeup de la competicion: https://huggingface.co/spaces/prasanna513/verran-tender-gym-mistral-writeup
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Reasoning-2512
- Dataset de entrenamiento: https://huggingface.co/datasets/narangankit86/verran-tender-gym-data
