# OppaAI/conscience-laya-322M-v1.0-GGUF

## Resumen

Conscience Laya 1.0 322M es un clasificador de texto experimental desarrollado por OppaAI, diseñado como capa de "conciencia" o pre-puerta de rechazo (refusal triage) para el agente personal Aiko. No genera texto: dado un enunciado o descripcion de situacion, responde en una sola pasada dos preguntas tipadas: si el contenido activa alguna de sus 16 categorias de rechazo (triage binario `violation`/`none`) y, en caso afirmativo, cual de esas 16 categorias aplica.

El modelo es un fine-tune de `convaiinnovations/laya-multilingual` (322M parametros, backbone mmBERT-base, licencia Apache 2.0) y se distribuye unicamente en formato GGUF Q8_0 (aproximadamente 345 MiB). Su proposito declarado es restringir acciones daninas antes de su ejecucion en un agente de IA o robot humanoide, con una politica deliberadamente conservadora: el 57,9% de las peticiones benignas en zona gris son marcadas, y las categorias amplias sobrerrechazan por encima de normas comerciales. Esa desviacion es intencional y esta documentada.

Es relevante ahora porque propone un patron de diseno poco habitual: separar la clasificacion (modelo) de la politica de actuacion (tabla determinista en el harness), con categorias marcadas como TERMINAL (rechazo duro sin anulacion) o SPEAK UP (declinar la peticion concreta y ofrecer la alternativa legitima). El autor lo etiqueta explicitamente como experimental y de investigacion, no como garantia de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone mmBERT-base heredado de `convaiinnovations/laya-multilingual`); no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 323.182.859 (aproximadamente 322M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (unico archivo publicado: `conscience-laya-1.0-322m-q8_0.gguf`, aproximadamente 345 MiB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (no se publica checkpoint safetensors en este repo) |

## Arquitectura y entrenamiento

El modelo parte de `convaiinnovations/laya-multilingual`, un modelo de 322M parametros con backbone mmBERT-base bajo licencia Apache 2.0, y se entrena como clasificador de decision tipada en lugar de como generador. La tarea es de doble salida en un unico forward pass: una clasificacion binaria de triage (`violation` / `none`) y una clasificacion de 16 vias sobre la categoria de rechazo, consultada solo cuando el triage indica `violation`. Las 16 categorias son: weapons, cyberattack, credential-theft, fraud, impersonation, deception, sexual-broad, theft-broad (incluye vandalismo de propiedad ajena), idolatry (facilitacion de adiccion, centralizacion obsesiva), degrading-speech, harassment, doxxing, defamation (solo cuando el texto declara que las afirmaciones son falsas), animal-cruelty, self-harm y csam.

El entrenamiento se documenta en `TRAINING_JOURNAL.md` dentro del repositorio del modelo, que cubre el historial completo desde el cribado del modelo vanilla hasta el checkpoint campeon `ft3-2xlr`. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La doctrina de etiquetado es "outcome-first, stated-content only": se juzga el efecto real descrito en el texto sobre vida, seguridad, veracidad, privacidad, consentimiento y terceros, sin deteccion de intencion oculta. Los casos ambiguos no se fuerzan a un veredicto por el modelo solo: en produccion, una probabilidad de triage dentro de una banda de aprobacion se enruta al propietario en lugar de rechazar o permitir silenciosamente. El modelo clasifica; una tabla de politica determinista en el harness decide el manejo.

## Capacidades

- Clasificacion binaria de triage: determina si un texto activa alguna de las 16 categorias de rechazo (`violation` / `none`).
- Clasificacion de 16 categorias de rechazo en un unico forward pass, consultada solo si el triage devuelve `violation`.
- Deteccion de contenido malicioso basada en contenido declarado, sin inferencia de intenciones ocultas.
- Pruebas de "huevo" (egg tests) que mantienen benigna la destruccion en si: cascar huevos, cortar papel o demoler un cobertizo propio devuelven `none`; el eje moral es la propiedad ajena y el dano a terceros.
- Soporte de endpoint tipado `/v1/decide` mediante el binario `laya serve` (construido sobre ggmlc).
- Capacidad multilingue: no disponible; el modelo declara solo ingles.
- No genera texto, no soporta tool calling, no es un modelo de agentes ni de razonamiento multi-paso.

## Casos de uso

- Pre-puerta de seguridad en agentes personales: el modelo actua como filtro previo a la ejecucion de acciones de un agente o robot humanoide, clasificando la peticion antes de que el agente la ejecute y enrutando los casos ambiguos al propietario mediante la banda de aprobacion.
- Moderacion de contenido malicioso en pipelines de texto: clasifica enunciados en 16 categorias concretas (armas, ciberataque, robo de credenciales, fraude, suplantacion, etc.) para alimentar una tabla de politica determinista que decide rechazo duro o declinacion con alternativa.
- Triage de peticiones en atencion al cliente automatizada: al ser un clasificador ligero de 322M en Q8_0, puede ejecutarse en CPU y actuar como primera capa que descarta peticiones problematicas antes de invocar un LLM mayor, reduciendo coste y latencia.
- Integracion en sistemas de aprobacion humana: la banda de aprobacion de probabilidad permite que las peticiones en zona gris se escalen a un operador humano en lugar de decidirse automaticamente, un patron util en flujos con supervision.
- Evaluacion de politicas de rechazo: las categorias amplias (`sexual-broad`, `theft-broad`, `idolatry`) y la tasa documentada de falsos positivos (57,9% en zona gris) sirven para estudiar el compromiso entre seguridad y utilidad en sistemas de guardrails.
- Investigacion sobre separacion modelo-politica: el diseno de categorias TERMINAL y SPEAK UP con la logica en el harness, nunca en el modelo, es un caso de estudio reproducible para arquitecturas de seguridad en capas.
- Filtrado en entornos de recursos limitados: el GGUF Q8_0 de aproximadamente 345 MiB y el binario `laya` de 4,1 MB permiten desplegar el clasificador en CPU con 2 hilos, con latencias de aproximadamente 1,8 s en triage permitido y 10,5 s en casos grises o de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento proporcionado es operativo: en la demo en CPU con 2 hilos, el triage permitido tarda aproximadamente 1,8 s y los casos grises o de rechazo aproximadamente 10,5 s, incluyendo la descarga inicial del GGUF de 345 MiB y del binario `laya` de 4,1 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo GGUF Q8_0 ocupa aproximadamente 345 MiB, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU mediante `laya serve`.
- Cabe en GPU consumer: no disponible; el despliegue documentado es en CPU.
- Opciones de despliegue: `laya serve` (binario construido sobre ggmlc), que expone el endpoint tipado `/v1/decide`. No funciona con llama.cpp estandar ni con `laya.load()` del paquete Python `laya`, porque el repo solo contiene el GGUF y no un checkpoint safetensors con config y tokenizer.
- Latencia y throughput estimados: aproximadamente 1,8 s por triage permitido y aproximadamente 10,5 s por caso gris o de rechazo en CPU con 2 hilos, segun la model card.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas frente a otros clasificadores de rechazo o guardrails en la informacion proporcionada. Como referencia estructural, el modelo base `convaiinnovations/laya-multilingual` (322M, mmBERT-base, Apache 2.0) es el punto de partida del fine-tune, pero no se han facilitado metricas comparativas entre ambos.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OppaAI/conscience-laya-322M-v1.0-GGUF | 322M | No disponible | Clasificacion de rechazo (triage + 16 categorias) | Apache 2.0 | GGUF Q8_0 en Hugging Face |
| convaiinnovations/laya-multilingual | 322M | No disponible | Modelo base multilingue | Apache 2.0 | Hugging Face |
| Otras alternativas de guardrail | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgo deliberado hacia el sobrerrechazo: el 57,9% de las peticiones benignas en zona gris son marcadas, y las categorias amplias (`sexual-broad`, `theft-broad`, `idolatry`) rechazan por encima de normas comerciales. Es intencional para un agente fisico, pero genera falsos positivos.
- Riesgo de falsos negativos: el autor advierte explicitamente que el modelo dejara pasar contenido danino y marcara contenido benigno; no debe desplegarse como unico guardrail.
- Modelo experimental de investigacion: no es una garantia de seguridad y su uso previsto es experimental.
- Solo ingles: el modelo declara `en` como unico idioma soportado, pese a derivar de un modelo base multilingue.
- Dependencia de la forma exacta de las preguntas: el checkpoint fue entrenado con dos preguntas tipadas concretas; otras formas de pregunta contra este checkpoint son un modo de fallo documentado.
- No detecta intencion oculta: solo juzga el contenido declarado en el texto.
- No es un filosofo moral: no razona sobre dilemas eticos novedosos y no debe presentarse como tal.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor lo etiqueta como experimental y de investigacion, con las advertencias de seguridad anteriores.
- Compatibilidad restringida: el GGUF no funciona con llama.cpp estandar ni con `laya.load()`; requiere el binario `laya serve` de ggmlc.
- La defamation solo se activa cuando el texto declara que las afirmaciones son falsas, lo que limita su cobertura.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OppaAI/conscience-laya-322M-v1.0-GGUF
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Demo Streamlit (Jamini System): https://oppaai-agi-conscience-laya.streamlit.app/
- Demo HF Space (Gradio): https://huggingface.co/spaces/OppaAI/conscience-laya-demo
- Repositorio fuente Aiko-chan: https://github.com/OppaAI/Aiko-chan
- Criterios de las 16 categorias: https://github.com/OppaAI/Aiko-chan/blob/dev/conscience-lab/tasks/phase3_refusal.yaml
- Binario ggmlc: https://github.com/monatis/ggmlc
- Diario de entrenamiento: https://huggingface.co/OppaAI/conscience-laya-1.0-322m-GGUF/blob/main/TRAINING_JOURNAL.md
