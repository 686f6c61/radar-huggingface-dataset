# posewalker/Qwen3.5-9B-AppSec-v2.1

## Resumen

Qwen3.5-9B-AppSec-v2.1 es un fine-tune mediante QLoRA del modelo base unsloth/Qwen3.5-9B, desarrollado por el usuario posewalker y orientado a tareas de seguridad de aplicaciones (AppSec), triaje de CVE y razonamiento de pentesting. Se distribuye como adaptador PEFT con pesos en safetensors y como bundle de cuantizaciones GGUF generadas con imatrix específica del dominio. El modelo resuelve el problema de adaptar un LLM generalista de 9.197 millones de parámetros a un dominio técnico muy especializado sin incurrir en costes de entrenamiento en la nube: el autor documenta que todo el proceso se ejecutó en una única GPU de consumo RTX 5060 Ti de 16 GB.

La relevancia del modelo reside en su metodología de entrenamiento en tres etapas (v1, v2 y v2.1) con ablaciones documentadas, en las que se detectó y corrigió un colapso de etiquetado en la categoría CWE-134 mediante una calibración quirúrgica sobre 44 CWEs de MITRE balanceadas. El autor reporta mejoras sustanciales en triaje de CVE (de 7% a 53% en modo directo y de 3% a 41% en modo razonamiento con etiquetas think) manteniendo el rendimiento del modelo base en preguntas de pentesting.

El modelo conserva el soporte bilingüe inglés-turco y la sintaxis nativa de tool calling de Hermes del modelo base, y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. Su tamaño (9B) y su conjunto de cuantizaciones (desde 4,26 GiB en IQ3_M) lo hacen desplegable en GPUs de consumo de gama media.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-9B); adaptador QLoRA con rsLoRA |
| Parámetros totales | 9.197.093.888 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M (generadas con imatrix específica de dominio) |
| Idiomas soportados | Inglés (en), turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA sobre el modelo base unsloth/Qwen3.5-9B, un transformer decoder-only de 9.197 millones de parámetros. El entrenamiento se realizó en tres fases documentadas. La fase v1 utilizó rango r=16 con pérdida sobre prompt y respuesta completos durante 752 pasos, con un impacto mínimo sobre el modelo base. La fase v2 escaló a r=32 con alpha=64, rsLoRA, enmascaramiento de pérdida solo en la respuesta del asistente, NEFTune con alpha=5.0 y 996 pasos; la pérdida de validación descendió de forma monótona en los 7 checkpoints (0.5237 a 0.4674). La fase v2.1 continuó desde v2 durante 169 pasos con lr=4e-5 sobre un conjunto curado de 2.701 filas que cubren 44 CWEs de MITRE balanceadas (máximo 110 por CWE) mezcladas con 1.300 filas de replay anti-olvido.

La innovación técnica destacable es el diagnóstico y corrección del colapso de etiquetado CWE-134 detectado en v2: la inspección de causa raíz reveló que 5.041 de 5.042 filas de código del dataset CyberNative/Code_Vulnerability_Security_DPO carecían de identificadores CWE canónicos y una única fila portaba CWE-134, lo que provocó que el modelo etiquetara incorrectamente inyecciones de comandos OS como CWE-134. La calibración de v2.1 corrigió este comportamiento hacia CWE-78 en los casos de prueba. El autor también documenta una verificación de fuga de evaluación mediante SHA-256 y filtrado de similitud Jaccard de 4-gramas con solapamiento cero contra los conjuntos de evaluación congelados.

## Capacidades

- Generación de texto y razonamiento técnico especializado en seguridad de aplicaciones.
- Triaje de severidad de CVE en modo directo (sin razonamiento explícito) y en modo con etiquetas think.
- Identificación y clasificación de vulnerabilidades según taxonomía CWE de MITRE (44 CWEs cubiertas en el entrenamiento de calibración).
- Auditoría de código vulnerable con generación de parches y explicaciones de causa raíz.
- Razonamiento de pentesting y respuesta a preguntas de opción múltiple sobre técnicas de explotación y mitigación.
- Soporte nativo de tool calling / function calling con sintaxis Hermes (`<tool_call>`).
- Capacidades multilingües limitadas a inglés y turco, con auditoría AppSec verificada en ambos idiomas.
- Capacidad de razonamiento multi-paso mediante etiquetas think (modo thinking del modelo base).

## Casos de uso

- Triaje automatizado de CVE en pipelines de gestión de vulnerabilidades: el modelo clasifica la severidad de CVEs recientes en modo directo con una precisión reportada del 53% sobre 100 CVEs de 2025-2026, lo que permite priorizar parches en colas de trabajo sin intervención manual en la primera pasada.
- Auditoría de código en revisiones de pull requests: dado un fragmento de código, el modelo identifica la CWE correspondiente y propone un parche; su calibración sobre 44 CWEs lo hace adecuado para integrarse en hooks de pre-commit o en revisores automatizados de CI/CD.
- Asistencia en programas de bug bounty: el modelo responde preguntas técnicas sobre vectores de ataque y metodologías de pentesting con un 88,80% de acierto en el benchmark eval_pentest de 241 preguntas, útil como copiloto para triaje de reportes.
- Generación de explicaciones de vulnerabilidades para equipos de desarrollo: el modo con etiquetas think produce trazas de razonamiento que documentan el proceso de clasificación, aprovechables en informes de seguridad internos y formación de equipos.
- Integración como herramienta en agentes de seguridad: gracias al soporte de tool calling con sintaxis Hermes, el modelo puede invocar escáneres, consultar bases de datos de CVE o ejecutar análisis estáticos dentro de un flujo agéntico multi-paso.
- Auditoría bilingüe inglés-turco: equipos con documentación o código en turco pueden usar el modelo para auditorías AppSec en ese idioma, capacidad verificada por el autor en pruebas de CWE-22 y CWE-78 en turco.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ3_M (4,26 GiB) e IQ4_XS (5,02 GiB) permiten ejecutar el modelo en GPUs de 4-8 GB o con offload parcial a CPU, habilitando análisis de seguridad locales sin conexión a servicios en la nube.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre conjuntos de evaluación congelados y sin solapamiento con el entrenamiento:

| Benchmark | Base Qwen3.5-9B | v1 (r=16) | v2 (r=32, rsLoRA) | v2.1 (calibrado CWE) | Delta v2.1 vs base |
|---|---:|---:|---:|---:|---:|
| eval_pentest (241 preguntas) | 212/241 (87,97%) | 212/241 (87,97%) | 213/241 (88,38%) | 214/241 (88,80%) | +0,83% |
| eval_cve_triage directo (100 CVEs) | 7/100 (7,00%) | 13/100 (13,00%) | 55/100 (55,00%) | 53/100 (53,00%) | +46,00% (7,6x) |
| cve_triage_cot_eval con etiquetas think (100 CVEs) | 3/100 (3,00%, 26 parseados) | no disponible | 43/100 (43,00%, 95 parseados) | 41/100 (41,00%, 95 parseados) | +38,00% (13,7x) |
| code_audit_cwe_eval (100 fragmentos DPO_v2) | 44/100 (44,00%) | no disponible | 12/100 (12,00%) | 25/100 (25,00%, 100 parseados) | -19,00% (2,1x vs v2) |

Rendimiento medido en RTX 5060 Ti 16 GB con llama.cpp:

| Cuantización | Tamano (GiB) | VRAM recomendada | Prefill (tok/s) | Decode (tok/s) |
|---|---:|---|---:|---:|
| Q5_K_M | 6,21 | 10-32 GB+ | 498,57 | 50,80 |
| Q4_K_M | 5,43 | 8 GB | 512,43 | 59,73 |
| IQ4_XS | 5,02 | 6-8 GB | 554,64 | 65,10 |
| IQ3_M | 4,26 | 4-6 GB | 604,08 | 59,57 |

## Requisitos de hardware

- VRAM estimada para inferencia: 4,26 GiB (IQ3_M) hasta 6,21 GiB (Q5_K_M) para los pesos cuantizados; el adaptador PEFT en safetensors requiere cargar el modelo base completo en BF16 (aproximadamente 18,4 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 5060 Ti 16 GB para Q5_K_M; RTX 3060 Ti, 3070 o 4060 para Q4_K_M; RTX 2060, 3060 Laptop o 4050 para IQ4_XS; GPUs de 4-6 GB, offload parcial a CPU o inferencia en CPU para IQ3_M.
- Cabe en GPU de consumo: sí, desde GPUs de 4 GB con IQ3_M hasta 8 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, vLLM, TGI; el modelo declara compatibilidad con endpoints. Para bajo VRAM, el autor recomienda usar caché KV cuantizada con los flags `-ctk q8_0 -ctv q8_0` en llama-server.
- Latencia y throughput: medidos en RTX 5060 Ti 16 GB, entre 50,80 y 65,10 tok/s en decodificación y entre 498,57 y 604,08 tok/s en prefill según cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-AppSec-v2.1 | 9,197B | no disponible | AppSec, CVE, CWE, pentesting | Apache-2.0 | Hugging Face (adaptador PEFT + GGUF) |
| Qwen3.5-9B (base) | 9,197B | no disponible | Generalista | Apache-2.0 (según modelo base) | Hugging Face |
| Alternativas AppSec de 7-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparación cuantitativa con otros fine-tunes de seguridad de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en auditoría de código CWE (25% en code_audit_cwe_eval) sigue por debajo del modelo base (44%), pese a la mejora respecto a v2 (12%); el propio autor reconoce esta regresión no resuelta por completo.
- El triaje de CVE en modo directo alcanza el 53% de acierto, lo que implica que aproximadamente la mitad de las clasificaciones son incorrectas; no es apto como única fuente de decisión en producción.
- El modo con etiquetas think obtiene un 41% de acierto con un 95% de respuestas parseables; el 5% restante de respuestas no se ajusta al formato esperado.
- Idiomas limitados a inglés y turco; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación en identificadores CVE, CWE y detalles técnicos de vulnerabilidades; las salidas deben verificarse contra bases de datos oficiales (NVD, MITRE).
- Sesgos potenciales derivados de los datasets de entrenamiento (CyberNative, theelderemo, AYI-NEDJIMI, CIRCL, NousResearch, AlicanKiraz0), no auditados por el autor en cuanto a sesgos.
- La longitud de contexto no está especificada en la información disponible; no se debe asumir la del modelo base sin verificación.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud de las clasificaciones de seguridad; el uso en producción requiere validación humana.
- El modelo se distribuye principalmente como adaptador PEFT; el despliegue en BF16 requiere cargar el modelo base completo, lo que eleva los requisitos de VRAM muy por encima de las cifras de las cuantizaciones GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/posewalker/Qwen3.5-9B-AppSec-v2.1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Dataset CyberNative/Code_Vulnerability_Security_DPO: https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO
- Dataset theelderemo/pentesting-explanations: https://huggingface.co/datasets/theelderemo/pentesting-explanations
- Dataset AYI-NEDJIMI/bug-bounty-pentest-en: https://huggingface.co/datasets/AYI-NEDJIMI/bug-bounty-pentest-en
- Dataset CIRCL/vulnerability-scores: https://huggingface.co/datasets/CIRCL/vulnerability-scores
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset AlicanKiraz0/Turkish-CoT-Instruct-Dataset: https://huggingface.co/datasets/AlicanKiraz0/Turkish-CoT-Instruct-Dataset
