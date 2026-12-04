# ZAQERIS/ZQN-12B

## Resumen

ZQN-12B es un modelo de lenguaje causal bilingüe (arabe e ingles) publicado por ZAQERIS AI, un grupo de investigacion independiente con sede en El Cairo. No se trata de un modelo entrenado desde cero: es un ajuste fino de DeepSeek-R1-Distill-Qwen-14B (licencia MIT), a su vez derivado de Qwen2.5-14B (Apache-2.0), al que se le han anadido adaptadores de bajo rango DVMU, un bloque residual LTBDD antes de la cabeza de salida y un prenormalizador de prompts basado en reglas. El autor reconoce explicitamente en la model card que una version anterior la describia erroneamente como entrenada desde cero.

El modelo conserva la arquitectura transformer densa del base (48 capas, `d_model` 5120, 40 cabezas de atencion y 8 de KV, `head_dim` 128) con una ventana de contexto nativa de 131.072 tokens ampliable a 262.144 mediante YaRN. Su principal aportacion tecnica es la compresion ZAQERIS M3-GPTQ a 3,2484 bits por peso, que reduce el peso en disco a 6,479 GiB a partir de 15,55B parametros fisicos totales (14,77B de nucleo denso mas 0,75B de adaptadores DVMU y 21,02M del bloque LTBDD).

El nombre "12B" es historico y no refleja el tamano real. El interes actual del modelo reside en su propuesta de compresion agresiva con cuantizacion vectorial residual de 8 dimensiones y en sus mecanismos de autocorreccion y razonamiento dialectico, aunque su adopcion es todavia muy limitada (785 descargas y 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal (familia Qwen2.5), 48 capas, `d_model` 5120, `intermediate_size` 13824, 40 cabezas de atencion / 8 de KV, `head_dim` 128 |
| Parametros totales | 15.546.031.104 (15,55B): 14,77B de nucleo denso + 0,75B DVMU + 21,02M LTBDD |
| Parametros activos | No aplica (modelo denso; el predecesor ZAQERIS-AXIOM si era MoE disperso) |
| Longitud de contexto | 131.072 tokens nativos; 262.144 con YaRN (`m_scale` = 1,069315) |
| Tipos de cuantizacion | ZAQERIS M3-GPTQ a 3,2484 bpw (RVQ 8D 3x8b + Block-Hadamard g=128 + OBQ salience 0,5 % / 0,4 % en `lm_head` + Cholesky por bloques de 8 + normalizacion por filas); `embed_tokens` en INT8 con offload a CPU; adaptadores DVMU en INT4 G64 |
| Idiomas soportados | Arabe, ingles y multilingue (segun etiquetas del repositorio) |
| Licencia | Apache-2.0 para las aportaciones de ZAQERIS; se mantienen los terminos MIT de DeepSeek y Apache-2.0 de Qwen |
| Formato de pesos | Safetensors (5 shards, 6.957.289.320 bytes, 6,479 GiB); requiere `custom_code` y `transformers` |
| Tokenizer | Qwen2 BPE del modelo base, `vocab_size` = 152.064, con etiquetas think y tokens `<｜User｜>` / `<｜Assistant｜>` |
| Parametros reales en safetensors | 6.673.532.772 (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso identico en esencia al de Qwen2.5-14B: 48 capas con atencion multi-cabeza con KV compartidas (40 cabezas de consulta y 8 de clave-valor), dimension de modelo 5120 y dimension intermedia 13824. Sobre esa base, ZAQERIS anade bloques adaptadores de bajo rango DVMU (0,75B parametros) y un cuello de botella residual LTBDD de 21,02M parametros situado justo antes de `lm_head`, ademas de un prenormalizador de prompts basado en reglas que corrige erratas comunes y rechaza cadenas de texto corruptas.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en las aportaciones de ZAQERIS. El modelo hereda el entrenamiento de destilacion de razonamiento de DeepSeek-R1-Distill-Qwen-14B. La innovacion tecnica destacable es el esquema de compresion M3-GPTQ: cuantizacion vectorial residual de 8 dimensiones con tres etapas de 8 bits, rotacion Block-Hadamard con grupo 128, seleccion de pesos salientes mediante OBQ al 0,5 %, descomposicion de Cholesky por bloques de 8 y normalizacion por filas, que alcanza 3,2484 bits por peso. El autor declara que el modelo no esta pensado para inferencia directa (`inference: false` en la model card).

## Capacidades

- Generacion de texto causal bilingue en arabe e ingles, con formato de razonamiento paso a paso mediante etiquetas think.
- Razonamiento matematico y de codigo heredado de la destilacion de DeepSeek-R1 sobre Qwen2.5-14B.
- Emision de llamadas a herramientas en marcado XML estructurado (`<call .../>` y `<plan ...>`) que un orquestador externo puede parsear.
- Caja de herramientas local opcional que implementa unicamente `sh`, `linux_diag`, `read_file`, `write_file` y `search`; navegador, correo, busqueda web y multimedia requieren un host externo.
- Motor de autocorreccion determinista basado en reglas y tabla de sustituciones (`COMMON_CORRECTIONS`, regla de sufijo `خ` a `ك` y rechazo de cadenas corruptas), validado en 10 casos unitarios.
- Motor de deliberacion LTBDD integrado en el codigo de modelado.
- Capacidades multilingues adicionales segun la etiqueta `multilingual`, sin detalle en la model card.
- No se declaran capacidades de vision, audio ni modo thinking extendido mas alla del formato de etiquetas heredado.

## Casos de uso

- Razonamiento matematico asistido en ingles y arabe: el modelo puede generar cadenas de razonamiento paso a paso con etiquetas think y resolver problemas de varios pasos, aprovechando la destilacion de DeepSeek-R1 y la ventana de 128K tokens para incluir enunciados y contexto extensos.
- Generacion y revision de codigo en pipelines de CI/CD: la emision de llamadas estructuradas `<call .../>` permite integrarlo en un orquestador que ejecute herramientas locales de diagnostico (`linux_diag`, `read_file`) para analizar fallos de build y proponer parches.
- Atencion al cliente bilingue en arabe e ingles: con 131.072 tokens de contexto puede mantener conversaciones multi-turno con historial largo y documentacion de producto adjunta, y el prenormalizador de erratas mejora la robustez ante entradas mal escritas.
- Despliegue en hardware modesto: gracias a la compresion a 3,2484 bpw y 6,479 GiB en disco, es viable en GPUs de consumo con 8-12 GB de VRAM, lo que permite prototipado local de asistentes de razonamiento sin infraestructura de centro de datos.
- Agente local de diagnostico de sistemas: combinado con la caja de herramientas incluida (`sh`, `linux_diag`, `search`), puede inspeccionar logs, ejecutar comandos de diagnostico y resumir hallazgos en un flujo de varios pasos supervisado por un host.
- Normalizacion y limpieza de prompts en arabes: el motor de autocorreccion basado en reglas puede usarse como preprocesador determinista antes de enviar consultas a otro modelo mayor, corrigiendo erratas frecuentes y descartando entradas corruptas.
- Investigacion sobre cuantizacion extrema: el esquema M3-GPTQ y su paper tecnico sirven como referencia reproducible para estudiar el impacto de 3,25 bpw en modelos de 14B, con pesos publicados y notebook de verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 7-8 GB para los pesos comprimidos a 3,2484 bpw, mas overhead de activaciones y cache KV; con contexto de 128K la cache KV crece de forma significativa (48 capas, 8 cabezas KV, `head_dim` 128) y puede requerir decenas de GB adicionales en contextos muy largos.
- El `embed_tokens` se descarga a CPU en INT8, lo que reduce la VRAM pero anade latencia por transferencia.
- GPU recomendadas: RTX 4090 (24 GB) para contexto largo, RTX 4080/4070 Ti (12-16 GB) para contexto moderado, A100/H100 para despliegues con contexto completo de 256K y concurrencia.
- Cabe en GPUs de consumo de 8-12 GB con contexto corto; no se garantiza en GPUs de 6 GB o menos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `custom_code`); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, y la model card marca `inference: false`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ZQN-12B | 15,55B fisicos (14,77B nucleo) | 128K nativo / 256K YaRN | Apache-2.0 + MIT/Apache-2.0 upstream | Hugging Face, `custom_code` | Compresion M3-GPTQ a 3,2484 bpw, 6,48 GiB |
| DeepSeek-R1-Distill-Qwen-14B | 14,77B | 128K (heredado de Qwen2.5) | MIT | Hugging Face, ampliamente soportado | Modelo base; sin compresion propietaria |
| Qwen2.5-14B | 14,77B | 128K | Apache-2.0 | Hugging Face, ecosistema maduro | Base original; soporte nativo en vLLM, llama.cpp, Ollama |
| ZAQERIS-AXIOM (predecesor) | 79,43B total / 12,39B activos | No disponible | No disponible | Repositorio del autor | MoE disperso de 36 capas, M3 a 3,16 bpp |

## Limitaciones y advertencias

- El modelo no fue entrenado desde cero; la model card corrige una afirmacion anterior en ese sentido. Cualquier evaluacion debe partir de DeepSeek-R1-Distill-Qwen-14B como referencia.
- El nombre "12B" no corresponde al tamano real (15,55B fisicos); puede inducir a error en comparaciones.
- Los metadatos de Hugging Face reportan 6.673.532.772 parametros en safetensors, frente a los 15,55B declarados en la model card; la discrepancia no se explica en la informacion disponible.
- La model card marca `inference: false` y el repositorio requiere `custom_code`, lo que limita el soporte en frameworks de inferencia estandar.
- La caja de herramientas local solo implementa `sh`, `linux_diag`, `read_file`, `write_file` y `search`; ejecutar comandos de shell conlleva riesgos de seguridad que deben mitigarse con sandboxing y supervision.
- El motor de autocorreccion esta validado en solo 10 casos unitarios, lo que es una evidencia muy limitada de robustez.
- Riesgo de alucinacion inherente a los modelos destilados de razonamiento, agravado por la cuantizacion agresiva a 3,2484 bpw, cuyo impacto en calidad no se documenta con benchmarks.
- No hay datos publicados sobre sesgos, rendimiento multilingue mas alla del arabe e ingles, ni evaluaciones de seguridad.
- La licencia Apache-2.0 cubre las aportaciones de ZAQERIS, pero persisten las obligaciones de atribucion MIT de DeepSeek y Apache-2.0 de Qwen; conviene revisarlas antes de uso comercial.
- Proyecto con muy poca traccion (785 descargas, 1 like) y un unico autor; no hay garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZAQERIS/ZQN-12B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Modelo original Qwen2.5-14B: https://huggingface.co/Qwen/Qwen2.5-14B
- Quickstart y verificacion (referenciado en la model card): `notebooks/ZQN_12B_Official_Quickstart_and_Verification.ipynb`
- Paper tecnico de M3-GPTQ (referenciado en la model card): `docs/papers/ZAQERIS_M3_GPTQ_PAPER.md`
- Referencias arXiv citadas en las etiquetas: arXiv:2501.12948 y arXiv:2412.15115
