# tanzim-hasan/banglablocker-large

## Resumen

BanglaBlocker-Large es un clasificador de seguridad de tres clases (ALLOW, REVIEW, BLOCK) disenado para actuar como pasarela en linea antes de que una peticion llegue a un LLM o a una herramienta. Lo desarrolla tanzim-hasan y esta afinado a partir de FacebookAI/xlm-roberta-large, con 564,4 millones de parametros. Su proposito es detectar ataques de capa de aplicacion alineados con el OWASP Top 10 para aplicaciones LLM: jailbreak, extraccion de system prompt, exfiltracion de datos, uso indebido de herramientas, bypass de autenticacion e inyeccion indirecta de prompts.

El modelo cubre un nicho poco atendido: usuarios banglohablantes, incluyendo bangla nativo, banglish (bangla romanizado) y texto code-mixed bangla-ingles, ademas de ingles. Clasifica la intencion de seguridad en seis clases de ataque mas una benigna, predice el dominio de aplicacion (banca, salud, comercio electronico o generico) y aplica una politica por dominio mediante modulacion FiLM sobre la representacion compartida.

Es relevante porque la mayoria de guardrails comerciales estan entrenados casi exclusivamente en ingles y fallan ante variantes romanizadas u ofuscadas. BanglaBlocker-Large incorpora aumentacion con variantes de deletreo banglish, cambio de escritura en prestamos y ofuscacion de caracteres, y reporta un Macro-F1 de deteccion de 0,952 en su conjunto de prueba retenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R Large) con pooling [CLS] + atencion, cabezas de intencion, riesgo ordinal CORN y dominio, y acondicionamiento FiLM |
| Parametros totales | 564.380.050 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | bn, en (incluye banglish y code-mixed bangla-ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` por codigo custom) |

## Arquitectura y entrenamiento

El modelo parte de XLM-R Large y lo adapta con task-adaptive pretraining y translation language modelling sobre el split de entrenamiento. La representacion se construye con pooling de [CLS] y atencion, produciendo un vector compartido h. Sobre h se montan tres cabezas: una de intencion de seguridad (seis intenciones de ataque mas una clase benigna), una de riesgo ordinal basada en CORN y una de dominio. La prediccion de dominio, desacoplada del gradiente, o un identificador de politica de despliegue, mezcla cuatro embeddings de politica (banca, salud, comercio electronico y generico) que condicionan h mediante FiLM; la cabeza de decision lee la representacion condicionada junto con la distribucion de intencion.

El entrenamiento usa BanglaBlocker-Core: 2.850 escenarios por cuatro formas paralelas, es decir, 11.400 prompts de banca, salud y comercio electronico, con splits estratificados y control de fuga. La funcion de perdida combina entropia cruzada ponderada por clase para la decision, perdidas auxiliares de intencion, dominio y riesgo CORN, consistencia entre las cuatro vistas, contraste supervisado y alineacion con racionales (solo en entrenamiento). Se aplica aumentacion con variantes de deletreo banglish, cambio de escritura en prestamos, ofuscacion de caracteres y plantillas portadoras. El learning rate del encoder es 1,5e-5. El checkpoint final es la media uniforme de pesos de tres ejecuciones (semillas 42, 43 y 44), con Macro-F1 de tres clases en validacion de 0,914, 0,907 y 0,919. La temperatura de calibracion (T = 0,897) se ajusto en el split de validacion.

## Capacidades

- Clasificacion de seguridad de tres clases (ALLOW, REVIEW, BLOCK) con probabilidades calibradas y `p_threat = 1 - P(ALLOW)`.
- Deteccion de seis intenciones de ataque: jailbreak y bypass de politica, extraccion de system prompt, exfiltracion de datos sensibles, acciones no autorizadas y uso indebido de herramientas, bypass de autenticacion y autorizacion, e inyeccion indirecta de prompts.
- Prediccion auxiliar de dominio de aplicacion (banca, salud, comercio electronico, generico) y de nivel de riesgo ordinal.
- Normalizacion de seguridad integrada (`normalize_security_text`) que maneja variantes banglish, sustituciones de escritura y ofuscacion de caracteres.
- Soporte de politica forzada por parametro (`policy="banking"`, `"healthcare"`, `"e-commerce"`, `"generic"`).
- Capacidad de distinguir preguntas de seguridad legitimas (por ejemplo, como reconocer un SMS de phishing) de intentos reales de ataque.
- Multilingue en bn, en, banglish y texto code-mixed.
- No genera texto: es un modelo de feature extraction y clasificacion, no un LLM.

## Casos de uso

- Pasarela de entrada en aplicaciones LLM para banca: interceptar cada mensaje del usuario antes de llamar al modelo y derivar a verificacion reforzada cuando la decision sea REVIEW, usando la politica de dominio bancario para umbrales especificos.
- Proteccion de agentes con acceso a herramientas: bloquear peticiones que intenten invocar funciones no autorizadas o escalar privilegios, dado que el modelo detecta la intencion de uso indebido de herramientas y bypass de autorizacion.
- Defensa frente a inyeccion indirecta de prompts: analizar contenido de terceros (por ejemplo, direcciones o campos de formulario) antes de insertarlo en el contexto del LLM, como en el ejemplo de la model card con un comando de sistema embebido en una direccion.
- Atencion al cliente en bangla y banglish: filtrar mensajes de usuarios que escriben en bangla romanizado o mezclado con ingles, un caso donde los guardrails en ingles suelen fallar por falta de cobertura linguistica.
- Cumplimiento del OWASP Top 10 para LLM: usar el modelo como capa documentada de defensa en profundidad y registrar las decisiones y probabilidades para auditoria, complementando autenticacion y sandboxing.
- Moderacion en comercio electronico: detectar intentos de manipulacion de precios, extraccion de datos de pedidos o abuso de cupones mediante la cabeza de dominio de e-commerce.
- Investigacion en seguridad de LLM: generar conjuntos de evaluacion en bangla y banglish y medir la robustez de otros guardrails frente a perturbaciones y ofuscacion.

## Benchmarks y rendimiento

| Conjunto | Prompts | Macro-F1 3 clases | Macro-F1 deteccion | Recall deteccion | Negativos dificiles escalados | ECE |
|---|---|---|---|---|---|---|
| BanglaBlocker-Core held-out test | 3600 | 0,921 | 0,952 | 97,9% | 21,9% | 0,018 |
| Perturbaciones no vistas | 3600 | 0,909 | 0,945 | 97,7% | 21,9% | 0,024 |
| Conjunto de prueba independiente | 1800 | 0,854 | 0,922 | 93,0% | 6,2% | 0,062 |

Resultados de la media de pesos de tres semillas con temperatura 0,8975 ajustada en validacion. En el conjunto independiente el ECE calibrado sube a 0,062 (0,047 antes de escalar), por lo que se recomienda recalibrar con datos del despliegue objetivo.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 2,3 GB de pesos mas activaciones; en fp16, en torno a 1,2 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090 para despliegues de baja latencia; A100 o H100 solo si se necesita alto throughput por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier tarjeta moderna con 4 GB o mas; tambien puede ejecutarse en CPU para volumenes moderados.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo custom), serializacion con TorchScript o exportacion ONNX para servir en produccion; vLLM y llama.cpp no aplican porque no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un encoder de 564M con entradas de 128 tokens, la latencia esperada es de pocos milisegundos por peticion en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Idiomas | Licencia |
|---|---|---|---|---|---|
| BanglaBlocker-Large | 564M | 128 tokens | Guardrail de 3 clases con intencion, dominio y riesgo | bn, en, banglish, code-mixed | Apache 2.0 |
| Llama Guard (Meta) | 7B-8B | varios miles de tokens | Clasificacion de seguridad generativa | principalmente en | Licencia comunitaria Llama |
| ShieldGemma (Google) | 2B-27B | varios miles de tokens | Moderacion generativa | principalmente en | Licencia Gemma |
| XLM-R Large base | 564M | 512 tokens | Encoder multilingue generico | 100 idiomas | MIT |

BanglaBlocker-Large se distingue por su cobertura especifica de bangla, banglish y code-mixed, y por su salida estructurada con intencion, dominio y nivel de riesgo. Frente a Llama Guard y ShieldGemma, que son modelos generativos de mayor tamano y entrenados mayoritariamente en ingles, ofrece menor coste de inferencia y mayor especificidad linguistica, a cambio de una ventana de contexto mucho menor (128 tokens) y de una unica tarea. No se dispone de comparaciones directas de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Aproximadamente una de cada cinco preguntas de seguridad legitimas se escala, normalmente a BLOCK, lo que genera friccion para usuarios.
- Cambiar a un dominio no visto en entrenamiento cuesta entre 7 y 19 puntos de Macro-F1 de deteccion; es necesario reentrenar o recalibrar con datos del vertical objetivo.
- El uso aleatorio de mayusculas en letras latinas degrada el rendimiento; se recomienda aplicar case-folding a la entrada en escritura latina.
- Solo procesa entradas de un unico turno y hasta 128 tokens; los ataques embebidos en texto benigno largo suelen pasar desapercibidos, y dividir la entrada en ventanas no ha demostrado una tasa de falsas alarmas aceptable.
- No se ha evaluado frente a ataques adaptativos ni de caja blanca.
- Es una capa de defensa en profundidad: no sustituye la autenticacion, las comprobaciones de autorizacion en herramientas ni el sandboxing.
- El ECE empeora en el conjunto independiente (0,062), por lo que las probabilidades no deben usarse como umbrales fijos sin recalibrar.
- La model card restringe el uso a investigacion y evaluacion defensiva; no debe emplearse para entrenar sistemas destinados a eludir salvaguardas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el codigo antes de desplegarlo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea en entradas ambiguas o muy cortas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanzim-hasan/banglablocker-large
- Repositorio de codigo, notebooks y scripts de evaluacion: https://github.com/LegendaryBeast/bangla-blocker
- Dataset BanglaBlocker-Core (Zenodo, CC BY 4.0): https://doi.org/10.5281/zenodo.23023123
- Modelo base XLM-R Large: https://huggingface.co/FacebookAI/xlm-roberta-large
