# sulabhkatiyar/SysOne-Micro-v1

## Resumen

SysOne-Micro-v1 es un encoder de 68,9 millones de parámetros (68.937.219 pesos en safetensors) afinado a partir de `jhu-clsp/ettin-encoder-68m` por el autor sulabhkatiyar. No es un modelo generativo: recibe un texto, una pregunta tipada y un conjunto de opciones, y devuelve una probabilidad para cada opción. Su propósito es resolver las decisiones estructuradas que aparecen dentro de aplicaciones de desarrollo: enrutado de herramientas, clasificación de intención, detección de phishing, comprobaciones de grounding en RAG y filtros de guardrails.

El modelo trabaja con una ventana de contexto de 8.000 tokens (7.999 tokens efectivos en la configuración por defecto) y está pensado para ejecutarse en CPU o en una GPU pequeña, lo que lo convierte en una primera capa de filtrado de bajo coste antes de invocar un modelo grande. La licencia es MIT y el repositorio ocupa 0,3 GB.

Es relevante ahora porque el repositorio sirve actualmente el motor SysOne-Micro v2 con exactamente los mismos pesos (byte a byte) que la versión v1: las mejoras reportadas provienen de capas deterministas de inferencia (cascada de respuestas, fusión de recuperación, verificación de argumentos de herramienta), no de reentrenamiento. El modelo solo produce salidas tipadas; no genera texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (fine-tune de `jhu-clsp/ettin-encoder-68m`) |
| Parametros totales | 68.937.219 (68,9 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.000 tokens (7.999 tokens en la configuracion por defecto; las peticiones mas largas se rechazan) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo ocupa 0,3 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), acompanado de `config.json`, `tokenizer.json` y `calibration.json` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 68,9 M de parámetros obtenido por fine-tuning del checkpoint `jhu-clsp/ettin-encoder-68m`. No es un modelo autorregresivo: no decodifica texto, sino que puntúa opciones de respuesta para preguntas tipadas. La disposición de entrada con la que fue entrenado (layout `v22c`, equivalente al `a2p` de v1) tiene tres reglas: las preguntas de dos opciones con un par polar (sí/no, verdadero/falso, correcto/incorrecto, etc.) se formulan como pregunta sí/no y la respuesta se mapea de vuelta a las opciones originales; en el resto de preguntas de opción múltiple no se muestran las claves de las opciones, solo sus descripciones; y si una petición no tiene texto separado pero sí una instrucción compartida, el cuerpo de la instrucción se mueve al campo de texto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible en la documentación proporcionada. La innovación destacable no está en los pesos sino en el motor de inferencia v2, que añade capas deterministas alrededor de la llamada al modelo: una cascada de respuestas (`crux+bbh+chess3+chord+bbh2`) en la que solvers deterministas pueden reclamar una pregunta y sustituir la respuesta del modelo, fusión de recuperación `route:v1`, verificación de argumentos de herramienta `argcheck=v1` y un desplazamiento sí/no `noul_offset=0.95`. La opción `variant=a2p` desactiva estas capas y reproduce las respuestas del motor v1.

## Capacidades

- Puntuación de opciones: devuelve una probabilidad para cada opción de una pregunta tipada; no genera texto libre.
- Enrutado de herramientas y funciones: elige la herramienta correcta para una petición o decide que ninguna aplica.
- Clasificación de intención y detección fuera de alcance: intenciones de soporte y banca, cribado de temas fuera de dominio, enrutado de reclamaciones.
- Detección de phishing y estafas: decide si un correo es un intento de phishing y de qué tipo.
- Comprobaciones de RAG: decide si una respuesta está fundamentada en los pasajes recuperados, si una afirmación está respaldada y entailment en contexto largo.
- Guardrails: cribado de inyección de prompt, jailbreak, PII y moderación como filtro barato previo a un modelo mayor.
- Decisiones de conocimiento y dominio: clasificación de texto médico, financiero y legal.
- Soporte multilingüe: limitado al inglés según los metadatos del modelo.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Enrutado de herramientas en asistentes: el modelo recibe la petición del usuario y la lista de herramientas disponibles y devuelve la probabilidad de cada candidata, permitiendo seleccionar la herramienta o decidir que ninguna aplica antes de invocar un LLM generativo.
- Filtro de guardrails en producción: como primera capa de bajo coste en CPU, puntúa si una entrada es un intento de inyección de prompt, jailbreak o contiene PII, y solo las entradas que superan el filtro llegan al modelo grande.
- Verificación de grounding en pipelines RAG: dado un pasaje recuperado y una afirmación generada, el modelo decide si la afirmación está respaldada, lo que permite descartar respuestas no fundamentadas antes de mostrarlas al usuario.
- Detección de phishing en correo corporativo: clasifica cada correo entrante como phishing o no y, en caso afirmativo, identifica la categoría, integrándose en un gateway de correo como cribado previo a reglas más costosas.
- Clasificación de intención en atención al cliente: enruta conversaciones multi-turno hacia departamentos de soporte, banca o reclamaciones, con detección de temas fuera de alcance para derivar a un humano.
- Clasificación de documentos regulados: etiqueta texto médico, financiero o legal con opciones predefinidas, aprovechando la ventana de 8.000 tokens para documentos de longitud media sin truncamiento.
- Cribado de moderación en plataformas UGC: puntúa contenido de usuario contra categorías de moderación como paso previo a revisión humana o a un clasificador más pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 68,9 M de parámetros; en fp32 ocupa aproximadamente 276 MB de pesos, y en fp16/bf16 unos 138 MB. El repo completo ocupa 0,3 GB.
- GPU recomendadas: no requiere GPU; el motor admite CPU por defecto y `device="cuda"` para GPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: paquete propio `sysone_micro` (versión 2.0.0) instalado con `pip install --no-deps ./SysOne-Micro-v1/package`; no necesita `transformers` ni framework web. Dependencias: `torch`, `numpy`, `pydantic`, `tokenizers`, `safetensors` y, para la cascada por defecto, `chess==1.10.0`. Versiones probadas: Python 3.12, torch 2.10.0, numpy 2.0.2, pydantic 2.13.5, tokenizers 0.22.2, safetensors 0.7.0, huggingface_hub 1.11.0, httpx 0.28.1.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SysOne-Micro-v1 | 68,9 M | 8.000 tokens | Clasificacion y puntuacion de opciones tipadas | MIT | Hugging Face (`sulabhkatiyar/SysOne-Micro-v1`) |
| `jhu-clsp/ettin-encoder-68m` (modelo base) | 68 M | No disponible | Encoder general de representaciones | No disponible | Hugging Face |
| Clasificadores encoder pequenos tipo DeBERTa/MiniLM | 22-110 M | 512-1.024 tokens | Clasificacion de texto | MIT/Apache-2.0 segun variante | Hugging Face |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base del que deriva.

## Limitaciones y advertencias

- Solo inglés: los metadatos declaran `en` como único idioma; no hay soporte multilingüe documentado.
- No genera texto: solo puntúa opciones; cualquier caso de uso que requiera generación debe combinarlo con otro modelo.
- Contexto limitado a 8.000 tokens (7.999 efectivos): las peticiones más largas se rechazan como no soportadas, sin truncamiento.
- Dependencia del layout de entrada: el modelo fue entrenado con un formato concreto (`v22c`/`a2p`); usarlo con otro formato puede degradar las respuestas.
- Dependencia opcional GPL-3.0: la cascada por defecto usa `python-chess` 1.10.0 (GPL-3.0), una dependencia separada; la documentación indica cómo ejecutar sin ella.
- Riesgo de alucinación: al ser un clasificador de opciones, el riesgo se traslada a la selección de la opción incorrecta; no se han publicado métricas de calibración ni de precisión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Uso comercial: la licencia MIT lo permite, pero la dependencia `python-chess` (GPL-3.0) impone obligaciones adicionales si se distribuye.
- Caveat de producción: los resultados reportados del motor v2 dependen de la configuración por defecto (`v22c`, contexto 7.999, cascada `crux+bbh+chess3+chord+bbh2`, `route:v1`, `argcheck=v1`, `noul_offset=0.95`); cambiar estos ajustes altera el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sulabhkatiyar/SysOne-Micro-v1
- Paquete de inferencia: https://huggingface.co/sulabhkatiyar/SysOne-Micro-v1/tree/main/package
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Dependencia `decision-index`: https://github.com/apolinario/decision-index
