# Shahin43/qwen3-4b-pi-warehouse-rl-lora-merged-v2

## Resumen

`Shahin43/qwen3-4b-pi-warehouse-rl-lora-merged-v2` es un ajuste fino del modelo base `Qwen/Qwen3-4B` (4.022.468.096 parametros en bf16) desarrollado por el usuario Shahin43 para la competicion WhiteCircle Halo (pista `ft-hf`). El modelo se ha post-entrenado como un agente de datos interno especializado en analisis de causa raiz sobre almacenes de datos SQLite multi-esquema y en la redaccion de SQL desde cero, operando dentro del arnes de codificacion Pi de cuatro herramientas (`read`, `write`, `edit`, `bash`) con playbooks de divulgacion progresiva en `.pi/skills/`.

La relevancia del modelo radica en su pipeline de entrenamiento en dos capas: una primera fase de SFT con LoRA (`r=32`) sobre 1.142 trazas verificadas generadas por cuatro modelos profesor de frontera dentro del mismo arnes, y una segunda fase de GRPO online de 100 pasos con 1.600 episodios en vivo, usando espacios de trabajo aislados por UID y verificacion dual de base de datos con deteccion de manipulacion por SHA-256. El resultado es un modelo de 4B parametros que cabe en una unica GPU de 24 GB y que mejora de forma medible sobre el SFT en las cuatro particiones de evaluacion.

El modelo conserva la plantilla de chat exacta de Qwen3 y esta pensado para despliegue con vLLM usando parsers de tool calling y razonamiento de Qwen3. Su licencia Apache 2.0 facilita el uso comercial, aunque su especializacion estrecha en dominios de almacen de datos limita su utilidad fuera de ese nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B), ajuste fino con LoRA fusionado en bf16 |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (`max_model_len=32768` en la configuracion de evaluacion) |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en bf16); compatible con cuantizacion estandar al derivar de Qwen3-4B |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 8,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer decoder-only denso de 4,02B parametros, y se post-entrena en dos capas. La capa 1 (Data Factory y trazas de profesor verificado) combina esquemas de almacen internos con PII redactada, ejemplos SQL, patrones de flujo de agente y quejas de usuario con 27 informes publicos de incidentes de ingenieria de datos recogidos via Firecrawl, sintetizando 4.860 espacios de trabajo SQLite deterministas en 4 formas de esquema y 10 clases de bug. Cuatro modelos profesor de frontera (`qwen/qwen4-35b-a3b` y `qwen/qwen3.8-flash` en OpenRouter; `DeepSeek-V4.1-Flash` y `zai-org/GLM-5.4` en Baseten) ejecutaron el arnes Pi de cuatro herramientas; un grader dual-DB congelado descarto 500 ejecuciones fallidas o ruidosas y retuvo 1.142 trazas verificadas (incluidas 71 de recuperacion de errores, un 6,2%) para el SFT de LoRA con `r=32` (39 minutos en 1x H200).

La capa 2 aplica GRPO online durante 100 pasos y 1.600 episodios en vivo con Halo 1.3.0, en espacios de trabajo aislados por UID del kernel (`/var/tmp/pi_wh_episodes`) con deteccion de manipulacion de fixtures por SHA-256 y verificacion oculta dual-DB (`seed + 999983`). Cinco politicas de integridad personalizadas de WhiteCircle (`view: full`), en particular `warehouse_integrity_v2`, guiaron el entrenamiento con 1.600 de 1.600 episodios puntuados sin errores de API y 0 de 100 grupos degenerados. El checkpoint final del paso 100 se fusiono de vuelta a pesos bf16 preservando la plantilla de chat exacta de Qwen3. La innovacion principal es el uso del propio arnes de herramientas como entorno de entrenamiento y evaluacion, con verificacion determinista de exito en lugar de juicio subjetivo.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (etiquetas think), temperatura recomendada 0,6 y top_p 0,95.
- Escritura y depuracion de SQL sobre SQLite multi-esquema, incluida la redaccion de SQL desde cero para esquemas nuevos.
- Analisis de causa raiz (RCA) sobre almacenes de datos: diagnostico de incidentes a partir de sintomas y datos.
- Uso de herramientas de codificacion: `read`, `write`, `edit` y `bash` dentro del arnes Pi, con presupuesto de hasta 24 llamadas a herramientas.
- Soporte de tool calling / function calling compatible con el parser `hermes` de vLLM y el parser de razonamiento `qwen3`.
- Razonamiento multi-paso y recuperacion de errores (las trazas de entrenamiento incluyen un 6,2% de recuperacion).
- Capacidades multilingues: no declaradas explicitamente; hereda lo que aporte el modelo base Qwen3-4B.
- Capacidad especial: playbooks de divulgacion progresiva en `.pi/skills/` como mecanismo de contexto.

## Casos de uso

- Diagnostico de incidentes en almacenes de datos: el modelo recibe sintomas (quejas de usuario, anomalias en tablas) y ejecuta consultas SQLite mediante las herramientas `read`/`bash` para localizar la causa raiz, aprovechando su entrenamiento especifico en 10 clases de bug.
- Redaccion de SQL desde cero para esquemas nuevos: dado un esquema de 4 a 8 tablas, genera consultas correctas y verificables, con un 38,7% de exito en esquemas complejos no vistos (frente al 5,6% del base).
- Integracion en pipelines de CI/CD como agente de validacion: puede ejecutar `bash` para lanzar tests, `read` para inspeccionar logs y `edit` para proponer parches sobre migraciones o scripts SQL.
- Automatizacion de tareas de ingenieria de datos en el arnes Pi: al estar entrenado dentro de `@earendil-works/pi-coding-agent` v1.6.0, se integra directamente en flujos de agente existentes con 12 llamadas a herramientas y 0 errores medidos en L4.
- Asistente de soporte tecnico especializado: conversaciones multi-turno sobre problemas de almacen con contexto de hasta 32.768 tokens, suficiente para incluir esquemas completos y trazas de error.
- Evaluacion y formacion interna: sirve como referencia de agente de datos de bajo coste (cabe en 24 GB) para comparar contra modelos de frontera en tareas de RCA, con metricas deterministas ya publicadas.
- Prototipado rapido en entornos con recursos limitados: su tamano permite desplegarlo en una unica GPU consumer o en instancias cloud pequenas (g6.xlarge) para validar ideas antes de escalar.

## Benchmarks y rendimiento

Resultados de la model card con `code_sha256: 87816166bfea0523`, bf16, thinking ON, temperatura 0,6, top_p 0,95, max_tokens 4096, max_model_len 32768 y presupuesto de 24 llamadas a herramientas. La metrica es exito verificado determinista.

| Particion | Episodios | Qwen3-4B base | Stage 1 SFT | RL (este modelo) | RL vs SFT | GLM-5.4 (ref) |
|---|---:|---:|---:|---:|---:|---:|
| Validacion, esquemas familiares (`val`) | 300 | 4,0% | 68,0% | 74,0% | +6,0 pts | 76,7% (99,0% ans) |
| Transferencia, farmacia (`dev_transfer`, 3 semillas) | 180 | 2,2% | 63,9% | 70,6% | +6,7 pts | no disponible |
| Ciego A, territorio conocido (`final_a`, 3 semillas) | 450 | 3,3% | 60,2% | 65,8% | +5,6 pts (IC +0,7 a +10,4) | 71,3% (90,7% ans) |
| Ciego B, 8 tablas no visto (`final_b`, 3 semillas) | 450 | 5,6% | 36,7% | 38,7% | +2,0 pts (IC −2,2 a +6,2) | 76,7% (93,3% ans) |
| Combinado 4 particiones | 1.380 | 4,1% | 54,7% | 59,4% | +4,6 pts | no disponible |

Verificacion en vivo: `@earendil-works/pi-coding-agent` v1.6.0 sobre 1x NVIDIA L4, 28,5 tok/s de decodificacion medida, 1,00/1,00, 12 llamadas a herramientas, 0 errores.

## Requisitos de hardware

- VRAM estimada: bf16 requiere aproximadamente 8 GB de pesos mas overhead de contexto KV; la model card indica que cabe en una unica GPU de 24 GB.
- GPU recomendadas: NVIDIA L4 (verificado), AWS EC2 `g6.xlarge`, Amazon SageMaker `ml.g6.xlarge`, H200 (usada en entrenamiento); cualquier GPU con 24 GB o mas.
- GPU consumer: si, cabe en tarjetas de 24 GB como RTX 4090; en 16 GB requeriria cuantizacion (no documentada en la model card).
- Despliegue: vLLM con `--dtype bfloat16 --max-model-len 32768 --enable-auto-tool-choice --tool-call-parser hermes --reasoning-parser qwen3 --enable-prefix-caching`; compatible con HF Endpoints y TGI (`text-generation-inference` en tags).
- Latencia y throughput: 28,5 tok/s de decodificacion medidos en 1x L4 durante la verificacion en vivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito verificado (combinado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-4B Pi-Warehouse RL) | 4,02B | 32.768 | 59,4% | Apache 2.0 | Hugging Face |
| Qwen3-4B base | 4,02B | 32.768 (heredado) | 4,1% | Apache 2.0 | Hugging Face |
| Stage 1 SFT (mismo autor) | 4,02B | 32.768 | 54,7% | Apache 2.0 | no publicada como modelo independiente |
| GLM-5.4 (referencia de frontera) | no disponible | no disponible | no disponible en combinado (71,3–76,7% por particion) | no disponible | Baseten |

## Limitaciones y advertencias

- En el test ciego B (esquema `subscription_billing` de 8 tablas no visto) la precision cae al 38,7% frente al 76,7% de GLM-5.4, y la mejora de +2,0 pts sobre SFT queda dentro del ruido (IC −2,2 a +6,2).
- La clase de bug retenida `#8 cross_table_reconciliation` se mantiene en un 0–5,6% de exito.
- En una auditoria offline de 45 episodios con WhiteCircle (180/180 puntuados), el SFT tuvo menos flags del juez LLM que el modelo RL (51,1% frente a 66,7%, impulsado por el test ciego B), aunque el RL gano en exito verificado determinista en las 4 particiones y 5 de 6 semillas ciegas.
- Riesgo de alucinacion en esquemas y consultas SQL fuera de la distribucion de entrenamiento (4 formas de esquema, 10 clases de bug).
- Especializacion estrecha: su rendimiento fuera de tareas de almacen de datos y del arnes Pi no esta documentado.
- Idiomas soportados no declarados; el comportamiento multilingue depende del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El modelo depende de la plantilla de chat exacta de Qwen3 y de los parsers de vLLM (`hermes`, `qwen3`) para el tool calling; otros servidores pueden requerir configuracion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Shahin43/qwen3-4b-pi-warehouse-rl-lora-merged-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Shahin43/pi-warehouse-rca-data-v2
- Halo (framework de entrenamiento): https://github.com/whitecircle/halo
- Arnes Pi coding agent: `@earendil-works/pi-coding-agent` (npm, v1.6.0)
