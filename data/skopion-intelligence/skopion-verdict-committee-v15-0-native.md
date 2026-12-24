# SKOPION-Intelligence/skopion-verdict-committee-v15.0-native

## Resumen

SKOPION Verdict Committee v15.0 Native es un modelo de clasificación de texto y evaluación (llm-as-a-judge / reward model) desarrollado por SKOPION-Intelligence, orientado a la toma de decisiones auditables en entornos regulados europeos: infraestructuras críticas (KRITIS), NIS-2, DORA y el Reglamento de IA de la UE. No es un generador de texto generalista, sino un comité evaluador que emite veredictos comparando candidatos o clasificando casos, con garantías formales de invarianza de posición y abstención calibrada.

Técnicamente se presenta como una cascada especulativa "System 1.5" que combina un componente de 4B (82 % del cómputo) con otro de 27B (18 %), fusionados mediante SLERP (alpha = 0,85) y una cabeza residual MLP de decisión (`verdict_head.pt`), todo en `bfloat16` con una huella de memoria de 60,4 GB. Incorpora predicción conforme por split-conformal (alpha = 0,01) para emitir una señal determinista de abstención y revisión humana.

Su relevancia actual radica en que documenta métricas de consistencia bilateral (99,97 % en 5.405 pares intercambiados) y una auditoría energética por decisión (8,38 J), además de invarianza de decisión del 100 % entre BF16, INT8 e INT4 en 250 sondas de calibración. Es importante señalar que el repositorio es una tarjeta archivada sin pesos publicados: los binarios están sujetos a licencia propietaria y se suministran únicamente a entidades verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada especulativa "System 1.5" (4B Gear-1 + 27B Gear-2) con fusión SLERP (alpha = 0,85) y cabeza residual MLP de veredicto (`verdict_head.pt`) |
| Parametros totales | Escala compuesta 4B (82 %) + 27B (18 %); total exacto no disponible |
| Parametros activos | No disponible (no se declara como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, INT8 (perfil edge), INT4 (perfil pico) |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (propietaria, "other") |
| Formato de pesos | `.safetensors` (no publicados) y `verdict_head.pt`; repositorio solo con metadatos |

## Arquitectura y entrenamiento

El modelo se describe como una cascada especulativa "System 1.5": un "Gear-1" de 4B que resuelve la mayoría de las decisiones (82 %) y un "Gear-2" de 27B que interviene en el 18 % restante. Los pesos se obtienen por fusión SLERP completa con alpha = 0,85, sin adaptadores PEFT, y se añade una cabeza residual MLP nativa (`verdict_head.pt`) que produce el veredicto final. El entrenamiento se realizó de forma determinista en `bfloat16` dentro de asignaciones de HPC académico europeo aprobadas. La huella de memoria declarada en BF16 es de 60,4 GB.

Una innovación destacable es la invarianza de posición bilateral, entrenada con una pérdida simétrica denominada `S4`: el modelo debe emitir el mismo veredicto independientemente del orden `(A,B)` o `(B,A)` de los candidatos, lo que se mide en 35 suites de pares intercambiados. Además, se aplica calibración conforme por split-conformal con umbral de riesgo alpha = 0,01, que emite de forma determinista una señal de abstención y revisión humana cuando la no conformidad excede el límite de seguridad. El autor declara una ganancia de calibración OOD de 4,74x menos energía respecto a un monolítico de 31B con +1,36 pp de precisión, sin reglas heurísticas externas. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de texto y emisión de veredictos de decisión (pipeline `text-classification`).
- Evaluación comparativa tipo llm-as-a-judge y reward model: compara candidatos y determina preferencia.
- Invarianza al orden de presentación de candidatos (consistencia bilateral).
- Abstención calibrada: emite una señal determinista de revisión humana ante casos fuera de distribución.
- Cobertura de cumplimiento normativo en dominios KRITIS, NIS-2, DORA y contexto del Reglamento de IA de la UE (anexo IV).
- Multilingüe en inglés, alemán y polaco.
- Ejecución en perfil edge con cuantización INT8 e INT4 manteniendo, según el autor, invarianza de decisión.
- No se documentan capacidades de generación abierta, tool calling, agentes, visión ni audio.

## Casos de uso

- Evaluación automática de respuestas de modelos: usar el comité para puntuar o comparar salidas de otros LLM en pipelines de evaluación continua, aprovechando la invarianza de posición para evitar sesgos de orden en los pares comparados.
- Triaje de incidencias en infraestructuras críticas (KRITIS): clasificar y priorizar incidentes con un veredicto auditable y umbral conforme que deriva a revisión humana los casos dudosos.
- Cumplimiento NIS-2 y DORA: clasificar evidencias o documentación regulatoria y registrar la decisión junto con telemetría de auditoría, dado el enfoque declarado en estas normativas.
- Sistemas de soporte a la decisión en banca o seguros: puntuar solicitudes o expedientes con una salida determinista y una señal de abstención cuando el riesgo excede alpha = 0,01.
- Despliegue en borde en entornos industriales: emplear la variante pico INT4 (2,25 GB de memoria, 11,4 ms de latencia) en dispositivos tipo Jetson Orin NX para decisiones locales sin salida a la nube.
- Auditoría de conformidad del Reglamento de IA de la UE (anexo IV): usar el mecanismo de abstención calibrada y los manifiestos SHA-256 como evidencia de control de riesgos en expedientes técnicos.
- Monitorización de calidad en plataformas multilingües (inglés, alemán, polaco): clasificar contenidos o evaluar respuestas en los tres idiomas soportados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (el campo `verified` figura como `false` en el model-index):

| Metrica / suite | skopion-verdict-committee-v15.0-native | baselabs/mammoth-1-27b | basal-omni-1.0-ultra-31b | basal-omni-pico |
|---|---|---|---|---|
| Media Strict-54 externa (54 suites) | 94,86 % | 94,26 % | 93,50 % | 74,00 % |
| Wave-11 y Wave-12 KRITIS (13 suites, 3.900 items) | 100,00 % | 100,00 % | 100,00 % | no disponible |
| Consistencia bilateral de posición (35 suites, 5.405 pares) | 99,97 % (2 flips) | 98,19 % (76 flips) | 97,59 % (101 flips) | no disponible |
| RewardBench 2 (4-way strict) | 93,33 % (27B) / 89,33 % (9B) / 89,00 % (4B) | 91,00 % | 89,67 % | no disponible |
| Pack de decisión en polaco (6 suites, más de 1.000 items) | 100,00 % | 99,17 % | 98,89 % | 74,00 % |

Perfiles de ejecución y eficiencia energética declarados por el autor:

| Perfil | Precision | Memoria | Latencia | Energia | Strict-54 |
|---|---|---|---|---|---|
| Referencia HPC (BF16) | BF16 | 60,4 GB | 28,4 ms | 8,38 J/decisión | 94,86 % |
| skopion-verdict-4b-v15.0-pico-int4 | INT4 | 2,25 GB | 11,4 ms | 1,88 J/decisión | 93,97 % |
| skopion-verdict-4b-v15.0-edge-int8 | INT8 | 4,22 GB | 12,8 ms | no disponible | no disponible |

La model card indica también una invarianza de decisión del 100 % entre BF16, INT8 e INT4 sobre 250 sondas de calibración bilateral, con deriva máxima de probabilidad de 0,001255 en INT8 y 0,018734 en pico INT4.

## Requisitos de hardware

- Perfil de referencia BF16: huella declarada de 60,4 GB, lo que exige aceleradores de clase centro de datos (A100 80 GB, H100 80 GB) o reparto multi-GPU; no cabe en GPU de consumo.
- Perfil edge INT8: 4,22 GB de memoria y 12,8 ms de latencia, apto para estaciones de trabajo compactas y nodos de borde; cabe en GPU de consumo con 8 GB o más (por ejemplo, RTX 4060/4070).
- Perfil pico INT4: 2,25 GB de memoria y 11,4 ms de latencia; validado por el autor en HP ZGX Nano AI y Jetson Orin NX, y compatible con GPU de consumo de 4-6 GB.
- Despliegue: el repositorio declara compatibilidad con `transformers` y `endpoints_compatible`; no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI, y al no publicarse los pesos no es posible desplegarlo sin acuerdo previo con el autor.
- Consumo energético declarado: 8,38 J por decisión en la referencia BF16 y 1,88 J por decisión en pico INT4, medido como E = P_activa * t_decisión.
- Throughput estimado: no disponible (solo se publican latencias por decisión).

## Comparativa con modelos similares

| Criterio | skopion-verdict-committee-v15.0-native | baselabs/mammoth-1-27b | basal-omni-1.0-ultra-31b | basal-omni-pico |
|---|---|---|---|---|
| Escala | 4B + 27B en cascada | 27B | 31B | No disponible (perfil pico) |
| Strict-54 medio | 94,86 % | 94,26 % | 93,50 % | 74,00 % |
| Consistencia bilateral | 99,97 % | 98,19 % | 97,59 % | No disponible |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| Licencia | Propietaria (auditoría soberana) | No disponible | No disponible | No disponible |
| Disponibilidad de pesos | No publicados; suministro a entidades verificadas | No disponible | No disponible | No disponible |

Los tres comparadores se citan en la propia model card del autor; no se dispone de información independiente sobre sus licencias ni sobre la publicación de sus pesos.

## Limitaciones y advertencias

- El repositorio es una tarjeta archivada con `weights_published = false`: no contiene binarios `.safetensors` ni `verdict_head.pt`, solo la model card, la telemetría de evaluación y los manifiestos SHA-256. No es posible ejecutar el modelo desde Hugging Face.
- Las métricas del model-index figuran con `verified = false`; los resultados son declarados por el autor y no cuentan con verificación independiente.
- Licencia propietaria (`skopion-sovereign-kritis-audit-license-v1.0`): restringe el uso comercial y el acceso a entidades europeas verificadas de infraestructuras críticas e investigación, previa solicitud a través de los sitios del autor.
- Cobertura idiomática limitada a inglés, alemán y polaco; no hay datos de rendimiento en castellano.
- No se informa de la longitud de contexto, lo que impide evaluar el rendimiento en entradas largas.
- No se documentan sesgos conocidos ni tasas de alucinación medidas para este checkpoint; al ser un modelo de veredicto, el riesgo se traslada a decisiones de clasificación erróneas.
- La abstención calibrada (alpha = 0,01) debe integrarse en el flujo de trabajo con una cola real de revisión humana; ignorar la señal de abstención invalida la garantía de conformidad.
- La ganancia de eficiencia frente al monolítico de 31B se declara sobre suites de estrés OOD propias del autor, no en benchmarks públicos externos.
- Los comparadores citados no son modelos ampliamente documentados fuera de esta model card, por lo que la comparativa debe tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-committee-v15.0-native
- Dataset de evaluación: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Concept DOI (verificación empírica v34.5.0): https://doi.org/10.5281/zenodo.24005152
- Registro Zenodo: https://doi.org/10.5281/zenodo.25422892
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Sitio del autor (Polonia): https://skopion.pl
- Sitio del autor (Alemania): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Contacto: kontakt@skopion.pl, kontakt@skopion.de
