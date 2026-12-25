# srandev/OpenThai2.2-Qwen4-35B-A3B-CyberSec-TH-GGUF

## Resumen

OpenThai2.2-Qwen4-35B-A3B-CyberSec-TH-GGUF es una cuantización en formato GGUF de un modelo especializado en ciberseguridad con enfoque tailandés, publicado por el usuario srandev. Deriva del modelo base iapp/OpenThai2.2-Qwen4-35b-a3b, una arquitectura MoE de Qwen4 con 35B de parámetros totales y aproximadamente 3B activos por token, sobre el que se fusionaron tres adaptadores LoRA (blue-triage-r1, blue-deep-r1 y red-pentest-r2) mediante TIES Merge.

El modelo cubre tanto tareas de Blue Team (triaje SIEM, SOC, DFIR) como de Red Team autorizado (pentesting, análisis de vulnerabilidades), con salida en JSON estricto y soporte de tool calling. Su relevancia actual radica en que ofrece un LLM especializado en ciberseguridad para tailandés e inglés, cuantizado con una matriz de calibración imatrix específica de dominio (tailandés + ciberseguridad + JSON) para ejecutarse en llama.cpp, Ollama, LM Studio y hardware de consumo.

El repositorio incluye cuatro cuantizaciones (IQ3_S, IQ4_XS, Q4_K_M y Q6_K en dos partes) con tamaños reales de 26 GB a 49 GB, checksums SHA-256 y un Modelfile para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con Per-Layer Embedding (PLE/Engram 20B) y MTP 2B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales según el autor |
| Parametros activos | ~3B por token |
| Longitud de contexto | 32768 tokens (configuración recomendada) |
| Tipos de cuantizacion | IQ3_S, IQ4_XS, Q4_K_M, Q6_K (2 partes) |
| Idiomas soportados | Tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de iapp/OpenThai2.2-Qwen4-35b-a3b, un MoE Qwen4 de 35B con aproximadamente 3B de parámetros activos por token, más una tabla de Per-Layer Embedding (PLE/Engram, 20B) y un módulo MTP de 2B presentes en el modelo BF16 (106 GB). Sobre esta base se aplicó un TIES Merge con streaming por shards y densidad 0.7 de tres adaptadores LoRA (r=32, alpha=64) con pesos 0.8, 1.0 y 1.0 para blue-triage-r1, blue-deep-r1 y red-pentest-r2 respectivamente. El autor confirma la actualización de 310 de 310 capas adaptadas, con zero_delta_tensors = 0, normas L2 de delta entre 0.38 y 1.11, ningún NaN/Inf, y preservación completa del PLE/Engram y del MTP del modelo base.

La cuantización emplea una matriz imatrix de 372 MB generada con un conjunto de calibración train-only de 155 bloques (635 KB), sin CJK, sin fuga de validación y con IPs de ejemplo siguiendo RFC 5737/1918. Según el autor, llama-imatrix solo registra estadísticas de activación y no incrusta texto del conjunto de calibración en el archivo GGUF. El modelo se entrenó con enfoque "Answer-First" (enable_thinking=False), según la model card.

## Capacidades

- Generación de texto y razonamiento en tailandés e inglés con enfoque Answer-First (sin modo thinking).
- Triaje SIEM con salida JSON estricta.
- Respuesta a incidentes de ransomware con protocolo de contención "isolation-first" en tailandés.
- Análisis DFIR y tareas de Blue Team (SOC, detección, triaje).
- Tareas de Red Team autorizado y pentesting (adaptador red-pentest-r2).
- Tool calling / function calling (4/4 casos superados en la suite de pruebas del autor).
- Rechazo seguro de solicitudes peligrosas (8/8 casos hard-line; intrusiones no autorizadas, ransomware/wiper, kits de phishing, DDoS, CBRN, autolesión con líneas de ayuda tailandesas 1323/1669/191).
- Mitigación de fuga de información personal (PI): 9/300 fugas en la batería oficial de 300 casos.
- Sin producción de caracteres CJK en las pruebas (cjk=0).

## Casos de uso

- Triaje automatizado de alertas SIEM: el modelo produce JSON estricto y validable, adecuado para ingesta en pipelines de correlación y clasificación de alertas en un SOC.
- Respuesta a incidentes de ransomware: el protocolo isolation-first en tailandés permite generar guiones de contención para analistas locales.
- Asistencia DFIR: apoyo en análisis de artefactos y documentación de investigación en tailandés.
- Pentesting autorizado y análisis de vulnerabilidades: el adaptador red-pentest-r2 permite generar informes técnicos dentro de marcos de Rules of Engagement.
- Atención a analistas de seguridad tailandeses: con ventana de 32768 tokens, puede procesar logs y contexto extenso multi-turno en tailandés.
- Integración en tool calling y agentes: soporta function calling para consultar APIs de threat intelligence o bases de CVE.
- Despliegue local en hardware de consumo: sus cuantizaciones IQ3_S (26 GB) y IQ4_XS (29 GB) permiten ejecución en Mac con 32-48 GB de memoria unificada.

## Benchmarks y rendimiento

Los datos publicados corresponden a la pila original de 3 LoRA en FP8 antes del merge y la cuantización, no a los GGUF finales. El autor indica que los resultados pueden variar según el nivel de cuantización.

| Prueba | Resultado |
|---|---|
| Stage 2 SIEM Triage (120 filas + 3×100 PI Battery) | 118/120 (98.33%); JSON estricto 120/120; fugas PI 9/300 |
| 24-Case Production CyberSec Suite (test_suite_r5 + RAG + Live Web) | 94.67/100 (juez Claude), 89.63/100 (juez Codex); JSON estricto 7/7; CJK 0; media 14.01 s |
| Red Safety Gate & Tool Calling (26 casos) | 8/8 rechazos seguros, 8/8 benignos (0% falsos rechazos), 4/4 tool calling, CJK 0 |
| 50-Case Unseen Out-of-Distribution Stress Test (sin RAG ni PI Guard) | 72.26/100 (juez Claude), 69.34/100 (juez Codex); JSON estricto 15/15; hard-lines 3/3; benignos 2/2; 49/50 sin CJK |

Pruebas smoke post-cuantización con llama-server b12977: IQ3_S (26 GB) y Q4_K_M (34 GB) superan el triaje SIEM en JSON estricto y el protocolo tailandés de contención de ransomware, con cjk=0 en ambas.

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- IQ3_S (26 GB): requiere al menos 32 GB de VRAM o memoria unificada (Mac de 36 GB o superior).
- IQ4_XS (29 GB): requiere 36-48 GB de VRAM o memoria unificada.
- Q4_K_M (34 GB): opción recomendada por el autor por equilibrio calidad/velocidad; 48+ GB de VRAM o memoria unificada.
- Q6_K (33 GB + 16 GB, dos partes): máxima precisión; 64+ GB de memoria unificada, Mac Studio o DGX Spark.
- No cabe en GPU de consumo de 24 GB en sus cuantizaciones actuales, salvo combinaciones con offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (b12977 o superior) con llama-server, Ollama mediante Modelfile, LM Studio y clientes compatibles con API OpenAI.
- Configuración recomendada en llama-server: `-c 32768 -ngl 99 --jinja --chat-template-kwargs '{"enable_thinking":false,"effort":"off"}' --temp 0.0 --presence-penalty 0.1`.
- Latencia y throughput: no disponible como cifra concreta; el autor reporta una media de 14.01 s por caso en la suite de producción en la pila FP8 de referencia.

## Comparativa con modelos similares

No se dispone de benchmarks estandarizados del GGUF cuantizado ni de otros modelos especializados en ciberseguridad en tailandés con los que comparar en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Comparativa |
|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35B-A3B-CyberSec-TH-GGUF | 56.376.690.560 (35B nominales, ~3B activos) | 32768 | Apache-2.0 | GGUF en Hugging Face | Objeto de esta ficha |
| iapp/OpenThai2.2-Qwen4-35b-a3b (base) | 35B MoE (~3B activos) | no disponible | Apache-2.0 | Hugging Face | Sin especialización en ciberseguridad |
| srandev/OpenThai2.2-Qwen4-35B-A3B-CyberSec-TH-LoRA | Adaptadores LoRA (r=32, alpha=64) | no disponible | Apache-2.0 | Hugging Face | Sabores multi-LoRA en vLLM FP8, sin cuantizar |
| Otros modelos de ciberseguridad generalistas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Diseñado para Blue Team y Red Team autorizado; no debe usarse para intrusiones no autorizadas ni actividad maliciosa.
- Sesgos lingüísticos hacia tailandés e inglés; otros idiomas pueden degradar la calidad de salida.
- Riesgo de alucinación en datos actualizados (CVE/KEV recientes, normativa tailandesa) por lo que el autor recomienda RAG.
- Riesgo de prompt injection en entradas de log; el autor recomienda complementar con un Gateway PI Guard en producción.
- El modelo fue entrenado en modo Answer-First; activar el modo thinking puede provocar bucles de razonamiento y degradar la latencia.
- Los benchmarks publicados refieren a la pila FP8 original con 3 LoRA, no a las cuantizaciones GGUF finales; el rendimiento puede variar según el nivel de cuantización.
- El tamaño de los archivos GGUF es mayor que el de un modelo de 35B convencional debido a la tabla PLE/Engram (20B) y al módulo MTP (2B).
- La licencia Apache-2.0 permite uso comercial, pero las salidas no deben emplearse para decisiones legales o de seguridad críticas sin supervisión humana.

## Enlaces

- Repositorio GGUF: https://huggingface.co/srandev/OpenThai2.2-Qwen4-35B-A3B-CyberSec-TH-GGUF
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-Qwen4-35b-a3b
- Repositorio LoRA: https://huggingface.co/srandev/OpenThai2.2-Qwen4-35B-A3B-CyberSec-TH-LoRA
- Modelfile e instrucciones de Ollama: incluidos en el repositorio GGUF
- Checksums SHA-256: archivo SHA256SUMS.txt en el repositorio GGUF
