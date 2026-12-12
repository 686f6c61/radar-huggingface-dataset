# Thox-ai/ThoxDecide-3B

## Resumen

ThoxDecide-3B es un modelo de decision y enrutamiento desarrollado por Thox-ai sobre el checkpoint post-entrenado `LiquidAI/d1-3B`, que a su vez deriva de LFM2.5-VL-3B de Liquid AI. Su proposito es unificar en un solo fichero de pesos dos funciones: conversacion ordinaria y toma de decisiones estructuradas sobre un estado de entrada (texto o JSON). Bajo el contrato ThoxMind (especificacion v1.1), el modelo responde preguntas tipadas y nombradas —si/no (`noul`), seleccion entre opciones (`choice`) o valoracion (`score`)— devolviendo una probabilidad por opcion junto con confianza y entropia, sin generar tokens en las rutas de decision.

La relevancia del modelo reside en su enfoque de calibracion: la confianza y la entropia determinan la automatizacion, de modo que las respuestas de baja confianza o alta entropia se escalan al sistema superior (Mesh) en lugar de adivinar. El mismo conjunto de pesos sirve tanto para enrutar como para conversar, eliminando la necesidad de un servicio de decision separado.

El estado del modelo es el de una linea base documentada, no promocionada. El tercer intento de entrenamiento (`d1-3b-lora-r32-v3`, 2026-11-02) supera a la base sin entrenar y al primer intento en el conjunto de validacion (0,797 frente a 0,746), pero sigue sin alcanzar varios umbrales preregistrados (noul, score-exact, ECE, entropy-gap, smallest-sufficient y golden-battery). El repositorio es privado y de uso interno exclusivo de THOX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal (base LFM2.5-VL-3B de Liquid AI, post-entrenada como d1-3B) |
| Parametros totales | 2.697.198.592 (2,70B segun safetensors); la model card declara 3,12B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (secuencia de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF); safetensors en bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (etiquetada como "other"); uso interno THOX |
| Formato de pesos | safetensors y GGUF (decision-stamped y chat-stamped) |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/d1-3B`, un checkpoint post-entrenado por Liquid AI a partir de LFM2.5-VL-3B para decisiones calibradas en una sola pasada. La arquitectura es hibrida y multimodal (image-text-to-text), con una torre de vision congelada durante el ajuste. THOX entrena sobre el checkpoint safetensors mediante fp-LoRA de rango 32 y alpha 64, aplicado a todas las capas lineales del modelo de lenguaje, con la torre de vision y el proyector congelados, longitud de secuencia 2048 y batch efectivo de 16, fusionando despues a bf16 para su publicacion.

Los datos provienen de `Thox-ai/thoxmind-decision-sft` (privado), con filas de decision renderizadas en el formato System One del modelo base y supervision unicamente sobre el token de respuesta. El split v1 contiene 5.699 filas (choice 2.470, noul 1.763, score 806, chat 660); el corpus v2 anade 853 filas hasta 6.552. El conjunto de validacion consta de 433 decisiones, un conjunto ambiguo de 24 estados y el golden set de 36 casos de thoxrouter, sin solapamiento de estados con entrenamiento. El intento 3 (version de registro) uso LR 1e-4 coseno, warmup de 10 pasos, 3 epocas, sin label smoothing, 1.229 pasos y perdida media de entrenamiento de 0,1043. El intento 1 queda superado y el intento 2 regreso y se conserva solo como registro.

## Capacidades

- Decisiones tipadas en una sola pasada: si/no (`noul`), eleccion entre opciones nombradas (`choice`) y valoracion (`score`), con probabilidad por opcion, confianza y entropia.
- Cero tokens generados en las rutas de decision, lo que reduce latencia y evita deriva generativa en el enrutamiento.
- Conversacion ordinaria con los mismos pesos (variante chat-stamped), en el mismo proceso y bucle que el endpoint de decision.
- Enrutamiento y triaje, incluida la bateria de seis preguntas de routing.
- Guardrails y comprobaciones de si/no para filtros de seguridad.
- Clasificacion de intencion y tema.
- Comprobaciones de extraccion de datos.
- Decisiones de escalado y salida honesta cuando la confianza es baja.
- Colocacion en malla (mesh placement) y eleccion del modelo minimo suficiente.
- Entrada de estado en texto o JSON; soporte de estados de imagen mediante la torre de vision (mmproj).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Triaje de soporte al cliente: el modelo clasifica y enruta tickets respondiendo preguntas tipadas sobre el estado del ticket (categoria, prioridad, necesidad de escalado) sin generar texto libre, lo que permite automatizar el enrutamiento con umbrales de confianza medibles.
- Guardrails en produccion: comprobaciones si/no sobre entradas y salidas de otros modelos para detectar contenido fuera de politica, aprovechando la calibracion y la entropia para derivar casos dudosos a revision humana.
- Enrutamiento entre modelos de una flota: eleccion del modelo minimo suficiente para cada peticion mediante decisiones `choice` sobre los candidatos disponibles, reduciendo coste computacional al no invocar modelos mayores cuando uno pequeno basta.
- Clasificacion de intencion en asistentes conversacionales: identificacion de la intencion del usuario en una sola pasada antes de derivar al flujo correspondiente, con la ventaja de que el mismo modelo atiende despues la conversacion.
- Verificacion de extraccion de datos: comprobacion de que los campos extraidos de un documento o JSON cumplen las condiciones esperadas, usando decisiones `noul` y `score` sobre el estado estructurado.
- Decisiones de escalado en pipelines de agentes: cuando un agente intermedio no alcanza confianza suficiente, el modelo emite una decision de escalado al sistema superior (Mesh) en lugar de continuar con una respuesta probablemente incorrecta.
- Moderacion y filtrado previo en procesos por lotes: evaluacion de estados en formato JSON para decidir si una peticion pasa, se rechaza o requiere revision, con coste bajo al no generar tokens.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas internas de validacion del proceso de entrenamiento, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se presentan tal cual, sin redondeo:

| Metrica | Base sin entrenar | Intento 1 | Intento 3 (registro) |
|---|---|---|---|
| Rendimiento global en held-out | no disponible | 0,746 | 0,797 |
| Barras superadas | — | tokens-generated, escalation, chat | choice, score-within-one, tokens-generated, escalation, chat |
| Barras no superadas | — | choice, score-within-one, noul, score-exact, ECE, entropy-gap, smallest-sufficient, golden-battery | noul, score-exact, ECE, entropy-gap, smallest-sufficient, golden-battery |
| Perdida media de entrenamiento | — | 0,0961 | 0,1043 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,4 GB en bf16 (2,70B parametros), unos 2,9 GB en Q8_0, 2,2 GB en Q6_K y 1,7 GB en Q4_K_M, sin contar el overhead de contexto y de la torre de vision.
- El entrenamiento se ejecuto en instancias a10g-small (GPU de 24 GB) con LoRA, lo que confirma que el ajuste cabe en GPUs de gama media profesional.
- GPU recomendadas: A10G, L4 o RTX 4090 para inferencia comoda en bf16; cualquier GPU consumer con 8 GB o mas para cuantizaciones Q4_K_M y Q6_K.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB de VRAM usando GGUF cuantizado.
- Opciones de despliegue: llama.cpp (commit minimo 88dcc46 para el endpoint `POST /v1/systemone`), con dos instancias llama-server (una decision-stamped y otra chat-stamped) tras el servidor ThoxMind v1.0.0 con backend colibri. La model card no menciona soporte verificado en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles; la model card solo indica que las rutas de decision no generan tokens, lo que reduce la latencia frente a la generacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxDecide-3B | 2,70B | no disponible | Decision calibrada + chat en un solo peso | LFM Open License v1.0 | Privado, uso interno THOX |
| LiquidAI/d1-3B (base) | 3,12B | no disponible | Decisiones calibradas en una pasada | LFM Open License v1.0 | Publico en Hugging Face |
| LFM2.5-VL-3B | 3,12B | no disponible | Vision-lenguaje generalista | LFM Open License v1.0 | Publico en Hugging Face |

La comparativa con modelos de clasificacion o enrutamiento de otros fabricantes no esta disponible en la informacion proporcionada. Frente a su base, ThoxDecide-3B anade el ajuste LoRA sobre datos propios de decision y routing, pero no supera varios de los umbrales de calidad preregistrados.

## Limitaciones y advertencias

- Modelo en estado de linea base documentada: no ha sido promocionado y falla las barras de noul, score-exact, ECE, entropy-gap, smallest-sufficient y golden-battery.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Licencia LFM Open License v1.0 con techo de ingresos: cualquier uso por encima de ese limite requiere una licencia comercial separada de Liquid AI.
- Repositorio privado y gobernanza INTERNAL-ONLY: no se ha hecho ni se implica ninguna publicacion publica.
- Uso medico fuera de alcance por politica explicita de THOX.
- Riesgo de alucinacion en la ruta de chat; las rutas de decision no generan tokens, pero su calibracion es imperfecta segun las metricas ECE y entropy-gap no superadas.
- El despliegue requiere llama.cpp con commit minimo 88dcc46 y dos instancias separadas (decision y chat) tras el servidor ThoxMind; no es un despliegue monolitico estandar.
- La discrepancia entre los parametros declarados en la model card (3,12B) y los reales de safetensors (2,70B) debe tenerse en cuenta al planificar recursos.
- El conjunto de datos de entrenamiento es privado, lo que limita la reproducibilidad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-3B
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
