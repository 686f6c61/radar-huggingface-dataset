# Xylolabs/MiniCPM5-15B-A2.5B-GGUF

## Resumen

MiniCPM5-15B-A2.5B-GGUF es la version cuantizada en formato GGUF de MiniCPM5-15B-A2.5B, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso desarrollado por OpenBMB y distribuido en Hugging Face por Xylolabs. El modelo original cuenta con 15.002.556.640 parametros totales y, segun la nomenclatura del nombre, aproximadamente 2.5B parametros activos por token, lo que lo situa en la categoria de modelos eficientes para despliegue en dispositivo (on-device agents).

El modelo esta orientado a agentes locales en telefonos y PC, con compatibilidad declarada con arneses de agente como Codex, Claude Code, DeepSeek Harness y WorkBuddy, y capacidades de agente general y de codigo. La relevancia de esta ficha radica en que Xylolabs publica una matriz completa de cuantizaciones GGUF (desde Q8_0 de 15.972 GB hasta MIX-IQ1_M de 3.941 GB) con metricas de divergencia KL frente al BF16, lo que permite elegir el compromiso tamano-calidad de forma cuantitativa.

La ficha se centra en la version GGUF para llama.cpp, no en los pesos originales del modelo base. El repositorio ocupa 170.2 GB e incluye multiples ficheros de cuantizacion; la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, familia MiniCPM5 |
| Parametros totales | 15.002.556.640 (aprox. 15B) |
| Parametros activos | aprox. 2.5B (segun nomenclatura A2.5B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa -c 32768) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-IQ4_NL, MIX-Q4_K_M, MIX-Q4_K_S, MIX-IQ4_XS, MIX-Q3_K_L, MIX-IQ3_M, MIX-Q3_K_M, MIX-IQ3_S, MIX-Q3_K_S, MIX-IQ3_XS, MIX-IQ3_XXS, MIX-IQ2_M, MIX-IQ2_S, MIX-IQ2_XS, MIX-IQ2_XXS, MIX-IQ1_M |
| Idiomas soportados | no disponible (la model card del base enlaza version en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture-of-Experts disperso de la serie MiniCPM5. El modelo base es `openbmb/MiniCPM5-15B-A2.5B`, con 15.002.556.640 parametros totales y aproximadamente 2.5B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 15B. Esta version GGUF es una cuantizacion del modelo base instruction-tuned, generada por Xylolabs con el metodo de cuantizacion mixta (prefijo MIX-) y con ficheros de importancia (tag `imatrix` en el Hub).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card del base menciona el MiniCPM Tech Report (arXiv:2506.07900) y un segundo identificador arXiv:2602.09003, que son las referencias donde se documentarian estos detalles. Xylolabs publica metricas de divergencia KL (WikiText-2, chat y held-out) frente al BF16 GGUF para cada cuantizacion, lo que constituye la innovacion tecnica principal de esta publicacion: una evaluacion cuantitativa de la perdida de calidad por nivel de compresion.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico avanzado: la model card del base declara certificacion de medalla de oro en el CMO 2026 (123/126) y una autoevaluacion de 32 puntos en el IMO 2026, por encima del corte de medalla de oro de 29.
- Capacidades de agente general y de agente de codigo, con compatibilidad declarada con Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Ejecucion local en dispositivo (telefonos y PC) mediante llama.cpp.
- Capacidades multilingues: no disponible en detalle; la model card del base ofrece documentacion en ingles y chino.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada; el pipeline es solo de texto.

## Casos de uso

- Agente de codigo local en portatil: el modelo puede ejecutarse con llama.cpp (`llama-cli -m MiniCPM5-15B-A2.5B-MIX-Q4_K_M.gguf -c 32768 -ngl 99 --min-p 0`) con unos 9.617 GB de pesos en Q4_K_M, encajando en GPU de consumo de 12-16 GB y ofreciendo un agente de codigo sin enviar codigo propietario a la nube.
- Asistente personal en dispositivo movil: con cuantizaciones IQ2 (4.444-5.579 GB) o IQ3 (6.395-7.500 GB) el modelo cabe en memoria unificada de telefonos de gama alta y PC ligeros, manteniendo datos privados en local.
- Razonamiento matematico asistido: para resolucion de problemas de competicion y explicaciones paso a paso, aprovechando el rendimiento declarado en CMO/IMO 2026; se usaria en Q5_K_M o Q6_K para preservar la precision numerica.
- Atencion al cliente automatizada multi-turno: con contexto de 32.768 tokens en el ejemplo de ejecucion, el modelo puede gestionar conversaciones largas con historial extenso en local, sin coste de API.
- Integracion en pipelines de CI/CD para revision de codigo: el modelo puede invocarse desde scripts con llama.cpp o servidores compatibles con la API de OpenAI (tag `endpoints_compatible`) para revisiones y sugerencias de parche.
- Evaluacion de compromiso calidad-tamano en produccion: la tabla de KL por cuantizacion permite a un equipo elegir, por ejemplo, MIX-Q4_K_M (9.617 GB, KL medio de WikiText-2 0.021845, answer check 6/6) frente a MIX-Q3_K_M (7.322 GB, KL 0.078045, answer check 5/6) segun la memoria disponible.
- Despliegue en entornos sin GPU: con cuantizaciones IQ2/IQ3 y llama.cpp en CPU, el modelo puede servir tareas de agente de baja concurrencia en servidores modestos.

## Benchmarks y rendimiento

La model card proporciona metricas de divergencia KL frente al BF16 GGUF (no benchmarks de tareas estandar como MMLU o HumanEval). Se reproducen los datos disponibles:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Answer check |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 15.972 GB | 0.007007 | 0.006021 | 0.007679 | 6/6 |
| MIX-Q6_K | 12.680 GB | 0.008048 | 0.006247 | 0.008928 | 6/6 |
| MIX-Q5_K_M | 11.344 GB | 0.010731 | 0.007603 | 0.011200 | 6/6 |
| MIX-Q5_K_S | 10.876 GB | 0.011675 | 0.008740 | 0.013217 | 6/6 |
| MIX-IQ4_NL | 9.617 GB | 0.023991 | 0.015185 | 0.023468 | 6/6 |
| MIX-Q4_K_M | 9.617 GB | 0.021845 | 0.013910 | 0.021136 | 6/6 |
| MIX-Q4_K_S | 9.177 GB | 0.026359 | 0.018090 | 0.028794 | 4/6 |
| MIX-IQ4_XS | 8.752 GB | 0.029879 | 0.020034 | 0.032484 | 5/6 |
| MIX-Q3_K_L | 7.500 GB | 0.072477 | 0.044586 | 0.069455 | 6/6 |
| MIX-IQ3_M | 7.365 GB | 0.077626 | 0.047075 | 0.074621 | 6/6 |
| MIX-Q3_K_M | 7.322 GB | 0.078045 | 0.047920 | 0.076417 | 5/6 |
| MIX-IQ3_S | 7.032 GB | 0.087396 | 0.058277 | 0.102415 | 5/6 |
| MIX-Q3_K_S | 7.163 GB | 0.086076 | 0.053972 | 0.092903 | 6/6 |
| MIX-IQ3_XS | 6.560 GB | 0.121831 | 0.070293 | 0.117128 | 4/6 |
| MIX-IQ3_XXS | 6.395 GB | 0.121970 | 0.083038 | 0.141276 | 4/6 |
| MIX-IQ2_M | 5.579 GB | 0.216634 | 0.138380 | 0.224433 | 5/6 |
| MIX-IQ2_S | 5.045 GB | 0.310208 | 0.225442 | 0.361931 | 4/6 |
| MIX-IQ2_XS | 4.843 GB | 0.360971 | 0.256605 | 0.409043 | 4/6 |
| MIX-IQ2_XXS | 4.444 GB | 0.470729 | 0.338806 | 0.514767 | 4/6 |
| MIX-IQ1_M | 3.941 GB | 0.805248 | 0.667559 | 0.873925 | 3/6 |

Ademas, la model card del modelo base declara una puntuacion de 11 en el AA-Index, primer puesto entre modelos de menos de 20B, y superioridad en capacidad global frente a Qwen3.6-35B-A3B con menos de la mitad de parametros totales. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto KV. Con contexto de 32.768 tokens y Q4_K_M (9.617 GB) se necesitan del orden de 11-13 GB de VRAM; con Q8_0 (15.972 GB) en torno a 18-20 GB; con IQ2_M (5.579 GB) en torno a 7-8 GB.
- GPU recomendadas: para Q8_0 o Q6_K, GPU de 24 GB (RTX 4090, RTX 3090, A10G); para Q4_K_M, GPU de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4060 Ti 16 GB); para IQ3/IQ2, GPU de 8 GB (RTX 3060 8 GB, RTX 4060).
- Cabe en GPU de consumo: si, en toda la gama RTX 30/40 con la cuantizacion adecuada; en Q4_K_M cabe en RTX 3060 12 GB y RTX 4070.
- Opciones de despliegue: llama.cpp (requiere b12847 o superior segun la model card), servidor compatible con la API de OpenAI (tag `endpoints_compatible`), y cualquier runtime que consuma GGUF (por ejemplo, Ollama o LM Studio, aunque no se mencionan explicitamente en la informacion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El tag `imatrix` indica que las cuantizaciones se generaron con matrices de importancia para mejorar la calidad a bajos bits.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (GGUF, esta ficha) | 15B | aprox. 2.5B | no disponible (ejemplo usa 32.768) | Apache 2.0 | Hugging Face, GGUF para llama.cpp |
| Qwen3.6-35B-A3B | 35B | aprox. 3B | no disponible | no disponible | citado como rival en la model card |
| Qwen3.5-35B-A3B | 35B | aprox. 3B | no disponible | no disponible | citado como rival en la model card |

Segun la model card del base, MiniCPM5-15B-A2.5B supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parametros totales, y ocupa el primer puesto del AA-Index entre modelos de menos de 20B. No se dispone de datos de contexto, licencia ni benchmarks detallados de los modelos Qwen citados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alulcinacion: no se documenta una evaluacion especifica; como todo LLM, existe riesgo, especialmente en cuantizaciones IQ2 e IQ1, donde la divergencia KL frente al BF16 supera 0.2-0.8 y el answer check baja a 3/6-5/6.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en la informacion disponible; el ejemplo de ejecucion usa 32.768 tokens. Los idiomas soportados no estan listados; la documentacion del base esta en ingles y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; se deben conservar LICENSE y NOTICE.
- Caveats para produccion: las cuantizaciones por debajo de Q4_K_M degradan notablemente la fidelidad (KL de WikiText-2 pasa de 0.021845 en Q4_K_M a 0.078045 en Q3_K_M y 0.216634 en IQ2_M); MIX-Q4_K_S e IQ4_XS obtienen 4/6 y 5/6 en answer check, por lo que no son recomendables para tareas sensibles a la precision. Requiere llama.cpp b12847 o superior. El repositorio ocupa 170.2 GB, lo que exige espacio en disco considerable si se descargan todas las cuantizaciones.
- El modelo es una cuantizacion de terceros (Xylolabs) del modelo base de OpenBMB; la calidad final depende tanto del base como del proceso de cuantizacion.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-15b-a2.5b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MiniCPM Tech Report (arXiv:2506.07900): https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- README en chino del base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/main/README-cn.md
- BENCHMARKS.md (top-1 agreement): https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-GGUF/blob/main/accuracy-by-size.csv
