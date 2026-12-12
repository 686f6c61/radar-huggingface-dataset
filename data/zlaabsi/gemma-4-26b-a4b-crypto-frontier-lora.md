# zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-LoRA

## Resumen

Gemma-4-26B-A4B Crypto-Frontier V4 es un ajuste fino (post-entrenamiento) del modelo `google/gemma-4-26B-A4B-it` desarrollado por el usuario zlaabsi, orientado específicamente al dominio de la criptografía y la criptografía post-cuántica (PQC). El modelo parte de la arquitectura MoE de Gemma 4 (26B parámetros totales, ~4B activos) y aplica una combinación de SFT con ReST^EM, DPO nativo causal y un "model soup" en el espacio de pesos para alinear el comportamiento hacia tareas de criptoanálisis, resolución de retos CTF y consultas técnicas de criptografía.

La relevancia del modelo reside en su especialización vertical: frente al modelo base generalista, este ajuste mejora de forma notable en la suite PQC-Frontier v2 (de 21,53% a 39,17%) manteniendo el rendimiento general (82,75% en General 400) e incluso mejorando ligeramente en MCQ de criptografía (91,85%). El autor reporta cero deriva de expertos MoE (0% MoE expert drift) en una de las ramas, un detalle técnico relevante para ajustes finos de modelos MoE.

El repositorio contiene únicamente los adaptadores LoRA (0,3 GB), no los pesos completos del modelo base, por lo que su uso requiere descargar `google/gemma-4-26B-A4B-it` y aplicar los adaptadores. La licencia es Gemma, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Gemma 4), ajuste mediante LoRA y DPO |
| Parametros totales | 26B (modelo base); adaptadores LoRA de ~0,3 GB |
| Parametros activos | ~4B (MoE, segun nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores son safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 26B parámetros totales y aproximadamente 4B activos. Sobre él se aplica un pipeline de post-entrenamiento en dos ramas. La rama A parte de una versión previa (`gemma4-v3-from-soup55-merged`) y aplica SFT con ReST^EM protegido contra replay sobre 1.612 filas (`v4_sft.jsonl`), con LoRA solo en atención (r=64, alpha=128, lr=2.5e-5, 1.5 épocas), seguido de DPO nativo causal sobre 611 pares (`beta=0.05`, lr=1.0e-5, r=32, alpha=64, 2.0 épocas). La rama B aplica DPO directamente desde el modelo base con 0% de deriva de expertos MoE, usando 611 pares (`beta=0.04`, lr=1.8e-5, r=64, alpha=128, 2.0 épocas).

El resultado final es un "model soup" alineado con pesos 0,50/0,50 de ambas ramas (`gemma4-v4-soup-dpo50`). La técnica de "White Circle Halo 1.3.0" y el DPO causal nativo son las innovaciones metodológicas destacadas por el autor. No se especifica el volumen total de tokens de entrenamiento ni la composición completa del dataset más allá de los ficheros `v4_sft.jsonl` y `v4_dpo.jsonl`.

## Capacidades

- Generación de texto y razonamiento general, con especialización en criptografía y criptografía post-cuántica.
- Resolución de preguntas tipo test (MCQ) sobre criptografía simétrica, asimétrica y matemáticas asociadas.
- Resolución de retos CTF estáticos de criptografía en múltiples turnos (evaluado con 8 turnos).
- Criptoanálisis guiado, incluyendo ataques a RSA (el autor reporta 8/21 en RSA frente a 7/21 del base).
- Soporte de tool calling, con métrica específica de manipulación de llamadas a herramientas (`tool_call_tamper 11,67%`).
- Capacidades generales heredadas del base: IFEval, MATH-500 y MMLU-Pro con rendimiento mantenido o ligeramente superior.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de esquemas criptográficos post-cuánticos: el modelo puede responder consultas técnicas sobre PQC y evaluar configuraciones, aprovechando su especialización en la suite PQC-Frontier v2.
- Formación y soporte técnico en criptografía: resolución de dudas sobre criptografía simétrica y asimétrica con una precisión del 97,56% y 97,37% respectivamente en MCQ.
- Retos CTF y entrenamiento en seguridad ofensiva: el modelo resuelve retos estáticos de criptografía en conversaciones multi-turno, útil para plataformas de formación y competiciones.
- Análisis asistido de implementaciones RSA: con un rendimiento del 38,10% en retos RSA, puede emplearse como asistente de primer nivel en revisiones de claves y parámetros.
- Evaluación de robustez frente a manipulación de herramientas: su métrica de `tool_call_tamper` permite integrarlo en pipelines donde se requiere detectar intentos de inyección en llamadas a funciones.
- Asistente de documentación criptográfica: generación de explicaciones técnicas y comparativas de algoritmos, apoyándose en el rendimiento general mantenido (82,75% en General 400).
- Investigación en ajuste fino de MoE: el repositorio documenta una metodología reproducible (DPO causal nativo con 0% de deriva de expertos) útil como referencia para experimentos con modelos MoE.

## Benchmarks y rendimiento

| Suite | Base (`gemma-4-26B-A4B-it`) | V3 Champ (`v3-dpo-strong`) | V4 Champ (`v4-soup-dpo50`) | Delta vs base |
|---|---:|---:|---:|---:|
| PQC-Frontier v2 (val/test) | 21,53% (test) | 39,31% (test) | 39,17% (val; T1 80,0%, T3 11,0%, T4 31,67%, 0,0% flags críticos, tool_call_tamper 11,67%) | +17,64 pts |
| General 400 (T=0) | 81,75% | 81,75% | 82,75% (IFEval 88,0%, MATH-500 85,33%, MMLU-Pro 76,67%) | +1,00 pt |
| AICrypto MCQ (135, T=0) | 90,37% (122/135) | 88,89% (120/135) | 91,85% (124/135; sym 97,56%, asym 97,37%, math 95,24%) | +1,48 pts |
| AICrypto Static CTF (74, 8 turnos) | 13,51% (10/74) | 8,11% (6/74) | 13,51% (10/74; RSA 8/21 = 38,10% > base 7/21; resuelto 04-RSA/33-reiwa-rot13 no visto) | 0,00 pt (RSA +4,77 pts) |
| CryptoBench (54, T=0) | 88,89% (48/54) | 96,30% (52/54) | 88,89% (48/54; recall 97,22%) | 0,00 pt |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base de 26B parámetros totales. Como referencia orientativa, un modelo MoE de 26B en cuantización de 4 bits requiere del orden de 15-18 GB, pero este dato no lo confirma el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del modelo base (26B) sugiere que requiere cuantización agresiva para caber en GPUs de consumo, pero no se aporta confirmación.
- Opciones de despliegue: no disponible; al tratarse de adaptadores LoRA en safetensors, requeriría cargar el modelo base con frameworks compatibles (transformers/PEFT, vLLM con soporte LoRA, etc.), sin confirmación del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B Crypto-Frontier V4 | 26B totales / ~4B activos | no disponible | PQC-Frontier v2 39,17%; AICrypto MCQ 91,85% | gemma | Adaptadores LoRA en HF |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / ~4B activos | no disponible | PQC-Frontier v2 21,53%; AICrypto MCQ 90,37% | gemma | Pesos completos en HF |
| `v3-dpo-strong` (versión previa del autor) | 26B totales / ~4B activos | no disponible | PQC-Frontier v2 39,31%; CryptoBench 96,30% | gemma | No disponible como repo independiente en la información |

## Limitaciones y advertencias

- Es un ajuste fino de dominio muy específico (criptografía); su rendimiento fuera de ese ámbito no está caracterizado más allá de las suites generales reportadas.
- El repositorio contiene solo adaptadores LoRA (0,3 GB), no un modelo autónomo; requiere el modelo base y su pipeline de carga.
- Los benchmarks son "sealed" y reportados por el propio autor; no hay validación independiente.
- El rendimiento en CTF estáticos es bajo en términos absolutos (13,51%), por lo que no sustituye a herramientas especializadas de criptoanálisis.
- Riesgo de alucinación en respuestas criptográficas: un 11,67% de `tool_call_tamper` indica cierta propensión a manipulaciones en llamadas a herramientas.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia de Google, que incluyen restricciones y obligaciones de atribución.
- No se especifican sesgos conocidos, idiomas soportados ni longitud de contexto, lo que limita la evaluación para producción multilingüe o de contexto largo.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
