# shreku/policyforge-nemotron-35-lightning-e1-sft

## Resumen

PolicyForge Nemotron-35-Lightning E1-SFT es un adaptador LoRA (PEFT) entrenado mediante supervisión fina (SFT) sobre el modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, un transformer híbrido de 30.000 millones de parámetros totales con 3.000 millones activos (MoE). Lo desarrolla el usuario shreku en el marco de la competición White Circle Halo 2026 (track ft-nemotron), y su propósito es especializar el modelo base en la compilación verificada de enmiendas de políticas a funciones Python restringidas y deterministas (`decide(case)`), comprobadas en un sandbox AST.

El adaptador ocupa 34,90 MB y se entrenó con un dataset de 685 filas. Es relevante porque demuestra que un ajuste LoRA de bajo rango sobre un modelo híbrido Mamba-2 + MoE + Attention puede mejorar simultáneamente tareas de dominio (compilación de políticas, +2,49 pp en dev) y capacidades generales (GSM8K pasa de 23/200 a 135/200), sin degradar la retención en MMLU-Pro e IFEval. Además, el trabajo documenta una ley empírica de congelación de capas Mamba-2 (r=0) que reduce la deriva de anclaje 2,35× a costa de capacidad en RLVR multicláusula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Mamba-2 SSM + MoE + Attention (52 capas: 23 Mamba-2, 23 MoE, 6 Attention) |
| Parametros totales | 30.000 millones (modelo base); adaptador LoRA de 34,90 MB |
| Parametros activos | 3.000 millones (MoE, modelo base) |
| Longitud de contexto | no disponible (el estudio evalúa a @1024 tokens) |
| Tipos de cuantizacion | no disponible (se evaluó en BF16 con vLLM; el adaptador es PEFT/LoRA en safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base es un híbrido de 52 capas que combina 23 capas Mamba-2 (SSM), 23 capas MoE y 6 capas de atención, con 30.000 millones de parámetros totales y 3.000 millones activos. Sobre él se aplica un adaptador LoRA de rango compacto (34,90 MB) entrenado con SFT supervisado sobre el dataset `shreku/policyforge-nemotron-e1-sft-clean` (685 filas), en el checkpoint-86 con semilla s303.

El entrenamiento se centra en compilación de políticas: transformar enmiendas de texto normativo en funciones Python restringidas y ejecutables, verificadas en un sandbox AST (C1). El trabajo incluye un estudio de congelación de capas Mamba-2 bajo RLVR con Trace-CISPO, SBFL 2D y Anchor-KL: congelar Mamba-2 (r=0, solo atención, 7,13 MB) reduce la divergencia de anclaje (anchor_jsd) 2,35× (de 4,87e-4 a 2,07e-4) y logra el mejor B6 Macro (74,95%) y Tool-Use-80 (71/80), aunque reduce la capacidad de RLVR multicláusula frente a Mamba-2 descongelado. También se documenta una bifurcación de modo thinking a @1024: con think=True el modelo base alcanza 171/200 en GSM8K pero 0% en estatutos; con think=False recupera estatutos (65,4%) e IFEval (38/42) a costa de GSM8K (24/200). Una variante V9.4 con atención r=64 fue rechazada por regresión en real_statutes (-15,75 pp) y en falsos positivos de tool calling (3,1% → 21,9%).

## Capacidades

- Generación de texto en inglés con razonamiento y modo thinking (etiquetas think).
- Compilación de enmiendas de políticas a funciones Python deterministas y ejecutables (`decide(case)`), verificadas en sandbox AST.
- Razonamiento matemático (GSM8K: 135/200 tras SFT, frente a 23/200 del base).
- Seguimiento de instrucciones (IFEval: 37/42).
- Conocimiento general y razonamiento (MMLU-Pro: 129/200).
- Tool calling / function calling (Tool-Use-80: 69/80; 87,5% en competing_tools).
- Capacidades multilingües: solo inglés declarado.
- Capacidad de agente y razonamiento multi-paso en el dominio de compilación de políticas.

## Casos de uso

- Compilación de normativa a código ejecutable: el modelo transforma enmiendas de políticas escritas en funciones Python restringidas y deterministas, verificadas en sandbox AST, lo que permite auditar y ejecutar reglas de negocio sin intervención manual.
- CI/CD de políticas (Policy CI/CD): integrado en pipelines, el adaptador compila cambios normativos una sola vez y genera artefactos ejecutables verificables, reduciendo el riesgo de regresiones en reglas de cumplimiento.
- Gestión de cumplimiento normativo federal: con un 79,83% de precisión en 17 estatutos federales reales (eCFR + Catala) y 100% de ejecutabilidad, es adecuado para prototipos de traducción de normativa a lógica ejecutable.
- Asistentes con tool calling: su 69/80 en Tool-Use-80 y 87,5% en selección entre herramientas competidoras lo hacen útil en agentes que deben elegir y invocar funciones correctamente.
- Evaluación de razonamiento matemático en pipelines de verificación: el salto en GSM8K (de 23 a 135/200) permite usarlo en tareas de comprobación aritmética dentro de flujos de validación de políticas con cláusulas numéricas.
- Generación de código restringido y seguro: el sandbox AST y la naturaleza determinista de las funciones generadas lo hacen apto para entornos donde el código producido debe ser auditable y sin efectos laterales.
- Investigación en post-entrenamiento de modelos híbridos SSM/MoE: el estudio de congelación Mamba-2 y la bifurcación de modo thinking sirven como referencia reproducible para experimentos de estabilidad-plasticidad.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Tarea | Dataset | Metrica | Valor | Comparacion vs Base |
|---|---|---|---|---|
| Compilacion de enmiendas de politica | PolicyForge dev (E1-SFT s303) | Family-Macro B1 | 93,39% | +2,49 pp vs 90,90% (media 3 semillas 94,06%) |
| Compilacion de estatutos federales reales | Real Federal Statutes (17 eCFR + Catala) | Family-Macro B1 | 79,83% | +7,24 pp vs 72,59%, 100% ejecutable |
| Compilacion compleja de enmiendas | PolicyForge dev-hard (E1-SFT s303) | Family-Macro B1 | 12,34% | +7,03 pp vs 5,31% (caps 55→16, p<1e-12) |
| Retencion de capacidad general | PolicyForge B6 (442 items: IFEval + GSM8K + MMLU-Pro) | B6 Macro | 73,37% | +22,80 pp vs 50,57%; GSM8K 23→135/200 (+56,00 pp) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 30B en BF16 requiere aproximadamente 60 GB de VRAM, y el adaptador LoRA añade solo 34,90 MB.
- GPU recomendadas: no disponible en la información proporcionada; la evaluación se realizó con vLLM offline en BF16 con `mamba_ssm_cache_dtype=float32`.
- Cabe en GPU de consumo: no disponible; un modelo de 30B en BF16 no cabe en GPU de consumo estándar sin cuantización, y no se documentan opciones de cuantización.
- Opciones de despliegue: vLLM (usado en la evaluación); PEFT para cargar el adaptador sobre el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de referencia es el propio modelo base NVIDIA Nemotron-3.5-Lightning-30B-A3B-BF16, frente al cual el adaptador mejora en todas las suites evaluadas (dev +2,49 pp, real_statutes +7,24 pp, dev-hard +7,03 pp, B6 Macro +22,80 pp).

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El rendimiento en compilación compleja (dev-hard) es bajo en términos absolutos (12,34%), aunque mejora respecto al base.
- Riesgo de alucinación en la generación de código ejecutable: aunque se verifica en sandbox AST, las funciones generadas pueden ser sintácticamente válidas pero semánticamente incorrectas.
- La bifurcación de modo thinking implica un compromiso: think=True mejora GSM8K pero anula la compilación de estatutos (0%); think=False recupera estatutos pero degrada GSM8K.
- La congelación de capas Mamba-2 mejora la estabilidad pero reduce la capacidad de RLVR multicláusula.
- Licencia openmdw-1.1: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar como Apache 2.0 o MIT.
- El adaptador depende de una revisión fijada del modelo base (a9904d24bcc1d289a1950fa9d2b978c47cf903b9); cambios en el base pueden romper la compatibilidad.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/shreku/policyforge-nemotron-35-lightning-e1-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/shreku/policyforge-nemotron-e1-sft-clean
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Framework White Circle Halo: https://github.com/whitecircle/halo
- Rama de submission: https://github.com/shrreku/halo/tree/sub/ft-nemotron
- Writeup e Interactive Lab: https://policyforges.lovable.app/tracks/ft-nemotron
- Space unificado: https://huggingface.co/spaces/shreku/policyforge
- Post en X: https://x.com/shreyashh_s/status/2132383173707489483
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
