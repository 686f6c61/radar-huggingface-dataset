# quartzap1/Nemotron-3.5-Decision-8B-PayDispute-LoRA

## Resumen
Nemotron-3.5-Decision-8B-PayDispute-LoRA (etiquetado por su autor como Nemotron-3.5-Decision-8B-PayDispute) es un ajuste fino de tipo LoRA QLoRA, publicado por quartzap1, sobre el checkpoint base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`. Es un modelo de decisión "System-One" orientado a la adjudicación de disputas de pago y contracargos en Estados Unidos, cubriendo Regulation E (12 CFR §1005.6/§1005.11), Regulation Z (12 CFR §1026.12/§1026.13) y el estándar Visa Compelling Evidence 3.0.

El modelo recibe un objeto JSON de estado con la narrativa del consumidor, metadatos de cuenta y riel de pago, telemetría de autenticación, línea temporal de reporte, historial de Visa CE 3.0 y evidencia del comerciante, y produce en una sola pasada bidireccional seis decisiones tipadas: régimen regulatorio, familia de código de motivo, obligación de crédito provisional en 10 días hábiles, viabilidad de la defensa CE 3.0, nivel de responsabilidad del consumidor (0-3) y ruta de adjudicación.

Su relevancia reside en que se ha entrenado y medido para ejecutarse en una GPU de consumo de 12 GB (RTX 3060), con un tamaño de repositorio de 0,4 GB, datos propios de evaluación (`quartzap1/PayDispute-Decision-1.0`) y licencia OpenMDW-1.1 heredada del modelo base. El autor no reporta aún descargas ni valoraciones, por lo que la validación comunitaria es nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (Ministral 3, `NemotronForDecision` con código personalizado) |
| Parametros totales | 8,49B (checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (entrenamiento QLoRA); pesos publicados en BF16; compatible con vLLM y SGLang (otras cuantizaciones no disponibles) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | Safetensors (etiqueta `custom_code`; biblioteca `transformers`) |

Otros datos relevantes del repositorio: los parametros entrenables del adaptador son 89,1M (1,04% del total), distribuidos en 238 modulos de atencion y MLP con `r=32, alpha=64`; los embeddings de entrada y la cabeza de lectura de decisión permanecen congelados.

## Arquitectura y entrenamiento
El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, un checkpoint de 8,49B descrito por el autor como Ministral 3 bidireccional con interfaz nativa de decisión (`NemotronForDecision` / `system_one`). Sobre esa base se aplica un ajuste fino con QLoRA de 4 bits en formato NF4, con rango 32 y alpha 64, actualizando 238 modulos de atencion y MLP. La disposicion de entrenamiento es "packed state-blind" (`state_sees_no_questions`), con un 50% de barajado del orden de las opciones (`canonical_fraction=0.5`). Posteriormente, los pesos se fusionan en FP32 en memoria de CPU y se exportan como checkpoint BF16 independiente.

La función de pérdida combina clasificación y calibración: `CrossEntropy + 0.25 * Brier + 0.25 * OrdinalRPS`, denominada por el autor Calibration-Aware Ordinal DecisionLoss. El conjunto de datos es `quartzap1/PayDispute-Decision-1.0`, con 800 casos de entrenamiento, 150 de validación y 200 de test, lo que suma 6.900 decisiones tipadas y particiones disjuntas por grupo. No se menciona en la información disponible ningún uso de RLHF o DPO, ni el número de tokens de entrenamiento.

## Capacidades
- Decisión estructurada conjunta de seis tareas tipadas en una sola pasada: cuatro de selección (`regulatory_regime` con 4 opciones, `reason_code_family` con 8 opciones y `adjudication_route` con 5 opciones), dos binarias noul (`provisional_credit_10bd_required` y `ce3_merchant_defense_viable`) y una puntuación ordinal de responsabilidad del consumidor en cuatro niveles (0, 50, 500 y responsabilidad total).
- Salida estructurada (JSON) para integración en flujos de adjudicación.
- Aplicación de marcos regulatorios estadounidenses concretos: Regulation E, Regulation Z y Visa Compelling Evidence 3.0.
- Interpretación de narrativa libre del consumidor combinada con metadatos estructurados de cuenta, riel, autenticación, línea temporal y evidencia del comerciante.
- Invariancia al orden de opciones entrenada explícitamente (50% de permutación).
- Calibración probabilística evaluada (ECE, Brier, RPS).
- Soporte de despliegue declarado para vLLM y SGLang, además de `transformers`.
- No se mencionan capacidades de generación abierta de texto, código, matemáticas avanzadas, visión, audio, tool calling ni razonamiento multi-paso. El modelo no dispone de interfaz conversacional documentada.

## Casos de uso
- Adjudicación automática de contracargos en un PSP: el sistema envía el JSON de estado de la disputa y recibe familia de código de motivo y ruta de adjudicación; las 8 clases de `reason_code_family` coinciden con familias Visa/Mastercard reales (fraude CNP 10.4, fraude CP 10.1/10.3, errores de proceso 12.5/12.6, mercancía no recibida 13.1, recurrente cancelada 13.2, no descrito 13.3, crédito no procesado 13.6 y no disputable).
- Cumbimiento del plazo de crédito provisional bajo Reg E: la salida binaria `provisional_credit_10bd_required` permite marcar casos que requieren abono provisional en 10 días hábiles según 12 CFR §1005.11(c), reduciendo el riesgo de incumplimiento.
- Evaluación de defensas CE 3.0 antes de disputar un contracargo: `ce3_merchant_defense_viable` sirve como filtro previo a la presentación de evidencia convincente por parte del comerciante, evitando representments con baja probabilidad de éxito.
- Enrutado a revisión humana: la ruta `escalate_senior_fraud_analyst` combinada con el nivel de responsabilidad ordinal permite priorizar colas de trabajo y asignar los casos de mayor exposición económica.
- Estimación de exposición económica: el nivel de responsabilidad (`consumer_liability_tier`, 0 a 3) alimenta cálculos de pérdida esperada por cartera y decisiones de condonación.
- Clasificación de régimen regulatorio en ingestas: distinguir `reg_e_eft`, `reg_z_billing_error`, `network_or_ucc_only` y `out_of_scope_inquiry` dirige cada caso al equipo y al procedimiento correctos.
- Auditoría y control de calidad: con métricas de calibración (ECE 0,0341 y Brier 0,0498 en el adaptador empaquetado), las probabilidades de salida pueden usarse para fijar umbrales de auto-aprobación y auto-denegación supervisados por umbrales configurables.
- Integración en servicios de baja latencia: el despliegue declarado en vLLM y SGLang permite servir el modelo empaquetado con una mediana de 2.339 ms en RTX 3060 y 6,45 GB de VRAM pico.

## Benchmarks y rendimiento
Resultados del autor en el split de test retenido de `PayDispute-Decision-1.0` (200 casos, 1.200 decisiones; 50 casos para JSON generativo), medidos en NVIDIA GeForce RTX 3060 de 12 GB:

| Modelo | Precision | EM de caso (6/6) | Macro-F1 medio | NLL | Brier | ECE | RPS de puntuacion | Latencia p50 | VRAM pico |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nemotron 3.5 8B (QLoRA propio, single) | 94,00% | 76,00% | 93,80% | 0,1977 | 0,0498 | 0,0341 | 0,0557 | 5.166,5 ms | 9,82 GB |
| Nemotron 3.5 8B (QLoRA propio, packed) | 93,75% | 75,50% | 93,83% | 0,1878 | 0,0473 | 0,0331 | 0,0623 | 2.339,2 ms | 6,45 GB |
| BGE-Large 335M (sonda neuronal) | 92,50% | 79,00% | 90,99% | 0,1899 | 0,0528 | 0,0057 | 0,0573 | 7,2 ms | 0,75 GB |
| TF-IDF + HGB (tabular supervisado) | 91,17% | 71,00% | 88,63% | 0,3241 | 0,0672 | 0,0426 | 0,0559 | 23,8 ms | 0,00 GB |
| TF-IDF + LogReg (lineal supervisado) | 86,92% | 61,00% | 84,86% | 0,3179 | 0,0887 | 0,0149 | 0,1081 | 0,3 ms | 0,00 GB |
| Nemotron 3.5 8B (base, single) | 78,33% | 27,50% | 80,28% | 0,7664 | 0,1776 | 0,1428 | 0,2603 | 4.111,4 ms | 9,36 GB |
| Nemotron 3.5 8B (base, packed) | 77,33% | 22,50% | 78,33% | 0,7876 | 0,1876 | 0,1399 | 0,3093 | 1.867,0 ms | 5,92 GB |
| LiquidAI d1-2B (zero-shot) | 60,33% | 2,50% | 53,95% | 0,9380 | 0,2648 | 0,0909 | 0,2344 | 339,1 ms | 3,73 GB |
| Gemma-3-1B-IT (JSON generativo) | 50,00% | 0,00% | 22,37% | 1,4937 | 0,4004 | 0,3243 | 0,2936 | 4.216,3 ms | 1,99 GB |

Posicionamiento de referencia que cita el autor (Decision Index 0.4, benchmarks públicos a 31 de diciembre de 2026, clase de hasta 10B):

| Modelo de decision abierto | Parametros | Decision Index | Latencia mediana (RTX PRO 6000) | API nativa de decision |
|---|---:|---:|---:|---|
| `nvidia/NVIDIA-Nemotron-3.5-Decision-8B` | 8,5B | 70,61 | 18,3 ms | `NemotronForDecision` / `system_one` |
| `baselabs/elephant-1` | 9,4B | 72,24 | 113,7 ms | no disponible (informacion truncada en la fuente) |

## Requisitos de hardware
- VRAM estimada: configuracion empaquetada con pico de 6,45 GB y configuracion single con pico de 9,82 GB, medidos en RTX 3060 de 12 GB.
- Entrenamiento QLoRA validado sobre GPU de consumo de 12 GB (RTX 3060, RTX 4070) con cuantizacion 4-bit NF4.
- El autor indica como objetivo de servicio en BF16 GPUs Ampere, Hopper y Blackwell; no detalla necesidades de VRAM para ese despliegue.
- Inferencia en consumer GPU: si, dentro de las 12 GB indicadas para el adaptador; no se documentan pruebas en GPU de 8 GB.
- Opciones de despliegue declaradas: `transformers` con codigo personalizado, vLLM y SGLang.
- Latencia y throughput: en RTX 3060 la mediana p50 es de 5.166,5 ms (single) y 2.339,2 ms (packed); el autor cita 18,3 ms de mediana en RTX PRO 6000 para el modelo base `Nemotron-3.5-Decision-8B` no ajustado. El throughput en tokens por segundo no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en esta tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Decision-8B-PayDispute-LoRA (este) | 8,49B (89,1M entrenables) | no disponible | 93,75% precision, 75,50% EM de caso | OpenMDW-1.1 | Hugging Face, 0 descargas |
| `nvidia/NVIDIA-Nemotron-3.5-Decision-8B` (base) | 8,49B | no disponible | 77,33% precision, 22,50% EM de caso | OpenMDW-1.1 | Hugging Face |
| BGE-Large 335M (sonda neuronal) | 335M | no disponible | 92,50% precision, 79,00% EM de caso, 7,2 ms p50 | no disponible | utilizado en los benchmarks del autor |
| LiquidAI d1-2B (zero-shot) | 2B (clase) | no disponible | 60,33% precision, 2,50% EM de caso | no disponible | usado como referencia zero-shot |
| Gemma-3-1B-IT (JSON generativo) | 1B (clase) | no disponible | 50,00% precision, 0,00% EM de caso | no disponible | usado como referencia generativa |

La comparativa es interna al dataset del autor: no se han publicado resultados independientes de estos modelos sobre `PayDispute-Decision-1.0`.

## Limitaciones y advertencias
- Dominio estrictamente cerrado: las seis tareas corresponden a un esquema fijo y no se documenta capacidad de responder preguntas abiertas ni de generalizar a otras tareas de decisión.
- Unica lengua declarada: ingles; no hay soporte documentado de otros idiomas ni de narrativas no inglesas.
- Longitud de contexto no disponible: se desconoce el limite real para narrativas largas o historiales extensos de CE 3.0.
- Riesgo de alucinacion en el sentido de clasificacion normativa incorrecta: el modelo puede asignar regímenes regulatorios o umbrales de responsabilidad erróneos; los resultados se han medido solo sobre 200 casos de test, por lo que la variabilidad fuera de esa distribucion es desconocida.
- La sonda neuronal BGE-Large 335M obtiene un EM de caso superior (79,00% frente a 75,50%) y una latencia tres ordenes de magnitud menor (7,2 ms frente a 2.339,2 ms), y ademas mejor ECE (0,0057 frente a 0,0331); para cargas de alto volumen conviene evaluar esa alternativa.
- Los modelos tabulares supervisados alcanzan precisiones cercanas (91,17-86,92%) con coste de inferencia minimo, lo que reduce la ventaja practica del modelo grande en producción.
- Licencia OpenMDW-1.1 heredada del modelo base: deben revisarse las condiciones de uso comercial y redistribucion del texto de la licencia antes de desplegar en producción.
- El repositorio ocupa 0,4 GB, coherente con un adaptador o exportacion ligera; el checkpoint BF16 completo no parece distribuido alli, por lo que puede ser necesario aplicarlo sobre el modelo base.
- Requiere `custom_code` (`NemotronForDecision`), lo que implica ejecutar codigo remoto del autor y auditar su origen antes de usar en entornos regulados.
- Uso en procesos regulados: la salida del modelo no sustituye la revision humana ni el cumplimiento legal; se recomienda exigir explicabilidad y auditoria de cada decision.
- Cero descargas y cero valoraciones en Hugging Face: sin validacion externa ni pruebas independientes.
- Idiomas, sesgos y comportamiento ante entradas adversariales no documentados.

## Enlaces
- Repositorio del modelo: https://huggingface.co/quartzap1/Nemotron-3.5-Decision-8B-PayDispute-LoRA
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Conjunto de datos: https://huggingface.co/datasets/quartzap1/PayDispute-Decision-1.0
- Licencia OpenMDW-1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Imagen de ranking de benchmarks: assets/fig1_leaderboard_overview.png (en el repositorio)
- Mapa de calor por pregunta: assets/fig3_per_question_heatmap.png (en el repositorio)
- Curva de convergencia QLoRA: assets/fig5_training_curve.png (en el repositorio)
- Referencia regulatoria: 12 CFR §1005.6, 12 CFR §1005.11 (Regulation E); 12 CFR §1026.12, 12 CFR §1026.13 (Regulation Z); Visa Compelling Evidence 3.0
- Otros enlaces, papers y demos: no disponibles
