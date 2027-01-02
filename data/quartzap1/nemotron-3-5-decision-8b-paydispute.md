# quartzap1/Nemotron-3.5-Decision-8B-PayDispute

## Resumen

Nemotron-3.5-Decision-8B-PayDispute es un ajuste fino de dominio del modelo NVIDIA Nemotron-3.5-Decision-8B-BF16, publicado por el usuario quartzap1 en Hugging Face. Está especializado en la adjudicación de disputas de pago minorista en Estados Unidos y contracargos, un dominio regulado por el Reglamento E (12 CFR §1005.6/§1005.11), el Reglamento Z (12 CFR §1026.12/§1026.13) y el estándar Visa Compelling Evidence 3.0. Resuelve un problema concreto: dada una narrativa de disputa en texto libre junto con metadatos de cuenta, telemetría de autenticación, cronología de notificaciones y evidencias del comercio, el modelo puntúa de forma conjunta seis decisiones tipificadas en una única pasada bidireccional.

El modelo se apoya en una arquitectura Ministral 3 bidireccional de 8,49B parámetros (según la model card del autor). El ajuste se realizó con QLoRA 4-bit NF4 (`r=32, alpha=64`) sobre los módulos de atención y MLP, con 89,1M parámetros entrenables (1,04%), y los pesos se fusionaron en FP32 en CPU para producir un checkpoint BF16 autónomo. El paquete de datos `PayDispute-Decision-1.0` contiene 800 casos de entrenamiento, 150 de validación y 200 de test (6.900 decisiones tipificadas). Es relevante ahora porque propone una salida estructurada reproducible (una elección de 4 opciones, una de 8, dos binarias, una ordinal de 0 a 3 y una de 5) en lugar de generación libre, con requisitos de hardware modestos y bajo licencia OpenMDW-1.1.

El modelo declarado como objetivo corre en una GPU de consumo de 12 GB (RTX 3060) con cuantización QLoRA, y su despliegue standalone en BF16 está pensado para Ampere, Hopper y Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 bidireccional (`NemotronForDecision`, código personalizado) |
| Parametros totales | 8,49B (según la model card del autor) |
| Parametros activos | No aplica (no es MoE); 89,1M parámetros entrenables durante el ajuste (1,04%) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; pesos finales en BF16. Otros formatos no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | safetensors (checkpoint BF16 standalone) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, descrito como un Ministral 3 bidireccional de 8,49B parámetros, y se ajusta mediante 4-bit NF4 QLoRA con rango 32 y alfa 64 sobre 238 módulos de atención y MLP. Los embeddings de entrada (`embed_tokens`) y el cabezal de lectura de decisión (`lm_head`) se mantienen congelados, con el objetivo explícito de preservar la geometría exacta de los códigos de opción. El entrenamiento utiliza un empaquetado *state-blind* (`state_sees_no_questions`) con un 50% de barajado del orden de opciones (`canonical_fraction=0.5`), de modo que el estado no ve las preguntas y la posición de las opciones no filtra la respuesta.

La función de pérdida combina entropía cruzada con dos términos de calibración: `CrossEntropy + 0.25 * Brier + 0.25 * OrdinalRPS`. El corpus es `PayDispute-Decision-1.0`, con 800 casos de entrenamiento, 150 de validación y 200 de test, 6.900 decisiones tipificadas en total y particiones disjuntas por grupo. Tras el ajuste, los adaptadores se fusionan en FP32 sobre RAM de CPU y se exporta un checkpoint BF16 autónomo. La model card no indica la composición detallada del dataset, si hubo RLHF o DPO, ni el número total de tokens de entrenamiento.

## Capacidades

- Puntuación conjunta de 6 decisiones tipificadas en una sola pasada bidireccional empaquetada: `regulatory_regime` (4 opciones), `reason_code_family` (8 opciones), `provisional_credit_10bd_required` (nula), `ce3_merchant_defense_viable` (nula), `consumer_liability_tier` (ordinal 0-3) y `adjudication_route` (5 opciones).
- Aplicación de marcos regulatorios estadounidenses: Reglamento E (12 CFR §1005.6/§1005.11), Reglamento Z (12 CFR §1026.12/§1026.13) y Visa Compelling Evidence 3.0.
- Codificación de familias de códigos de motivo Visa y Mastercard (fraude CNP 10.4, fraude CP 10.1/10.3, error de procesamiento 12.5/12.6, mercancía no recibida 13.1, recurrencia cancelada 13.2, no descrito 13.3, crédito no procesado 13.6, no disputable por autorización).
- Cálculo del crédito provisional obligatorio de 10 días hábiles bajo el Reglamento E.
- Evaluación de la viabilidad de defensa del comercio bajo Visa Compelling Evidence 3.0.
- Asignación ordinal del nivel de responsabilidad del consumidor (0 a 3, hasta 500 dólares o ilimitada).
- Selección de ruta de adjudicación: aprobación automática de reembolso, emisión de crédito provisional con investigación, impugnación de la representación CE3, escalado a analista sénior de fraude o denegación automática con explicación escrita.
- Capacidad de salida estructurada tipada; la model card menciona JSON generativo como variante evaluada.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso; el modelo es de *feature-extraction* y decisión.

## Casos de uso

- Adjudicación previa de contracargos en tiempo real: el modelo recibe el estado JSON con narrativa y metadatos y devuelve las seis decisiones tipadas, permitiendo enrutar los casos hacia aprobación automática, investigación provisional o revisión humana con latencias declaradas de 2,3 s empaquetado en una RTX 3060.
- Cumplimiento del crédito provisional de 10 días hábiles del Reglamento E: la salida booleana `provisional_credit_10bd_required` se conecta directamente a un sistema de plazos y auditoría, evitando cálculos manuales sobre §1005.11(c).
- Defensa de representación bajo Visa Compelling Evidence 3.0: la decisión `ce3_merchant_defense_viable` permite identificar de forma automática qué disputas cuentan con evidencia suficiente del comercio y cuáles requieren impugnación (`challenge_ce3_representment`).
- Triaje masivo de expedientes: con un modelo de 8,49B y una necesidad de 5,92-6,45 GB de VRAM en modo empaquetado 4-bit, es viable procesar lotes de miles de expedientes en una única GPU de consumo.
- Auditoría y revisión de decisiones con explicación escrita: cuando `adjudication_route` devuelve `auto_deny_written_explanation`, el sistema puede generar la carta de denegación y conservar el vector de seis decisiones como registro auditable.
- Clasificación de códigos de motivo para informes de red: `reason_code_family` con 8 opciones permite consolidar estadísticas internas de disputas por familia (fraude, procesamiento, mercancía, recurrencia) sin depender de codificación manual.
- Escalado a analistas sénior de fraude: la ruta `escalate_senior_fraud_analyst` ofrece un mecanismo objetivo de derivación cuando el nivel de responsabilidad es tier 2 o 3 o la evidencia del comercio es ambigua.
- Evaluación de modelos de decisión en investigación: el paquete `PayDispute-Decision-1.0` (200 casos de test, 1.200 decisiones tipificadas) sirve como banco reproducible para comparar modelos de decisión regulatoria.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test reservado de `PayDispute-Decision-1.0` (200 casos, 1.200 decisiones tipificadas), medidos en una NVIDIA GeForce RTX 3060 de 12 GB. La variante "generativa JSON" emplea 50 casos. Datos tal como aparecen en la model card:

| Modelo | Accuracy | All-6 Case EM | Macro-F1 medio | NLL | Brier | ECE | Score RPS | Latencia p50 | VRAM pico |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nemotron 3.5 8B (QLoRA · Single) | 94,00% | 76,00% | 93,80% | 0,1977 | 0,0498 | 0,0341 | 0,0557 | 5166,5 ms | 9,82 GB |
| Nemotron 3.5 8B (QLoRA · Packed) | 93,75% | 75,50% | 93,83% | 0,1878 | 0,0473 | 0,0331 | 0,0623 | 2339,2 ms | 6,45 GB |
| BGE-Large 335M (Neural Probe) | 92,50% | 79,00% | 90,99% | 0,1899 | 0,0528 | 0,0057 | 0,0573 | 7,2 ms | 0,75 GB |
| TF-IDF + HGB (Supervised Tabular) | 91,17% | 71,00% | 88,63% | 0,3241 | 0,0672 | 0,0426 | 0,0559 | 23,8 ms | 0,00 GB |
| TF-IDF + LogReg (Supervised Linear) | 86,92% | 61,00% | 84,86% | 0,3179 | 0,0887 | 0,0149 | 0,1081 | 0,3 ms | 0,00 GB |
| Nemotron 3.5 8B (Base · Single) | 78,33% | 27,50% | 80,28% | 0,7664 | 0,1776 | 0,1428 | 0,2603 | 4111,4 ms | 9,36 GB |
| Nemotron 3.5 8B (Base · Packed) | 77,33% | 22,50% | 78,33% | 0,7876 | 0,1876 | 0,1399 | 0,3093 | 1867,0 ms | 5,92 GB |
| LiquidAI d1-3B (zero-shot) | 63,17% | 7,50% | 59,15% | 0,8404 | 0,2412 | 0,0990 | 0,2592 | 488,8 ms | 6,16 GB |
| LiquidAI d1-2B (zero-shot) | 60,33% | 2,50% | 53,95% | 0,9380 | 0,2648 | 0,0909 | 0,2344 | 339,1 ms | 3,73 GB |
| Gemma-3-1B-IT (JSON generativo) | 50,00% | 0,00% | 22,37% | 1,4937 | 0,4004 | 0,3243 | 0,2936 | 4216,3 ms | 1,99 GB |

La model card incluye además una tabla de posicionamiento del ecosistema (índice de decisión público 0.4, a 31 de diciembre de 2026) en la que `nvidia/NVIDIA-Nemotron-3.5-Decision-8B` figura con 8,5B parámetros, un índice público de 70,61 y una latencia mediana de 18,3 ms en RTX PRO 6000. El resto de la tabla está truncado en la información disponible. Todos los números son los declarados por el autor; no se ha reproducido independientemente ninguno.

## Requisitos de hardware

- VRAM medida en RTX 3060 12 GB por el autor: 9,82 GB en modo *single* y 6,45 GB en modo *packed* para la versión QLoRA; 9,36 GB y 5,92 GB respectivamente para el modelo base sin ajustar.
- GPU recomendadas: RTX 3060 12 GB o superior para QLoRA y para inferencia 4-bit; Ampere, Hopper o Blackwell para servir en BF16.
- Cabida en GPU de consumo: sí, según el autor, en RTX 3060 de 12 GB y RTX 4070; también en GPUs con 8 GB en modo empaquetado según el pico declarado de 6,45 GB.
- Opciones de despliegue: Transformers (librería declarada), vLLM y SGLang (etiquetados), con soporte de código personalizado (`custom_code`).
- Latencia declarada: 2.339,2 ms p50 en packed y 5.166,5 ms p50 en single sobre RTX 3060 12 GB. No se publican medidas de throughput en tokens/s.
- El tamaño del repositorio es de 17,0 GB, coherente con un checkpoint BF16 completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en el test | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Nemotron-3.5-Decision-8B-PayDispute (este) | 8,49B | No disponible | Accuracy 93,75-94,00%; Macro-F1 93,80-93,83% | OpenMDW-1.1 | Hugging Face (quartzap1) |
| `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` (base) | 8,49B | No disponible | Accuracy 77,33-78,33%; Macro-F1 78,33-80,28% | OpenMDW-1.1 | Hugging Face (NVIDIA) |
| BGE-Large 335M (neural probe) | 335M | No disponible | Accuracy 92,50%; Macro-F1 90,99%; ECE 0,0057 | No disponible en la información | No disponible |
| TF-IDF + HGB (tabular supervisado) | No disponible | No aplica | Accuracy 91,17%; Macro-F1 88,63% | No disponible | No disponible |
| LiquidAI d1-3B (zero-shot) | No disponible | No disponible | Accuracy 63,17%; Macro-F1 59,15% | No disponible | No disponible |

La principal diferencia frente a las alternativas clásicas es que los modelos tabulares y el probe neuronal obtienen resultados competitivos con latencia muy inferior (0,3-23,8 ms frente a 2.339 ms), a costa de requerir ingeniería de características específica del dominio. El modelo ajustado supera al base de NVIDIA en aproximadamente 15-16 puntos de accuracy y multiplica por más de dos la exactitud por caso completo.

## Limitaciones y advertencias

- Sesgo y dominio: entrenado únicamente en inglés y sobre un dataset propio de 800 casos, de alcance estadounidense (Reglamentos E y Z, Visa CE 3.0). Su comportamiento fuera de ese marco o en otras redes (por ejemplo Mastercard, aunque los códigos están presentes) no está documentado.
- Riesgo de alucinación: la arquitectura devuelve puntuaciones sobre un espacio de opciones cerrado, lo que reduce la generación libre, pero la model card también evalúa una variante de JSON generativo con accuracy muy inferior (50% en 50 casos, Gemma-3-1B-IT). Cualquier uso en producción debería emplear la salida tipada, no la generativa.
- Riesgo de generalización sobreajustada: las métricas proceden de un único split de test de 200 casos del mismo corpus de entrenamiento; no se han publicado validaciones cruzadas con otras fuentes.
- Calibración: ECE de 0,0331-0,0341, significativamente peor que el probe BGE-Large (0,0057). Si se usan las probabilidades como umbral operativo, conviene recalibrarlas.
- Trazabilidad: las métricas y las cifras de rendimiento son autorreportadas por quartzap1; no figuran resultados reproducidos por terceros.
- Licencia: OpenMDW-1.1, heredada del modelo base NVIDIA. Deben verificarse las obligaciones de atribución y las condiciones de uso comercial antes de desplegarlo.
- Uso regulatorio: las decisiones del modelo no sustituyen la evaluación de un profesional de cumplimiento; en particular, la asignación de responsabilidad del consumidor (tiers de 0 a 500 dólares o ilimitada) debe validarse contra la normativa vigente.
- Hardware: requiere `custom_code` (confianza remota en el repositorio de código del modelo) y `trust_remote_code` en Transformers; esto es una superficie de riesgo adicional en producción.
- Estadísticas de comunidad nulas: 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente (creado el 1 de enero de 2027) y sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quartzap1/Nemotron-3.5-Decision-8B-PayDispute
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Dataset: https://huggingface.co/datasets/quartzap1/PayDispute-Decision-1.0 (referenciado en el campo `datasets`; la URL no se confirma en la información disponible)
- Licencia OpenMDW-1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Referencia normativa Reglamento E: 12 CFR §1005.6 / §1005.11 (no se proporciona URL)
- Referencia normativa Reglamento Z: 12 CFR §1026.12 / §1026.13 (no se proporciona URL)
