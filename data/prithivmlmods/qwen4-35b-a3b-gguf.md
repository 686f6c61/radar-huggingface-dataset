# prithivMLmods/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es el primer modelo de pesos abiertos de la serie Qwen4, publicado por el equipo Qwen de Alibaba el 4 de diciembre de 2026. Se trata de un modelo multimodal de tipo Mixture-of-Experts (MoE) disperso que combina 35.000 millones de parametros nucleares con 3.000 millones activados por token, repartidos entre 8 expertos enrutados y 1 compartido de un total de 256. A esto se suma una tabla de embeddings de n-gramas (bigramas y trigramas) de 20.000 millones de parametros descargable en la capa 2, una cabeza de Multi-Token Prediction (MTP) de 2.000 millones y un codificador de vision.

La arquitectura se organiza en 40 capas con un esquema de atencion hibrido que intercala atencion lineal Gated DeltaNet con Qwen Sparse Attention (QSA) a nivel de bloque, complementado por flujos Gated Residual de 4 ramas. Soporta una ventana de contexto nativa de 1.048.576 tokens, con soporte de cache KV en NVFP4, y acepta entradas de texto, imagen y video de hasta horas de duracion. Incorpora cuatro niveles controlables de razonamiento (`xhigh`, `high` por defecto, `low` y `off`) y la opcion `preserve_thinking`.

La relevancia actual del modelo reside en su enfoque hacia flujos agenticos de largo horizonte con eficiencia de tokens, codigo de frontend, 3D y videojuegos, y trabajo de conocimiento. Se distribuye bajo licencia Apache 2.0 y cuenta con soporte desde el primer dia en Transformers, vLLM, SGLang, TokenSpeed, llama.cpp, Ollama, Unsloth, mlx-vlm y LiteRT-LM. La ficha que nos ocupa es la cuantizacion GGUF publicada por prithivMLmods, que incluye variantes con MTP integrado y calibracion por matriz de importancia (imatrix).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso multimodal con atencion hibrida (Gated DeltaNet lineal + Qwen Sparse Attention), 40 capas, Gated Residual de 4 ramas, cabeza MTP y codificador de vision |
| Parametros totales | 56.376.690.560 (incluye tabla de n-gramas de 20B y cabeza MTP de 2B) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | BF16, NVFP4, MXFP4_MOE, IQ3_M, IQ3_XS, IQ4_NL, IQ4_XS, Q3_K_L (y otras variantes Q_K) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo con variantes MTP integrado); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE dispersa con 256 expertos totales, de los que 8 se enrutan por token junto a 1 experto compartido, resultando en 3.000 millones de parametros activos sobre un nucleo de 35.000 millones. La disposicion de atencion es hibrida: intercala capas de atencion lineal Gated DeltaNet con bloques de Qwen Sparse Attention (QSA), lo que reduce el coste computacional en contextos largos. Los flujos Gated Residual de 4 ramas estabilizan el entrenamiento y la propagacion de gradientes en profundidad. A la capa 2 se anade una tabla de embeddings de bigramas y trigramas de 20.000 millones de parametros que puede descargarse a memoria, y una cabeza de Multi-Token Prediction de 2.000 millones permite decodificacion especulativa sin modelo borrador separado.

La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni confirma el uso de RLHF o DPO. Si se documenta el soporte nativo de cache KV en NVFP4 y la integracion de MTP en los GGUF, que predice multiples tokens futuros en una sola pasada. Las cuantizaciones de esta ficha aplican overrides de tipo de tensor y calibracion imatrix: los pesos sensibles a precision de Hyper-Connection (`output_hc_down`, `output_hc_up` y las capas MTP de `blk.40`) se mantienen en Q8_0, mientras que el resto de pesos MTP de `blk.40` (proyecciones de atencion, expertos enrutados, experto compartido y `nextn.eh_proj`) se cuantizan a Q4_K para preservar la funcionalidad MTP.

## Capacidades

- Generacion de texto conversacional y razonamiento con cuatro niveles de pensamiento controlables (`xhigh`, `high`, `low`, `off`) y opcion `preserve_thinking`.
- Comprension de imagenes y video de hasta horas de duracion gracias al codificador de vision y al contexto de 1M tokens.
- Generacion de codigo, con enfasis en frontend, 3D y videojuegos.
- Razonamiento matematico y tareas de conocimiento intensivo.
- Flujos agenticos de largo horizonte con eficiencia de tokens.
- Decodificacion especulativa integrada mediante MTP, sin modelo borrador externo.
- Soporte de tool calling y function calling (implicito en el diseno para agentes; la model card no detalla el formato exacto).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Agentes de codigo de largo horizonte: el modelo puede mantener tareas multi-paso sobre repositorios extensos gracias al contexto de 1M tokens y al MTP para acelerar la generacion en bucles agenticos.
- Generacion de codigo frontend y 3D: adecuado para scaffolding de interfaces, shaders y logica de videojuegos, con soporte de tool calling para integrarse en pipelines de CI/CD.
- Analisis de video de larga duracion: la ventana de 1M tokens y el codificador de vision permiten resumir o consultar grabaciones de horas en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso y contexto de producto/documentacion embebido, con niveles de pensamiento bajos para reducir latencia.
- Procesamiento de documentos con imagenes: extraccion y razonamiento sobre PDFs escaneados, tablas e infografias combinando entrada de texto e imagen.
- Asistente de investigacion y knowledge work: sintesis de corpus largos, comparativas y redaccion tecnica con el nivel `xhigh` para tareas de alta exigencia.
- Despliegue local en estaciones de trabajo: las variantes IQ4_XS e IQ4_NL (31-32 GB) permiten inferencia en hardware de consumo de gama alta con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que el modelo supera a Qwen3.8-27B e Inkling 2 Mini, pero no aporta cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 requiere aproximadamente 113 GB; NVFP4 unos 46 GB; MXFP4_MOE unos 42,5 GB; IQ4_NL unos 32,1 GB; IQ4_XS unos 31 GB; Q3_K_L unos 30,4 GB; IQ3_M unos 27,7 GB; IQ3_XS unos 26,7 GB.
- GPU recomendadas: NVIDIA Blackwell (B200, B300, GB202, RTX Pro 6000 con SM120) para las variantes NVFP4 y MXFP4_MOE; A100/H100 para BF16 con suficiente memoria; RTX 4090 (24 GB) no cubre las variantes mas pequenas sin offload.
- Cabe en GPU de consumo: solo con offload parcial o cuantizaciones de 3 bits en GPUs de 24-32 GB, con degradacion de velocidad.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, vLLM, SGLang, TokenSpeed, Transformers, Unsloth, mlx-vlm y LiteRT-LM.
- Latencia y throughput: no disponibles en la informacion proporcionada; el MTP integrado y la cache KV NVFP4 estan disenados para reducir latencia en Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,4B totales / 3B activos | 1.048.576 | Apache 2.0 | Pesos abiertos, GGUF y safetensors |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible |
| Inkling 2 Mini | no disponible | no disponible | no disponible | no disponible |

La model card cita Qwen3.8-27B e Inkling 2 Mini como comparables en rendimiento, pero no aporta especificaciones ni cifras que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no documentado en la model card; debe evaluarse en produccion.
- Sesgos: no se detallan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Las cuantizaciones de 3 bits (IQ3_M, IQ3_XS) degradan la calidad y pueden afectar a la funcionalidad MTP.
- El contexto de 1M tokens implica un coste de memoria KV elevado; el soporte NVFP4 de cache KV depende de hardware Blackwell y del motor de inferencia.
- La tabla de n-gramas de 20B anade requisitos de memoria si no se descarga a disco/RAM.
- No hay benchmarks publicados que respalden las afirmaciones de rendimiento de la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Actualizacion MTP (2026-12-07): https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/tree/main/Qwen4-35B-A3B-GGUF-MTP-Update-2026-12-07
- Paper, blog y demos: no disponibles en la informacion proporcionada.
