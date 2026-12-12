# sysrekt/Qwen4-21B-A3B-Systems-GGUF

## Resumen

Qwen4-21B-A3B-Systems es un modelo derivado del Qwen4-35B-A3B de Alibaba, publicado por el usuario independiente sysrekt bajo licencia Apache 2.0. Se trata de una poda estructural agresiva del modelo base: mediante la tecnica REAP (Router-weighted Expert Activation Pruning) se reduce el numero de expertos enrutados de 128 a 128 en top-8 (segun la model card, "Stratified Systems/Agentic REAP") y el resultado es un modelo MoE hibrido de aproximadamente 23.020 millones de parametros totales, con 3.000 millones activos por token (de ahi el sufijo A3B). El objetivo declarado es especializarlo en tareas de programacion de sistemas y flujos agenticos en ingles.

La relevancia del modelo esta en su empaquetado: se distribuye como un unico GGUF cuantizado Q4_K de 14,079 GB, disenado para ejecutarse en un equipo de consumo con 8 GB de VRAM mas 64 GB de RAM DDR5, usando llama.cpp b13034. Es, por tanto, una propuesta de inferencia local de un modelo de razonamiento y codigo de gran tamano, con un contexto de 65.536 tokens y una cache KV en q8_0.

El autor anade un pipeline de ajuste propio: SimPO con ponderacion de etiquetas think, "causal thought surgery" sobre datos on-policy de qwen/qwen4-max, un RL verificable multi-turno anti-bucle y una sincronizacion MTP posterior. La model card es fundamentalmente una guia de despliegue para el gateway propietario del autor (boxllm.exe), no una ficha tecnica convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (transformer + Gated DeltaNet / SSM), 41 bloques MoE, 128 expertos enrutados con top-8 mas experto compartido, capa PLE (per-layer embeddings) de 2.0M |
| Parametros totales | 23.020.046.208 (~23,0 B) |
| Parametros activos | ~3 B (sufijo A3B; valor exacto no disponible) |
| Longitud de contexto | 65.536 tokens (segun configuracion del gateway) |
| Tipos de cuantizacion | Q4_K (expertos enrutados), Q8_0 (tronco denso y cache KV), IQ4_NL (PLE), BF16 (gates ssm_beta_alpha) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con tag safetensors; pesos publicados en GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una arquitectura MoE hibrida que combina atencion con capas de estado (Gated DeltaNet, un tipo de SSM lineal) y bloques de mezcla de expertos. La variante Systems hereda esa estructura pero aplica una poda REAP estratificada sobre los expertos enrutados, manteniendo 128 expertos con top-8 y un experto compartido, y conservando un vocabulario de 137.728 tokens orientado a ingles y a dominios de sistemas. La model card menciona explicitamente gates de escritura/decaimiento `ssm_beta_alpha` en BF16 y una capa PLE (per-layer embeddings) de 2.0M parametros cuantizada en IQ4_NL.

El ajuste posterior combina varias etapas: SimPO con ponderacion de etiquetas think sobre datos on-policy generados por qwen/qwen4-max ("causal thought surgery"), un RL verificable multi-turno anti-bucle de dos iteraciones con STE en Q8_0 y RefKL, y una sincronizacion MTP (multi-token prediction) de 350 pasos tras el RL. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset. La model card reporta una perplejidad de 1,7274 sobre 32 chunks para el artefacto Q4_K, sin especificar el corpus de evaluacion.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de pensamiento (etiquetas think) y presupuesto de razonamiento configurable (`reasoning_budget_tokens`).
- Programacion de sistemas: el ajuste esta orientado a codigo de bajo nivel, scripts de infraestructura y tareas agenticas de tipo "box-agent".
- Soporte de tool calling y function calling, segun el perfil `box-agent` del gateway.
- Flujos agenticos multi-turno con reinyeccion de `reasoning_content` en el turno activo.
- Contexto largo de 65.536 tokens, adecuado para repositorios y sesiones de agente prolongadas.
- Decodificacion con muestreo configurable (temperature 0,6, top-k 20, top-p 0,95, min-p 0,05, DRY para anti-repeticion).
- Capacidades multimodales, de audio o vision: no disponibles.

## Casos de uso

- Asistente de programacion de sistemas en local: el modelo puede generar y revisar codigo C, Rust o scripts de infraestructura en una maquina de 8 GB de VRAM, gracias a su empaquetado Q4_K de 14 GB y su contexto de 65.536 tokens.
- Agente de terminal autonomo: con tool calling y el perfil `box-agent`, encaja en flujos que ejecutan comandos, leen ficheros y planifican pasos multi-turno sobre un unico host.
- Automatizacion de operaciones (runbooks): puede interpretar logs largos y proponer remediaciones dentro de la ventana de contexto, sin salir del equipo local.
- Revision de codigo en CI/CD: integrado via llama.cpp o el gateway del autor, permite pre-revisar parches y detectar regresiones en pipelines con requisitos de privacidad.
- Razonamiento con presupuesto controlado: el parametro `reasoning_budget_tokens` permite acotar el coste de pensamiento en tareas de analisis de sistemas con latencia predecible.
- Prototipado de agentes en entornos air-gapped: al ser Apache 2.0 y ejecutarse en hardware de consumo, sirve para laboratorios sin acceso a APIs externas.
- Generacion de documentacion tecnica en ingles a partir de codigo y trazas, aprovechando el contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de evaluacion es la perplejidad reportada por el autor:

| Metrica | Valor | Condiciones |
|---|---|---|
| Perplejidad (32 chunks) | 1,7274 | Artefacto Q4_K, corpus no especificado |
| VRAM propia del modelo | ~3,71 GiB | Con cache KV q8_0 a 65.536 tokens |
| Tamano del artefacto | 13,112 GiB (14,079 GB) | GGUF Q4_K unico |

## Requisitos de hardware

- VRAM estimada: ~3,71 GiB para el modelo con cache KV q8_0 a 65.536 tokens; el resto de pesos (expertos) se descargan a RAM via `override-tensor` a CPU.
- RAM recomendada: 64 GB DDR5, segun el autor, para alojar los expertos enrutados en CPU.
- GPU objetivo: 8 GB de VRAM; cabe en RTX 3060 Ti, RTX 4060 Ti 8 GB, RTX 3070 o superiores. En GPUs de 16-24 GB (RTX 4080, RTX 4090, A100) se puede mantener mas parte del modelo en VRAM y reducir latencia.
- Despliegue: llama.cpp b13034 (verificado por el autor), con `load-mode = mmap` y `lazy-mode = on`; tambien deberia funcionar con Ollama o servidores compatibles con GGUF, aunque no esta verificado.
- Latencia y throughput: no disponibles; dependen del reparto CPU/GPU y del ancho de banda DDR5.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-21B-A3B-Systems (este) | ~23,0 B | ~3 B | 65.536 | Apache 2.0 | GGUF Q4_K |
| Qwen4-35B-A3B (base) | ~35 B | ~3 B | no disponible | Apache 2.0 | safetensors |
| MoE de ~20-30 B con ~3 B activos (referencia generica) | ~20-30 B | ~3 B | variable | variable | safetensors/GGUF |

La comparativa cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; no se han publicado resultados de benchmarks que permitan situar el modelo frente a otros de su categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La poda REAP y el ajuste propio pueden degradar el rendimiento general respecto al Qwen4-35B-A3B original; no hay benchmarks que lo cuantifiquen.
- Riesgo de alucinacion y de bucles en generacion larga; el autor incorpora RL anti-bucle y DRY precisamente por este motivo.
- La model card esta orientada a un gateway propietario (`boxllm.exe`, `aliases.toml`) y no documenta el uso con otros servidores; la integracion con vLLM o TGI no esta soportada por el formato GGUF.
- El modelo se publico con 0 descargas y 0 likes, sin validacion independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar el artefacto (SHA-256 publicado) antes de desplegarlo.
- El repositorio ocupa 329,1 GB, aunque el artefacto principal es de 14 GB; verificar que se descarga el fichero correcto.
- El contexto efectivo puede ser menor que 65.536 tokens en funcion de la memoria disponible y del reparto CPU/GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sysrekt/Qwen4-21B-A3B-Systems-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (build b13034): https://github.com/ggml-org/llama.cpp
- Paper de REAP (Router-weighted Expert Activation Pruning): no disponible en la informacion proporcionada
- Paper de SimPO: no disponible en la informacion proporcionada
- Documentacion del gateway del autor: no disponible en la informacion proporcionada
