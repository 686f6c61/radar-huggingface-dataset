# Signalistics/Swift-Qwen4-35B-A3B-harness-adapters-hipfire

## Resumen

Swift-Qwen4-35B-A3B-harness-adapters-hipfire es un repositorio de modelos cuantizados publicado por Signalistics que empaqueta siete variantes del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales, con unos 3.000 millones activos segun la nomenclatura A3B). Cada variante fusiona el modelo base Swift-Qwen4-35B-A3B de UkisAI con un adaptador LoRA de refuerzo por RL procedente de harness-hub, disenado para un harness de agentes concreto: Oh My Pi, pi, Codex CLI, DeepSeek Harness, Hermes Agent, OpenCode y fast-agent-ptc. El resultado se cuantiza con la herramienta Hipfire (formato MQ4-XTS-RTN-SYM) orientada a GPUs AMD RDNA (gfx1201).

El repositorio resuelve un problema de despliegue: permite ejecutar en hardware AMD un modelo MoE de razonamiento y codigo con adaptaciones especificas para distintos entornos de agentes, compartiendo un mismo tronco cuantizado y un borrador especulativo DFlash2. Cada tronco ocupa 42.370.588.696 bytes (39,46 GiB) e incluye expertos enrutados cuantizados de forma simetrica, atencion y embeddings en Q8F16, cabeza `lm_head` en MQ6G256V2, 128 fragmentos PLE en Q8 y una cabeza MTP nativa de 1207. Los siete adaptadores modifican solo las 40 proyecciones de atencion completa (`self_attn.{q,k,v,o}_proj`), con un coseno medio frente al delta de atencion de Swift inferior a 0,0007, por lo que el resto de pesos permanece intacto.

La relevancia actual radica en que combina tres tendencias: modelos MoE eficientes en inferencia, adaptaciones LoRA por harness de agentes (no por tarea) y cuantizacion especifica para GPUs AMD de consumo y gama profesional, un nicho tradicionalmente desatendido frente al ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa, GDN, MTP y PLE (según tensores citados en la model card) |
| Parametros totales | 35B (nomenclatura Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura) |
| Longitud de contexto | 196.608 tokens (`max_seq = 196608` en `config/models.toml`) |
| Tipos de cuantizacion | MQ4-XTS-RTN-SYM (expertos enrutados simetricos RTN), Q8F16 (atencion, GDN, embeddings), MQ6G256V2 (`lm_head`), Q8 (PLE shards), F16 (sidecar de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Hipfire HFQ (`.mq4-xts-rtn-sym`, `.mq4v2.hfq`, `.hfq`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La model card menciona explicitamente tensores de atencion completa (`self_attn.{q,k,v,o}_proj`), GDN (probablemente atencion lineal o híbrida de tipo Gated Delta Network), cabezas MTP (Multi-Token Prediction) nativas de 1207 y fragmentos PLE (probablemente embeddings por capa o parametros de longitud extendida). El contexto configurado alcanza 196.608 tokens.

Sobre ese base, UkisAI publica Swift-Qwen4-35B-A3B (revision `b4be5d497ee6`), que introduce un delta de atencion propio. A partir de ahi, Signalistics fusiona cada uno de los siete LoRA de harness-hub (`r=32`, `alpha=64`, `scale=2.0`), entrenados por RL para un harness de agentes especifico. La fusion se realiza antes de cuantizar con Hipfire (`beta` en commit `2e6d171c`), herramienta de codigo abierto de warpfront orientada a GPUs AMD RDNA (gfx1201). El coseno medio entre el delta de Swift y cada LoRA es practicamente nulo (entre -0,0001 y +0,0007), lo que justifica que la fusion no degrade las capacidades del base y que los expertos enrutados, expertos compartidos, tensores de vision, tensores MTP y fragmentos PLE queden sin tocar.

El repositorio incluye un borrador especulativo DFlash2 compartido (`qwen4-35b-a3b-dflash2.mq4v2.hfq`, 378,5 MiB) para decodificacion especulativa, un sidecar de vision F16 (`qwen4-35b-a3b-vision.hfq`, 857,6 MiB) con 333 tensores `model.visual.*` sin modificar, configuracion lista para los siete troncos y parches opcionales para soporte de sidecar de vision y vision multi-imagen con herramientas OpenAI. La deduplicacion Xet permite descargar varios troncos transfiriendo solo los pesos de atencion modificados.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento configurable (etiquetas think) segun la configuracion incluida.
- Generacion de codigo y tareas de programacion, reforzadas por los LoRA de harness-hub orientados a agentes de codigo.
- Soporte de agentes y razonamiento multi-paso mediante adaptaciones especificas por harness (Oh My Pi, pi, Codex CLI, DeepSeek Harness, Hermes Agent, OpenCode, fast-agent-ptc).
- Tool calling y function calling, con parches opcionales para vision multi-imagen combinada con herramientas OpenAI.
- Capacidades de vision a traves del sidecar F16 con 333 tensores `model.visual.*`.
- Decodificacion especulativa con borrador DFlash2 para reducir latencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Prediccion multi-token (MTP) nativa con cabeza de 1207.

## Casos de uso

- Agente de codigo en terminal: desplegar el tronco `codex` o `opencode` en un entorno CLI para tareas de edicion y refactorizacion automatica; el LoRA especifico alinea el modelo con el protocolo del harness y el contexto de 196.608 tokens permite manejar repositorios grandes.
- Automatizacion de pipelines CI/CD con agentes: usar el tronco `pi` o `fast-agent-ptc` para ejecutar pasos de razonamiento y llamadas a herramientas dentro de un flujo automatizado, aprovechando el soporte de tool calling y la decodificacion especulativa DFlash2 para reducir latencia.
- Asistente de investigacion con vision: emplear el sidecar F16 de vision para analizar capturas, diagramas o documentos escaneados junto con el tronco `hermes`, combinando razonamiento y entrada multimodal.
- Orquestacion multi-agente en entornos de desarrollo: desplegar varios troncos en paralelo (por ejemplo `omp` y `dsh`) compartiendo el borrador DFlash2 y el sidecar de vision, con deduplicacion Xet para reducir el coste de almacenamiento.
- Evaluacion de adaptaciones por harness: comparar el comportamiento de los siete troncos sobre la misma tarea para elegir el harness mas adecuado, dado que todos parten del mismo base y solo difieren en las 40 proyecciones de atencion.
- Inferencia en GPUs AMD RDNA (gfx1201): ejecutar el modelo en hardware AMD de consumo o gama profesional mediante Hipfire, un nicho con soporte limitado en el ecosistema CUDA.
- Razonamiento de contexto largo: tareas que requieran hasta 196.608 tokens, como analisis de repositorios completos o conversaciones multi-turno extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fusion (coseno medio entre el delta de Swift y cada LoRA, entre -0,0001 y +0,0007, y variacion media de pesos entre 0,066 % y 0,138 %) y digests SHA-256 de cada tronco, no resultados de evaluacion como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: cada tronco ocupa 39,46 GiB en disco; el sidecar de vision anade 857,6 MiB y el borrador DFlash2 378,5 MiB. La VRAM necesaria para inferencia completa es al menos del orden de 40-45 GiB, aunque no se especifica en la informacion disponible.
- GPU recomendadas: hardware AMD RDNA con arquitectura gfx1201 (la cuantizacion Hipfire esta orientada a esa familia). No se detallan modelos concretos.
- Cabe en GPU de consumo: no disponible; el tamano del tronco (39,46 GiB) supera la VRAM de la mayoria de GPUs de consumo actuales, por lo que probablemente requiera GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: Hipfire (`library_name: hipfire`, repositorio `warpfront/hipfire`), con configuracion `config/models.toml` y `config/dflash-drafts.conf` incluidas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa DFlash2 esta pensada para reducir latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-harness-adapters-hipfire | 35B totales, ~3B activos | 196.608 | Apache 2.0 | Hugging Face (Hipfire HFQ) |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | No disponible en la informacion | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | No disponible en la informacion | Hugging Face |
| Signalistics/Swift-Qwen4-35B-A3B-hipfire | 35B totales, ~3B activos | No disponible | Apache 2.0 | Hugging Face (Hipfire HFQ) |

La comparativa se limita a las variantes del mismo base citadas en la model card; no se dispone de datos de rendimiento ni de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni analisis de fiabilidad.
- Limitaciones de contexto o idioma: el contexto maximo es de 196.608 tokens; los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se desconoce la licencia del modelo base Qwen/Qwen4-35B-A3B y de los LoRA de harness-hub, lo que puede afectar a la redistribucion.
- Cuantizacion agresiva: los expertos enrutados usan MQ4-XTS-RTN-SYM (4 bits simetricos), lo que puede degradar la calidad frente al modelo en precision completa; no se aportan evaluaciones comparativas.
- Dependencia de hardware: la cuantizacion Hipfire esta orientada a AMD RDNA (gfx1201); no se garantiza compatibilidad con CUDA ni con otras arquitecturas.
- Dependencia de version: la cuantizacion se genero con Hipfire `beta` en el commit `2e6d171c`; cambios posteriores de la herramienta pueden afectar a la compatibilidad.
- Repositorio muy grande: 297,9 GB en total, aunque la deduplicacion Xet reduce la descarga de multiples troncos.
- Sin datos de uso: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Los parches de vision y vision multi-imagen con herramientas OpenAI son opcionales y no se ha verificado su estabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Signalistics/Swift-Qwen4-35B-A3B-harness-adapters-hipfire
- Modelo base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion harness-hub: https://huggingface.co/harness-hub
- Variante sin adaptadores: https://huggingface.co/Signalistics/Swift-Qwen4-35B-A3B-hipfire
- Herramienta Hipfire: https://github.com/warpfront/hipfire
- Borrador DFlash2: https://huggingface.co/hipfire-models/qwen4-35b-a3b
- Oh My Pi: https://github.com/can1357/oh-my-pi
- pi coding agent: https://github.com/earendil-works/pi
- Codex CLI: https://github.com/openai/codex
- DeepSeek Harness: https://www.npmjs.com/package/@deepseek-ai/dsh
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- OpenCode: https://opencode.ai
- fast-agent-ptc: https://github.com/evalstate/fast-agent
