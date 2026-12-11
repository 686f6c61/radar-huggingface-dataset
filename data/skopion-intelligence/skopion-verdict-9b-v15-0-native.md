# SKOPION-Intelligence/skopion-verdict-9b-v15.0-native

## Resumen

SKOPION Verdict 9B v15.0 Native es un modelo de decisión y clasificación de texto (pipeline `text-classification`) desarrollado por SKOPION-Intelligence, orientado a tareas de evaluación tipo LLM-as-a-judge, reward modeling y veredictos binarios o comparativos en entornos regulados. Está diseñado específicamente para su uso en infraestructuras críticas europeas sujetas a KRITIS, NIS-2 y al Reglamento Europeo de IA (EU AI Act), con especial énfasis en la invariancia posicional y en mecanismos de abstención calibrada.

El modelo parte de un backbone transformer de 9.000 millones de parámetros (BF16 nativo, con variantes Edge-INT8 y Pico-INT4) fusionado mediante SLERP (alpha = 0.85) y rematado con una cabeza MLP residual de veredicto (`verdict_head.pt`). Se distribuye como un lanzamiento de solo metadatos: la model card, la telemetría de evaluación de 56 suites y los manifiestos de verificación SHA-256 son públicos, pero los pesos neuronales están sujetos a licencia soberana y se aprovisionan únicamente a entidades verificadas.

La relevancia actual del modelo radica en su propuesta de garantías formales (abstención conformal calibrada con alpha = 0.01, invariancia bilateral de posición al 99,97%) y en su eficiencia energética declarada (8,55 julios por decisión), aspectos poco habituales en modelos de evaluación de este tamaño y que apuntan a despliegues en nodos de seguridad dedicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con backbone fusionado por SLERP (alpha = 0.85) y cabeza MLP residual de veredicto (`verdict_head.pt`) |
| Parámetros totales | 9B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 nativo, Edge-INT8, Pico-INT4 |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (other) |
| Formato de pesos | safetensors (BF16) + `verdict_head.pt`; variantes INT8 e INT4 |
| Pipeline | text-classification |
| Huella de memoria | 18,3 GB (BF16) / 9,61 GB (INT8) |
| Librería | transformers |
| Fecha de creación | 2026-11-05 |
| Última actualización | 2026-11-16 |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone transformer de 9B parámetros fusionado mediante SLERP con alpha = 0.85, al que se añade una cabeza MLP residual de decisión (`verdict_head.pt`) entrenada de forma determinista en bfloat16. No emplea PEFT ni adaptadores: la ejecución es completamente standalone. El entrenamiento se realizó, según la model card, en asignaciones aprobadas de HPC académico europeo, aunque no se especifican el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica principal es la calibración conformal de abstención (split-conformal, alpha = 0.01), que emite tokens deterministas de revisión humana cuando la no conformidad supera los umbrales de seguridad, en línea con el Anexo IV del EU AI Act. Además, se entrena con una pérdida simétrica S4 que garantiza invariancia ante el orden de los candidatos (A, B) frente a (B, A), y se reporta una ganancia de calibración OOD de +9,86 puntos porcentuales (89,58% a 99,44%) sin reglas heurísticas externas. La cuantización a INT8 e INT4 mantiene invariancia de decisión exacta (100% de acuerdo en 250 sondas bilaterales, con deriva máxima de probabilidad de 0,001255 en INT8 y 0,018734 en INT4).

## Capacidades

- Clasificación y emisión de veredictos binarios o comparativos sobre pares de candidatos (A, B) con invariancia posicional.
- Evaluación tipo LLM-as-a-judge y reward modeling para pipelines de alineamiento o selección de respuestas.
- Cumplimiento normativo: veredictos orientados a KRITIS, NIS-2, DORA y EU AI Act, con abstención calibrada cuando la confianza es insuficiente.
- Soporte multilingüe en inglés, alemán y polaco (con un pack específico de decisión en polaco de más de 1.000 ítems).
- Decisión con latencia baja (29,5 ms por decisión en BF16) y perfil energético medido (8,55 J por decisión).
- Invariancia de cuantización: mismas decisiones en BF16, INT8 e INT4 dentro de las sondas de calibración.
- Capacidad de ejecución en nodos HPC de referencia y en perfiles edge (variantes 4B).
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Auditoría de cumplimiento KRITIS/NIS-2: el modelo evalúa pares de configuraciones o políticas de seguridad y emite un veredicto con abstención automática cuando la no conformidad supera el umbral conformal, lo que permite integrarlo en flujos de auditoría regulada sin intervención manual en los casos claros.
- Evaluación de respuestas en pipelines de RLHF: como reward model o juez, clasifica pares de respuestas generadas por otros LLM; la invariancia posicional al 99,97% evita el sesgo de orden que afecta a otros jueces.
- Selección de proveedores o configuraciones en infraestructura crítica: dado un par de propuestas técnicas, el modelo emite un veredicto reproducible (misma salida con INT8 que con BF16), lo que facilita la trazabilidad y la reproducibilidad en procesos de compra pública.
- Moderación y triaje de decisiones sensibles: la emisión determinista de `[ABSTAIN_HUMAN_REVIEW]` permite derivar a revisión humana únicamente los casos de baja confianza, reduciendo la carga operativa.
- Despliegue en edge para seguridad perimetral: la variante 4B Pico-INT4 (2,25 GB, 11,4 ms, 1,88 J por decisión) cabe en dispositivos Jetson Orin NX o HP ZGX Nano AI para clasificación local sin conexión a la nube.
- Evaluación multilingüe en Europa central: el pack polaco con 100% de acierto en más de 1.000 ítems lo hace adecuado para flujos regulatorios en Polonia y Alemania.
- Verificación criptográfica de decisiones: los manifiestos SHA-256 permiten auditar que los pesos y la telemetría no han sido alterados, requisito habitual en entornos DORA.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Benchmark | skopion-verdict-9b-v15.0 | baselabs/mammoth-1-27b | basal-omni-1.0-ultra-31b | basal-omni-pico |
|---|---|---|---|---|
| Strict-54 media externa (54 suites) | 94,25% | 94,26% | 93,50% | 74,00% |
| Strict-52 verificada | 94,25% | 94,26% | 93,50% | — |
| KRITIS Wave-11 y Wave-12 (13 suites, 3.900 ítems) | 100,00% | 100,00% | 100,00% | — |
| Consistencia posicional bilateral (35 suites, 5.405 pares) | 99,97% (2 flips) | 98,19% (76 flips) | 97,59% (101 flips) | — |
| RewardBench 2 (4-way estricto) | 93,33% (27B) / 89,33% (9B) / 89,00% (4B) | 91,00% | 89,67% | — |
| Pack de decisión polaco (6 suites, >1.000 ítems) | 100,00% | 99,17% | 98,89% | 74,00% |

Matriz de perfiles de ejecución declarada:

| Perfil | Precisión | Memoria | Latencia | Energía (J/decisión) | Strict-54 |
|---|---|---|---|---|---|
| 4B Pico-INT4 (Jetson Orin NX) | INT4 | 2,25 GB | 11,4 ms | 1,88 J | 93,97% |
| 4B Edge-INT8 | INT8 | 4,22 GB | 12,8 ms | 3,14 J | 94,02% |
| 4B Native | BF16 | 8,04 GB | 14,6 ms | 3,87 J | 94,04% |
| Committee v15.0 (cascada 82% 4B + 18% 27B) | BF16 | 60,4 GB | 28,4 ms | 8,38 J | 94,86% |
| 9B Native | BF16 | 18,3 GB | 29,5 ms | 8,55 J | 94,25% |

## Requisitos de hardware

- VRAM estimada: 18,3 GB en BF16 y 9,61 GB en INT8 para la variante de 9B.
- GPU recomendadas: nodos HPC de referencia con GPU de centro de datos (A100, H100) para BF16; una RTX 4090 (24 GB) puede alojar la variante INT8 con margen ajustado.
- En GPU de consumo: la variante 9B en INT8 cabe en RTX 4090 y RTX 3090 (24 GB); la variante 4B Pico-INT4 (2,25 GB) cabe en Jetson Orin NX, HP ZGX Nano AI y GPUs de gama media.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 29,5 ms por decisión en BF16 (9B) y 11,4 ms en INT4 (4B Pico), con consumos de 8,55 J y 1,88 J por decisión respectivamente, medidos en nodos de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Strict-54 | Consistencia posicional | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| skopion-verdict-9b-v15.0-native | 9B | no disponible | 94,25% | 99,97% | Soberana (acceso restringido) | Solo metadatos públicos; pesos bajo aprovisionamiento |
| baselabs/mammoth-1-27b | 27B | no disponible | 94,26% | 98,19% | no disponible | no disponible |
| basal-omni-1.0-ultra-31b | 31B | no disponible | 93,50% | 97,59% | no disponible | no disponible |
| basal-omni-pico | no disponible | no disponible | 74,00% | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos de referencia citados por el propio autor; no se dispone de información independiente sobre sus licencias, contextos o disponibilidad.

## Limitaciones y advertencias

- Los pesos neuronales no son de descarga pública: el repositorio es de solo metadatos y el acceso a los binarios requiere aprovisionamiento por parte de SKOPION a entidades verificadas (KRITIS/NIS-2/DORA y research).
- Licencia propietaria (skopion-sovereign-kritis-audit-license-v1.0): no es una licencia open source y las condiciones de uso comercial dependen del acuerdo de aprovisionamiento.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false` en el model-index).
- Cobertura lingüística limitada a inglés, alemán y polaco; no se documenta soporte para castellano ni otras lenguas.
- No se especifican la longitud de contexto, el volumen de tokens de entrenamiento ni la composición del dataset, lo que dificulta evaluar el riesgo de sesgo y alucinación.
- El modelo está diseñado para clasificación y veredictos, no para generación abierta de texto; su uso fuera de ese dominio no está documentado.
- La abstención conformal depende de la calibración declarada (alpha = 0,01); si la distribución de entrada en producción se aleja de la de calibración, la garantía de cobertura puede degradarse.
- No se documentan integraciones con servidores de inferencia estándar (vLLM, TGI, llama.cpp), lo que puede complicar el despliegue en producción fuera de `transformers`.
- No se han publicado datos sobre sesgos demográficos, toxicidad ni robustez adversarial más allá de las suites propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-9b-v15.0-native
- Dataset de evaluación: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Sitio del autor (Polonia): https://skopion.pl
- Sitio del autor (Alemania): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Contacto: kontakt@skopion.pl / kontakt@skopion.de
