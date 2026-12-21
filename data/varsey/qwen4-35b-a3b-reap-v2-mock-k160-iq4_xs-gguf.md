# varsey/Qwen4-35B-A3B-REAP-v2-mock-k160-IQ4_XS-GGUF

## Resumen

`varsey/Qwen4-35B-A3B-REAP-v2-mock-k160-IQ4_XS-GGUF` es un artefacto GGUF sintetico publicado por el usuario varsey para validar de extremo a extremo un pipeline de poda de expertos (REAP) y conversion a GGUF sobre una arquitectura Qwen4-35B-A3B MoE. No es un modelo utilizable: el propio autor lo declara explicitamente como "mock / synthetic artifact" cuyos pesos proceden de un checkpoint sintetico y cuyas salidas carecen de significado. Su interes es, por tanto, metodologico: documenta un flujo completo de seleccion de expertos, cuantizacion con matriz de importancia y despliegue con shards separados.

El modelo parte de una arquitectura MoE de 40 capas de decoder, hidden size 2048, hyper-connection width 8192 y PLE (per-layer token embedding) de dimension 128. Los expertos se podan de 256 a 160 por capa de forma uniforme (K=160) mediante el criterio REAP con ponderacion por fuente y `reserve=8`. El resultado se cuantiza a IQ4_XS con un plan por tensor que mantiene en Q8_0 los grupos densos criticos (shared-expert, attn_k/v) y en Q6_K attention q/output, indexer, ssm_out, attn_gate y output.

El repo ocupa 12,9 GB y el fichero final IQ4_XS pesa 12,0 GiB con 881 tensores y aproximadamente 4,48 bits por peso (BPW). Los metadatos del Hub reportan 22.950.147.200 parametros en los pesos completos. La tabla PLE no esta embebida en el tronco: requiere un shard separado (`q4-ple-Q4_0.gguf`) que se carga con `--shard` y se descarga a CPU con `-ot per_layer_token_embd=CPU`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), 40 capas de decoder, hidden 2048, hyper-connection width 8192, PLE input dim 128 |
| Parametros totales | 22.950.147.200 (metadatos del Hub); base nominal 35B-A3B, tras poda a 160 expertos por capa |
| Parametros activos | No disponible (la arquitectura base es A3B, pero no se detalla el activo tras la poda) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `-c 8192` y otro ejemplo `-c 190000` |
| Tipos de cuantizacion | IQ4_XS (expertos), Q8_0 (shared-expert, attn_k/v), Q6_K (attn_q, attn_output, indexer, ssm_out, attn_gate, output), Q4_K (token_embd); ~4,48 BPW |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (12,0 GiB, 881 tensores) + shard PLE separado `q4-ple-Q4_0.gguf` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de tipo Qwen4-35B-A3B con 40 capas de decoder, dimension oculta de 2048, hyper-connection width de 8192 y una tabla PLE (per-layer token embedding) de dimension de entrada 128. Los expertos se reducen de 256 a 160 por capa mediante poda uniforme con criterio REAP ponderado por fuente (`opencode 2.0, swe 2.0, tool 1.5, pycode 1.0, think 1.0, general 1.0`), con `reserve=8` y un `force_keep` derivado de la informacion de poda PLE de la v1. El proceso de poda recorta tensores fusionados de expertos y filas del router (`04_prune.py`), genera una vista limpia sin shards PLE y convierte a GGUF con `convert_hf_to_gguf.py --no-mtp --outtype q8_0`.

No hay entrenamiento real detras: los datos de calibracion y evaluacion son capturas sinteticas de un agente Python ("opencode") empaquetadas en `data/mock-agent/`, usadas para estadisticas por experto (`03_expert_stats.py`), seleccion de K y matriz de importancia (`llama-imatrix`). La seleccion de K=160 se hizo comparando variantes KLD (`keep192/160/128/96`, `sw160`, `res160`), pero el propio autor advierte que el ranking es sintetico y solo valida la tuberia. La cuantizacion final se produce con `llama-quantize --allow-requantize --imatrix ... --tensor-type-file plan.txt ... IQ4_XS`, con overrides por tensor para los grupos densos.

## Capacidades

- Generacion de texto: el modelo carga y decodifica correctamente con `llama-completion` y `llama-server`, pero las salidas son sin sentido por ser un artefacto sintetico.
- Razonamiento y modo thinking: el pipeline de ejemplo usa `--reasoning on`, `--reasoning-effort high`, `--reasoning-budget 4024` y `--chat-template-kwargs '{"preserve_thinking": true}'`, lo que indica soporte de plantilla de chat con etiquetas think en el runtime.
- Tool calling y agentes: los datos de calibracion son capturas de agente Python ("opencode") con fuentes ponderadas para tool y swe, pero no se documenta soporte funcional de function calling en este artefacto.
- Decodificacion especulativa: el ejemplo de servidor usa `--spec-type ngram-mod` con parametros `n-match 24`, `n-min 48`, `n-max 64` y `--spec-draft-n-max 2`.
- Multilingue: no disponible.
- Vision y audio: no disponibles; el ejemplo usa `--no-mmproj-auto`.

## Casos de uso

- Validacion de pipelines de poda MoE: el repo sirve como referencia reproducible para comprobar que un flujo REAP + conversion GGUF + cuantizacion con imatrix carga y decodifica de extremo a extremo antes de invertir en calibracion real.
- Pruebas de integracion de runtime llama.cpp: el ejemplo con `llama-server`, shard PLE separado, `-ot per_layer_token_embd=CPU`, `--flash-attn on`, `--kv-unified` y `--cache-type-k/v q4_0` permite validar banderas de despliegue y offload en GPUs de 8 GB.
- Benchmark de throughput en hardware consumer: el autor reporta unos 50 tokens por segundo en una NVIDIA GeForce RTX 4060 Laptop de 8 GB de VRAM, util como referencia de rendimiento del runtime con esta configuracion de cuantizacion.
- Estudio de estrategias de cuantizacion por tensor: el fichero `plan.txt` documenta overrides (Q8_0 en shared-expert y attn_k/v, Q6_K en attention q/output, indexer, ssm_out, attn_gate y output, Q4_K en token_embd) que sirven de plantilla para modelos MoE similares.
- Analisis de seleccion de expertos: `pruning_info.json` registra criterio, expertos mantenidos por capa y pesos fuente, util para auditar decisiones de poda antes de aplicar el pipeline a un checkpoint real.
- Pruebas de carga con shards externos: el patron de tronco sin PLE mas shard `q4-ple-Q4_0.gguf` cargado con `--shard` y descargado a CPU es un caso de estudio para despliegues con memoria dividida entre GPU y RAM.
- Validacion de plantillas de chat con modo razonamiento: los parametros `--reasoning on`, `--reasoning-budget` y `preserve_thinking` permiten probar la plantilla Jinja y el manejo de etiquetas think en el servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad numerica no es significativa por tratarse de un checkpoint sintetico. El unico dato de rendimiento reportado es aproximadamente 50 tokens por segundo en una NVIDIA GeForce RTX 4060 Laptop de 8 GB de VRAM con la configuracion de ejemplo.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero final IQ4_XS pesa 12,0 GiB; el tronco Q8 intermedio de K160 ocupa unos 23 GB. El autor reporta funcionamiento en 8 GB de VRAM con offload parcial y el shard PLE en CPU (`-ot per_layer_token_embd=CPU`).
- GPU recomendadas: el ejemplo validado usa NVIDIA GeForce RTX 4060 Laptop de 8 GB; para el tronco Q8 completo se menciona una GPU de 24 GB con `-ub 512`.
- Cabe en GPU consumer: si, con cuantizacion IQ4_XS y descarga de expertos o PLE a CPU/RAM (`--n-cpu-moe`, `-ot per_layer_token_embd=CPU`).
- Opciones de despliegue: `llama-server` y `llama-completion` de llama.cpp; el ejemplo usa `--jinja`, `--flash-attn on`, `--kv-unified`, `--cache-type-k q4_0`, `--cache-type-v q4_0`, `--moe-cache-mib 0`, `--no-context-shift` y `--load-mode none`.
- Latencia y throughput: aproximadamente 50 tokens por segundo en RTX 4060 Laptop 8 GB segun el autor; el resto de configuraciones no disponible.

## Comparativa con modelos similares

No disponible. El artefacto es un mock sintetico sin benchmarks ni calidad evaluable, por lo que no procede compararlo con modelos MoE reales de la misma categoria.

## Limitaciones y advertencias

- Artefacto sintetico: el autor advierte que los pesos del tronco provienen de un checkpoint sintetico y que las salidas carecen de significado; no debe usarse para evaluacion de calidad ni para servir trafico real.
- Datos de calibracion mock: las capturas de agente, la matriz de importancia y el ranking de K (K=160, `reap-res160`) son sinteticos y solo validan la tuberia, no constituyen la decision real de K.
- Dependencia de shard externo: la tabla PLE no esta embebida; sin `q4-ple-Q4_0.gguf` y `-ot per_layer_token_embd=CPU` el modelo no opera correctamente.
- Licencia no disponible: no se especifica licencia, por lo que no puede asumirse uso comercial.
- Idiomas no disponibles: no se documenta cobertura multilingue.
- Estado del proyecto: el autor indica que un Q4 real y publicable sigue pendiente de datos de calibracion reales, mediciones Gate 0 en portatil (incluida comparativa base-vs-Ora) y tareas privadas Tier R.
- Riesgo de alucinacion: no aplica evaluacion, pero al ser un modelo sintetico cualquier salida debe considerarse ruido.
- Parametros activos no documentados: aunque la base es A3B, no se detalla el activo tras la poda a 160 expertos por capa.

## Enlaces

- Hugging Face: https://huggingface.co/varsey/Qwen4-35B-A3B-REAP-v2-mock-k160-IQ4_XS-GGUF
- Ficheros del repo: `qwen4-reap-v2-k160-IQ4_XS.gguf`, `plan.txt`, `pruning_info.json`, `README.md` (referenciados en la model card)
- Shard PLE requerido: `q4-ple-Q4_0.gguf` (artefacto PLE reutilizable de la v1, no incluido en este repo)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
