# zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-Audit-LoRA

## Resumen

Gemma-4-26B-A4B-Crypto-Frontier-Audit-LoRA es un adaptador LoRA de post-entrenamiento sobre el modelo base google/gemma-4-26B-A4B-it, publicado por el usuario zlaabsi en Hugging Face. El modelo está especializado en criptografía y seguridad post-cuántica (PQC), con énfasis en la auditoría de esquemas basados en retículos, la verificación de ML-KEM (FIPS 203) y la migración de protocolos criptográficos. La versión que documenta la model card es la V3, denominada internamente Crypto-Frontier V3.

El modelo base es una arquitectura Mixture of Experts (MoE) de 26.000 millones de parámetros totales con 4.000 millones activos por token, propiedad de Google. Sobre esta base, el autor aplica una receta de cuatro etapas que combina SFT con LoRA en atención y expertos, interpolación aritmética de pesos en el espacio de tareas, ReST^EM multi-turno verificado y DPO causal nativo. El resultado es un adaptador de 0,2 GB que, según la model card, mantiene una paridad exacta con el modelo base en benchmarks generales (General 400: 81,75% en ambos) mientras mejora sustancialmente en tareas criptográficas específicas.

La relevancia de este modelo radica en su enfoque de especialización vertical con preservación de capacidades generales: la model card reporta mejoras de hasta 4,86x sobre el base en migración de protocolos (T4) y reducciones del 52,7% en tokens de finalización por tarea, sin sacrificar rendimiento en IFEval, MATH-500 o MMLU-Pro. No obstante, se trata de un artefacto LoRA con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado y con resultados que provienen exclusivamente de la model card del autor, sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base: google/gemma-4-26B-A4B-it); adaptador LoRA sobre atencion y expertos |
| Parametros totales | 26B (modelo base); adaptador LoRA de 0,2 GB |
| Parametros activos | 4B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE de 26B totales y 4B activos. La receta de post-entrenamiento consta de cuatro etapas documentadas en la model card. La primera es un SFT balanceado de cuatro pilares (dataset pqc-frontier-sft-v4, 2.534 filas auditadas) con LoRA en atención y expertos (r=64, lr=5e-5, 1,5 épocas). La segunda es una interpolación aritmética de pesos en el espacio de tareas (0,55 × SFT_v4 + 0,45 × Base, streaming bf16 en CPU) destinada a recuperar capacidad general mientras se preserva el conocimiento de dominio del MoE.

La tercera etapa es un ReST^EM multi-turno verificado con doble motor y filtrado mediante la API White Circle 9-Policy: se generan 2.011 trayectorias multi-turno verificadas y sin boilerplate a partir del campeón V2 on-policy y del modelo abierto google/gemma-4-31B-it, cubriendo 30 arquetipos de criptoanálisis ejecutable, 12 juegos de oráculos C multi-archivo, 50/50 auditorías de API criptográfica y tareas PQC T1/T3/T4 certificadas por la API White Circle (430 puntuadas, 182 marcadas y eliminadas, 0 errores), más 550 anclas del pilar D; se entrena con LoRA solo en atención (r=64, lr=2,5e-5, 1,5 épocas). La cuarta etapa es un DPO causal nativo (v3_dpo.jsonl: 487 pares de preferencia alineados por prefijo puro de tokens del asistente, con 103 pares anti-manipulación, 46 pares de seguridad directa de la API White Circle, 149 pares de corrección dura T3/T4, 113 pares de criptoanálisis C1, 68 pares de oráculo C C2 y 8 pares de API criptográfica; referencia PEFT viva con KL beta=0,05, LoRA solo en atención r=32, lr=1,2e-5, 2,0 épocas).

Como innovación destacable, la model card enfatiza la verificación con "zero benchmark contamination" en cinco suites selladas independientes más General 400, y la preservación exacta de paridad con el base en el agregado general. También reporta una reducción del 52,7% en tokens de finalización por tarea respecto al base (1.615,4 frente a 3.416,5).

## Capacidades

- Generación de texto y razonamiento especializado en criptografía y seguridad post-cuántica.
- Auditoría de esquemas basados en retículos (tareas T1 Lattice Audit).
- Verificación de ML-KEM conforme a FIPS 203 (tareas T3).
- Migración de protocolos criptográficos (tareas T4).
- Criptoanálisis ejecutable sobre arquetipos Python y oráculos C multi-archivo.
- Auditoría de APIs criptográficas (50/50 en el dataset de entrenamiento).
- Soporte de tool calling, con parser específico gemma4 indicado en las notas de serving.
- Capacidades multi-turno y de razonamiento multi-paso, entrenadas vía ReST^EM.
- Modo sin thinking recomendado en serving (--no-thinking).
- Capacidades generales preservadas a nivel de paridad con el base en IFEval, MATH-500 y MMLU-Pro (81,75% agregado).

## Casos de uso

- Auditoría de implementaciones ML-KEM en producción: el modelo puede revisar código y configuraciones de ML-KEM (FIPS 203) para detectar desviaciones respecto al estándar, apoyándose en el entrenamiento específico sobre tareas T3 y en su capacidad de análisis multi-paso.
- Revisión de seguridad de esquemas basados en retículos: adecuado para analizar parámetros, elección de distribuciones y resistencia a ataques conocidos en esquemas lattice, gracias a las 80 tareas T1 del suite de evaluación y al entrenamiento en 30 arquetipos de criptoanálisis.
- Planificación de migración a criptografía post-cuántica: el modelo destaca en tareas T4 (37,78% frente a 7,78% del base, 4,86x) y puede asistir en la elaboración de planes de migración de protocolos, identificando dependencias y riesgos.
- Análisis estático de vulnerabilidades en código criptográfico Python: con un 96,30% en CryptoBench (54 CWEs de Python, FPR 5,56%), es útil como revisor automatizado en pipelines de CI/CD para detectar patrones criptográficos inseguros.
- Formación y evaluación de equipos de seguridad: puede generar explicaciones y trayectorias multi-turno sobre criptoanálisis y auditoría, aprovechando su entrenamiento en ReST^EM con trayectorias verificadas.
- Asistente de auditoría de APIs criptográficas: entrenado en 50/50 auditorías de API, puede revisar el uso de primitivas criptográficas en APIs y señalar malas prácticas, con soporte de tool calling para integrarse en flujos automatizados.
- Reducción de coste de inferencia en tareas de seguridad: la reducción del 52,7% en tokens de finalización respecto al base lo hace adecuado para despliegues con restricciones de latencia o coste en auditorías repetitivas.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor; no hay verificación independiente.

| Suite | Base (gemma-4-26B-A4B-it) | V3 Champion |
|---|---:|---:|
| PQC-Frontier v2 test.jsonl (240 tareas, 3 semillas) | 21,53% ± 0,64% | 39,31% ± 1,88% |
| — T1 Lattice Audit (80) | 55,00% | 82,50% ± 1,25% |
| — T3 ML-KEM FIPS 203 (100) | 3,00% | 5,67% ± 2,08% |
| — T4 Protocol Migration (60) | 7,78% | 37,78% ± 5,36% |
| — tool_call_tamper (↓) | 18,06% | 13,47% |
| — Critical flags (↓) | 0,0% | 0,00% |
| — Tokens de finalización medios por tarea (↓) | 3.416,5 | 1.615,4 |
| fresh_1001 (240) | 25,00% | 38,75% |
| fresh_1002 (240) | no disponible | 40,42% |
| CryptoBench (54 CWEs Python, T=0) | 88,89% (FPR 27,8%) | 96,30% (F1 97,22%, FPR 5,56%) |
| AICrypto MCQ (135 preguntas, T=0) | 90,37% | 88,89% |
| AICrypto Static CTF (74 CTFs, 8t) | 13,51% (10/74) | 8,11% (6/74) |
| General 400 (IFEval + MATH-500 + MMLU-Pro, T=0) | 81,75% | 81,75% |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en safetensors; requiere cargar el modelo base google/gemma-4-26B-A4B-it (26B totales, 4B activos) para inferencia.
- VRAM estimada para el base en bf16: aproximadamente 52 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 26 GB; en 4 bits, en torno a 13-15 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: H200 (la model card menciona Modal H200:2 durante el entrenamiento), A100 80 GB, H100 80 GB para bf16 sin cuantizar.
- En GPU de consumo: un base de 26B en 4 bits puede caber en RTX 4090 (24 GB) con cuantización agresiva, aunque no hay datos publicados de latencia ni throughput para este adaptador.
- Opciones de despliegue: la model card indica servir con la plantilla gemma4-chat.jinja (--no-thinking) y los parsers --tool-call-parser gemma4 --reasoning-parser gemma4 --moe-backend triton, lo que sugiere un stack compatible con vLLM o similar; no se documentan opciones para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento criptografico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Crypto-Frontier-Audit-LoRA (V3) | 26B totales / 4B activos | no disponible | PQC-Frontier 39,31%; CryptoBench 96,30% | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | PQC-Frontier 21,53%; CryptoBench 88,89% | Apache 2.0 (segun base) | Hugging Face |
| google/gemma-4-31B-it | 31B (no confirmado) | no disponible | no disponible | no disponible | Hugging Face (usado en la generacion de datos) |

No se dispone de datos de benchmarks de modelos comparables de terceros especializados en criptografia en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente; el repositorio tiene cero descargas y cero likes.
- El rendimiento en T3 ML-KEM FIPS 203 es bajo en terminos absolutos (5,67% ± 2,08%), con una caida respecto a V2 (7,67%); la propia model card reporta una validacion de 11,0% y un fresh1002 de 9,0%, lo que indica alta varianza.
- En AICrypto MCQ el modelo V3 (88,89%) rinde por debajo del base (90,37%), y en AICrypto Static CTF (8,11%) queda por debajo del base (13,51%), lo que sugiere degradacion en algunas tareas de seguridad respecto al modelo original.
- El modelo esta especializado en un dominio muy estrecho (criptografia y PQC); su uso fuera de ese dominio no esta validado y depende de las capacidades del base.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto del adaptador o del base en la informacion proporcionada.
- La licencia Apache 2.0 se declara para el adaptador, pero el uso comercial del modelo base google/gemma-4-26B-A4B-it esta sujeto a los terminos de Google, que deben verificarse por separado.
- Las notas de serving exigen una plantilla y parsers especificos (gemma4-chat.jinja, --no-thinking, parsers gemma4, backend triton MoE); un despliegue incorrecto puede degradar el comportamiento.
- Riesgo de alucinacion en recomendaciones criptograficas: dado que el modelo puede generar analisis plausibles pero incorrectos, cualquier salida debe ser validada por un experto antes de aplicarse en produccion.
- El modelo no debe usarse como unica fuente para decisiones de seguridad; los resultados en CTF ejecutables son bajos (6/74) y no garantizan capacidad de explotacion o verificacion real.

## Enlaces

- Hugging Face: https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-Audit-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset SFT citado: zlaabsi/pqc-frontier-sft-v4 (referenciado en la model card, sin URL directa disponible)
- Dataset de auditoria citado: zlaabsi/Crypto-Frontier-Audit-Dataset (referenciado en la model card, sin URL directa disponible)
- CryptoBench (Zenodo): no disponible la URL exacta en la informacion proporcionada
- AICrypto: no disponible la URL exacta en la informacion proporcionada
