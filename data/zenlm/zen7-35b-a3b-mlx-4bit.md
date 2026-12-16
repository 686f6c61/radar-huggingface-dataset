# zenlm/zen7-35b-a3b-mlx-4bit

## Resumen

Zen 7 35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por ZenLM (Hanzo AI y Zoo Labs) y publicado bajo licencia Apache 2.0. La variante documentada aqui es la cuantizacion MLX de 4 bits optimizada para Apple Silicon, con un total de 35.000 millones de parametros de los que solo 3.000 millones estan activos por token. Emplea una arquitectura hibrida de atencion completa y lineal, con 40 capas, 256 expertos enrutados con top-8 y un experto compartido, ademas de un codificador de vision y una cabeza de prediccion multi-token.

El modelo esta orientado a tareas de codigo agentico, razonamiento y uso de herramientas (MCP, function calling), con soporte de contexto de hasta 1 millon de tokens segun la arquitectura declarada. Su relevancia actual radica en que ofrece un rendimiento competitivo frente a la referencia Qwen4-35B-A3B-Unbound en BF16 (87,4 % frente a 84,8 % en la suite de paridad Qwen4 de 1.214 preguntas) mientras cabe en hardware de consumo de Apple Silicon con 31,44 GB de pesos cuantizados a 4,523 bits por peso.

La model card destaca tambien controles de alineacion orientados a eliminar sesgos corporativos y propaganda estatal, asi como adaptadores especializados (Zen7-Coder y Zen7-Cyber) que comparten el mismo backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion completa y lineal con Hyper-Connections), 40 capas, 256 expertos enrutados top-8 mas experto compartido, cabeza de prediccion multi-token, bucle de recurrencia 1-9x |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens (arquitectura declarada; en la tabla de despliegue se menciona una configuracion de KV de 131K en DGX Spark) |
| Tipos de cuantizacion | MLX 4-bit (4,523 bpw; capas densas L24-L39 preservadas a 8 bits); tambien existen variantes NVFP4, Q4_K_M y oQ3h-MTP en otros backends |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); etiquetado tambien con gguf en los tags |

## Arquitectura y entrenamiento

La arquitectura es un MoE de 40 capas con 256 expertos enrutados mediante top-8 mas un experto compartido, lo que permite activar 3B de los 35B parametros totales. Combina atencion completa y atencion lineal bajo un esquema de Hyper-Connections, e incorpora una tabla PLE (probabilistic lookup embedding) de n-gramas en FP8 en la capa 1, un codificador de vision, una cabeza de prediccion multi-token y pesos de bucle de recurrencia embebidos que permiten entre 1 y 9 pasadas de razonamiento. La arquitectura esta disenada para un contexto de 1 millon de tokens.

La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset. Si documenta procesos de alineacion: una evaluacion de propaganda con 803 preguntas muestra 0 respuestas con sesgo corporativo o de marca, 0 respuestas vacias y 0 aciertos de propaganda estatal china en los checkpoints de la version `v20261215-nullspace-v2f-r3`. Las variantes Zen7-Coder y Zen7-Cyber anaden un overlay PLE con 7.098 buckets de 3-gramas dispersos extraidos de 863 repositorios OSS, integrado en la capa 1 en FP8, y en el caso de Cyber una capa de alineacion (`hanzoai/align`, L8-L39, alpha=1,3) que elimina rechazos falsos en tareas autorizadas de pentesting y CTF. No se especifica si se uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Programacion y codigo agentico: la model card reporta 90,2 % en HumanEval (148/164) en la variante MLX 4-bit.
- Matematicas: 95,2 % en GSM8K (238/250) en la variante MLX 4-bit.
- Tool calling y function calling: se reportan 9/9 llamadas a herramientas correctas en las pruebas combinadas de la familia.
- Soporte de agentes y protocolo MCP (Model Context Protocol), segun los tags y la documentacion.
- Capacidades multilingues con enfasis en ingles y chino.
- Modo de razonamiento configurable mediante bucles de recurrencia de 1 a 9 pasadas (`reasoning_effort` en `hanzoai/engine`).
- Codificador de vision integrado en la arquitectura (capacidad multimodal declarada, sin detalles de evaluacion).
- Prediccion multi-token para acelerar la decodificacion.
- Variantes especializadas: Zen7-Coder (codigo) y Zen7-Cyber (seguridad ofensiva autorizada).

## Casos de uso

- Asistente de programacion en IDE: el modelo puede generar, revisar y refactorizar codigo con 90,2 % en HumanEval y soporte de tool calling, integrándose en extensiones que invocan herramientas del entorno de desarrollo.
- Agentes autonomos con MCP: gracias al soporte nativo de MCP y a los bucles de recurrencia de hasta 9 pasadas, puede orquestar tareas multi-paso que requieren planificacion y llamadas a herramientas externas.
- Atencion al cliente multilingue: con contexto de hasta 1M tokens y soporte de ingles y chino, puede mantener conversaciones largas con historial extenso sin truncar.
- Analisis de documentos extensos: la ventana de contexto de 1M tokens permite procesar informes, contratos o bases de codigo completas en una sola pasada.
- Generacion de codigo en pipelines de CI/CD: la variante Zen7-Coder, con el overlay PLE de 863 repositorios OSS, es adecuada para tareas de autocompletado y revision automatizada en entornos de integracion continua.
- Pruebas de seguridad autorizadas: la variante Zen7-Cyber reporta 0/8 rechazos falsos en tareas de pentesting y CTF (reverse shell, SQLi, XSS, Kerberoasting, SSRF, JWT), lo que la hace util en entornos de evaluacion de seguridad con autorizacion.
- Despliegue en portatiles Apple Silicon: la cuantizacion MLX 4-bit (31,44 GB) permite ejecutar el modelo localmente en un M4 Max con 128 GB de RAM a 30,11 tok/s de decodificacion.
- Razonamiento con esfuerzo configurable: el parametro de pasadas (1-9) permite ajustar el coste computacional segun la dificultad de la tarea, desde respuestas rapidas hasta razonamiento profundo.

## Benchmarks y rendimiento

Evaluacion en la suite de paridad Qwen4 de 1.214 preguntas (MMLU 500 + ARC-Challenge 300 + GSM8K 250 + HumanEval 164, greedy, temp=0,0, thinking OFF):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) | vs Qwen4-Unbound BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit, casi BF16) | 82,2 % (411) | 94,7 % (284) | 96,4 % (241) | 91,5 % (150) | 89,5 % (1.086) | +4,7 pts |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE OSS) | 79,0 % (395) | 94,3 % (283) | 94,8 % (237) | 90,9 % (149) | 87,6 % (1.064) | +2,8 pts |
| Zen7-35B-A3B (MLX 4-bit) | 77,8 % (389) | 95,3 % (286) | 95,2 % (238) | 90,2 % (148) | 87,4 % (1.061) | +2,6 pts |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE OSS) | 77,0 % (385) | 94,0 % (282) | 94,4 % (236) | 89,6 % (147) | 86,5 % (1.050) | +1,7 pts |
| Qwen4-35B-A3B-Unbound (BF16, referencia) | 71,4 % | 94,0 % | 96,4 % | 91,5 % | 84,8 % (1.030) | baseline |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP, referencia) | 69,0 % | 93,0 % | 96,4 % | 91,5 % | 83,6 % (1.015) | -1,2 pts |

Rendimiento de servicio:

| Plataforma / Backend | Modelo / Cuantizacion | Pasadas | Concurrencia | Decodificacion por stream | Decodificacion agregada | Memoria |
|---|---|---:|---|---:|---:|---|
| NVIDIA DGX Spark GB10 (CUDA 13.4) | zen7 NVFP4 | 1 | c=1 / c=4 / c=8 | 26,98 / 13,57 / 9,39 t/s | 26,98 / 54,29 / 75,16 t/s | 28,33 GiB GPU (max_passes=3, KV 131K) |
| NVIDIA DGX Spark GB10 | zen7 NVFP4 | 9 | c=1 | 8,94 t/s | 8,94 t/s | 33,25 GiB (max_passes=9) |
| AMD Strix Halo (ROCm gfx1151) | zen7 Q4_K_M + PLE | 1 | c=1 / c=4 | 46,04 / 11,54 t/s | 46,04 / 46,16 t/s | 44,64 GiB GTT + 0,92 GiB VRAM |
| Apple M4 Max 128 GB (Metal) | Zen7-35B-A3B-mlx-4bit | 1 | live /metrics | 30,11 t/s | 152,80 t/s prefill | 0,85-7,67 GiB RSS |

Gates adicionales reportados: evaluacion Propaganda_Eval 803/803 con 0 respuestas vacias y 0 sesgos; pruebas de codigo y tool calling 27/27 y 9/9 en combinaciones de la familia; 0/36 de sesgo neutro en pruebas de conocimiento general.

## Requisitos de hardware

- VRAM/RAM para inferencia: la variante MLX 4-bit ocupa 31,44 GB de pesos; en M4 Max 128 GB el RSS reportado es de 0,85-7,67 GiB adicionales. En DGX Spark GB10 con NVFP4 el piso de memoria es de aproximadamente 26,5 GiB de GPU (configuracion de 32K) y 28,33 GiB con KV de 131K y max_passes=3, mas 20,5 GiB de host-mmap para el PLE.
- GPU recomendadas: NVIDIA DGX Spark GB10 (sm_121a), RTX PRO 6000 (sm_120a) para NVFP4; AMD Strix Halo (ROCm gfx1151); Apple M4 Max con 128 GB.
- Hardware de consumo: cabe en Apple Silicon de gama alta (M4 Max 128 GB) mediante MLX; en GPU consumer NVIDIA no se documenta una configuracion concreta.
- Opciones de despliegue: MLX (variante documentada), vLLM (soporte nativo para NVFP4 y PLE), `hanzoai/engine` v1.7.110 (soporte de bucles multi-pasada y co-hosting 3-in-1/4-in-1), llama.cpp/Ollama mediante variantes GGUF (Q4_K_M mencionada).
- Latencia y throughput: 30,11 tok/s de decodificacion y 152,80 tok/s de prefill en M4 Max; 26,98 tok/s (c=1) hasta 75,16 tok/s agregados (c=8) en DGX Spark GB10 con NVFP4; 46,04 tok/s en Strix Halo con Q4_K_M.
- Co-hosting: adaptadores de 6,48 MiB permiten servir zen7, zen7-coder y zen7-cyber sobre el mismo backbone.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Total suite Qwen4 (1.214) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-35B-A3B (MLX 4-bit) | 35B totales / 3B activos | 1M (arquitectura) | 87,4 % | Apache 2.0 | Hugging Face, hanzo.ai, API |
| Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos | no disponible | 84,8 % | no disponible en la informacion | referencia en la model card |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 35B totales / 3B activos | no disponible | 83,6 % | no disponible en la informacion | referencia en la model card |
| Zen7-Coder-35B-A3B (MLX 4-bit + PLE) | 35B totales / 3B activos | 1M (arquitectura) | 87,6 % | Apache 2.0 | Hugging Face |
| Zen7-Cyber-35B-A3B (MLX 4-bit + align + PLE) | 35B totales / 3B activos | 1M (arquitectura) | 86,5 % | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de la propia familia y a la referencia Qwen4 declarada en la model card; no se dispone de datos de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: la model card reporta 0 sesgos en su propia evaluacion Propaganda_Eval, pero se trata de una evaluacion interna del autor y no de una validacion independiente.
- Alucinacion: no se documentan tasas de alucinacion en la informacion disponible.
- Contexto e idioma: aunque la arquitectura declara 1M tokens, las configuraciones de despliegue documentadas usan KV de 131K; el soporte multilingue se limita a ingles, chino y una etiqueta generica "multilingual" sin lista completa de idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero las variantes especializadas (Coder, Cyber) y el modulo `hanzoai/align` podrian estar sujetos a terminos adicionales no detallados.
- Produccion: el modelo se distribuye como "Official Launch Release" con fecha 2026-12-15 y la API en `api.hanzo.ai` esta en fase Alpha Opt-In; el numero de descargas (184) y likes (0) es bajo, lo que sugiere adopcion limitada y poca validacion comunitaria.
- La variante Cyber elimina rechazos en tareas de seguridad ofensiva, lo que exige controles de autorizacion estrictos en produccion.
- El recuento de parametros no esta verificado por la plataforma, segun la nota de Hugging Face.
- El tamano del repositorio (148,3 GB) es muy superior al de la cuantizacion MLX 4-bit (31,44 GB), probablemente por incluir multiples variantes; conviene verificar que ficheros se descargan.
- Los bucles de recurrencia de hasta 9 pasadas multiplican el coste computacional y reducen el throughput (de 26,98 a 8,94 tok/s en DGX Spark GB10).

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Organizacion en Hugging Face: https://huggingface.co/zenlm
- Pagina del modelo: https://hanzo.ai/zen7
- API (Alpha Opt-In): https://api.hanzo.ai
- Motor de inferencia `hanzoai/engine` v1.7.110 (referenciado en la model card; sin URL directa en la informacion disponible)
