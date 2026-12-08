# satost112/Qwen4-35B-A3B-ja-clean

## Resumen

Qwen4-35B-A3B-ja-clean es un ajuste fino del modelo Qwen/Qwen4-35B-A3B publicado por Alibaba Qwen el 4 de diciembre de 2026 bajo licencia Apache-2.0. Lo desarrolla Skillbridge Inc. (スキルブリッジ株式会社) a traves de su equipo Aile AI, y su objetivo es corregir un problema concreto del modelo base: la mezcla de caracteres chinos simplificados, hangul y fragmentos de palabras en ingles dentro de respuestas generadas en japones. El modelo resultante mantiene la arquitectura MoE del original (40 capas, 35.000 millones de parametros totales, 3.000 millones activos) y sustituye los pesos del modelo base sin requerir plugins adicionales en el motor de inferencia.

La intervencion es quirurgica: congela los expertos MoE, el mezclador de cuatro flujos (`hyper_connection_mixer`), los embeddings, la torre de vision y las capas 0 a 33; solo modifica `lm_head.weight` y las proyecciones de atencion de las seis ultimas capas (34 a 39), distribuidas en tres shards. Segun las mediciones del autor, la tasa de mezcla de caracteres chinos simplificados baja del 46,0% del modelo base al 1,7% (5 de 300) con `presence_penalty=1.5`, mientras que la puntuacion en `pfgen-bench` sube de 0,7285 a 0,7613.

El modelo es relevante para quienes despliegan LLM en produccion en japones: demuestra que un ajuste de bajo rango en la cabeza de salida y las capas finales puede corregir un defecto de idioma sin degradar la capacidad generativa general ni exigir cambios en el stack de inferencia. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (capas `self_attn` y `linear_attn`), torre de vision integrada |
| Parametros totales | 56.823.261.843 (segun safetensors); el autor declara 35B totales / 3B activos |
| Parametros activos | 3.000 millones (declarado por el autor) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de vLLM con `--max-model-len`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, repo de 113,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (revision `849378c8db0d4537b7c6731738147378729d8920`), un transformer MoE de 40 capas con atencion hibrida: las capas 34, 36, 37 y 38 usan `linear_attn`, mientras que las capas 35 y 39 usan `self_attn` clasica. Incluye un mezclador de cuatro flujos (`hyper_connection_mixer`) y una torre de vision, lo que explica la etiqueta `image-text-to-text` en Hugging Face. El ajuste congela todos estos componentes y solo entrena los tensores de salida: `lm_head.weight` y las proyecciones q/k/v/o e in_proj_z/out_proj de las seis ultimas capas.

El entrenamiento combina un LoRA de rango 128 sobre `lm_head` con una puerta lineal de contexto de 9 clases de caracteres, que se fusiona directamente en los pesos finales para no anadir coste en inferencia. La estrategia de datos es notable: en las posiciones de japones normal se usa como profesor la distribucion del propio Qwen4-35B-A3B (sin prompt de sistema), y solo en las posiciones donde comienza la mezcla se inyecta contexto de instruccion. En intervalos de mezcla de varios tokens se pone el peso de la perdida a 0 para bloquear el aprendizaje de continuaciones en lengua extranjera. No se documentan el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en japones e ingles con baja tasa de contaminacion linguistica.
- Razonamiento con modo de pensamiento (etiquetas think) configurable mediante `enable_thinking` y `reasoning_effort` (por ejemplo, `low`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, torre de vision heredada del modelo base).
- Traduccion y salida controlada en idioma extranjero: 27 de 27 tareas de traduccion mantuvieron el idioma solicitado.
- Generacion de codigo y matematicas (heredadas del modelo base, sin evaluacion especifica en la informacion disponible).
- Compatibilidad con el parser de razonamiento `qwen3` en vLLM.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en japones: el modelo mantiene conversaciones multi-turno con hasta 32.768 tokens de contexto y reduce drasticamente la aparicion de caracteres chinos simplificados, un defecto visible para usuarios japoneses. La tasa de mezcla del 1,7% (0,3% sin penalizacion) lo hace apto para respuestas de cara al publico.
- Generacion de documentacion tecnica en japones: la preservacion de la distribucion del modelo base en posiciones sin mezcla evita que el ajuste degrade el estilo y la terminologia; util para manuales, fichas de producto y articulos.
- Traduccion y localizacion: con 27 de 27 tareas de traduccion manteniendo el idioma solicitado, sirve para pipelines de traduccion en y desde japones donde el modelo base filtraba terminos en chino o ingles.
- Procesamiento de documentos con imagen: al conservar la torre de vision, puede extraer y describir contenido de capturas, formularios escaneados o graficos con salida en japones limpio.
- Asistentes internos sobre corpus japones: el contexto de 32K permite inyectar fragmentos de politicas internas o bases de conocimiento y generar resumenes sin cambiar de motor de inferencia respecto al modelo base.
- Despliegue como sustituto directo en infraestructura existente: al ser un reemplazo drop-in de Qwen4-35B-A3B en vLLM y Transformers, permite migrar sin tocar el codigo de integracion, solo cambiando el identificador del modelo.
- Moderacion y reescritura de texto: la puerta de contexto de 9 clases de caracteres y el control de idioma lo hacen util para normalizar respuestas generadas por otros sistemas antes de publicarlas.

## Benchmarks y rendimiento

Mediciones del autor con NVIDIA H200 (1 GPU), vLLM, mismos prompts y muestreo. `pfgen-bench`: 50 preguntas x 30 intentos, `temperature=1.0`, `top_p=0.98`, sin pensamiento. Mezcla linguistica: 300 tareas de respuesta en japones del conjunto de desarrollo de 360.

| Modelo | pfgen-bench (30 intentos) | Chino simplificado (sin pensar, pp=1.5) | Chino simplificado (pp=0) | Chino simplificado (pensar, low) | Latinas tras japones (pp=1.5) | Otras lenguas (pp=1.5) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-ja-clean (este modelo) | 0,7613 | 5/300 (1,7%) | 1/300 (0,3%) | 7/300 (2,3%) | 6/300 (2,0%) | 6/300 (2,0%) |
| Qwen4-35B-A3B-ja-clean-guarded (v3 + guarda) | 0,7584 | 2/300 (0,7%) | 1/300 (0,3%) | 3/300 (1,0%) | 0/300 (0,0%) | 5/300 (1,7%) |
| Rango de 5 derivados publicos existentes | 0,6380-0,7471 | 4/300-63/300 (1,3%-21,0%) | 3/300-27/300 (1,0%-9,0%) | 6/300-52/300 (2,0%-17,3%) | 1/300-69/300 (0,3%-23,0%) | 4/300-64/300 (1,3%-21,3%) |
| Qwen/Qwen4-35B-A3B (base) | 0,7285 | 138/300 (46,0%) | 113/300 (37,7%) | 175/300 (58,3%) | 66/300 (22,0%) | 141/300 (47,0%) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 113,7 GB en safetensors, por lo que en BF16 requiere al menos 2 GPU de 80 GB (A100/H100/H200) o una H200 de 141 GB. En cuantizacion de 8 bits cabria en una unica GPU de 80 GB; en 4 bits, en torno a 30-35 GB, asequible en una RTX 4090 o RTX 5090.
- GPU recomendadas: H200 (usada por el autor para las mediciones), H100, A100 80 GB. Para cuantizacion agresiva, RTX 4090 (24 GB) puede quedarse justa; RTX 5090 o configuraciones de 32 GB son mas holgadas.
- Cabe en GPU de consumo: solo con cuantizacion de 4 bits y contexto reducido; el modelo base es de 56.800 millones de parametros totales, lo que limita el margen.
- Despliegue: vLLM (`vllm serve` con `--trust-remote-code`, `--reasoning-parser qwen3`, `--max-model-len 32768`) y Hugging Face Transformers (`AutoModelForCausalLM` con `trust_remote_code=True`). Soporte de llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles. El autor solo reporta el hardware de evaluacion (1x H200) sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pfgen-bench | Mezcla chino simplificado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-clean | 35B totales / 3B activos | 32.768 | 0,7613 | 1,7% (pp=1.5) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-ja-clean-guarded | 35B totales / 3B activos | 32.768 | 0,7584 | 0,7% (pp=1.5) | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 0,7285 | 46,0% (pp=1.5) | Apache-2.0 | Hugging Face |
| Derivados publicos japoneses (rango de 5) | no disponible | no disponible | 0,6380-0,7471 | 1,3%-21,0% | no disponible | Hugging Face |

Los derivados publicos comparados no se identifican individualmente en la model card; solo se ofrece su rango de medicion. No se dispone de comparacion con modelos de otros fabricantes (Llama, Mistral, etc.) en japones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al heredar el modelo base, arrastra los sesgos de Qwen4-35B-A3B, no evaluados en esta ficha.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el ajuste no aborda factualidad.
- Mezcla residual: con `presence_penalty=1.5` persiste un 1,7% de respuestas con chino simplificado y un 2,0% con letras latinas tras japones. En modo de pensamiento (`reasoning_effort=low`) la tasa sube al 2,3%. Si se necesita mayor limpieza, el autor remite a la variante `guarded`.
- Cobertura idiomatica: solo japones e ingles declarados. El rendimiento en otros idiomas no esta evaluado y puede degradarse respecto al base.
- Contexto: 32.768 tokens segun el ejemplo de despliegue; no se confirma si el modelo soporta ventanas mayores.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, con obligacion de conservar `LICENSE` y `NOTICE`. El modelo base tambien es Apache-2.0, por lo que no hay conflicto.
- Dependencia del modelo base: al ser un ajuste de pesos, cualquier cambio de tokenizer o de arquitectura en futuras revisiones de Qwen4-35B-A3B puede romper la compatibilidad.
- Trazabilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados del autor.
- Reproducibilidad: las cifras provienen de un unico H200 con scripts publicados en GitHub, pero no se han replicado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Variante con guarda de inferencia: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean-guarded
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo, evaluacion y guardas (GitHub): https://github.com/skill-bridge/qwen4-ja-clean
- pfgen-bench (PFN): https://github.com/pfnet-research/pfgen-bench
- Desarrollador, Skillbridge Inc.: https://skillbridge.co.jp/
- Equipo Aile AI: https://skillbridge.co.jp/ai-kaihatsu-teigaku/
