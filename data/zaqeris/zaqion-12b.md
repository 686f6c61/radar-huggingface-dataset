# ZAQERIS/ZAQION-12B

## Resumen

ZQN-12B es un modelo de lenguaje causal bilingüe (arabe/ingles) publicado por ZAQERIS AI, un grupo de investigacion independiente con sede en El Cairo. No se trata de un modelo entrenado desde cero: es un fine-tuning de DeepSeek-R1-Distill-Qwen-14B (a su vez derivado de Qwen2.5-14B) al que se han anadido adaptadores de bajo rango DVMU, un bloque residual LTBDD de 21,02 M de parametros antes de `lm_head`, un prenormalizador de prompts basado en reglas y una compresion propietaria denominada ZAQERIS M3-GPTQ. El nombre "12B" es historico: la nucleo denso conserva 14,77 B de parametros del modelo base.

La relevancia practica del modelo reside en su estrategia de compresion: gracias a M3-GPTQ (3,2484 bits por peso, combinando RVQ 8D de 3x8 bits, Block-Hadamard con grupo 128, OBQ con saliencia del 0,5 %, Cholesky por bloques de 8 y normalizacion por filas) el checkpoint completo ocupa 6,479 GiB en disco, lo que permite desplegar un transformer de 48 capas y 131 072 tokens de contexto nativo en hardware de consumo. El modelo esta pensado para razonamiento paso a paso con etiquetas think, matematicas, codigo y dialogo en arabe e ingles, con soporte de marcado estructurado de herramientas tipo XML.

La ficha refleja la informacion disponible en la model card y los metadatos del repositorio; los datos no publicados se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-14B: 48 capas, d_model 5120, intermediate_size 13824, 40 cabezas de atencion / 8 KV, head_dim 128), con adaptadores DVMU y bloque residual LTBDD anadidos |
| Parametros totales | 15.546.031.104 (15,55 B): 14,77 B nucleo denso + 0,75 B DVMU + 21,02 M LTBDD |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens nativos (128K); 262.144 tokens extendidos via YaRN (m_scale = 1,069315) |
| Tipos de cuantizacion | ZAQERIS M3-GPTQ a 3,2484 bpw; `embed_tokens` en INT8 con offload a CPU; adaptadores DVMU en INT4 G64 |
| Idiomas soportados | Arabe, ingles y multilingue (segun metadatos); tokenizer Qwen2 BPE con vocab_size 152.064 |
| Licencia | Apache 2.0 para las aportaciones de ZAQERIS; se mantienen los terminos MIT de DeepSeek y Apache-2.0 de Qwen |
| Formato de pesos | Safetensors (5 shards, 6.957.289.320 bytes); requiere `custom_code` y `trust_remote_code` |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-14B (fine-tune) |
| Tamano en disco | 6,479 GiB comprimido; repositorio de 10,1 GB |
| Descargas / likes | 785 descargas, 1 like (a fecha de actualizacion del repositorio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B: un transformer decoder-only denso de 48 capas con atencion de 40 cabezas de consulta y 8 cabezas KV (GQA), dimension oculta 5120 y FFN de 13824. Sobre esa base, ZAQERIS anade tres componentes: bloques adaptadores de bajo rango DVMU (aproximadamente 0,75 B de parametros), un bloque residual de cuello de botella LTBDD de 21,02 M de parametros situado justo antes de `lm_head`, y un prenormalizador de prompts basado en reglas que corrige erratas comunes y cadenas de texto corruptas antes de la inferencia. El tokenizer es el original de DeepSeek-R1-Distill-Qwen, con las etiquetas think y los tokens de rol de Qwen2.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el fine-tuning. La model card corrige explicitamente una version anterior que afirmaba un entrenamiento desde cero. La innovacion tecnica destacable es el esquema de compresion M3-GPTQ, que combina cuantizacion vectorial residual (RVQ 8D de 3x8 bits) con transformadas de Hadamard por bloques, seleccion de saliencia OBQ, descomposicion de Cholesky por bloques de 8 y normalizacion por filas, alcanzando 3,2484 bpw con un checkpoint de 6,48 GiB. Se incluye tambien un motor de autocorreccion ligero basado en tabla de reglas y una regla de sustitucion de caracteres arabes.

## Capacidades

- Generacion de texto causal en arabe e ingles, con razonamiento paso a paso mediante etiquetas think.
- Razonamiento matematico y resolucion de problemas, heredado del destilado de DeepSeek-R1.
- Generacion de codigo, incluyendo marcado estructurado de llamadas a herramientas en XML (`<call .../>` y `<plan ...>`).
- Soporte de tool calling mediante marcado parseable por un orquestador externo o por la caja de herramientas local incluida.
- Caja de herramientas local opt-in con funciones `sh`, `linux_diag`, `read_file`, `write_file` y `search`; navegador, correo, busqueda web y medios requieren orquestador externo.
- Razonamiento multi-paso y planificacion mediante el bloque LTBDD y el motor de deliberacion.
- Autocorreccion de entradas: prenormalizador con tabla `COMMON_CORRECTIONS`, regla de sufijo `خ` a `ك` y rechazo de cadenas corruptas.
- Robustez frente a erratas (typo-robustness) declarada por el autor.
- Capacidades multilingues limitadas a los idiomas declarados (ar, en, multilingual); no se documenta vision ni audio.

## Casos de uso

- Atencion al cliente bilingue en arabe e ingles: el modelo sostiene conversaciones multi-turno con hasta 131 072 tokens de contexto nativo, lo que permite adjuntar historiales completos e historial de tickets sin truncar.
- Generacion de codigo en pipelines de CI/CD: el marcado `<call .../>` permite invocar herramientas externas (ejecucion de tests, lectura de ficheros) desde un orquestador, integrando el modelo en flujos de revision automatica.
- Asistencia a la investigacion matematica: el razonamiento con etiquetas think y la herencia de DeepSeek-R1 lo hacen util para resolver problemas paso a paso y documentar la cadena de razonamiento.
- Despliegue en hardware de consumo: con 6,48 GiB de checkpoint comprimido, puede ejecutarse en una GPU unica de gama alta para prototipos, demos y entornos de desarrollo sin infraestructura de centro de datos.
- Analisis de documentacion tecnica en arabe: la ventana de 128K permite procesar manuales y contratos extensos, con correccion previa de erratas en la entrada.
- Agente local de diagnostico de sistemas: la caja de herramientas opt-in (`linux_diag`, `sh`, `read_file`, `search`) permite construir un agente que inspeccione un servidor y proponga acciones, siempre bajo supervision del host.
- Normalizacion y limpieza de prompts en produccion: el prenormalizador de reglas puede usarse como capa previa para reducir errores en consultas de usuarios con erratas o texto corrupto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint comprimido ocupa 6,479 GiB; con overhead de activaciones y cache KV para contexto largo, se recomienda al menos 12-16 GB de VRAM para contexto moderado y 24 GB o mas para aprovechar la ventana de 128K.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion con contexto extendido; RTX 4090 (24 GB) y RTX 3090 (24 GB) para contexto nativo completo.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 16 GB o mas para contextos reducidos; el offload de `embed_tokens` a CPU en INT8 reduce la presion de VRAM.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ZQN-12B (ZAQERIS) | 15,55 B totales (14,77 B nucleo + adaptadores) | 128K nativo / 256K YaRN | Apache 2.0 + MIT/Apache-2.0 upstream | Hugging Face, 785 descargas |
| DeepSeek-R1-Distill-Qwen-14B | 14,77 B | 128K (heredado de Qwen2.5) | MIT | Hugging Face, ampliamente usado |
| Qwen2.5-14B | 14,77 B | 128K (32K nativo, extendido) | Apache 2.0 | Hugging Face |

ZQN-12B anade sobre el destilado de DeepSeek la compresion M3-GPTQ (3,2484 bpw, 6,48 GiB frente a los aproximadamente 28 GB en fp16 del modelo base), adaptadores DVMU, el bloque LTBDD y el prenormalizador de reglas. No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no fue entrenado desde cero; la model card corrige una afirmacion anterior en ese sentido, lo que exige cautela sobre cualquier material previo del autor.
- El nombre "12B" no refleja el tamano real (15,55 B fisicos, 14,77 B de nucleo denso).
- No se han publicado benchmarks; el rendimiento real frente al modelo base es desconocido.
- El motor de autocorreccion se valido con una prueba unitaria de 10 casos, insuficiente como evidencia de robustez general.
- La caja de herramientas local expone funciones de shell y sistema de ficheros (`sh`, `read_file`, `write_file`); su uso en produccion requiere aislamiento y supervision estrictos.
- El soporte de navegador, correo, busqueda web y medios no esta incluido y depende de un orquestador externo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo.
- El alcance multilingue declarado se limita a arabe e ingles; el rendimiento en otros idiomas no esta verificado.
- La licencia Apache 2.0 cubre solo las aportaciones de ZAQERIS; persisten las obligaciones de atribucion de DeepSeek (MIT) y Qwen (Apache-2.0).
- Requiere `trust_remote_code=True` por el codigo personalizado, lo que implica ejecutar codigo del autor del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ZAQERIS/ZAQION-12B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Modelo upstream de Qwen: https://huggingface.co/Qwen/Qwen2.5-14B
- Notebook de inicio rapido y verificacion: notebooks/ZQN_12B_Official_Quickstart_and_Verification.ipynb (en el repositorio)
- Paper de cuantizacion M3-GPTQ: docs/papers/ZAQERIS_M3_GPTQ_PAPER.md (en el repositorio)
- Referencias citadas en metadatos: arXiv:2501.12948 y arXiv:2412.15115
