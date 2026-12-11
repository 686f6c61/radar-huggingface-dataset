# SKOPION-Intelligence/skopion-verdict-4b-v15.0-edge-int8

## Resumen

SKOPION Verdict 4B v15.0 Edge-INT8 es un modelo de decisión y clasificación de texto de 4.000 millones de parámetros, publicado por SKOPION-Intelligence, diseñado específicamente como juez automático (llm-as-a-judge) y modelo de recompensa para entornos de cumplimiento normativo europeo. Está orientado a la evaluación de decisiones binarias y comparativas (A frente a B) en contextos de infraestructura crítica (KRITIS), la directiva NIS-2 y el reglamento europeo de IA, con capacidades declaradas de abstención calibrada conforme al anexo IV del EU AI Act.

El modelo se distribuye en una variante cuantizada a INT8 con un peso en memoria declarado de 4,22 GB y una latencia de 12,8 ms por decisión, lo que lo sitúa en el segmento edge y de estación de trabajo soberana. Internamente combina una columna vertebral fusionada mediante SLERP (alpha = 0,85) con una cabeza residual MLP de veredicto (`verdict_head.pt`), entrenada de forma determinista en bfloat16. No se trata de un modelo generativo de propósito general, sino de un clasificador especializado con salida de decisión y tokens de abstención.

La relevancia actual del modelo reside en su enfoque hacia el cumplimiento normativo europeo y la auditabilidad criptográfica: la model card incluye manifiestos SHA-256, telemetría de 56 suites de evaluación y auditoría energética en julios por decisión. Sin embargo, el repositorio es una publicación de solo metadatos: los pesos neuronales no están disponibles públicamente y se aprovisionan bajo licencia a entidades verificadas de infraestructura crítica y centros de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con columna vertebral fusionada por SLERP y cabeza residual MLP de veredicto (`verdict_head.pt`) |
| Parametros totales | 4B (4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 group-wise symmetric (esta variante); INT4 (variante pico); BF16 (variante nativa) |
| Idiomas soportados | Ingles, aleman, polaco |
| Licencia | SKOPION Sovereign KRITIS Audit License v1.0 (licencia propietaria, no open source) |
| Formato de pesos | No disponible en el repositorio publico (los pesos se aprovisionan externamente; la model card menciona `.safetensors` y `verdict_head.pt`) |

## Arquitectura y entrenamiento

La arquitectura descrita combina una columna vertebral de tipo transformer fusionada mediante SLERP con alpha = 0,85, a la que se añade una cabeza residual MLP específica de veredicto (`verdict_head.pt`). El modelo se presenta como "zero-PEFT standalone", es decir, sin adaptadores PEFT en tiempo de inferencia: la fusión de pesos está integrada en el binario final. El entrenamiento de la cabeza se realizó de forma determinista en bfloat16 dentro de asignaciones de computación de alto rendimiento (HPC) académicas europeas aprobadas.

Entre las innovaciones técnicas declaradas destacan: una función de pérdida simétrica bilateral (denominada S4) que busca invariancia al orden de los candidatos, con un 99,97 % de consistencia en 5.405 pares intercambiados; una calibración conformal de riesgo con umbral alpha = 0,01 que emite tokens deterministas de abstención para revisión humana; y una invariancia de cuantización declarada del 100 % en la decisión entre BF16, INT8 e INT4, con una deriva máxima de probabilidad de 0,001255 para INT8. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de texto y emisión de veredictos de decisión binarios o comparativos (A frente a B) para tareas de evaluación automática.
- Función de juez automático (llm-as-a-judge) y modelo de recompensa para pipelines de evaluación y alineamiento.
- Invariancia al orden de presentación de candidatos gracias a la pérdida simétrica bilateral, con un 99,97 % de consistencia declarada.
- Abstención calibrada conforme al anexo IV del EU AI Act: emite tokens de abstención para revisión humana cuando la no conformidad supera el umbral de seguridad.
- Capacidades multilingües en inglés, alemán y polaco, con un paquete de decisión específico en polaco declarado al 100 %.
- Evaluación de cumplimiento normativo en contextos KRITIS, NIS-2 y DORA.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio ni tool calling.

## Casos de uso

- Evaluación automática de respuestas en pipelines de alineamiento: el modelo actúa como juez de recompensa comparando pares de respuestas candidatas, con invariancia al orden que reduce el sesgo posicional en la anotación automática.
- Auditoría de cumplimiento KRITIS y NIS-2: clasificación de decisiones y configuraciones frente a las suites de cumplimiento declaradas, con abstención calibrada cuando el caso queda fuera de la distribución de entrenamiento.
- Triaje con derivación a revisión humana: el mecanismo de abstención conformal permite integrar el modelo en flujos donde las decisiones de alto riesgo deben escalarse a un operador humano conforme al EU AI Act.
- Despliegue en infraestructura edge y estaciones de trabajo soberanas: con 4,22 GB en INT8 y 12,8 ms por decisión, es viable en nodos compactos con soporte AVX-512 VNNI para decisiones en tiempo casi real.
- Evaluación multilingüe en Europa central y del este: el soporte nativo de alemán y polaco lo hace adecuado para la validación de contenidos y decisiones en esos mercados sin traducción intermedia.
- Monitorización energética y de eficiencia en producción: la telemetría declarada de julios por decisión (3,14 J) permite presupuestar el coste energético de sistemas de decisión automatizada a gran escala.
- Verificación criptográfica de integridad de modelos: los manifiestos SHA-256 publicados facilitan la auditoría de la cadena de suministro del modelo en entornos regulados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Suite / metrica | skopion-verdict-4b v15.0 edge-int8 | baselabs/mammoth-1-27b | basal-omni-1.0-ultra-31b | basal-omni-pico |
|---|---|---|---|---|
| Strict-54 media externa (54 suites) | 94,02 % | 94,26 % | 93,50 % | 74,00 % |
| Strict-52 verificada | 94,02 % | 94,26 % | 93,50 % | No disponible |
| KRITIS olas 11 y 12 (13 suites, 3.900 items) | 100,00 % | 100,00 % | 100,00 % | No disponible |
| Consistencia posicional bilateral (35 suites, 5.405 pares) | 99,97 % (2 flips) | 98,19 % (76 flips) | 97,59 % (101 flips) | No disponible |
| RewardBench 2 (4-way estricto) | 93,33 % (27B) / 89,33 % (9B) / 89,00 % (4B) | 91,00 % | 89,67 % | No disponible |
| Paquete de decision polaco (6 suites, mas de 1.000 items) | 100,00 % | 99,17 % | 98,89 % | 74,00 % |

Perfil de eficiencia declarado por el autor:

| Perfil | Precision | Memoria | Latencia | Energia (J/decision) | Strict-54 |
|---|---|---|---|---|---|
| pico-int4 (Jetson Orin NX) | INT4 | 2,25 GB | 11,4 ms | 1,88 J | 93,97 % |
| edge-int8 (esta variante) | INT8 | 4,22 GB | 12,8 ms | 3,14 J | 94,02 % |
| native (nodo HPC) | BF16 | 8,04 GB | 14,6 ms | 3,87 J | 94,04 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 4,22 GB en INT8 (esta variante); 2,25 GB en la variante INT4; 8,04 GB en BF16.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona perfiles de ejecución edge, estación de trabajo soberana e IPC industrial con AVX-512 VNNI, así como HP ZGX Nano AI y Jetson Orin NX para la variante INT4.
- Cabe en GPU de consumo: sí, con 4,22 GB en INT8 es viable en GPUs de consumo con al menos 6 GB de VRAM, aunque el autor no publica una lista de modelos validados.
- Opciones de despliegue: se indica compatibilidad con la librería transformers y endpoints; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 12,8 ms por decisión en INT8, 11,4 ms en INT4 y 14,6 ms en BF16, según telemetría del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Precision (Strict-54) | Consistencia bilateral | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skopion-verdict-4b v15.0 edge-int8 | 4B | 94,02 % | 99,97 % | Propietaria SKOPION | Solo metadatos; pesos bajo solicitud |
| baselabs/mammoth-1-27b | 27B | 94,26 % | 98,19 % | No disponible | No disponible |
| basal-omni-1.0-ultra-31b | 31B | 93,50 % | 97,59 % | No disponible | No disponible |
| basal-omni-pico | No disponible | 74,00 % | No disponible | No disponible | No disponible |

El modelo de 4B iguala prácticamente el rendimiento de alternativas de 27B y 31B en la matriz Strict-54 con una huella de memoria muy inferior, y supera a ambas en consistencia posicional bilateral y en el paquete de decisión polaco. No se dispone de información sobre los modelos de referencia más allá de los datos de esta model card.

## Limitaciones y advertencias

- Los pesos no son de acceso público: el repositorio contiene solo la model card, la telemetría y los manifiestos de verificación; el uso real requiere aprovisionamiento bajo licencia desde skopion.de o skopion.pl.
- La licencia es propietaria (SKOPION Sovereign KRITIS Audit License v1.0) y está restringida a entidades verificadas de infraestructura crítica europea, NIS-2, DORA y centros de investigación; no es apta para uso comercial general sin acuerdo.
- Todos los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index; no hay evaluación independiente disponible.
- El modelo es un clasificador de decisión, no un generador: no debe emplearse para generación de texto libre, código o razonamiento abierto.
- Cobertura lingüística limitada a inglés, alemán y polaco; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación no evaluado en la información disponible; el mecanismo de abstención conformal mitiga parcialmente los casos fuera de distribución, pero no sustituye la validación humana en decisiones de alto riesgo.
- Sesgos conocidos: no documentados en la información proporcionada; la especialización en marcos regulatorios europeos puede introducir sesgo hacia interpretaciones normativas concretas.
- El identificador de fecha del repositorio (noviembre de 2026) y la ausencia de descargas o likes aconsejan tratar la disponibilidad y el soporte como inciertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v15.0-edge-int8
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Sitio del autor (Polonia): https://skopion.pl
- Sitio del autor (Alemania): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Dataset de referencia: SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites (en Hugging Face)
- Contacto: kontakt@skopion.pl y kontakt@skopion.de
