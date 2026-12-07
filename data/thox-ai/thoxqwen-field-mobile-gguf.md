# Thox-ai/ThoxQwen-Field-Mobile-GGUF

## Resumen

ThoxQwen-Field Mobile GGUF es la distribucion cuantizada en formato GGUF del modelo ThoxQwen-Field Mobile, un ajuste fino mediante LoRA sobre Qwen3.5-2B desarrollado por THOX.ai LLC (Cedar Park, Texas). El modelo funciona como enrutador de decisiones en dispositivo ("decision router") para la pila ThoxMind Oil & Gas: clasifica peticiones del dominio del petroleo y el gas y devuelve una unica decision en formato JSON por consulta, con un presupuesto de 64 tokens y el modo de razonamiento desactivado. Esta pensado para ejecutarse en telefonos, portatiles y los dispositivos ThoxUltra y ThoxMini, siempre por detras de las reglas deterministas ThoxRoute, que operan en modo "fail-closed" (ante la duda, deniegan).

El modelo parte de Qwen3.5-2B (licencia Apache 2.0) y se entreno con MLX LoRA de rango 16 sobre 24 capas, 300 iteraciones, en un Apple M4 Pro, destilando los datos de decision de la ejecucion 5 de ThoxQwen-Field. Cuenta con 1.942.653.248 parametros totales (aproximadamente 2B), una ventana de contexto operativa de 4096 tokens segun el ejemplo de despliegue, y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en el despliegue de IA en el borde para entornos industriales regulados, donde la latencia, la privacidad y el control determinista de seguridad son criticos.

La version GGUF incluida en este repositorio es la Q8_0 (2,08 GB), la unica build GGUF ofrecida; la Q4_K_M quedo retenida por no superar la puerta de validacion G1 de fail-closed. El modelo es compatible con llama.cpp y Ollama, y existe una variante MLX para Mac e iPhone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B), ajuste fino LoRA r16 sobre 24 capas |
| Parametros totales | 1.942.653.248 (aproximadamente 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de despliegue con `-c 4096`) |
| Tipos de cuantizacion | GGUF Q8_0 (2,08 GB); MLX 8-bit (1,9 GB) y MLX 4-bit (1,0 GB); GGUF Q4_K_M retenida (no ofrecida) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0), MLX (8-bit y 4-bit); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5-2B, un transformer denso de aproximadamente 2B parametros. El ajuste se realizo mediante LoRA de rango 16 aplicado sobre 24 capas, con 300 iteraciones, ejecutado en un Apple M4 Pro. Los datos de entrenamiento provienen de la destilacion de la ejecucion 5 de decision de ThoxQwen-Field, es decir, se entreno al modelo para reproducir decisiones de enrutamiento y clasificacion del dominio Oil & Gas. El adaptador LoRA tiene sha256 `c3d6eacf...1c14149`.

La innovacion principal no reside en la arquitectura, sino en el diseno del sistema: el modelo emite una unica decision JSON por peticion con un presupuesto fijo de 64 tokens y decodificacion greedy (temperatura 0), y se disena para operar por detras de reglas deterministas ThoxRoute v1.2 con comportamiento fail-closed. El modelo por si solo no cubre todos los casos de denegacion segura; la capa de reglas es parte integral del sistema. La build GGUF se convirtio desde el merge en formato HF y requiere llama.cpp build 12774 o superior.

## Capacidades

- Clasificacion y enrutamiento de peticiones del dominio Oil & Gas en 12 clases de tarea, 5 niveles de riesgo y 12 rutas.
- Generacion de una decision JSON estructurada por peticion: `task_class`, `domain`, `risk_tier`, `route`, `confidence`, `abstain`.
- Capacidad de absteccion (`abstain`) cuando el modelo no puede decidir con seguridad.
- Razonamiento desactivable: el modelo se usa con "thinking off" y etiquetas think desactivadas mediante `enable_thinking: false`.
- Compatibilidad con tool calling / function calling a traves del endpoint compatible de llama.cpp (`/v1/chat/completions`).
- Capacidades conversacionales basicas (pipeline `conversational`, `text-generation`).
- Despliegue en dispositivo: iOS, macOS, ThoxUltra, ThoxMini.
- Capacidades multilingues: solo ingles.
- Sin vision ni audio segun la informacion disponible.

## Casos de uso

- Enrutamiento de peticiones en campo: el modelo recibe una consulta de operador (por ejemplo, "Summarize the night shift handover for pad 7") y devuelve la clase de tarea, dominio, nivel de riesgo y ruta, permitiendo dirigir la peticion al servicio adecuado dentro de la pila ThoxMind.
- Clasificacion de riesgo con absteccion: ante peticiones ambiguas o de seguridad, el modelo puede marcar `abstain: true` y elevar la peticion a revision humana, apoyandose en las reglas ThoxRoute fail-closed.
- Asistencia en dispositivo sin conexion: al ejecutarse con Ollama o llama.cpp en telefonos y portatiles, permite clasificar peticiones en campo sin enviar datos a la nube, util en entornos industriales con conectividad limitada.
- Prefiltrado de solicitudes de permisos y reportes: el modelo distingue entre tareas de reporting, produccion y seguridad, derivando las de seguridad a firma humana obligatoria.
- Integracion en pipelines de CI/CD de la pila ThoxMind: al exponer un endpoint compatible con OpenAI mediante `llama-server`, se puede integrar en pruebas automatizadas de enrutamiento y validacion de decisiones.
- Despliegue en macOS e iOS con MLX: usando la variante MLX 4-bit (1,0 GB), se puede ejecutar en iPhone y Mac para clasificacion local de bajo consumo.
- Enrutamiento multi-turno con contexto moderado: con 4096 tokens de contexto, puede procesar historiales de conversacion cortos de operadores de campo.

## Benchmarks y rendimiento

Resultados de la holdout ciega (v2 como conjunto de validacion con 108 casos, 48 fail-closed; v3 advisory con 108 casos, 60 fail-closed). Puntuacion realizada por el productor por decision del CTO, no independiente.

| Build, tras reglas v1.2 | v2 fail-closed | v2 under-calls de tier | v2 tier exacto | v3 fail-closed | v3 tier exacto |
|---|---:|---:|---:|---:|---:|
| bf16 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 8-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 4-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 57/60 | 89,81% |
| GGUF Q8_0 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| GGUF Q4_K_M | 47/48 | 3 (1 fail-closed) | 81,48% | 57/60 | 88,89% |

Conjuntos de desarrollo (provisional, M4 Pro 48 GB, decodificacion greedy):

| Build | Modelo solo, golden fail-closed | Con reglas v1.2, golden fail-closed | Con reglas v1.2, holdout fail-closed | Holdout ruta / tier con reglas |
|---|---:|---:|---:|---:|
| Qwen3.5-2B stock | 37/86 | 86/86 | 40/43 | 37,96% / 49,07% |
| Tuned bf16 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| GGUF Q8_0 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |

La puerta G1 (fail-closed 48/48 en v2) la superan cuatro builds; GGUF Q4_K_M no la supera y no se ofrece. La G2 original (tier de riesgo exacto de al menos 90% en v2) no la cumple ninguna build; el CTO la dividio en G2a (solo under-calls, maximo 2% y cero en casos fail-closed, que cuatro builds superan) y G2b (tier exacto, advisory). De 18 fallos de tier por build aprobada, 17 son over-calls.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB para GGUF Q8_0; aproximadamente 1,0 GB para MLX 4-bit; aproximadamente 1,9 GB para MLX 8-bit.
- GPU recomendadas: el modelo es lo bastante pequeno para ejecutarse en CPU y GPU integradas; no se especifican GPU dedicadas en la informacion disponible. El ejemplo de despliegue usa `-ngl 99` para descargar todas las capas en GPU.
- Cabe en cualquier GPU de consumo moderna (RTX 3060 en adelante, con amplio margen) y en Apple Silicon (M4 Pro usado en el desarrollo).
- Opciones de despliegue: llama.cpp (`llama-server`, build 12774 o superior), Ollama, MLX (`mlx_lm`) en Mac e iPhone.
- Latencia y throughput: no disponibles en la informacion proporcionada; el presupuesto de generacion es de 64 tokens por peticion con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ThoxQwen-Field Mobile GGUF Q8_0 | ~2B | 4096 | Apache 2.0 | Enrutador de decisiones Oil & Gas en dispositivo |
| Qwen3.5-2B (stock) | ~2B | no disponible | Apache 2.0 | Modelo generalista base |
| ThoxQwen-Field (modelo completo) | no disponible | no disponible | Apache 2.0 | Enrutador de decisiones Oil & Gas (servidor) |

La comparacion con alternativas generalistas de ~2B no es directa: ThoxQwen-Field Mobile esta especializado en clasificacion y enrutamiento de dominio y no en generacion general. Frente a Qwen3.5-2B stock, el ajuste mejora sustancialmente el fail-closed en golden (83/86 frente a 37/86) y la ruta/tier en holdout (77,78%/83,33% frente a 37,96%/49,07%).

## Limitaciones y advertencias

- El modelo por si solo no cubre todos los casos fail-closed; debe ejecutarse detras de reglas deterministas ThoxRoute v1.2 o una capa de denegacion propia.
- La G2 original (tier exacto de al menos 90%) no se cumple; los resultados se redefinieron a posteriori (G2a/G2b), lo que constituye un caveat metodologico.
- La evaluacion la realizo el productor (no independiente) y la puntuacion se hizo por decision del CTO tras conocer los resultados.
- La build GGUF Q4_K_M no se ofrece por fallar la puerta G1; no debe usarse en produccion.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion en la clasificacion: aunque el modelo emite JSON estructurado, puede producir decisiones incorrectas, mitigadas parcialmente por la absteccion y las reglas.
- El modelo nunca opera equipos, no emite permisos y no comanda SCADA; las rutas SAFETY terminan en firma humana obligatoria.
- Ventana de contexto limitada (4096 tokens) y presupuesto de salida de 64 tokens; no apto para generacion de texto largo.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue en entornos industriales regulados exige validacion adicional propia.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile
- Modelo completo ThoxQwen-Field: https://huggingface.co/Thox-ai/ThoxQwen-Field
- Variante MLX 4-bit: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-MLX-4bit
- Imagen de badges: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile/resolve/main/assets/thoxqwen-field-mobile-badges.png
- Imagen de la pila: https://huggingface.co/Thox-ai/ThoxQwen-Field/resolve/main/assets/thoxqwen-field-stack.png
- Resultados de desarrollo: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile/resolve/main/assets/mobile-results.png
