# prithivMLmods/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es el primer modelo de pesos abiertos de la serie Qwen4, publicado por el equipo Qwen de Alibaba el 4 de diciembre de 2026. Se trata de un modelo multimodal de tipo Mixture-of-Experts (MoE) disperso que combina 35B parametros nucleares con 3B activados por token, a los que se suman una tabla de embeddings de n-gramas (bigramas/trigramas) de 20B offloadable en la capa 2 y una cabeza de Multi-Token Prediction (MTP) de 2B. El repositorio de prithivMLmods ofrece exclusivamente cuantizaciones GGUF del modelo base.

La arquitectura se organiza en 40 capas con un esquema de atencion hibrido que intercala Gated DeltaNet (atencion lineal) con Qwen Sparse Attention (QSA) a nivel de bloque, junto con 4 ramas de Gated Residual. Soporta una ventana de contexto nativa de 1.048.576 tokens, entradas de texto, imagen y video de escala horaria, y cuatro niveles de razonamiento controlables (`xhigh`, `high` por defecto, `low` y `off`).

Su relevancia actual radica en la combinacion de contexto ultralargo, eficiencia de tokens mediante MoE disperso y decodificacion especulativa integrada en los propios pesos (MTP), lo que lo orienta a flujos de trabajo agenticos de largo horizonte, generacion de codigo frontend/3D y trabajo de conocimiento. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion hibrida (Gated DeltaNet lineal + Qwen Sparse Attention por bloques), 40 capas, Gated Residual de 4 ramas, vision encoder y cabeza MTP |
| Parametros totales | 56.376.752.001 (incluye 35B nucleares, tabla de n-gramas de 20B y cabeza MTP de 2B) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | BF16, NVFP4, MXFP4_MOE, IQ3_M, IQ3_XS, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_K_M (MTP en Q8_0 para pesos Hyper-Connection y Q4_K para el resto de blk.40) |
| Idiomas soportados | en (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE dispersa con 256 expertos, de los cuales 8 enrutados mas 1 compartido se activan por token, resultando en 3B parametros activos sobre 35B nucleares. La innovacion estructural principal es la atencion hibrida: Gated DeltaNet (atencion lineal con estado recurrente) intercalada con Qwen Sparse Attention (QSA) a nivel de bloque, lo que permite manejar contextos de un millon de tokens con coste subcuadratico. Se complementa con 4 ramas de Gated Residual y una tabla de embeddings de n-gramas de 20B en la capa 2 que puede descargarse a CPU/almacenamiento (offload), reduciendo la presion sobre VRAM.

Incorpora una cabeza de Multi-Token Prediction (MTP) de 2B que actua como decodificacion especulativa integrada en los pesos, sin necesidad de un modelo borrador separado. El modelo es multimodal: incluye un vision encoder para entradas de imagen y video. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones del repositorio aplican calibracion mediante importance matrix (imatrix) y overrides de tipo de tensor para preservar la funcionalidad MTP en bits bajos.

## Capacidades

- Generacion de texto y razonamiento con cuatro niveles de pensamiento controlables (`xhigh`, `high`, `low`, `off`) y parametro `preserve_thinking`.
- Comprension de imagenes y video de escala horaria mediante el vision encoder (pipeline image-text-to-text).
- Generacion de codigo orientada a frontend, 3D y videojuegos.
- Flujos agenticos de largo horizonte y razonamiento multi-paso gracias al contexto de 1.048.576 tokens.
- Decodificacion especulativa nativa via MTP, que acelera la inferencia local sin modelo borrador externo.
- Soporte de KV cache en NVFP4 (cuantizacion-aware) para reducir memoria en contexto largo.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte dia uno en Transformers, vLLM, SGLang, TokenSpeed, llama.cpp, Ollama, Unsloth, mlx-vlm y LiteRT-LM.
- No se detalla en la informacion disponible soporte explicito de tool calling o function calling.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir bases de codigo enteras y responder preguntas de arquitectura o refactorizacion sin chunking, manteniendo coherencia entre ficheros.
- Agentes autonomos de largo horizonte: la ventana de contexto y el modo de pensamiento configurable permiten mantener estado de tareas multi-paso durante horas, con `preserve_thinking` para conservar trazas de razonamiento entre turnos.
- Generacion de codigo frontend y 3D: el modelo esta optimizado para este dominio segun la model card, integrandose en pipelines de CI/CD mediante llama-server o vLLM para generar y validar componentes.
- Procesamiento de video de larga duracion: el vision encoder admite video de escala horaria, util para resumen de reuniones, analisis de vigilancia o extraccion de eventos en grabaciones extensas.
- Trabajo de conocimiento con documentos masivos: ingesta de contratos, informes o expedientes de cientos de miles de tokens para extraccion y sintesis sin perdida de contexto.
- Despliegue local en estaciones de trabajo Blackwell: las cuantizaciones NVFP4 (46 GB) y MXFP4_MOE (42,5 GB) permiten ejecutar el modelo en RTX Pro 6000 o RTX 50-series con FP4, habilitando asistentes privados sin conexion.
- Atencion al cliente multi-turno: la ventana de contexto permite mantener historiales de conversacion muy largos y consultar bases de conocimiento extensas en la misma sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card afirma que el modelo supera a Qwen3.8-27B e Inkling 2 Mini en su clase, pero no aporta cifras concretas de MMLU, HumanEval, GSM8K ni otras metricas.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: BF16 113 GB; NVFP4 46 GB; MXFP4_MOE 42,5 GB; Q4_K_M 36,1 GB; IQ4_NL 32,1 GB; IQ4_XS 31 GB; Q4_0 32 GB; Q3_K_L 30,4 GB; Q3_K_M 28,9 GB; Q3_K_S 27,3 GB; IQ3_M 27,7 GB; IQ3_XS 26,7 GB.
- GPU recomendadas: NVIDIA Blackwell (B200, B300, RTX Pro 6000, RTX 50-series) para los formatos FP4; A100/H100 para BF16 o cuantizaciones de 4 bits.
- Cabe en GPU de consumo: las cuantizaciones IQ3_XS (26,7 GB) e IQ3_M (27,7 GB) caben en GPUs de 32 GB (RTX 5090); las de 4 bits (31-36 GB) requieren 48 GB o repartir entre GPU y RAM gracias al offload de la tabla de n-gramas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, vLLM, SGLang, TokenSpeed, Transformers, Unsloth, mlx-vlm, LiteRT-LM.
- Latencia y throughput: no disponibles en la informacion proporcionada; el MTP integrado y la atencion lineal reducen el coste por token en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B nucleares / 3B activos | 1.048.576 | Apache 2.0 | Pesos abiertos, GGUF, vLLM, SGLang |
| Qwen3.8-27B | 27B (no confirmado) | No disponible | No disponible | No disponible |
| Inkling 2 Mini | No disponible | No disponible | No disponible | No disponible |

La model card cita Qwen3.8-27B e Inkling 2 Mini como referencias de su clase, pero no aporta especificaciones ni resultados comparativos detallados. No se dispone de datos suficientes para una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Idioma: la model card solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni tasas de alucinacion.
- Sesgos: no se proporciona informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.
- Contexto: aunque la ventana es de 1.048.576 tokens, no se documenta la degradacion de calidad en contextos extremos (needle-in-a-haystack, etc.).
- Cuantizaciones de 3 bits: las variantes IQ3 y Q3 pueden degradar calidad; la model card recomienda IQ4_NL e IQ4_XS para equilibrio calidad/tamano.
- MTP en bits bajos: aunque se aplican overrides (Q8_0 en Hyper-Connection, Q4_K en el resto de blk.40) para preservar la decodificacion especulativa, su fidelidad en cuantizaciones agresivas no esta cuantificada.
- Formatos FP4: NVFP4 y MXFP4_MOE solo ofrecen ventaja en hardware Blackwell; en otras GPUs pueden no ser utilizables por el motor de inferencia.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Repositorio de 741,4 GB: el espacio en disco necesario para descargar todas las cuantizaciones es considerable.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero BF16: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.BF16.gguf
- Fichero NVFP4: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-NVFP4.gguf
- Fichero MXFP4_MOE: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.MXFP4_MOE.gguf
- Fichero IQ3_M: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.IQ3_M.gguf
- Fichero IQ3_XS: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.IQ3_XS.gguf
- Fichero IQ4_NL: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.IQ4_NL.gguf
- Fichero IQ4_XS: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.IQ4_XS.gguf
- Fichero Q3_K_L: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.Q3_K_L.gguf
- Fichero Q3_K_M: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.Q3_K_M.gguf
- Fichero Q3_K_S: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.Q3_K_S.gguf
- Fichero Q4_0: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.Q4_0.gguf
- Fichero Q4_K_M: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.Q4_K_M.gguf
