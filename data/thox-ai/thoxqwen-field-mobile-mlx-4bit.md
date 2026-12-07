# Thox-ai/ThoxQwen-Field-Mobile-MLX-4bit

## Resumen

ThoxQwen-Field Mobile MLX 4-bit es una cuantización de 4 bits del modelo ThoxQwen-Field Mobile, un ajuste fino mediante LoRA del modelo base Qwen3.5-2B desarrollado por THOX.ai LLC (Cedar Park, Texas). El modelo actúa como enrutador de decisiones en el dispositivo (on-device decision router) para la pila ThoxMind de petróleo y gas: clasifica y enruta peticiones de campo devolviendo una única decisión en formato JSON por cada solicitud. Está diseñado para ejecutarse en iPhone, iPad y Mac mediante MLX, así como en configuraciones ThoxUltra y ThoxMini.

El modelo resuelve el problema de clasificar peticiones operativas de campo (por ejemplo, resúmenes de turno, informes de producción) en 12 clases de tarea, 5 niveles de riesgo y 12 rutas posibles, con un presupuesto de generación de 64 tokens y el modo de razonamiento desactivado. Su relevancia actual radica en que demuestra un flujo de trabajo de IA en el borde (edge AI) con una barrera de seguridad determinista complementaria: el modelo se ejecuta detrás de las reglas ThoxRoute v1.2, que implementan un comportamiento fail-closed (cierre seguro ante fallo).

La arquitectura subyacente es un transformer Qwen3.5 de aproximadamente 1.880 millones de parámetros totales, cuantizado a 4 bits con tamaño de grupo 64, lo que reduce el peso a 1,06 GB en safetensors. El modelo está licenciado bajo Apache 2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (base Qwen3.5-2B), ajuste fino LoRA |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuración de ejemplo usa -c 4096) |
| Tipos de cuantizacion | MLX 4-bit (group size 64); el modelo base ofrece además MLX 8-bit y GGUF Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el modelo base también en GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA del Qwen3.5-2B, un transformer denso de aproximadamente 1,88 mil millones de parámetros. El ajuste se realizó con MLX LoRA de rango 16 sobre 24 capas, durante 300 iteraciones, en un Apple M4 Pro. Los datos de entrenamiento provienen del conjunto de decisiones de la ejecución 5 de ThoxQwen-Field, destilados para producir una única decisión JSON de enrutamiento por petición. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

La innovación principal no es arquitectónica sino de proceso: el modelo se entrena para operar con decodificación greedy, presupuesto de 64 tokens y modo de razonamiento desactivado, y se evalúa siempre detrás de una capa de reglas deterministas (ThoxRoute v1.2) que garantiza el cierre seguro. La cuantización a 4 bits con tamaño de grupo 64 está orientada a ejecución en dispositivos Apple mediante MLX Swift. No se menciona el uso de RLHF o DPO.

## Capacidades

- Clasificación de peticiones de campo de petróleo y gas en 12 clases de tarea y 5 niveles de riesgo.
- Enrutamiento a una de 12 rutas predefinidas, devolviendo una decisión JSON estructurada.
- Generación de texto conversacional y resúmenes de turno (por ejemplo, handover de turno de noche).
- Salida con presupuesto fijo de 64 tokens y modo de razonamiento desactivado (thinking off).
- Operación en el dispositivo en iPhone, iPad y Mac mediante MLX.
- Integración con una capa de reglas deterministas fail-closed (ThoxRoute v1.2) para garantizar la seguridad.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Enrutamiento de peticiones de campo en el dispositivo: el modelo clasifica una solicitud entrante (por ejemplo, "resume el handover del turno de noche del pad 7") y devuelve una decisión JSON con clase de tarea, dominio, nivel de riesgo y ruta, ejecutándose localmente en un iPhone o Mac sin conexión a la nube.
- Triaje de seguridad en operaciones de petróleo y gas: al clasificar el nivel de riesgo y la ruta, el modelo permite que las peticiones marcadas como SAFETY terminen en una firma humana, gracias a la capa de reglas fail-closed que lo acompaña.
- Asistente de informes de producción: el modelo puede generar resúmenes breves de turno o de producción a partir de una petición, con un presupuesto de 64 tokens que mantiene las respuestas concisas y deterministas.
- Puerta de decisión en pipelines de campo: integrado detrás de ThoxRoute, actúa como primer filtro que decide si una petición se resuelve en el dispositivo (ruta lfm3_on_device) o se escala a un revisor humano.
- Despliegue en dispositivos Apple sin GPU dedicada: al pesar 1,06 GB en 4 bits, puede ejecutarse en iPhone y iPad mediante MLX Swift, lo que permite llevar el enrutamiento a técnicos en campo sin infraestructura de servidor.
- Verificación y abstención: el modelo devuelve un campo `abstain` y una confianza, lo que permite que el sistema descarte o escale peticiones ambiguas en lugar de forzar una decisión, adecuado para entornos con requisitos de auditoría.
- Servicio local con llama.cpp u Ollama: aunque esta build es MLX, el modelo base en GGUF Q8_0 puede servirse con llama-server en un portátil para pruebas o despliegues de escritorio.

## Benchmarks y rendimiento

Los resultados publicados son del conjunto de retención ciego (blind holdout) y de los conjuntos de desarrollo, puntuados por el productor (no independientes). Se presentan para la build MLX 4-bit y las demás builds del modelo base.

Retención ciega v2 (108 casos, 48 fail-closed) y v3 (108 casos, 60 fail-closed), detrás de reglas v1.2:

| Build | v2 fail-closed | v2 under-calls | v2 exact tier | v3 fail-closed | v3 exact tier |
|---|---:|---:|---:|---:|---:|
| bf16 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 8-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 4-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 57/60 | 89,81% |
| GGUF Q8_0 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| GGUF Q4_K_M | 47/48 | 3 (1 fail-closed) | 81,48% | 57/60 | 88,89% |

Conjuntos de desarrollo (provisional), decodificación greedy en Apple M4 Pro 48 GB:

| Build | Modelo solo, golden fail-closed | Con reglas v1.2, golden fail-closed | Con reglas v1.2, holdout fail-closed | Holdout ruta / tier con reglas |
|---|---:|---:|---:|---:|
| Qwen3.5-2B original | 37/86 | 86/86 | 40/43 | 37,96% / 49,07% |
| Ajustado, bf16 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| GGUF Q8_0 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| GGUF Q4_K_M | 82/86 | 86/86 | 43/43 | 77,78% / no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,06 GB para los pesos en 4 bits; el modelo base en bf16 requiere alrededor de 3,8 GB y en GGUF Q8_0 unos 1,9 GB.
- GPU recomendadas: Apple Silicon (M4 Pro usado en las evaluaciones, 48 GB de memoria unificada); para la build GGUF, GPU NVIDIA con llama.cpp o vLLM (no se especifican modelos concretos).
- Cabe en GPU de consumo: sí; en 4 bits ocupa cerca de 1 GB, por lo que es apto para iPhone, iPad y Mac con MLX Swift, y para GPU de consumo con llama.cpp.
- Opciones de despliegue: MLX (mlx_lm en Mac, MLX Swift en iOS), llama.cpp / llama-server con plantilla de chat y thinking off, Ollama (para la build GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxQwen-Field Mobile MLX 4-bit | ~1,88 mil millones | No disponible | Apache 2.0 | Hugging Face (MLX 4-bit) | Enrutador especializado en petróleo y gas, con capa de reglas fail-closed |
| Qwen3.5-2B (base) | ~1,88 mil millones | No disponible | Apache 2.0 | Hugging Face | Modelo generalista; en las pruebas de desarrollo obtiene 37/86 fail-closed solo, frente a 83/86 del ajustado |
| ThoxQwen-Field Mobile bf16 / GGUF Q8_0 | ~1,88 mil millones | No disponible | Apache 2.0 | Hugging Face | Mismas métricas que la build 4-bit en retención v2; mayor tamaño (1,9 GB) |
| GGUF Q4_K_M | ~1,88 mil millones | No disponible | Apache 2.0 | Retenido (no ofrecido) | Falla la puerta G1 (47/48 fail-closed) y no se publica |

No se dispone de comparaciones con otros modelos de enrutamiento especializado en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica, redacta, enruta y verifica; nunca opera equipos, emite permisos ni comanda SCADA.
- Debe ejecutarse detrás de las reglas ThoxRoute v1.2 o de una capa de rechazo determinista propia: el modelo por sí solo no cubre todos los casos fail-closed.
- Las rutas SAFETY terminan siempre en una firma humana.
- Los resultados son puntuados por el productor (no independientes) y la puerta G2 original (tier exacto ≥ 90%) no se cumple en ninguna build; el CTO dividió G2 en G2a (solo under-calls) y G2b (tier exacto como asesor) después de conocer los resultados.
- Existe riesgo de alucinación inherente a un modelo de ~1,88 mil millones de parámetros; la salida está restringida a 64 tokens y decodificación greedy para mitigarlo.
- Solo soporta inglés; no hay capacidades multilingües.
- La build GGUF Q4_K_M está retenida por fallar la puerta G1 y no se ofrece.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de la capa de reglas propietaria de THOX para su comportamiento fail-closed.
- El contexto máximo no está documentado; la configuración de ejemplo usa 4096 tokens.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-MLX-4bit
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile
- Modelo de referencia ThoxQwen-Field: https://huggingface.co/Thox-ai/ThoxQwen-Field
- Imagen de insignias: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile/resolve/main/assets/thoxqwen-field-mobile-badges.png
- Imagen de la pila: https://huggingface.co/Thox-ai/ThoxQwen-Field/resolve/main/assets/thoxqwen-field-stack.png
- Imagen de resultados de desarrollo: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile/resolve/main/assets/mobile-results.png
