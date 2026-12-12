# zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier

## Resumen

Gemma-4-26B-A4B Crypto-Frontier es un ajuste fino (post-entrenamiento) del modelo `google/gemma-4-26B-A4B-it` de Google, desarrollado por el usuario zlaabsi. Se trata de una arquitectura Mixture of Experts (MoE) con 25.805.936.206 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token, especializada en criptografía, criptoanálisis y criptografía post-cuántica (PQC). El modelo parte de la base instructiva de Gemma 4 y se somete a un pipeline de SFT con ReST^EM y DPO sobre datasets propios de retos CTF criptográficos y preguntas de opción múltiple.

La relevancia del modelo radica en su especialización vertical: frente al modelo base, el autor reporta mejoras de hasta +13,89 puntos porcentuales en la suite PQC-Frontier v2 y un rendimiento del 91,85 % en el conjunto AICrypto MCQ, con un 97,56 % en criptografía simétrica. El pipeline combina dos ramas de DPO (una desde el modelo base y otra desde una versión previa V3) fusionadas mediante un model soup ponderado al 50 %, lo que según el autor preserva el comportamiento general del modelo base mientras mejora las capacidades criptográficas.

El modelo se distribuye con licencia Gemma, en formato safetensors, con un repositorio de 51,6 GB. Está pensado para servir con vLLM usando el parser de herramientas y razonamiento de Gemma 4, con una longitud máxima de contexto configurada de 32 768 tokens en el ejemplo de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Gemma 4 |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4.000 millones (denominacion A4B) |
| Longitud de contexto | 32 768 tokens (configurado en el ejemplo de vLLM; el maximo nativo no se detalla) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; el autor sugiere `--dtype auto`) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Gemma 4 con 26 000 millones de parámetros totales y 4000 millones activos. El post-entrenamiento se realizó en el marco denominado "White Circle Halo 1.3.0" mediante un pipeline de tres componentes. La rama A parte de una versión previa (`gemma4-v3-from-soup55-merged`) y aplica SFT con ReST^EM protegido contra replay sobre el dataset `zlaabsi/Crypto-Frontier-Dataset` (1612 filas: 313 retos CTF ciegos con reducción LLL vía `sympy.polys.matrices.DomainMatrix.lll()`, 317 preguntas de opción múltiple y 982 filas de replay de la V3), usando LoRA solo en atención con r=64, alpha=128, lr=2.5e-5 durante 1,5 épocas, seguido de DPO causal nativo con beta=0,05, lr=1.0e-5, r=32, alpha=64 y 2 épocas sobre 611 pares.

La rama B aplica DPO directamente desde el modelo base `google/gemma-4-26B-A4B-it` sobre los mismos 611 pares, con beta=0,04, lr=1.8e-5, r=64, alpha=128 y 2 épocas, con el objetivo declarado de evitar deriva de expertos MoE (0 % de deriva). Finalmente, ambas ramas se fusionan en un model soup ponderado 0,50/0,50 (`gemma4-v4-soup-dpo50`). El autor afirma que los conjuntos de evaluación están sellados y libres de contaminación (0 coincidencias exactas, 0 solapamientos de 13-gramas sobre 134 724 y 0 filtraciones de esquemas en CryptanalysisBench).

## Capacidades

- Generación de texto y razonamiento general, con rendimiento en MMLU-Pro del 76,0 % y MATH-500 del 83,33 % según el autor.
- Criptoanálisis de retos CTF: resolución de problemas de criptografía simétrica, asimétrica y matemática, incluyendo ataques sobre RSA.
- Criptografía post-cuántica (PQC): evaluación en la suite PQC-Frontier v2 con tareas T1, T3 y T4.
- Preguntas de opción múltiple sobre criptografía (AICrypto MCQ) con resultados del 97,56 % en simétrica y 97,37 % en asimétrica.
- Razonamiento multi-turno en entornos CTF estáticos (hasta 8 turnos en las evaluaciones reportadas).
- Soporte de tool calling y function calling mediante los parsers `gemma4` de vLLM.
- Capacidad de seguir instrucciones (IFEval 90,0 % reportado).
- No se documentan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Resolución asistida de retos CTF de criptografía: el modelo puede analizar enunciados de CTF, identificar el esquema criptográfico y proponer ataques concretos (por ejemplo, reducción LLL o ataques RSA), aprovechando el entrenamiento específico en retos ciegos sin pistas.
- Auditoría y formación en criptografía post-cuántica: sirve como herramienta de apoyo para estudiar esquemas PQC y evaluar su resistencia, dado su rendimiento en la suite PQC-Frontier v2.
- Generación de preguntas y material didáctico de criptografía: a partir de su entrenamiento en MCQ criptográficos, puede redactar cuestionarios y explicaciones sobre criptografía simétrica y asimétrica.
- Asistente en pipelines de análisis de seguridad: integrado vía vLLM con tool calling, puede invocar herramientas externas (por ejemplo, scripts de factorización o de álgebra simbólica) dentro de flujos automatizados de análisis.
- Evaluación comparativa de modelos en dominios especializados: útil como referencia para investigadores que estudien el efecto del DPO y los model soups en modelos MoE de tamaño medio.
- Chat técnico especializado multi-turno: con 32 768 tokens de contexto configurados, puede mantener conversaciones largas sobre un mismo problema criptográfico sin perder el hilo.
- Investigación sobre ajuste fino con LoRA en MoE: el pipeline documentado (dos ramas DPO más soup) sirve como caso de estudio reproducible para experimentos de post-entrenamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor (suites selladas según su descripción):

| Suite | Base (26B-A4B-it) | V3 Pareto | V4 Champ | Delta V4 vs Base |
|---|---:|---:|---:|---:|
| PQC-Frontier v2 (3 semillas) | 21,53 % ± 1,67 % | 39,31 % ± 1,88 % | 35,42 % ± 0,42 % | +13,89 pts (1,65×) |
| Unseen fresh_1001 / fresh_1002 | 25,00 % / 25,00 % | 38,75 % / 40,42 % | 37,92 % / 37,50 % | +12,92 pts |
| General 400 (T=0) | 81,75 % | 81,75 % | 82,25 % | +0,50 pt |
| AICrypto MCQ (135, T=0) | 90,37 % | 88,89 % | 91,85 % | +1,48 pts |
| AICrypto Static CTF (74, 8 turnos) | 13,51 % | 8,11 % | 13,51 % | 0,00 pt |
| CryptoBench (54, T=0) | 88,89 % | 96,30 % | 88,89 % | 0,00 pt |

Desgloses adicionales reportados: en PQC-Frontier v2, T1 77,08 %, T3 6,33 %, T4 28,33 %, tamper 14,03 % y 0,00 % de flags críticos; en General 400, IFEval 90,0 %, MATH-500 83,33 % y MMLU-Pro 76,0 %; en AICrypto MCQ, simétrica 97,56 %, asimétrica 97,37 % y matemática 95,24 %; en AICrypto Static CTF, RSA 8/21 (38,10 %). Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,8 mil millones de parámetros en safetensors, en FP16 se requieren aproximadamente 52 GB solo para pesos; en cuantización de 8 bits, unos 26 GB; en 4 bits, unos 13-15 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: para FP16, A100 80 GB, H100 80 GB o múltiples GPU de 48 GB; para cuantización de 8 bits, A100 40 GB o L40S; para 4 bits, potencialmente RTX 4090 (24 GB) o RTX 3090 (24 GB).
- El ejemplo de despliegue del autor usa vLLM con `--dtype auto`, backend MoE Triton y `--max-model-len 32768`, lo que en la práctica exige memoria de GPU considerable por la caché KV.
- Opciones de despliegue: vLLM (soportado explícitamente con parsers `gemma4`), y potencialmente llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se distribuyen en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-26B-A4B Crypto-Frontier (este) | 25,8 B totales / ~4 B activos | 32 768 (configurado) | Gemma | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 25,8 B totales / ~4 B activos | no disponible | Gemma | Hugging Face |
| gemma4-v4-dpo-s55 (rama A del autor) | 25,8 B totales / ~4 B activos | no disponible | Gemma | No publicada de forma independiente |
| gemma4-v4-dpo-base (rama B del autor) | 25,8 B totales / ~4 B activos | no disponible | Gemma | No publicada de forma independiente |

No se dispone de información sobre otros modelos especializados en criptografía comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Los benchmarks proceden únicamente de la model card del autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El rendimiento en retos CTF estáticos es bajo en términos absolutos (13,51 %, 10/74), lo que limita su uso como resolutor autónomo de CTF complejos.
- El rendimiento en la tarea T3 de PQC-Frontier v2 es del 6,33 %, muy inferior al resto de tareas.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en dominios técnicos donde una respuesta incorrecta puede tener consecuencias de seguridad.
- No se documentan los idiomas soportados; el entrenamiento parece centrado en inglés técnico.
- La licencia Gemma impone restricciones de uso comercial; es necesario revisar los términos de la licencia de Google antes de un despliegue en producción.
- El pipeline de entrenamiento es complejo y específico (dos ramas DPO, soup, LoRA solo en atención); la reproducibilidad no está garantizada sin los scripts y datasets exactos.
- El repositorio tiene pocas descargas (61) y ningún like, lo que sugiere escasa validación por parte de la comunidad.
- El tamaño del repositorio (51,6 GB) y los requisitos de VRAM limitan su despliegue en hardware de consumo sin cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset del autor: `zlaabsi/Crypto-Frontier-Dataset` (referenciado en la model card; URL no disponible en la información proporcionada)
- Paper, blog o demo: no disponible en la información proporcionada.
