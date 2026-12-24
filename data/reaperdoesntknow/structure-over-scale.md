# reaperdoesntknow/Structure-Over-Scale

## Resumen
Structure Over Scale es un repositorio de Hugging Face asociado al trabajo de investigación «Structure Over Scale: CPU-Native Training of Sparse Cognitive Architectures at $1.60 Per Model», publicado por Convergent Intelligence LLC (Research Division) y atribuido a Roy C en marzo de 2026. Su tesis central es que, para arquitecturas escasas y geométricamente optimizadas por debajo de los 2.000 millones de parámetros, entrenar en CPU a FP32 ofrece una eficiencia de coste por capacidad muy superior al entrenamiento en GPU a FP16/BF16.

El trabajo reporta el entrenamiento de 15 modelos en cuatro familias arquitectónicas propias, Mixture of Attentions (MoA), fusión entre arquitecturas (Qemma), inteligencia de enjambre (SAGI) y modelos de lenguaje causal en espacio métrico (DiscoverLM), con un coste computacional total de 24 dólares en un único procesador AMD EPYC 9454P. Es relevante por su propuesta metodológica de siete pilares: preservación de precisión FP32, arquitecturas cognitivas escasas, currículo de desarrollo, ingesta continua de datos, optimización nativa para Zen 4, gobernanza termodinámica autorregulada y computación con estándares abiertos.

El repositorio no publica una model card convencional con especificaciones de inferencia del propio modelo, sino un artículo técnico. Esta ficha se redacta a partir de esa información disponible y marca como «no disponible» todo dato que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familias propias: Mixture of Attentions (MoA), fusión entre arquitecturas (Qemma), enjambre (SAGI) y espacio métrico (DiscoverLM). Transformer estándar no confirmado |
| Parametros totales | No disponible |
| Parametros activos | Entre el 0,02 % y el 7 % de los parámetros por token (arquitecturas escasas) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el entrenamiento se realiza en FP32 nativo |
| Idiomas soportados | Inglés (tag `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |
| Pipeline | No disponible |
| Precisión de entrenamiento | FP32 |
| Hardware de entrenamiento | AMD EPYC 9454P (48 núcleos, 96 hilos), AVX2, AOCL/OpenMP, NUMA-aware |
| Coste reportado de entrenamiento | 24 USD totales para 15 modelos; media de 1,60 USD por modelo |

## Arquitectura y entrenamiento
El trabajo no describe un transformer convencional, sino cuatro familias de arquitecturas escasas y «geométricamente correctas»: Mixture of Attentions (MoA), fusión entre arquitecturas (Qemma), inteligencia de enjambre (SAGI) y modelos de lenguaje causal en espacio métrico con atención métrica y cumplimiento de la desigualdad triangular (DiscoverLM). El diseño busca activar únicamente entre el 0,02 % y el 7 % de los parámetros por token, encajando mejor con el «branching» de la CPU que con el SIMD de la GPU.

El entrenamiento sigue un currículo de desarrollo que progresa de lenguaje a lógica, luego a transferencia y finalmente a profundidad. Se emplea ingesta continua de datos («belt-fed») para evitar desperdicio por truncamiento y se preserva FP32 de extremo a extremo. El artículo justifica esta decisión con una medida experimental del «impuesto de precisión»: en matrices 8×8 con cinco decimales, FP16 tiene un error absoluto medio de 2,53·10⁻⁴ frente a 4,35·10⁻⁸ en FP32, una ratio de 5.810× en una sola multiplicación, que se compone hasta una ratio de 23.225× a profundidad 50. No se reportan detalles sobre composición concreta del dataset, tokens totales vistos ni uso de RLHF/DPO.

## Capacidades
- Generación de texto en inglés.
- Razonamiento de lógica básica, según el currículo reportado.
- Modelado de lenguaje causal en las familias DiscoverLM y afines.
- Arquitecturas escasas con activación parcial selectiva por token.
- Ejecución e inferencia en CPU sin dependencia de CUDA.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento («thinking»): no disponibles o no documentadas.

## Casos de uso
- Prototipado educativo de formación en CPU: el trabajo permite reproducir entrenamientos completos por menos de 2 dólares por modelo en un EPYC 9454P, útil para laboratorios con presupuesto limitado o para docencia en universidades sin clúster GPU.
- Investigación en arquitecturas escasas: comparar MoA, Qemma, SAGI y DiscoverLM sobre la misma metodología permite aislar el efecto de la arquitectura sin el ruido del coste GPU.
- Inferencia en servidores sin aceleradores: los modelos están pensados para correr en CPU con AVX2 y FP32, lo que encaja en infraestructuras on-premise sin GPU.
- Experimentación en precisión numérica: las métricas de error FP16 vs FP32 a distinta profundidad son directamente reutilizables para justificar decisiones de cuantización frente a FP32.
- Evaluación de modelos con currículo de desarrollo: el esquema de ingesta continua y currículo de lenguaje → lógica → transferencia sirve como plantilla para datasets pequeños y bien estructurados.
- Pruebas de gobernanza autorregulada: el pilar de «gobernanza termodinámica» con medida emergente basada en discrepancia L2-star puede aplicarse en investigación de control interno de entrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos resultados empíricos presentes son las mediciones de error numérico FP16 frente a FP32:

| Profundidad | Error relativo FP32 | Error relativo FP16 | Ratio FP16/FP32 |
|---|---|---|---|
| 1 | 0,00003 % | 0,14 % | 4.850× |
| 10 | 0,00011 % | 0,68 % | 6.166× |
| 20 | 0,00008 % | 0,77 % | 9.371× |
| 50 | 0,00029 % | 6,71 % | 23.225× |

## Requisitos de hardware
- Entrenamiento reportado: un único AMD EPYC 9454P (48 núcleos, 96 hilos), con AVX2 FP32 y AOCL/OpenMP.
- VRAM para inferencia: no disponible; el entrenamiento no usa GPU.
- GPU recomendadas: no disponibles; el diseño es explícitamente CPU-nativo.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no documentada.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. El trabajo no proporciona comparativas de rendimiento frente a otros modelos del mismo rango, ni lista métricas de calidad (MMLU, HumanEval, GSM8K u otras) que permitan comparar con alternativas. El propio artículo declara no reclamar paridad con modelos frontera entrenados con billones de tokens.

## Limitaciones y advertencias
- Alcance limitado: el rodaje empírico es de 15 modelos pequeños (<2B según el texto), sin paridad con modelos grandes; el artículo lo reconoce expresamente.
- Sesgos: no documentados; los modelos se entrenan en inglés, sin cobertura multilingüe declarada.
- Riesgo de alucinación: no evaluado; no hay metricas de fidelidad.
- Licencia Apache 2.0: permite uso comercial si se cumplen las condiciones estándar de atribución y aviso de cambios.
- Dependencia de precisión: FP32 en CPU implica mayor coste por token que FP16/BF16 en GPU, por lo que su ventaja es de coste total de entrenamiento, no necesariamente de latencia de inferencia.
- Repositorio incipiente: coincidencia cero en descargas al momento de la consulta; no hay evidencia pública de producción.
- Ausencia de documentación operativa: no se publican formatos de pesos, tamaños exactos ni pipeline de inferencia; integrar el modelo en un producto requeriría contactar al autor o leer el artículo completo.
- Los datos experimentales del artículo no han sido validados de forma independiente en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- DOI del trabajo: https://doi.org/10.57967/hf/8165
- Autor: reaperdoesntknow (Convergent Intelligence LLC, Research Division)
