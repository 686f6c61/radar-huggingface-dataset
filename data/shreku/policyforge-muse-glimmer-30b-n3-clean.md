# shreku/policyforge-muse-glimmer-30b-n3-clean

## Resumen

PolicyForge · Muse-Glimmer-30B N3-Clean es un adaptador LoRA de post-entrenamiento publicado por el usuario shreku sobre el modelo base meta-models/Muse-Glimmer-30B (revision fijada 1297fd7dfeac4598948a5d15886968435c81c2b7). No se trata de un modelo completo, sino de un conjunto de pesos delta (1.5 GB en el repositorio, en formato safetensors) que debe aplicarse sobre el modelo base para obtener el modelo final. El adaptador se entrenó en el marco de la competición White Circle Halo (track ft-meta) con el método SMPO (una variante de optimización de preferencias con normalización por longitud) y un LoRA de rango 64 y alpha 128, aplicado únicamente a la torre de lenguaje.

El objetivo declarado del adaptador es la compilación de políticas: transformar especificaciones en lenguaje natural en programas ejecutables y estructurados (AST) que respeten contratos de sandbox, con énfasis en el cumplimiento estricto de restricciones, la reducción de falsas alarmas y la validez sintáctica de la salida. Según la model card, el adaptador mejora métricas de compilación de políticas sobre el modelo base en un conjunto de evaluación sellado (fresh_blind_v5) y en benchmarks estándar como IFEval, GSM8K y MMLU-Pro, aunque con caídas puntuales en algunas categorías.

La relevancia actual del artefacto es acotada: es un adaptador de competición con dos semillas publicadas (s303 en la raíz y s101 en replication_s101), sin pipeline declarado, sin idiomas especificados y con cero descargas en el momento de la consulta. Resulta útil para quien quiera reproducir o auditar el post-entrenamiento de compilación de políticas sobre Muse-Glimmer-30B, no como modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Muse-Glimmer-30B; LoRA de rango 64, alpha 128, aplicado a la torre de lenguaje |
| Parametros totales | No disponible (adaptador de 1.5 GB en safetensors; el modelo base es de 30B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento

El adaptador se construye sobre meta-models/Muse-Glimmer-30B, un transformer de 30B parámetros del que no se detallan en la información disponible ni la arquitectura interna (atención, número de capas, tipo de positional encoding) ni el contexto máximo. El post-entrenamiento emplea SMPO con normalización por longitud, con los hiperparámetros chosen_sft_ratio=1.0, beta=1.0 y target_margin=0.4, y un LoRA de rango 64 y alpha 128 limitado a la torre de lenguaje. Se publican dos semillas (s303 y s101) entrenadas con la misma receta; ambas superan una verificación de merge en BF16 con coseno de 0.9694 y 0.9687 respectivamente, y proyección de 0.9948 y 0.9945.

El conjunto de datos de entrenamiento es shreku/policyforge-n3-clean-atem-native, orientado a compilación de políticas y programas AST. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del propio SMPO. La innovación técnica destacable es el enfoque de "policy compilation": el adaptador internaliza un contrato de sandbox (C1) de modo que, con un prompt estándar sin pistas explícitas, alcanza un 93.66% en fresh_blind_v5, cifra que el modelo base solo logra cuando se le da el contrato de forma explícita en el prompt.

## Capacidades

- Generación de programas estructurados en formato AST para compilación de políticas, con énfasis en validez sintáctica (tasa de programas inválidos reducida del 3.82% al 0.69%).
- Cumplimiento de contratos y restricciones de sandbox sin necesidad de indicaciones explícitas en el prompt.
- Razonamiento multi-paso sobre reglas con estado, plazos de elegibilidad, precedencias y límites marginales.
- Tool calling y uso de herramientas: la retención en tool_use_retention_v1 sube del 93.75% al 98.75% con tasa de falsas alarmas del 0%.
- Seguimiento de instrucciones formativas: IFEval pasa de 36/42 a 42/42 en la semilla s303.
- Razonamiento matemático básico: GSM8K sube de 178/200 a 190/200.
- Conocimiento general: MMLU-Pro sube de 137/200 a 149/200 (s303) y 154/200 (s101).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Compilación de políticas de negocio a código: el adaptador traduce reglas de elegibilidad, plazos y precedencias a programas AST ejecutables, con una tasa de programas inválidos del 0.69% en la evaluación sellada, lo que reduce la necesidad de validación manual posterior.
- Automatización de revisiones de cumplimiento normativo: dado un conjunto de estatutos y un caso, el modelo genera la evaluación estructurada aplicando precedencias y límites; en real_statutes alcanza el 100% en ambas semillas.
- Generación de reglas para motores de decisión: integrado en un pipeline que compile la salida AST a un DSL interno, el adaptador sirve para producir reglas de elegibilidad con estado y fechas límite, donde mejora +6.14 pp sobre el modelo base.
- Asistentes de configuración de sandbox: al internalizar el contrato C1, el modelo puede generar configuraciones que respetan restricciones de seguridad sin que el operador tenga que repetir el contrato en cada prompt, lo que simplifica los sistemas de atención a desarrolladores.
- Evaluación de políticas con distracciones controladas: útil en pipelines de testeo de robustez, aunque con la advertencia de que la categoría sparse_distractor_schemas empeora (-6.56 pp en s303), por lo que conviene combinarlo con validadores externos en ese escenario.
- Filtrado y clasificación con tool calling: la retención del 98.75% con 0% de falsas alarmas en tool_use_retention_v1 lo hace adecuado para agentes que deben decidir cuándo invocar una herramienta sin disparar llamadas espurias.
- Reproducción de investigación en post-entrenamiento: las dos semillas publicadas con hashes verificables y métricas de merge permiten auditar la receta SMPO y comparar estabilidad entre semillas en entornos de investigación.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en modo offline con temperature=0, max_new_tokens=1024 y vLLM 0.32.0 sobre RTX 6000 PRO Blackwell, en el conjunto sellado fresh_blind_v5 (24 familias AST × 3 semillas = 5.760 pares):

| Metrica | Base E0 | N3-Clean s303 | N3-Clean s101 | Media 2 semillas |
|---|---:|---:|---:|---:|
| Macro B1 fresh_blind_v5 | 82,41% | 90,54% (+8,13 pp) | 88,30% (+5,89 pp) | +7,01 pp |
| Ventanas periódicas acotadas | 47,60% | 88,23% (+40,63 pp) | 75,52% (+27,92 pp) | +34,28 pp |
| Lookup multi-clave entre tablas | 83,44% | 91,67% (+8,23 pp) | 91,67% (+8,23 pp) | +8,23 pp |
| Elegibilidad con estado y plazos | 80,63% | 86,77% (+6,14 pp) | 80,94% (+0,31 pp) | +3,23 pp |
| Límites marginales y topes | 95,52% | 95,83% (+0,31 pp) | 95,83% (+0,31 pp) | +0,31 pp |
| Precedencias y anulaciones | 100,00% | 100,00% | 100,00% | +0,00 pp |
| Esquemas distractores dispersos | 87,29% | 80,73% (-6,56 pp) | 85,83% (-1,46 pp) | -4,01 pp |
| Tasa de falsas alarmas (menor mejor) | 10,69% | 4,60% (-6,09 pp) | 4,91% (-5,78 pp) | -5,94 pp |
| Tasa de programas inválidos (menor mejor) | 3,82% | 0,69% (-3,13 pp) | 0,69% (-3,13 pp) | -3,13 pp |
| Sealed v4 Blind (24 familias, Wave 2) | 80,01% | 87,53% (+7,52 pp, 22/24 ganadas) | 82,28% (+2,27 pp) | +4,90 pp |
| dev-hard (media 3 semillas) | 42,57% | 50,71% (+8,14 pp) | 64,31% (+21,74 pp) | +14,94 pp |
| real_statutes | 99,15% | 100,00% | 100,00% | +0,85 pp |
| tool_use_retention_v1 (FAR) | 93,75% (9,4%) | 98,75% (0,0% FAR) | 98,75% (0,0% FAR) | +5,00 pp |
| IFEval (42) | 36/42 (85,7%) | 42/42 (100,0%) | 39/42 (92,9%) | +10,7 pp |
| GSM8K (200) | 178/200 (89,0%) | 190/200 (95,0%) | 190/200 (95,0%) | +6,0 pp |
| MMLU-Pro (200) | 137/200 (68,5%) | 149/200 (74,5%) | 154/200 (77,0%) | +7,25 pp |

## Requisitos de hardware

- El adaptador pesa 1.5 GB en safetensors, pero la inferencia requiere cargar el modelo base completo de 30B parámetros.
- VRAM estimada para el modelo base en BF16: aproximadamente 60 GB, lo que exige GPU de 80 GB (A100 80GB, H100 80GB) o varias GPU en paralelo.
- Con cuantización de 4 bits del modelo base, la inferencia podría caber en GPU de consumo de 24 GB (RTX 4090, RTX 3090), aunque no se documentan cuantizaciones del adaptador ni del base en la información disponible.
- Despliegue: la model card cita vLLM 0.32.0 (imagen public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0) como entorno de evaluación; al ser un adaptador PEFT, también puede cargarse con la librería peft sobre transformers.
- Latencia y throughput: no disponibles.
- Hardware de referencia de las evaluaciones: RTX 6000 PRO Blackwell.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores comparables de compilación de políticas en la información proporcionada. Como referencia del modelo base y de alternativas genéricas de 30B, solo se puede contrastar lo siguiente:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PolicyForge Muse-Glimmer-30B N3-Clean (este) | Adaptador sobre 30B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| meta-models/Muse-Glimmer-30B (base) | 30B | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de 30B de propósito general | No disponible | No disponible | No disponible | No disponible |

No se han publicado comparaciones con otros adaptadores o modelos en la información disponible.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere descargar y cargar el modelo base meta-models/Muse-Glimmer-30B en la revisión exacta indicada para que los pesos sean válidos.
- El rendimiento cae en la categoría sparse_distractor_schemas: -6,56 pp en s303 y -1,46 pp en s101 respecto al base, por lo que no debe usarse sin validación externa en escenarios con esquemas distractores.
- screen_v2 también empeora (77,08% a 76,56% en s303 y 72,40% en s101).
- La model card reconoce que gran parte de la brecha del modelo base se explica por cumplimiento de contrato: con prompting explícito del contrato C1, el base alcanza 93,66% en fresh_blind_v5, superior al 90,54% del adaptador s303. El adaptador internaliza el contrato, pero no supera al base con contrato explícito.
- Riesgo de alucinación en la generación de programas AST: aunque la tasa de programas inválidos baja al 0,69%, sigue siendo no nula y requiere un validador sintáctico en producción.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 para los pesos del adaptador y el código de entrenamiento, con la salvedad de que los artefactos de la competición White Circle Halo se rigen por los términos de dicha competición, lo que puede imponer condiciones adicionales.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente.
- El repositorio no declara pipeline ni idiomas, lo que dificulta su integración automática en plataformas de despliegue.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/shreku/policyforge-muse-glimmer-30b-n3-clean
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/shreku/policyforge-n3-clean-atem-native
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
