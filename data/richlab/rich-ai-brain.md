# RichLAB/RICH-AI-BRAIN

## Resumen

RICH-AI-BRAIN es un ajuste fino (fine-tuning) del modelo abliterado huihui-ai/Huihui-gemma-4-E4B-it-abliterated, desarrollado por RichLAB. El autor lo presenta como un "cerebro de IA autónomo local" orientado a razonamiento profundo en coreano, construido mediante QLoRA SFT en 4 bits y un posterior alineamiento por DPO con TRL. El modelo base pertenece a la familia Gemma 4 E4B, una arquitectura de tipo transformer con mezcla de expertos (MoE) y aproximadamente 7.500 millones de parámetros totales, de los cuales solo una fracción se activa por token.

El modelo está pensado para ejecutarse en local (el autor menciona LM Studio y una RTX 3060) y se distribuye tanto en formato safetensors como en GGUF cuantizado Q4_K_M, lo que lo hace desplegable en hardware de consumo. Su propuesta diferencial no es tanto el modelo en sí como el ecosistema que lo acompaña: un corpus de 1.254 papers de arXiv, un archivo de memoria persistente de 1.258 entradas con recuperación híbrida (BM25 + dense RRF + reranking con FlashRank sobre LanceDB) y un conjunto de datos de entrenamiento de 977 ejemplos SFT más 20 pares de preferencia DPO.

La relevancia de esta ficha es doble: por un lado, documenta un caso de ajuste fino de bajo coste sobre una base Gemma 4 abliterada; por otro, evidencia las limitaciones típicas de este tipo de proyectos personales, con volúmenes de datos de alineamiento muy reducidos (20 pares DPO) y sin resultados de benchmarks publicados que respalden las afirmaciones de "nivel doctorado" del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Gemma 4 E4B |
| Parametros totales | 7.518.069.290 (~7,52 mil millones) |
| Parametros activos | no disponible (modelo MoE E4B; el numero exacto de parametros activos no se especifica en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; GGUF Q4_K_M para inferencia; safetensors en precision completa |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de huihui-ai/Huihui-gemma-4-E4B-it-abliterated, una variante "abliterada" (con las direcciones de rechazo eliminadas) del Gemma 4 E4B instruct. La arquitectura subyacente es un transformer con mezcla de expertos de la familia Gemma 4, con unos 7.520 millones de parametros totales. El autor no detalla en la model card la composicion exacta de expertos, la longitud de contexto nativa ni el volumen de tokens de preentrenamiento del modelo base.

El ajuste se realizo en dos fases. Primero, un QLoRA SFT en 4 bits NF4 sobre 977 ejemplos de entrenamiento integrados, ejecutado segun el autor en una RTX 3060. Despues, un alineamiento por preferencias con `trl.DPOTrainer` sobre 20 pares de datos DPO. El resultado se fusiono en un unico checkpoint y se cuantizo a GGUF Q4_K_M para su uso en LM Studio. El autor tambien menciona un pipeline de recuperacion aumentada propio (BM25 + dense RRF + reranking en dos etapas con FlashRank sobre LanceDB) que alimenta el "cerebro" con 1.258 entradas de memoria persistente de 768 dimensiones; este componente es externo al modelo y no forma parte de sus pesos.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento profundo orientado a dominio cientifico y tecnico (el autor lo vincula a un corpus de papers de arXiv sobre IA, agentes, RL, medicina, derecho, fiscalidad, electronica, semiconductores, matematicas, fisica, quimica, biomedicina y biomecanica).
- Capacidades heredadas del modelo base Gemma 4 E4B instruct (generacion, respuesta a instrucciones, codigo basico), aunque el ajuste se ha centrado en coreano.
- Integracion con pipelines de recuperacion externa (RAG) mediante el ecosistema de memoria del autor.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente tecnico local en coreano: el modelo puede responder consultas sobre papers de IA, agentes y RL usando el corpus de 1.254 documentos como base de recuperacion, desplegado en LM Studio sobre una GPU de consumo.
- Resumen y explicacion de literatura cientifica: dado su ajuste sobre un corpus arXiv multidisciplinar, es adecuado para sintetizar articulos y explicar conceptos de fisica, quimica o biomedicina a partir de fragmentos recuperados por el pipeline RAG.
- Prototipado de asistentes de dominio legal o fiscal en coreano: el autor incluye papers de derecho y fiscalidad en el corpus; el modelo puede servir como capa generativa sobre una base documental propia.
- Chatbot conversacional de bajo coste: con cuantizacion Q4_K_M y ~7,5 mil millones de parametros totales MoE, cabe en GPUs de 8-12 GB y permite iteracion rapida en entornos de desarrollo.
- Investigacion sobre abliteration y alineamiento: util como caso de estudio de ajuste QLoRA + DPO sobre una base abliterada, para analizar como afectan los datos de preferencia a la conducta del modelo.
- Base para fine-tuning adicional en coreano: al publicarse los adaptadores LoRA y DPO por separado, sirve como punto de partida para experimentos de alineamiento con presupuesto reducido.
- Generacion de contenido tecnico en coreano para documentacion interna o prototipos de producto, siempre con revision humana dado el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones en coreano, y las afirmaciones de "nivel doctorado" del autor no van acompanadas de datos cuantitativos verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors completo ocupa 23,9 GB de repositorio; en cuantizacion Q4_K_M el peso ronda los 4-5 GB, por lo que la inferencia requiere aproximadamente 6-8 GB de VRAM incluyendo cache de contexto.
- GPU recomendadas: RTX 3060 (12 GB) es la tarjeta que el autor declara haber usado para el entrenamiento QLoRA; tambien cabe en RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090. Para precision completa (safetensors) se necesita una A100 40 GB, H100 o similar.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM usando la cuantizacion Q4_K_M.
- Opciones de despliegue: LM Studio (mencionado explicitamente por el autor), llama.cpp para GGUF, vLLM y TGI para safetensors en servidor, y Ollama si se convierte el GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RICH-AI-BRAIN | ~7,52 mil millones (MoE) | no disponible | Apache 2.0 | Hugging Face (safetensors + GGUF) | Ajuste QLoRA + DPO sobre Gemma 4 E4B abliterado, orientado a coreano |
| huihui-ai/Huihui-gemma-4-E4B-it-abliterated | ~7,52 mil millones (MoE) | no disponible | Apache 2.0 | Hugging Face | Modelo base sin ajuste adicional; mismo tamano y arquitectura |
| Gemma 4 E4B-it (Google) | ~7,52 mil millones (MoE) | no disponible | Gemma Terms of Use | Hugging Face | Base original con alineamiento estandar; licencia distinta a Apache 2.0 |
| Qwen2.5-7B-Instruct | ~7,6 mil millones (denso) | 128K (segun documentacion publica de Qwen) | Apache 2.0 | Hugging Face | Alternativa densa multilingue con amplio soporte de herramientas |

## Limitaciones y advertencias

- Volumen de datos de alineamiento muy reducido: solo 20 pares DPO y 977 ejemplos SFT, insuficiente para garantizar una alineacion robusta o un comportamiento consistente en produccion.
- Riesgo elevado de alucinacion: el modelo combina una base abliterada (sin mecanismos de rechazo) con un corpus de recuperacion externo; puede generar afirmaciones plausibles pero incorrectas sobre papers o dominios especializados.
- Sesgos: al entrenarse sobre un corpus arXiv y datos generados por el autor, puede reproducir sesgos academicos y de dominio; no se documentan evaluaciones de sesgo.
- Cobertura idiomatica limitada: solo coreano e ingles declarados; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 esta sujeto a los terminos de Google; conviene verificar la compatibilidad de la cadena de licencias antes de un despliegue comercial.
- Base abliterada: la eliminacion de direcciones de rechazo reduce las salvaguardas del modelo, lo que exige moderacion externa en aplicaciones de cara al usuario.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, por lo que no debe asumirse superioridad frente al modelo base.
- Proyecto personal con mantenimiento incierto: el repositorio tiene 1.107 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion por la comunidad.
- Componentes externos no incluidos: el pipeline RAG (LanceDB, FlashRank, BM25) y el corpus de papers no forman parte de los pesos; el rendimiento depende de reimplementarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RichLAB/RICH-AI-BRAIN
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-E4B-it-abliterated
- Repositorio TRL (DPOTrainer): https://github.com/huggingface/trl
- LM Studio: https://lmstudio.ai/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LanceDB: https://lancedb.com/
- FlashRank: https://github.com/PrithivirajDamodaran/FlashRank
