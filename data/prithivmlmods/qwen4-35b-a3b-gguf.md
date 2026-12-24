# prithivMLmods/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es el primer modelo de pesos abiertos de la serie Qwen4, publicado el 4 de diciembre de 2026 por el equipo Qwen de Alibaba. Se trata de un modelo multimodal de tipo Mixture-of-Experts (MoE) disperso que combina 35.000 millones de parametros en el nucleo, con 3.000 millones activados por token, junto con una tabla de embeddings de n-gramas (bigramas/trigramas) de 20.000 millones de parametros que puede descargarse a otra memoria, una cabeza de Multi-Token Prediction (MTP) de 2.000 millones y un codificador de vision. Segun los metadatos del repositorio, el total de parametros del checkpoint es de 56.376.690.560.

El modelo esta disenado para flujos agenticos de largo horizonte, programacion de frontend, 3D y videojuegos, y trabajo de conocimiento, con una ventana de contexto nativa de 1.048.576 tokens y cuatro niveles de razonamiento configurables (`xhigh`, `high` por defecto, `low` y `off`). Su relevancia actual radica en que ofrece pesos abiertos bajo licencia Apache 2.0 con soporte desde el primer dia en Transformers, vLLM, SGLang, llama.cpp, Ollama, Unsloth, mlx-vlm y LiteRT-LM.

Esta ficha corresponde a la cuantizacion GGUF publicada por el usuario prithivMLmods, que incluye variantes desde BF16 (113 GB) hasta IQ3_XS (26,7 GB), formato NVFP4 para NVIDIA Blackwell y una actualizacion especifica con soporte MTP para decodificacion especulativa integrada en los pesos. En el momento de la consulta acumulaba 114.664 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso multimodal, 40 capas, atencion hibrida (Gated DeltaNet linear attention + Qwen Sparse Attention/QSA), 4 ramas Gated Residual, MTP head y vision encoder |
| Parametros totales | 56.376.690.560 (metadatos Hub); nucleo declarado de 35B + 20B de tabla de embeddings n-grama + 2B de MTP |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | BF16, NVFP4, MXFP4_MOE, IQ3_M, IQ3_XS, IQ4_NL, IQ4_XS, Q3_K_L; overrides Q8_0/Q4_K en pesos MTP |
| Idiomas soportados | En (ingles) segun metadatos y model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base Qwen/Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un MoE disperso de 40 capas que intercala atencion lineal Gated DeltaNet con Qwen Sparse Attention (QSA) a nivel de bloque, apoyada en cuatro ramas de Gated Residual. El enrutado de expertos selecciona 8 expertos de 256 mas uno compartido, lo que explica que solo 3.000 millones de parametros esten activos por token frente a los 35.000 millones del nucleo. A esto se suma una tabla de embeddings de bigramas/trigramas de 20.000 millones de parametros en la capa 2 que puede descargarse a otra memoria, una cabeza MTP de 2.000 millones para prediccion multitoken y un codificador de vision que habilita entradas de texto, imagen y video de escala horaria.

En el plano de cuantizacion, la model card indica que se han aplicado overrides especificos de tipo de tensor y calibracion con matriz de importancia (imatrix) para preservar la fidelidad de salida y mantener operativo el MTP en cuantizaciones de baja precision: los pesos Hyper-Connection sensibles a la precision (salida `output_hc_down`, `output_hc_up` y capas Hyper-Connection de `blk.40`) se mantienen en Q8_0, mientras que el resto de pesos de `blk.40` (proyecciones de atencion, expertos MoE enrutados, experto compartido y `nextn.eh_proj`) se cuantizan a Q4_K. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento con cuatro niveles de control (`xhigh`, `high` por defecto, `low`, `off`) y opcion `preserve_thinking`.
- Comprension de imagen y video (pipeline `image-text-to-text`), con codificador de vision integrado.
- Programacion de frontend, 3D y videojuegos, segun los casos objetivo declarados por el autor.
- Flujos agenticos de largo horizonte gracias a la ventana de 1.048.576 tokens.
- Razonamiento multitoken mediante la cabeza MTP, util para decodificacion especulativa.
- Capacidad multilingue limitada al ingles segun los metadatos (`language: en`).
- No se documenta en la informacion disponible soporte explicito de tool calling o function calling.

## Casos de uso

- Agentes de codigo de largo horizonte: la ventana de 1M tokens permite mantener en contexto repositorios completos y trazas largas de edicion, mientras el MTP acelera la generacion en bucle.
- Programacion de frontend, 3D y videojuegos: el modelo declara estar optimizado para estas tareas y puede integrarse en asistentes de IDE o pipelines de generacion de assets.
- Analisis de video de escala horaria: el codificador de vision y la ventana larga permiten resumir o responder preguntas sobre grabaciones extensas.
- Atencion al cliente automatizada: conversaciones multiturno con historial extenso gracias al contexto nativo de 1.048.576 tokens.
- Despliegue local en estaciones de trabajo con GPU consumer: las variantes IQ4_XS (31 GB) e IQ3_M (27,7 GB) permiten ejecutar el modelo con llama.cpp u Ollama en equipos de gama alta.
- Inferencia acelerada en NVIDIA Blackwell: la variante NVFP4 (46 GB) y MXFP4_MOE (42,5 GB) estan pensadas para maximizar el rendimiento en GPU SM120/B200/B300.
- Procesado de documentos extensos con imagenes: combinacion de texto e imagen en un unico pipeline `image-text-to-text` para extraccion y resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma de forma cualitativa que el modelo supera a Qwen3.8-27B e Inkling 2 Mini en su clase, sin cifras concretas.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: BF16 113 GB; NVFP4 46 GB; MXFP4_MOE 42,5 GB; IQ4_NL 32,1 GB; IQ4_XS 31 GB; Q3_K_L 30,4 GB; IQ3_M 27,7 GB; IQ3_XS 26,7 GB.
- GPU recomendadas: NVIDIA Blackwell (B200, B300, RTX Pro 6000, arquitectura SM120/GB202) para las variantes NVFP4 y MXFP4_MOE; para BF16 se requiere un nodo multi-GPU de gama alta.
- Compatibilidad con GPU consumer: las variantes de 3 y 4 bits (26,7-32,1 GB) son las unicas plausibles en GPU consumer de 32-48 GB; con 24 GB no cabe el modelo completo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, vLLM, SGLang, TokenSpeed, Transformers, Unsloth, mlx-vlm y LiteRT-LM.
- Latencia y throughput: no disponible en la informacion proporcionada; se espera aceleracion por decodificacion especulativa MTP, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B nucleo (3B activos), 56,4B totales en checkpoint | 1.048.576 | Apache 2.0 | Pesos abiertos, GGUF y safetensors | Declarado superior a Qwen3.8-27B e Inkling 2 Mini (sin cifras) |
| Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | Referencia negativa citada por el autor |
| Inkling 2 Mini | no disponible | no disponible | no disponible | no disponible | Referencia negativa citada por el autor |

Los datos de los modelos comparables no aparecen detallados en la informacion proporcionada, por lo que la comparativa se limita a la mencion cualitativa de la model card.

## Limitaciones y advertencias

- Idiomas: la model card y los metadatos solo declaran ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni tasas de alucinacion.
- Cuantizacion: las variantes de 3 bits (IQ3_M, IQ3_XS) degradan la calidad; la model card recomienda IQ4_NL o IQ4_XS para el mejor equilibrio.
- MTP: la decodificacion especulativa integrada depende de que el motor de inferencia soporte la extension MTP del GGUF; en motores sin soporte se pierde la aceleracion.
- NVFP4 y MXFP4_MOE requieren hardware NVIDIA Blackwell; en otras GPU no ofrecen ventaja.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Pesos Hyper-Connection y MTP mantenidos a Q8_0/Q4_K: modificar estas capas manualmente puede romper la fidelidad de salida.
- No se documenta soporte de tool calling ni de agentes con llamadas a funciones, pese al enfoque agentico declarado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivo BF16 (MTP Update 2026-12-07): https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-GGUF-MTP-Update-2026-12-07/Qwen4-35B-A3B.BF16.gguf
- Archivo NVFP4: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-GGUF-MTP-Update-2026-12-07/Qwen4-35B-A3B-NVFP4.gguf
- Archivo MXFP4_MOE: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.MXFP4_MOE.gguf
- Archivo IQ3_M: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.IQ3_M.gguf
- Archivo IQ3_XS: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.IQ3_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.IQ4_NL.gguf
- Archivo IQ4_XS: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.IQ4_XS.gguf
- Archivo Q3_K_L: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B.Q3_K_L.gguf
