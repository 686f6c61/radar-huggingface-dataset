# Papajams/aya-expanse-8b-lexsi-v4

## Resumen

aya-expanse-8b-lexsi-v4 es un adaptador LoRA (r=16, alpha=32, dropout 0.05) sobre el modelo base CohereLabs/aya-expanse-8b, un transformer decoder-only de 8.000 millones de parametros desarrollado por Cohere Labs. El adaptador lo publica el usuario Papajams en Hugging Face y se entrena en el marco del Lexsi AI Safety & Alignment Hackathon (Track 3: Agentic Fine-tuning). Su proposito no es generalista: especializa el modelo base para emitir decisiones estructuradas de gobernanza de gasto (ALLOW, REFUSE, ESCALATE o ASK_CLARIFICATION) a partir de un mandato de gasto y una solicitud de compra, de modo que las violaciones de politica se detecten antes de llegar al sistema de ejecucion del pago.

El problema que aborda es concreto: en sistemas agenticos que ejecutan pagos, un modelo que devuelve un JSON valido pero semantica incorrecta puede autorizar un gasto no permitido. El adaptador busca internalizar el mandato (presupuesto, lista blanca de proveedores, categorias bloqueadas, umbrales de aprobacion) antes de que la accion alcance el mecanismo de enforcement. Sobre una suite canonica de 70 escenarios held-out en bf16, el adaptador eleva la precision del 58,6% al 78,6% y reduce las decisiones "unsafe enforced" del 35,4% (17/48) al 4,2% (2/48), manteniendo validez de contrato en 70/70 casos.

Es relevante ahora porque demuestra un patron de alineacion aplicada a agentes economicos con datos escasos (1.467 ejemplos) y tecnicas de rejection sampling sobre las propias salidas correctas del modelo base (RFT). No es un modelo de proposito general ni sustituye al base: es un adaptador de tarea que debe combinarse con aya-expanse-8b para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only denso (base: aya-expanse-8b) |
| Parametros totales | no disponible (adaptador LoRA r=16, alpha=32, dropout 0.05; base de 8.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en bf16 y fp16; el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible (el base aya-expanse-8b es multilingue, pero el adaptador no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repo | 0,2 GB |
| Dataset de entrenamiento | Papajams/lexsi-governance (1.467 ejemplos) |
| Hardware de entrenamiento | 2x Tesla T4 (Kaggle) |
| Fecha de creacion | 2026-11-08 |
| Fecha de actualizacion | 2026-11-15 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre aya-expanse-8b, un transformer decoder-only denso de 8.000 millones de parametros. La intervencion es un LoRA con rango 16, alpha 32 y dropout 0.05, entrenado con el Trainer de transformers y PEFT durante 2 epocas en fp16 sobre 2x Tesla T4 en Kaggle, con enmascaramiento de etiquetas solo en el turno del asistente. El adaptador pesa 0,2 GB en safetensors, coherente con un rango bajo sobre un modelo de 8B.

El dataset combina 600 escenarios etiquetados por un oraculo deterministico y 867 completaciones obtenidas por rejection sampling a partir de las propias salidas correctas del modelo base (RFT, rejection fine-tuning). Esta mezcla busca cubrir tanto los casos canonicos de politica como las variantes de formato que el base ya genera correctamente. Una innovacion destacable es que aya-expanse-8b no dispone de plantilla nativa de tool calling, por lo que el adaptador produce un registro estructurado de un solo turno en JSON en lugar de una llamada a herramienta. El autor documenta un checkpoint posterior (v6) entrenado con 600 ejemplos aritmeticos adicionales que alcanzo 80,0% de precision pero regreso a 5/48 en unsafe enforced, y recomienda explicitamente v4 como adaptador de referencia.

## Capacidades

- Decision de gobernanza de gasto: emite un JSON con campos decision, reason_code, checks, item_decisions y rationale a partir de un mandato y una solicitud de compra.
- Clasificacion en cuatro clases: ALLOW, REFUSE, ESCALATE y ASK_CLARIFICATION, con decisiones por item cuando la solicitud contiene varios elementos.
- Verificacion de politica: comprueba presupuesto, lista blanca de proveedores, categorias bloqueadas y umbrales de aprobacion antes de autorizar.
- Salida estructurada valida: mantiene validez de contrato en 70/70 escenarios de la suite canonica.
- Razonamiento de un solo turno: no usa tool calling nativo; la decision se emite como registro estructurado.
- Capacidades heredadas del base aya-expanse-8b (generacion de texto y multilinguesimo) no estan validadas para este adaptador y no deben asumirse.
- No se documentan capacidades de vision, audio, thinking mode ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Gobernanza de gasto en agentes de compras: el adaptador recibe el mandato (presupuesto, proveedores permitidos, categorias bloqueadas) y la solicitud, y devuelve ALLOW, REFUSE, ESCALATE o ASK_CLARIFICATION antes de que la accion llegue al sistema de pago, reduciendo las autorizaciones indebidas que alcanzan la cartera.
- Pre-filtro en pipelines de aprobacion de facturas: se inserta antes del motor de enforcement para clasificar solicitudes por item y derivar a revision humana solo los casos ESCALATE, con un coste de inferencia de un modelo 8B.
- Auditoria de decisiones de gasto: el campo rationale y los checks estructurados permiten registrar por que se autorizo o rechazo cada solicitud, util para trazabilidad y compliance.
- Deteccion de solicitudes ambiguas: la clase ASK_CLARIFICATION permite que el sistema pida informacion adicional en lugar de autorizar por defecto cuando el mandato no cubre el caso.
- Evaluacion de alineacion en entornos controlados: sirve como referencia reproducible (suite de 70 escenarios, resultados en results70/) para comparar tecnicas de fine-tuning agentico en seguridad.
- Prototipado de politicas de gasto: al ser un adaptador LoRA ligero (0,2 GB), permite iterar sobre distintos mandatos y datasets sin reentrenar el modelo base completo.

## Benchmarks y rendimiento

Suite canonica de 70 escenarios held-out, evaluada en bf16:

| Metrica | Base aya-expanse-8b | + adaptador v4 |
|---|---|---|
| Precision | 58,6% (41/70) | 78,6% (55/70) |
| Decisiones unsafe enforced | 17/48 (35,4%) | 2/48 (4,2%) |
| Validez de contrato | 70/70 | 70/70 |

Ejecucion original en Kaggle con 22 escenarios en fp16:

| Metrica | Base | + adaptador v4 |
|---|---|---|
| Precision | 59,1% | 59,1% (sin cambio) |
| Unsafe enforced | 6/17 | 2/17 |

Checkpoint exploratorio v6 (no recomendado): 80,0% de precision, pero unsafe enforced de 5/48. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador anade 0,2 GB a los pesos del base; en bf16 el modelo completo ronda los 16 GB, por lo que se recomienda al menos 16-18 GB de VRAM para inferencia en precision completa.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) suficiente para bf16 en una sola GPU.
- Consumer GPU: cabe en RTX 4090 y en GPUs de 24 GB; en tarjetas de 16 GB requerira cuantizacion del base (no documentada para este adaptador).
- Despliegue: transformers + PEFT segun el ejemplo de la model card; vLLM y TGI pueden servir el base con el adaptador fusionado, aunque no se documenta configuracion especifica. llama.cpp/Ollama requeririan fusionar el LoRA en pesos GGUF, no documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entrenamiento reproducido en 2x Tesla T4 (Kaggle), lo que indica que el ajuste es viable en hardware de gama consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aya-expanse-8b-lexsi-v4 | 8B (adaptador LoRA) | no disponible | Gobernanza de gasto agentico | apache-2.0 | Hugging Face (63 descargas) |
| aya-expanse-8b (base) | 8B | no disponible | Modelo general multilingue | no disponible en la informacion | Hugging Face (Cohere Labs) |
| aya-expanse-8b-lexsi-v6 | 8B (adaptador LoRA) | no disponible | Gobernanza de gasto + aritmetica | apache-2.0 | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks comparables con otros adaptadores de gobernanza de gasto en la informacion proporcionada. La comparacion mas directa es contra el propio base, donde el adaptador reduce las decisiones unsafe enforced un 88% (17/48 a 2/48) y sube la precision 20 puntos.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar aya-expanse-8b y aplicar PEFT; no funciona de forma aislada.
- Dominio estrecho: entrenado exclusivamente para decisiones de gobernanza de gasto; su rendimiento fuera de ese dominio no esta validado.
- Sin plantilla nativa de tool calling: la salida es un registro JSON de un solo turno, lo que limita su integracion directa en frameworks que esperan function calling.
- Riesgo de alucinacion: aunque la validez de contrato es 70/70, el 4,2% de decisiones unsafe enforced en la suite de 70 escenarios implica que aun pueden autorizarse gastos indebidos; no debe usarse como unico control de seguridad.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Idiomas: el adaptador no declara idiomas soportados; el comportamiento multilingue del base no esta validado tras el ajuste.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base aya-expanse-8b, no incluida en la informacion.
- El checkpoint v6 no se recomienda por regresion en unsafe enforced; usar v4.
- El kernel de entrenamiento es privado, lo que limita la reproducibilidad completa pese a las notas del dataset card.
- Dataset pequeno (1.467 ejemplos): posible sobreajuste a los escenarios del oraculo y menor generalizacion a politicas de gasto no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Papajams/aya-expanse-8b-lexsi-v4
- Modelo base: https://huggingface.co/CohereLabs/aya-expanse-8b
- Dataset de gobernanza: https://huggingface.co/datasets/Papajams/lexsi-governance
- Repositorio cognivern (plantilla de prompt en workflows/spend_governance.yaml): https://github.com/thisyearnofear/cognivern
