# Shahin43/gemma4-26b-a4b-pi-warehouse-rl-v3

## Resumen

Gemma-4-26B-A4B Pi-Warehouse Data Agent (v3) es un ajuste fino de dominio derivado de `google/gemma-4-26B-A4B-it`, un modelo de arquitectura Mixture of Experts (MoE) con 25.805.936.206 parametros totales y aproximadamente 4B parametros activos por token. Lo desarrolla el usuario Shahin43 dentro del denominado Pi coding harness, un entorno de agentes de codigo, y esta especializado en analisis de causa raiz (RCA) sobre almacenes de datos SQL y en la generacion de consultas para esquemas de almacen.

El problema que aborda es concreto: dotar a un agente de un comportamiento fiable en tareas multi-turno de inspeccion de bases de datos, llamadas a herramientas y redaccion de SQL, manteniendo limpia la sintaxis de tool calling a lo largo de muchas iteraciones. Para ello se aplica un post-entrenamiento en dos fases: primero un SFT con LoRA sobre atencion y luego un GRPO filtrado por verificador, con enmascaramiento de las salidas de herramienta en los gradientes de politica.

Es relevante ahora porque demuestra un patron reproducible de post-entrenamiento de agentes sobre un modelo MoE abierto de tamano medio (26B totales, 4B activos), con licencia Apache 2.0 y pesos en safetensors, pensado para desplegarse en una sola GPU de 80 GB o superior mediante vLLM. El modelo es de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) heredada de Gemma 4 |
| Parametros totales | 25.805.936.206 |
| Parametros activos | ~4B (denominacion A4B del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio recomendada (`--max-model-len 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor recomienda servir en `bfloat16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repositorio: 51,6 GB) |

## Arquitectura y entrenamiento

La base es Gemma 4 en variante MoE: 26B parametros totales con unos 4B activos por token, lo que reduce el coste computacional de inferencia frente a un denso de tamano equivalente. Sobre esa base se aplica un post-entrenamiento en dos etapas ejecutado con Halo 1.3.1 sobre una instancia Modal `1x B200`.

La etapa 1 consiste en un SFT con LoRA restringido a las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), rango 32, durante 2 epocas (130 pasos) y 3,70M tokens de asistente sin enmascarar, sobre 1.286 trayectorias multi-profesor cribadas por verificador en cinco dominios de almacen, incluyendo dos esquemas de ocho tablas (`logistics_fleet` y `cloud_metering`). La fusion se hace en streaming a BF16. La etapa 2 aplica GRPO multi-turno filtrado con WhiteCircle: 2.417 rollouts en vivo en dos rondas, enmascaramiento de las salidas de herramienta delimitadas por las etiquetas de respuesta de herramienta para que no contribuyan a los gradientes de politica, y GRPO con ventaja positiva filtrada (`A = max(0, A)`, `kl_beta=0.02`, 129 pasos, 272 grupos contrastivos verificados y 2.169 rollouts). El objetivo declarado de esa segunda fase es mantener limpia la sintaxis de tool calling a lo largo de conversaciones multi-turno.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activable (`chat_template_kwargs={"enable_thinking": true}`), con etiquetas think gestionadas por el parser nativo de Gemma 4 en vLLM.
- Generacion y correccion de SQL sobre esquemas de almacen, incluyendo esquemas complejos de ocho tablas.
- Tool calling y function calling nativos, con `--enable-auto-tool-choice` y parser `gemma4` en vLLM.
- Comportamiento de agente multi-paso: ejecucion de ciclos de llamada a herramienta, lectura de resultados y nueva consulta, con una media de 11,3 a 12,1 llamadas por episodio en evaluacion.
- Analisis de causa raiz (RCA) sobre datos de almacen, orientado a diagnosticar discrepancias o incidentes a partir de consultas.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Diagnostico de causa raiz en almacenes de datos: el modelo recorre esquemas, lanza consultas de comprobacion y encadena hipotesis hasta identificar la causa de una discrepancia; es adecuado por su entrenamiento especifico en RCA y su tolerancia a ciclos largos de tool calling (mas de 11 llamadas de media).
- Generacion de SQL para pipelines de analitica: dado un esquema y una pregunta de negocio, produce consultas verificables; el filtrado por verificador dual-DB durante el entrenamiento reduce la tasa de consultas invalidas (query pass del 92,9% al 96,2% en los splits evaluados).
- Agente de codigo integrado en CLI: se usa dentro de Pi CLI (`pi --provider custom-vllm --model ... --thinking high`) para tareas de inspeccion y manipulacion de datos desde terminal.
- Automatizacion de soporte a analistas: responde preguntas sobre esquemas desconocidos con transferencia razonable (73,3% +/- 1,4% en `dev_transfer`), lo que permite desplegarlo sobre dominios no vistos durante el entrenamiento.
- Validacion y auditoria de consultas: puede revisar SQL existente contra el esquema y senalar errores, apoyandose en el modo de razonamiento y en la ejecucion de consultas de comprobacion.
- Integracion en pipelines de CI/CD de datos: como paso de verificacion de migraciones o cambios de esquema, ejecutando consultas de contraste antes de promover cambios.
- Entrenamiento de agentes especializados: sirve como referencia reproducible de post-entrenamiento GRPO con enmascaramiento de tool outputs para equipos que quieran replicar el pipeline sobre otros dominios.

## Benchmarks y rendimiento

Evaluacion con grader dual-DB congelado, 1.380 episodios por etapa:

| Split | Episodios | Base Gemma-4-26B-A4B | Stage 1 SFT | Stage 2 RL (este modelo) | Query pass | Llamadas medias |
|---|---:|---:|---:|---:|---:|---:|
| `val` (esquemas familiares) | 300 | 45,0% | 72,3% | 76,3% | 96,0% | 11,3 |
| `dev_transfer` (dominio no visto, 3 semillas) | 180 | 38,3% +/- 2,4% | 71,7% +/- 1,4% | 73,3% +/- 1,4% | 95,6% | 11,5 |
| `final_a` (territorio conocido a ciegas, 3 semillas) | 450 | 43,6% +/- 1,7% | 73,3% +/- 0,9% | 74,9% +/- 2,1% | 96,2% | 11,6 |
| `final_b` (8 tablas complejo a ciegas, 3 semillas) | 450 | 57,1% +/- 1,1% | 72,9% +/- 1,1% | 74,4% +/- 0,6% | 92,9% | 12,1 |

No se han publicado en la informacion disponible resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada: con pesos en BF16 el repositorio ocupa 51,6 GB, por lo que se necesita una GPU de 80 GB o mas para servir con margen de cache KV y contexto de 32.768 tokens.
- GPU recomendadas por el autor: H100, H200 o B200; el entrenamiento se realizo en una B200.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en BF16; requeriria cuantizacion, no documentada en la model card.
- Despliegue recomendado: vLLM con `--dtype bfloat16`, `--max-model-len 32768`, `--gpu-memory-utilization 0.90`, `--moe-backend triton`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4`, `--reasoning-parser gemma4` y `--enable-prefix-caching`.
- Parametros de muestreo recomendados: `temperature=0.6`, `top_p=0.95`, `max_tokens=4096`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Pi-Warehouse RL v3) | 25,8B totales / ~4B activos | 32.768 en servicio | 73,3%-76,3% segun split; query pass 92,9%-96,2% | Apache 2.0 | Hugging Face, safetensors |
| `google/gemma-4-26B-A4B-it` (base) | 25,8B totales / ~4B activos | No disponible | 38,3%-57,1% en la misma evaluacion | Licencia Gemma (no verificada en esta ficha) | Hugging Face |
| `Qwen3-4B` (Parte 1 del mismo estudio) | 4B densos | No disponible | No disponible en esta informacion | No disponible | Hugging Face |

La comparativa con modelos de la misma categoria fuera del linaje del estudio no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a SQL de almacen y RCA; el rendimiento en tareas generales puede degradarse respecto al modelo base.
- Solo ingles: la model card declara unicamente `en`, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinacion en consultas y en diagnosticos: aunque el entrenamiento filtra por verificador, la query pass no es del 100% (92,9% en el split mas complejo).
- Dependencia de herramientas: el modelo asume un harness con ejecucion real de consultas; sin ese entorno, sus respuestas pierden la senal de verificacion.
- Sin datos publicados de benchmarks genericos ni de cuantizacion; no se puede garantizar comportamiento equivalente fuera de BF16.
- Modelo con cero descargas y cero likes en el momento de la ficha: no hay validacion independiente de la comunidad.
- Licencia Apache 2.0 declarada, pero los pesos derivan de Gemma 4; conviene verificar la compatibilidad de la licencia del modelo base para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shahin43/gemma4-26b-a4b-pi-warehouse-rl-v3
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Caso de estudio Parte 2 (writeup y benchmarks): https://huggingface.co/spaces/Shahin43/pi-warehouse-rca-gemma4
- Caso de estudio Parte 1 (Qwen3-4B): https://huggingface.co/spaces/Shahin43/pi-warehouse-rca-v2
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/Shahin43/pi-warehouse-rca-data-v3
