# SKOPION-Intelligence/skopion-verdict-4b-v15.0-native

## Resumen

SKOPION Verdict 4B v15.0 Native-Sovereign es un modelo de decisión y clasificación de texto de 4.000 millones de parámetros desarrollado por SKOPION-Intelligence, orientado específicamente a tareas de evaluación automática (llm-as-a-judge), modelado de recompensa y veredictos de cumplimiento normativo en el ámbito de infraestructuras críticas europeas. El modelo se presenta como una alternativa soberana a los jueces automáticos de gran escala, con un foco explícito en KRITIS, NIS-2, DORA y el Reglamento Europeo de IA.

La arquitectura combina un backbone transformer fusionado mediante SLERP (alpha = 0.85) con una cabeza MLP residual de decisión (`verdict_head.pt`), ejecutada de forma determinista en bfloat16 sobre asignaciones de HPC académico europeo. El modelo no depende de PEFT ni de adaptadores externos: se distribuye como pesos completos standalone en safetensors BF16 con un footprint de 8,04 GB.

La relevancia actual del modelo radica en dos características poco habituales en esta categoría: una garantía de abstención conformal calibrada (alpha = 0.01) que emite el token `[ABSTAIN_HUMAN_REVIEW]` cuando la no conformidad supera los límites de seguridad, y una invariancia de posición bilateral que garantiza consistencia del 99,97% al intercambiar los candidatos evaluados (A,B) frente a (B,A). El acceso a los pesos está restringido a entidades verificadas bajo una licencia soberana propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone fusionado por SLERP (alpha = 0.85) y cabeza MLP residual de decisión (`verdict_head.pt`) |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (nativo), INT8 (edge), INT4 (pico) |
| Idiomas soportados | Ingles, aleman, polaco |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (acceso restringido a entidades verificadas) |
| Formato de pesos | Safetensors BF16 (8,04 GB) y `verdict_head.pt`; binarios no incluidos en el repositorio público (release solo de metadatos) |

## Arquitectura y entrenamiento

El modelo parte de un backbone transformer de 4B parámetros cuyos pesos han sido fusionados mediante SLERP (Spherical Linear Interpolation) con alpha = 0.85, lo que sugiere una combinación de dos o más checkpoints previos en el espacio esférico de pesos. Sobre ese backbone se acopla una cabeza MLP residual de decisión entrenada de forma determinista en bfloat16 dentro de asignaciones de HPC académico europeo aprobadas. No se emplean adaptadores PEFT: la ejecución es standalone con pesos completos.

El entrenamiento incorpora una pérdida simétrica de invariancia de posición (denominada S4) que penaliza discrepancias al evaluar pares de candidatos en orden (A,B) frente a (B,A), y una calibración conformal de umbral de riesgo con alpha = 0.01 que permite la abstención determinista. La model card reporta una ganancia de calibración OOD de +8,82 puntos porcentuales (de 90,63% a 99,44%) sin reglas heurísticas externas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto y emisión de veredictos binarios o multietiqueta para tareas de evaluación automatizada.
- LLM-as-a-judge: evaluación comparativa de pares de respuestas con invariancia de orden (A,B) frente a (B,A).
- Modelado de recompensa (reward model) para pipelines de alineamiento y selección de respuestas.
- Evaluación de cumplimiento normativo en marcos KRITIS, NIS-2, DORA y EU AI Act.
- Abstención conformal calibrada: emisión determinista del token `[ABSTAIN_HUMAN_REVIEW]` cuando la no conformidad supera el umbral alpha = 0.01.
- Soporte multilingüe en inglés, alemán y polaco, con un pack específico de decisión en polaco.
- Invariancia de posición bilateral verificada al 99,97% en 35 suites de pares intercambiados.
- Invariancia de decisión ante cuantización: 100% de acuerdo exacto entre BF16, INT8 e INT4 en 250 sondas bilaterales de calibración.
- Despliegue en edge: variantes INT8 (4,22 GB) e INT4 (2,25 GB) para nodos compactos y Jetson Orin NX.
- No se documentan capacidades de generación libre de texto, tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Evaluación automática de respuestas en pipelines de RLHF o RLAIF: el modelo actúa como juez que puntúa pares de respuestas generadas por otros modelos, con invariancia de orden que evita el sesgo de posición típico en jueces automáticos.
- Auditoría de cumplimiento KRITIS y NIS-2: clasificación determinista de evidencias documentales frente a los requisitos de las olas 11 y 12 del benchmark soberano, con abstención automática cuando la confianza no alcanza el umbral conformal.
- Triaje de decisiones en infraestructuras críticas: despliegue en nodos edge INT4 (2,25 GB, 11,4 ms por decisión, 1,88 J) para clasificar eventos operativos en entornos con restricciones energéticas y de conectividad.
- Verificación de conformidad con el EU AI Act (Anexo IV): el mecanismo de abstención conformal permite generar trazas auditables de cuándo el sistema derivó una decisión a revisión humana.
- Selección de respuestas en sistemas de atención al cliente regulados: el modelo compara pares de borradores de respuesta y emite un veredicto con consistencia bilateral, adecuado para entornos financieros o sanitarios bajo DORA.
- Procesamiento multilingüe en Europa central: clasificación de documentos en alemán y polaco con el pack de decisión en polaco (100% en 1.000+ ítems según el autor), útil para entidades con operaciones transfronterizas.
- Investigación en calibración conformal: el modelo sirve como referencia reproducible para estudiar abstención calibrada y invariancia de cuantización en jueces automáticos de pequeño tamaño.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | skopion-verdict-4b-v15.0-native | baselabs/mammoth-1-27b | basal-omni-1.0-ultra-31b | basal-omni-pico |
|---|---|---|---|---|
| Strict-54 External Mean (54 suites) | 94,04% | 94,26% | 93,50% | 74,00% |
| Strict-52-Verified Mean | 94,04% | 94,26% | 93,50% | — |
| Wave-11 y Wave-12 KRITIS (13 suites, 3.900 ítems) | 100,00% | 100,00% | 100,00% | — |
| Consistencia de posición bilateral (35 suites, 5.405 pares) | 99,97% (2 flips) | 98,19% (76 flips) | 97,59% (101 flips) | — |
| RewardBench 2 (4-Way Strict) | 93,33% (27B) / 89,33% (9B) / 89,00% (4B) | 91,00% | 89,67% | — |
| Pack de decisión polaco (6 suites, 1.000+ ítems) | 100,00% | 99,17% | 98,89% | 74,00% |

Perfil energético y de latencia declarado:

| Perfil | Precision | Memoria | Latencia | Energia | Strict-54 |
|---|---|---|---|---|---|
| pico-int4 (Jetson Orin NX) | INT4 | 2,25 GB | 11,4 ms | 1,88 J | 93,97% |
| edge-int8 | INT8 | 4,22 GB | 12,8 ms | 3,14 J | 94,02% |
| native (HPC) | BF16 | 8,04 GB | 14,6 ms | 3,87 J | 94,04% |
| committee-v15.0 (cascada 82% 4B + 18% 27B) | BF16 | 60,4 GB | 28,4 ms | 8,38 J | 94,86% |
| 9b-v15.0 | BF16 | 18,3 GB | 29,5 ms | 8,55 J | 94,25% |

## Requisitos de hardware

- VRAM estimada: 8,04 GB en BF16 nativo; 4,22 GB en INT8; 2,25 GB en INT4.
- GPU recomendadas: nodos HPC con A100 o H100 para el perfil BF16 de referencia; RTX 4090 o A6000 para BF16 en estación de trabajo; Jetson Orin NX o HP ZGX Nano AI para el perfil INT4.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con BF16 holgado, y en GPUs de 8-12 GB con INT8 o INT4.
- Opciones de despliegue: la model card solo referencia la librería `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia declarada: 14,6 ms por decisión en BF16 sobre nodo HPC de referencia; 12,8 ms en INT8; 11,4 ms en INT4.
- Consumo energético declarado: 3,87 J por decisión en BF16, 3,14 J en INT8 y 1,88 J en INT4.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict-54 | Consistencia bilateral | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| skopion-verdict-4b-v15.0-native | 4B | No disponible | 94,04% | 99,97% | Soberana restringida | Solo metadatos públicos; pesos bajo solicitud |
| baselabs/mammoth-1-27b | 27B | No disponible | 94,26% | 98,19% | No disponible | No disponible |
| basal-omni-1.0-ultra-31b | 31B | No disponible | 93,50% | 97,59% | No disponible | No disponible |
| basal-omni-pico | No disponible | No disponible | 74,00% | No disponible | No disponible | No disponible |

El modelo de 4B iguala prácticamente el rendimiento del de 27B (94,04% frente a 94,26%) con una séptima parte de los parámetros, y supera a ambos competidores en consistencia de posición bilateral. La contrapartida es una licencia restrictiva y la ausencia de pesos descargables directamente desde Hugging Face.

## Limitaciones y advertencias

- Los binarios de pesos no están incluidos en el repositorio público: la release es solo de metadatos y el acceso requiere verificación como entidad europea de infraestructura crítica o investigación.
- La licencia `skopion-sovereign-kritis-audit-license-v1.0` restringe el uso comercial y exige solicitud explícita; no es una licencia de código abierto.
- Todos los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index.
- Cobertura lingüística limitada a inglés, alemán y polaco; no se documenta soporte para castellano ni otras lenguas.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar su uso en documentos largos.
- El modelo está diseñado para clasificación y veredictos, no para generación libre de texto; no debe emplearse como modelo conversacional.
- Riesgo de alucinación no evaluado en la información disponible; el mecanismo de abstención conformal mitiga parcialmente este riesgo en dominios cubiertos por la calibración.
- Sesgos conocidos: no documentados.
- La latencia y el consumo energético declarados dependen del hardware de referencia (HPC y Jetson Orin NX); en otros entornos pueden variar.
- El token `[ABSTAIN_HUMAN_REVIEW]` requiere lógica de enrutamiento a revisión humana en el sistema anfitrión; el modelo no la implementa por sí mismo.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v15.0-native
- Dataset de evaluación: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Programa de investigación (Alemania): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal (Polonia): https://skopion.pl
- Contacto: kontakt@skopion.de / kontakt@skopion.pl
