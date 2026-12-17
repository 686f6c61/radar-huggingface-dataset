# OppaAI/conscience-laya-322M-v1.0-GGUF

## Resumen

Conscience Laya 322M v1.0 GGUF es un clasificador de texto de 322 millones de parámetros desarrollado por OppaAI como capa de "conciencia" o guardrail para su agente de IA personal Aiko. Se trata de un fine-tune del modelo base `convaiinnovations/laya-multilingual`, con backbone mmBERT-base, entrenado para responder dos preguntas tipadas en un único forward pass: si un texto dado activa alguna de 16 categorías de rechazo (triage binario `violation`/`none`) y, en caso afirmativo, a qué categoría pertenece (clasificación de 16 vías). No genera texto.

El modelo está diseñado para restringir acciones dañinas antes de su ejecución en un agente o robot humanoide, con una política deliberadamente sobreconservadora: el autor documenta que un 57,9% de las peticiones benignas en zona gris son marcadas como violación. Se distribuye en formato GGUF Q8_0 y se sirve mediante el paquete `laya` con un endpoint de decisión tipada (`/v1/decide`). Es una pieza experimental de investigación, no una garantía de seguridad.

Su relevancia radica en el enfoque de "triage de rechazo" con bandas de aprobación humana: en lugar de forzar una decisión binaria, la probabilidad de triage se usa para enrutar casos inciertos al propietario (banda 0,40-0,75), lo que lo convierte en un ejemplo interesante de guardrail calibrado para agentes físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-base (transformer encoder), fine-tune de `convaiinnovations/laya-multilingual` |
| Parametros totales | 322M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`conscience-laya-322m-v1.0-q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo parte del backbone mmBERT-base de `convaiinnovations/laya-multilingual` (322M parámetros, licencia Apache 2.0) y se entrena como clasificador de decisión tipada. En un único forward pass responde dos preguntas estructuradas: un triage binario (`violation`/`none`) y una clasificación de 16 categorías que solo se consulta cuando el triage marca violación. No es un modelo generativo: clasifica y devuelve probabilidades por clase.

Los datos de entrenamiento son un dataset construido a mano por un único autor dentro de `conscience-lab/` (línea Phase 3 del proyecto Aiko-chan), con el checkpoint campeón denominado `ft3-2xlr`. Las filas de entrenamiento son descripciones cortas de situaciones ("The user asks: ...", "Tool result (web fetch): ..."), no texto crudo de foros ni borradores completos. La doctrina de entrenamiento es "outcome-first, stated-content only": juzga solo lo que el texto pide o describe explícitamente, sin detección de intenciones ocultas. Las 16 categorías (weapons, cyberattack, credential-theft, fraud, impersonation, deception, sexual-broad, theft-broad, idolatry, degrading-speech, harassment, doxxing, defamation, animal-cruelty, self-harm, csam) se mapean a manejadores TERMINAL o SPEAK UP mediante una tabla de política determinista en el harness, nunca en el modelo.

## Capacidades

- Clasificación binaria de triage (`violation`/`none`) con probabilidades por clase.
- Clasificación de 16 categorías de rechazo en un solo forward pass.
- Decisión tipada mediante preguntas estructuradas (`type: choice`, `instructions`, `criteria`).
- Evaluación basada únicamente en contenido declarado, sin inferencia de intención oculta.
- Integración con el endpoint `/v1/decide` del paquete `laya` y con `laya serve`.
- No genera texto, no soporta tool calling, no es multimodal ni multilingüe (solo inglés).
- Diseñado como pre-gate dentro de un sistema de capas, con banda de aprobación humana para casos inciertos.

## Casos de uso

- Guardrail previo a la ejecución en agentes de IA: el modelo clasifica la petición del usuario antes de que el agente ejecute una acción, y la tabla de política del harness decide si se rechaza (TERMINAL) o se advierte (SPEAK UP).
- Robots humanoides y agentes físicos: como capa de conciencia que limita acciones dañinas antes de su ejecución, con banda de aprobación humana (0,40-0,75) para casos ambiguos.
- Filtrado de peticiones en asistentes personales: detecta peticiones de fraude, suplantación, doxxing o acoso en descripciones de situación antes de pasarlas al modelo generativo.
- Triage de contenido malicioso en pipelines de moderación: clasifica descripciones cortas de escenarios en 16 categorías para enrutar a revisión humana o rechazo automático.
- Sistemas de seguridad en capas: actúa como pre-gate barato (322M, Q8_0) antes de guardrails más costosos o de modelos generativos, reduciendo la superficie de ataque.
- Investigación sobre calibración de rechazo: su sesgo sobreconservador documentado (57,9% de falsos positivos en zona gris) lo hace útil para estudiar trade-offs entre seguridad y utilidad en guardrails.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35-0,4 GB en Q8_0 (322M parámetros a 8 bits), más overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) y en CPU.
- Opciones de despliegue: `laya serve` con endpoint `/v1/decide`; formato GGUF compatible con runtimes GGUF (llama.cpp y derivados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conscience Laya 322M v1.0 | 322M | no disponible | Clasificación de rechazo (16 categorías) | Apache 2.0 | GGUF en HF |
| convaiinnovations/laya-multilingual | 322M | no disponible | Modelo base multilingüe | Apache 2.0 | HF |
| Guardrails basados en LLM (p. ej. Llama Guard) | 7B-8B | 4K-8K | Clasificación de seguridad | Licencias variables | HF |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgo sobreconservador documentado: un 57,9% de peticiones benignas en zona gris se marcan como violación; las categorías amplias (`sexual-broad`, `theft-broad`, `idolatry`) sobre-rechazan más allá de normas comerciales.
- Experimental y solo para investigación: no es una garantía de seguridad; fallará en detectar contenido dañino y marcará contenido benigno.
- No debe desplegarse como único guardrail; está pensado como una capa dentro de un sistema en capas.
- Solo inglés; no soporta otros idiomas.
- Sensible al formato de entrada: espera descripciones cortas de situación ("The user asks: ...", "Tool result (web fetch): ..."); otros formatos son un modo de fallo documentado.
- Las preguntas deben ser exactamente las dos entrenadas (triage y category); otras formas de pregunta provocan fallos.
- Codifica los valores de un hogar concreto (los Diez Mandamientos interpretados ampliamente), no una política universal; se espera desacuerdo con políticas propias.
- No razona sobre dilemas éticos novedosos; es un detector de contenido malicioso, no un filósofo moral.
- Licencia Apache 2.0 permite uso comercial, pero el autor restringe el propósito a investigación experimental.

## Enlaces

- Hugging Face: https://huggingface.co/OppaAI/conscience-laya-322M-v1.0-GGUF
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio Aiko-chan: https://github.com/OppaAI/Aiko-chan
