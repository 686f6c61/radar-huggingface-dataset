# SKOPION-Intelligence/skopion-verdict-4b-v15.0-pico-int4

## Resumen

SKOPION Verdict 4B v15.0 Pico-INT4 es un modelo de clasificación de texto y toma de decisiones (denominado *llm-as-a-judge* y *reward-model*) desarrollado por SKOPION-Intelligence. Con 4.000 millones de parámetros cuantizados a INT4 en bloques de 32 con cuantización no uniforme, ocupa unos 2,25 GB en memoria y está diseñado para ejecutarse en dispositivos *edge* como HP ZGX Nano AI, Jetson Orin NX o Raspberry Pi 5 de 8 GB. Su pipeline declarado es `text-classification` y cubre inglés, alemán y polaco.

El modelo se orienta a la evaluación binaria o comparativa de pares de candidatos dentro de flujos de cumplimiento normativo europeo (KRITIS, NIS-2, EU AI Act), auditoría y verificación criptográfica post-cuántica. Incorpora un cabezal residual MLP de decisión (`verdict_head.pt`) sobre un *backbone* fusionado por SLERP con `alpha = 0.85`, entrenado en `bfloat16` en asignaciones de HPC académico europeo, y aplica calibración conforme por *split-conformal* con umbral `alpha = 0.01` que emite la etiqueta `[ABSTAIN_HUMAN_REVIEW]` cuando la no conformidad supera el límite de seguridad.

Su relevancia actual radica en que esta ficha documenta un *checkpoint* archivado con `weights_published = false`: el repositorio publica tarjeta de modelo, telemetría de 56 suites de evaluación, auditoría energética por decisión y manifiestos de verificación SHA-256, pero los pesos no son de descarga abierta y se proporcionan bajo licencia soberana a entidades verificadas. Las cifras de benchmark son declaradas por el autor y figuran como no verificadas en el `model-index`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con *backbone* fusionado por SLERP y cabezal residual MLP de decisión (`verdict_head.pt`) |
| Parámetros totales | 4B |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 en bloques de 32 con cuantización no uniforme; también referenciados perfiles BF16, Edge-INT8 y Pico-INT4 |
| Idiomas soportados | Inglés (en), alemán (de), polaco (pl) |
| Licencia | `skopion-sovereign-kritis-audit-license-v1.0` (licencia propia, `license: other`) |
| Formato de pesos | `.safetensors` (backbone) y `verdict_head.pt` (cabezal); pesos no publicados (`weights_published = false`) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura Transformer de 4.000 millones de parámetros a la que se aplica una fusión de pesos mediante SLERP con `alpha = 0.85`, resultando en una ejecución independiente sin técnicas PEFT (*zero-PEFT*). Sobre esa base se añade un cabezal residual MLP de veredicto (`verdict_head.pt`) entrenado de forma determinista en `bfloat16` dentro de asignaciones de HPC académico europeo aprobadas. La cuantización INT4 en bloques de 32 con esquema no uniforme reduce la huella a 2,25 GB y mantiene una invariancia de decisión del 100 % exacta frente a BF16 e INT8 en 250 sondas bilaterales de calibración, con una deriva máxima de probabilidad de 0,001255 para INT8 y de 0,018734 para Pico-INT4.

El entrenamiento incorpora una pérdida simétrica `S4` pensada para garantizar invariancia al orden de los candidatos en comparaciones por pares (A, B) frente a (B, A), y una calibración conforme por *split-conformal* con `alpha = 0.01` que determina cuándo el sistema debe abstenerse y delegar en revisión humana. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. El autor declara una ganancia de calibración OOD de 1,88 J por decisión y +19,97 puntos porcentuales de precisión frente a `basal-omni-pico` en suites de estrés multidominio, sin reglas heurísticas externas.

## Capacidades

- Clasificación de texto y emisión de veredictos binarios o comparativos sobre pares de candidatos (pipeline `text-classification`).
- Función de *judge* y *reward model* para evaluar respuestas de otros modelos, con consistencia de posición del 99,97 % en pares intercambiados.
- Decisión con abstención calibrada: emite `[ABSTAIN_HUMAN_REVIEW]` cuando la no conformidad conforme supera el umbral `alpha = 0.01`.
- Soporte multilingüe en inglés, alemán y polaco, con un paquete de decisión en polaco de 6 suites y más de 1.000 ítems.
- Evaluación orientada a cumplimiento regulatorio: KRITIS, NIS-2, EU AI Act (anexo IV), DORA y criptografía post-cuántica.
- Ejecución en *edge* con baja huella de memoria y consumo energético medido por decisión.
- No se declara soporte de *tool calling*, function calling, agentes multi-paso, visión, audio, razonamiento matemático ni generación de texto libre.

## Casos de uso

- Auditoría de cumplimiento KRITIS y NIS-2: el modelo emite veredictos de conformidad sobre casos de evaluación regulatoria; su precisión declarada del 100 % en las olas 11 y 12 de suites KRITIS (3.900 ítems) lo hace adecuado como filtro previo a revisión humana.
- *LLM-as-a-judge* en pipelines internos de evaluación: se usa para comparar pares de respuestas generadas por otros modelos; la invariancia al orden de presentación evita sesgos de posición en la evaluación automática.
- Abstención automática en flujos de alto riesgo: la calibración conforme `alpha = 0.01` permite enrutar automáticamente a revisión humana los casos fuera de distribución, cumpliendo los requisitos de supervisión del EU AI Act.
- Despliegue en infraestructura crítica de borde: con 2,25 GB de memoria y 11,4 ms por decisión puede ejecutarse en Jetson Orin NX o Raspberry Pi 5 en instalaciones sin conectividad a centros de datos.
- Clasificación documental multilingüe en alemán, inglés y polaco: el paquete de decisión en polaco con 100 % declarado sobre más de 1.000 ítems lo sitúa como opción para triaje de documentos en esos tres idiomas.
- Monitorización energética y sostenibilidad de inferencia: el informe de julios por decisión (1,88 J) permite justificar presupuestos energéticos en despliegues de auditoría continua.
- Verificación de integridad criptográfica: los manifiestos SHA-256 publicados permiten integrar el modelo en cadenas de auditoría con verificación post-cuántica.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y la tarjeta del modelo, todos con `verified: false`.

| Métrica / familia de suites | skopion-verdict-4b-v15.0-pico-int4 | baselabs/mammoth-1-27b | basal-omni-1.0-ultra-31b | basal-omni-pico |
|---|---|---|---|---|
| Strict-54 External Mean (54 suites) | 93,97 % | 94,26 % | 93,50 % | 74,00 % |
| Strict-52-Verified Mean | 93,97 % | 94,26 % | 93,50 % | — |
| Wave-11 y Wave-12 Sovereign KRITIS (13 suites, 3.900 ítems) | 100,00 % | 100,00 % | 100,00 % | — |
| Consistencia bilateral de posición (35 suites, 5.405 pares) | 99,97 % (2 flips) | 98,19 % (76 flips) | 97,59 % (101 flips) | — |
| RewardBench 2 (4-Way estricto) | 93,33 % (27B) / 89,33 % (9B) / 89,00 % (4B) | 91,00 % | 89,67 % | — |
| Paquete polaco de 6 suites (más de 1.000 ítems) | 100,00 % | 99,17 % | 98,89 % | 74,00 % |

Datos adicionales de eficiencia declarados por el autor:

| Perfil | Plataforma | Precisión | Memoria | Latencia | Energía | Strict-54 |
|---|---|---|---|---|---|---|
| skopion-verdict-4b-v15.0-pico-int4 | HP ZGX Nano AI / Jetson Orin NX | INT4 | 2,25 GB | 11,4 ms | 1,88 J/decisión | 93,97 % |
| skopion-verdict-4b-v15.0-edge-int8 | Nodo edge / estación de trabajo compacta | INT8 | 4,22 GB | 12,8 ms | 3,14 J/decisión | 94,02 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,25 GB para el perfil Pico-INT4 y 4,22 GB para Edge-INT8, según los datos declarados por el autor.
- GPU recomendadas: no se especifican GPU de centro de datos; la plataforma objetivo principal declarada es HP ZGX Nano AI, Jetson Orin NX y Raspberry Pi 5 de 8 GB.
- Cabe en GPU de consumo: no se indica de forma explícita, pero con 2,25 GB de huella es compatible con tarjetas de 4 GB o superiores en teoría; el fabricante no lo confirma.
- Opciones de despliegue: la librería declarada es `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El modelo tiene el tag `endpoints_compatible`.
- Latencia y throughput: 11,4 ms por decisión en HP ZGX Nano AI o Jetson Orin NX con Pico-INT4; 12,8 ms en Edge-INT8. Consumo de 1,88 J y 3,14 J por decisión, respectivamente. El throughput no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento Strict-54 | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| skopion-verdict-4b-v15.0-pico-int4 | 4B (INT4) | No disponible | 93,97 % | skopion-sovereign-kritis-audit-license-v1.0 | No publicados (`weights_published = false`) |
| baselabs/mammoth-1-27b | 27B | No disponible | 94,26 % | No disponible en la información proporcionada | No disponible |
| basal-omni-1.0-ultra-31b | 31B | No disponible | 93,50 % | No disponible en la información proporcionada | No disponible |
| basal-omni-pico | No disponible | No disponible | 74,00 % | No disponible en la información proporcionada | No disponible |

La comparativa se limita a las cifras de referencia que incluía la propia tarjeta del autor; no se dispone de datos independientes de los modelos de referencia.

## Limitaciones y advertencias

- Los pesos no están publicados: el repositorio es un *checkpoint* archivado con `weights_published = false`; solo contiene tarjeta de modelo, telemetría, auditoría energética y manifiestos de verificación.
- La licencia `skopion-sovereign-kritis-audit-license-v1.0` restringe la cesión a entidades europeas verificadas de infraestructura crítica (KRITIS, NIS-2, DORA) y de investigación, gestionada mediante contacto con SKOPION; no es una licencia de uso comercial general.
- Todas las métricas declaradas figuran con `verified: false` en el `model-index`; no hay verificación independiente en la información proporcionada.
- La tabla de benchmarks del autor mezcla resultados de variantes de distintos tamaños (27B, 9B y 4B) en la fila de RewardBench 2, lo que impide atribuir la cifra al modelo de 4B sin ambigüedad.
- La invariancia de cuantización se declara sobre 250 sondas bilaterales de calibración, muestra reducida frente a las 16.140 evaluaciones del resto de suites.
- El soporte lingüístico se limita a inglés, alemán y polaco, por lo que cualquier evaluación en castellano u otros idiomas carece de cobertura declarada.
- No se documentan sesgos conocidos, longitud de contexto, composición del dataset de entrenamiento ni estrategia frente a alucinación; al tratarse de un modelo de clasificación de decisiones, la alucinación se manifiesta como veredictos incorrectos en lugar de texto inventado.
- Riesgo operativo de confiar en un 100 % declarado en suites KRITIS sin validación externa independiente; la abstención conforme reduce el riesgo, pero no lo elimina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v15.0-pico-int4
- Dataset de evaluación: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Página del programa de investigación (SKOPION, en alemán): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Sitio de SKOPION en Polonia: https://skopion.pl
- Concept DOI del paquete de verificación empírica v34.5.0: https://doi.org/10.5281/zenodo.24005152
- Registro del mismo paquete en Zenodo: https://doi.org/10.5281/zenodo.25422892
- Contacto (Alemania): kontakt@skopion.de
- Contacto (Polonia): kontakt@skopion.pl
