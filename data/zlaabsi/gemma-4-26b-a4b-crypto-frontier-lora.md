# zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-LoRA

## Resumen

Gemma-4-26B-A4B-Crypto-Frontier-LoRA es un adaptador LoRA de post-entrenamiento publicado por el usuario zlaabsi sobre el modelo base google/gemma-4-26B-A4B-it. El adaptador está especializado en criptografía, criptografía post-cuántica (PQC) y criptoanálisis, y se ha entrenado con la herramienta White Circle Halo 1.3.0 mediante una combinación de SFT con ReST^EM, DPO causal nativo y un model soup en espacio de pesos (mezcla al 50% de dos ramas DPO).

El modelo base es un Gemma 4 de 26 000 millones de parámetros totales con arquitectura MoE (4 000 millones de parámetros activos, de ahí el sufijo A4B), aunque la model card no detalla la longitud de contexto ni la composición exacta del dataset de entrenamiento. El adaptador se publica como pesos safetensors de 0,3 GB, lo que confirma que se distribuye únicamente el delta LoRA y no el modelo completo.

Su relevancia radica en que el autor reporta mejoras sustanciales en suites de evaluación de criptografía post-cuántica (+17,64 puntos sobre el base en PQC-Frontier v2) manteniendo el rendimiento general del modelo base en benchmarks estándar (MMLU-Pro, MATH-500, IFEval), lo que sugiere que el ajuste está bien acotado al dominio sin degradar capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma 4) |
| Parametros totales | 26B (modelo base) |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base soporta las cuantizaciones habituales de Gemma 4) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (LoRA, 0,3 GB) |

## Arquitectura y entrenamiento

El adaptador se ha entrenado sobre google/gemma-4-26B-A4B-it, un modelo MoE con 26B parámetros totales y 4B activos. El procedimiento de post-entrenamiento combina dos ramas DPO que luego se fusionan mediante un model soup en espacio de pesos (50% cada una):

- Rama A (gemma4-v4-dpo-s55): SFT con ReST^EM protegido contra replay sobre 1 612 filas de v4_sft.jsonl, con LoRA attention-only (r=64, alpha=128, lr=2,5e-5, 1,5 épocas) partiendo de gemma4-v3-from-soup55-merged, seguido de DPO causal nativo sobre 611 pares (beta=0,05, lr=1,0e-5, r=32, alpha=64, 2 épocas).
- Rama B (gemma4-v4-dpo-base): DPO causal nativo directo desde el modelo base, sin deriva de expertos MoE (0%), sobre los mismos 611 pares con beta=0,04, lr=1,8e-5, r=64, alpha=128, 2 épocas.
- Mezcla final: 0,50 × rama A + 0,50 × rama B.

El dataset de entrenamiento es zlaabsi/Crypto-Frontier-Dataset. La model card no detalla el número total de tokens ni la composición del dataset, pero el foco declarado es criptografía post-cuántica, criptoanálisis y resolución de retos CTF estáticos.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Gemma 4.
- Conocimiento especializado en criptografía, criptografía post-cuántica (PQC), criptoanálisis y resolución de retos CTF.
- Razonamiento matemático y resolución de problemas (MATH-500: 85,33% en la suite General 400 reportada).
- Seguimiento de instrucciones (IFEval: 88,0% en la misma suite).
- Capacidad de tool calling heredada del base; la model card reporta un 11,67% de tool_call_tamper en PQC-Frontier v2, lo que indica que el modelo puede invocar herramientas aunque con riesgo de manipulación en el dominio criptográfico.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Auditoría y análisis de esquemas criptográficos post-cuánticos: el modelo puede revisar implementaciones de algoritmos basados en retículos o códigos y señalar debilidades estructurales, aprovechando el ajuste específico en PQC-Frontier.
- Resolución asistida de retos CTF de criptografía: en competiciones o entrenamiento, el modelo puede analizar enunciados de retos estáticos (RSA, curvas elípticas, cifrados simétricos) y proponer estrategias de ataque, con un 38,10% de acierto reportado en la categoría RSA de AICrypto Static CTF.
- Generación de explicaciones didácticas sobre criptografía: el modelo puede redactar material formativo sobre primitivas criptográficas, protocolos y amenazas post-cuánticas, manteniendo el rendimiento general del base en tareas de instrucción (IFEval 88%).
- Asistente de revisión de código criptográfico: integrado en pipelines de revisión, puede detectar patrones inseguros en implementaciones (por ejemplo, uso incorrecto de nonces o parámetros de curva) y sugerir alternativas seguras.
- Evaluación de resistencia de protocolos a ataques cuánticos: el modelo puede analizar especificaciones de protocolos y clasificar su exposición a ataques de Shor o Grover, útil en fases de diseño de sistemas que migran a PQC.
- Soporte en tareas de investigación en criptoanálisis: como asistente para generar hipótesis de ataques, resumir literatura o plantear experimentos, aprovechando el ajuste DPO que prioriza respuestas técnicamente correctas en el dominio.
- Automatización de clasificación de primitivas criptográficas: el modelo puede etiquetar y categorizar fragmentos de código o especificaciones según el esquema criptográfico que implementan (simétrico, asimétrico, matemático), con un 91,85% de acierto en AICrypto MCQ.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (suites selladas, sin contaminación):

| Suite | Base (gemma-4-26B-A4B-it) | V3 Champ | V4 Champ (este modelo) | Delta vs Base |
|---|---:|---:|---:|---:|
| PQC-Frontier v2 (test/val) | 21,53% (test) | 39,31% (test) | 39,17% (val) | +17,64 pts |
| General 400 (T=0) | 81,75% | 81,75% | 82,75% | +1,00 pt |
| AICrypto MCQ (135, T=0) | 90,37% (122/135) | 88,89% (120/135) | 91,85% (124/135) | +1,48 pts |
| AICrypto Static CTF (74, 8 turnos) | 13,51% (10/74) | 8,11% (6/74) | 13,51% (10/74) | 0,00 pts (RSA +4,77 pts) |
| CryptoBench (54, T=0) | 88,89% (48/54) | 96,30% (52/54) | 88,89% (48/54) | 0,00 pts |

Desglose adicional reportado en General 400: IFEval 88,0%, MATH-500 85,33%, MMLU-Pro 76,67%. En AICrypto MCQ: simétrico 97,56%, asimétrico 97,37%, matemático 95,24%. En PQC-Frontier v2: T1 80,0%, T3 11,0%, T4 31,67%, 0,0% de flags críticos, tool_call_tamper 11,67%. En CryptoBench: recall 97,22%.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco, pero requiere cargar el modelo base Gemma-4-26B-A4B-it (26B parámetros totales, 4B activos) para la inferencia.
- VRAM estimada para el modelo base en precisión completa (bf16): aproximadamente 52 GB para pesos, más overhead de activaciones y KV cache. Con cuantización 4-bit, el modelo base puede caber en torno a 14-16 GB, pero no se especifican cuantizaciones oficiales en la información disponible.
- GPU recomendadas para el modelo base en bf16: A100 80GB, H100 80GB o configuraciones multi-GPU. En cuantización 4-bit podría ejecutarse en RTX 4090 (24 GB) o GPUs con 16 GB o más, aunque no se confirma en la información disponible.
- Opciones de despliegue: no disponibles en la información proporcionada. Al tratarse de un adaptador LoRA sobre Gemma 4, sería desplegable con las herramientas que soporten el base (vLLM, TGI, llama.cpp si existe conversión GGUF), pero no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en criptografía | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-Crypto-Frontier-LoRA (este) | 26B totales / 4B activos (base) | no disponible | PQC-Frontier v2: 39,17%; AICrypto MCQ: 91,85% | apache-2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | PQC-Frontier v2: 21,53%; AICrypto MCQ: 90,37% | apache-2.0 | Hugging Face |
| zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier (V3) | 26B totales / 4B activos (base) | no disponible | PQC-Frontier v2: 39,31%; AICrypto MCQ: 88,89%; CryptoBench: 96,30% | apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos especializados en criptografía post-cuántica comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador se distribuye como LoRA (0,3 GB) y requiere cargar el modelo base google/gemma-4-26B-A4B-it para su uso; no es un modelo autocontenido.
- La model card no documenta sesgos conocidos, riesgo de alucinación específico ni limitaciones de idioma.
- En tareas de criptoanálisis de retos CTF estáticos, el acierto es bajo (13,51%, 10/74), por lo que no debe usarse como única herramienta en escenarios de seguridad reales.
- El 11,67% de tool_call_tamper reportado en PQC-Frontier v2 indica un riesgo no trivial de manipulación de llamadas a herramientas en el dominio criptográfico; conviene validar las invocaciones en producción.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener sus propios términos que deben verificarse antes de desplegar en producción.
- El número de descargas y likes es 0 en el momento de la consulta, lo que sugiere que el modelo es reciente y no ha sido ampliamente validado por la comunidad.
- No se documentan cuantizaciones oficiales ni opciones de despliegue, lo que puede complicar la integración en entornos de producción.
- El rendimiento en CryptoBench (88,89%) es inferior al de la versión V3 (96,30%), por lo que la elección entre versiones depende del caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo primario (V4 completo): https://huggingface.co/zlaabsi/Gemma-4-26B-A4B-Crypto-Frontier
- Dataset: https://huggingface.co/datasets/zlaabsi/Crypto-Frontier-Dataset
- Writeup e figuras interactivas: https://huggingface.co/spaces/zlaabsi/crypto-frontier
- Código: https://github.com/zlaabsi/halo
- Herramienta White Circle Halo: https://github.com/whitecircle/halo
