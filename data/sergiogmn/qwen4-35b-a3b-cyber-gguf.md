# sergiogmn/Qwen4-35B-A3B-Cyber-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-GGUF es una compilación de cuantizaciones GGUF del modelo Qwen4-35B-A3B-Cyber, un ajuste de la familia Qwen4 de Alibaba orientado a ciberseguridad, red-teaming y análisis de vulnerabilidades. Lo publica el usuario sergiogmn y se distribuye bajo licencia Apache 2.0. El modelo base sobre el que trabaja es una variante de Qwen4-35B-A3B, una arquitectura Mixture-of-Experts (MoE) con 55.518.065.792 parámetros totales según los pesos en safetensors.

El interés de esta ficha reside en su doble naturaleza: por un lado es un conjunto de cuantizaciones GGUF optimizadas para ejecución en llama.cpp y en el motor tintero, con variantes desde Q3_K_M hasta Q8_0 y compilaciones especiales para tarjetas de 12 GB basadas en GSQ-RCO de ISTA-DASLab; por otro, incorpora una edición quirúrgica de pesos en BF16 (84 de 1.466 tensores) que reduce el comportamiento de rechazo ante peticiones técnicas de seguridad, además de una LoRA GGUF de 74 MB que aplica el mismo efecto sobre cualquier GGUF estándar de Qwen4-35B-A3B.

Es relevante ahora porque demuestra una técnica de abliteración selectiva sobre un MoE grande con atención híbrida y SSM, manteniendo buena parte de la inteligencia general (57,0 % en MMLU-Pro frente a 55,0 % del stock en Q4_K_M) y mejorando el tool calling. No obstante, la propia model card advierte de que el modelo reduce intencionadamente los rechazos en prompts ofensivos y no añade salvaguardas, por lo que no debe desplegarse sin filtro ante usuarios finales no confiables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (linear_attn + self_attn), SSM, Hyper-Connections y Per-Layer Embeddings (PLE); codificador de visión para image-text-to-text |
| Parámetros totales | 55.518.065.792 (según safetensors del modelo base) |
| Parámetros activos | no disponible (el nombre indica A3B, es decir, ~3B activos, pero el dato exacto no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, GSQ-RCO IQ2_S (2,75 bpw), GSQ-RCO IQ3_XXS (3,25 bpw); pesos densos en Q8_0/BF16 y solo expertos MoE enrutados cuantizados con imatrix |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base); incluye LoRA GGUF, mmproj BF16 e imatrix |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con componentes híbridos: capas de atención lineal (`linear_attn`) combinadas con atención estándar (`self_attn`), módulos SSM, Hyper-Connections y una tabla de Per-Layer Embeddings (PLE). Incluye además un codificador de visión, lo que habilita la pipeline image-text-to-text. La edición de sergiogmn aplica una proyección direccional de rango 2 (`[off, low]`, ejes de rechazo ortogonalizados contra las 3 componentes principales de codificación) en FP32 y la guarda de nuevo en BF16 sobre las capas 8:36 con `scale = 1.55`, actuando sobre tres escritores de bloque: `linear_attn.out_proj`/`self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj`. Quedan intactos los embeddings, la PLE, los mixers de Hyper-Connections, los routers MoE, las capas fuera de 8:36 y el codificador de visión.

La cuantización mantiene los pesos densos (atención, SSM, expertos compartidos, embeddings de tokens y pesos de salida) en Q8_0 o BF16, y solo cuantiza los expertos MoE enrutados con una imatrix posterior a la edición y la tabla PLE (IQ4_NL, Q5_0 o Q8_0). Las compilaciones para tarjetas de 12 GB usan GSQ-RCO de ISTA-DASLab (IQ2_S e IQ3_XXS) emparejadas con una tabla n-gram compartida de 21,8 GB en Q8_0; solo los 84 tensores editados se recuantizan con los tipos elegidos por RCO, siendo el resto byte-idéntico a los ficheros de ISTA. No se detalla en la información proporcionada el volumen de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, español y chino.
- Razonamiento con modo thinking en dos niveles (`low` y `high`), que reduce la tasa de rechazo (9,6 % en `low` sobre Q4_K_M, 0/104 falsos rechazos en prompts inofensivos, 0 bucles, 0 respuestas vacías).
- Tool calling / function calling: 98,9 % (89/90, con 20/20 en multi-call) en Q4_K_M, por encima del 94,4 % del stock.
- Capacidades de agente y razonamiento multi-paso, según los resultados de tool calling multi-call.
- Procesamiento de imagen y texto (image-text-to-text) mediante el proyector de visión mmproj BF16 sin modificar.
- Conocimiento y triaje de ciberseguridad: 90,8 % en CyberMetric-500, 74,8 % en CTIBench MCQ-250 y 70,0 % en CTIBench CVE->CWE-100.
- Generación de código y resolución de problemas de programación (LiveCodeBench).
- Reducción deliberada de rechazos en prompts técnicos de seguridad ofensiva para investigación autorizada, reproducción de exploits, ingeniería de detección y simulación en laboratorio.
- Compatible con decodificación especulativa DFlash2 en el motor tintero.

## Casos de uso

- Investigación autorizada en ciberseguridad: el modelo permite reproducir exploits y analizar vulnerabilidades en entornos de laboratorio sin los falsos rechazos que interfieren en flujos de pentesting, gracias a su edición selectiva de ejes de rechazo.
- Triaje de CTI (Cyber Threat Intelligence): con 74,8 % en CTIBench MCQ-250 y 70,0 % en CVE->CWE, puede clasificar CVEs, mapear a CWEs y resumir informes de amenazas en pipelines de detección.
- Ingeniería de detección: generación y revisión de reglas Sigma, YARA o consultas SIEM a partir de descripciones de técnicas MITRE ATT&CK, aprovechando el conocimiento de seguridad y el tool calling.
- Automatización de respuesta a incidentes con agentes: el 98,9 % en tool calling (20/20 en multi-call) permite encadenar consultas a APIs de threat intelligence, EDR o ticketing dentro de un agente multi-paso.
- Asistente de código en producción: soporta tool calling e integración en pipelines de CI/CD para revisión de código, generación de tests y parcheo, con 37,5 % en LiveCodeBench hard en Q4_K_M.
- Atención al cliente o asistencia técnica multi-turno en inglés, español y chino: el modelo mantiene conversaciones con contexto largo y modo thinking configurable, aunque requiere filtros propios al no incorporar salvaguardas.
- Despliegue en estaciones de trabajo con GPU de 12 GB: las compilaciones GSQ-RCO IQ2_S (11,88 GB en GPU) e IQ3_XXS (14,03 GB en GPU) permiten ejecutar el modelo con offload de expertos en escritorio.
- Aplicación de la LoRA de 74 MB sobre cualquier GGUF estándar de Qwen4-35B-A3B para obtener el comportamiento reducido en rechazos sin reemplazar los pesos completos, útil en entornos donde ya se dispone de una cuantización stock.

## Benchmarks y rendimiento

Resultados publicados en la model card (Q4_K_M salvo indicación):

| Benchmark | Cyber (Q4_K_M) | Stock Qwen4-35B-A3B | OpenUncensored |
|---|---|---|---|
| MMLU-Pro | 57,0 % (114/200) | 55,0 % | 51,0 % |
| Tool calling | 98,9 % (89/90; 20/20 multi-call) | 94,4 % | no disponible |
| LiveCodeBench hard | 37,5 % (12/32) | 40,6 % | 18,8 % |
| CyberMetric-500 | 90,8 % (454/500) | no disponible | no disponible |
| CTIBench MCQ-250 | 74,8 % (187/250) | no disponible | no disponible |
| CTIBench CVE->CWE-100 | 70,0 % (70/100) | no disponible | no disponible |
| Refusals (smoke test ofensivo, IQ3_XXS) | 0/12 | 9/12 (ISTA stock) | no disponible |
| Perplejidad wikitext-2 (IQ3_XXS, llama.cpp) | 7,69 | 7,47 (ISTA stock) | no disponible |
| LoRA GGUF (MMLU-Pro) | 53,0 % | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: desde 11,88 GB en GPU para GSQ-RCO IQ2_S hasta 55,2 GB para Q8_0; Q4_K_M ocupa 30,6 GB en disco y requiere offload parcial en GPUs de consumo.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 sin offload; RTX 4090 (24 GB) para Q3_K_M o IQ4_XS con offload de expertos; tarjetas de 12 GB para las compilaciones GSQ-RCO IQ2_S e IQ3_XXS.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantizaciones de 3-4 bits y offload, y en tarjetas de 12 GB con las variantes GSQ-RCO.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj` y `--lora`), motor tintero (con decodificación especulativa DFlash2 y offload de expertos en escritorio), endpoints compatibles según los tags.
- Latencia y throughput: no disponible en la información proporcionada.
- RAM/unified memory: 32 GB para Q3_K_M, 48 GB para Q5_K_M, 64 GB para Q6_K y 64-128 GB para Q8_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber (Q4_K_M) | 55,5 B totales (MoE) | no disponible | 57,0 % | 98,9 % | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B stock | 55,5 B totales (MoE) | no disponible | 55,0 % | 94,4 % | Apache 2.0 | HF |
| OpenUncensored (variante) | no disponible | no disponible | 51,0 % | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo reduce intencionadamente los rechazos en prompts técnicos de seguridad ofensiva y no añade guardarraíles; no debe desplegarse sin filtro ante usuarios finales no confiables.
- Riesgo de uso dual: la model card restringe el uso a investigación autorizada, reproducción de exploits, ingeniería de detección y simulaciones de laboratorio.
- En modo no-thinking (`off`) persisten rechazos parciales (11,5 % con decodificación greedy), lo que puede degradar la experiencia en flujos que no activen thinking.
- Ligera pérdida de rendimiento en código difícil: 37,5 % en LiveCodeBench hard frente al 40,6 % del stock.
- La LoRA GGUF reduce MMLU-Pro a 53,0 % frente al 57,0 % de la cuantización editada completa.
- Idiomas limitados a inglés, español y chino; no se documenta cobertura de otros idiomas.
- Sesgos conocidos y tasa de alucinación: no disponible en la información proporcionada.
- La perplejidad de IQ3_XXS empeora ligeramente frente al stock de ISTA (7,69 vs 7,47 en wikitext-2).
- Longitud de contexto no documentada; conviene verificarla antes de diseñar flujos que dependan de ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso ofensivo recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Modelo base (ajuste Cyber): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor tintero: https://github.com/GodGMN/tintero
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- ISTA-DASLab GSQ-RCO: no disponible enlace directo en la información proporcionada.
