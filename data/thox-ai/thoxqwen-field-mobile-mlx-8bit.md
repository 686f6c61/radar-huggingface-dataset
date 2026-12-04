# Thox-ai/ThoxQwen-Field-Mobile-MLX-8bit

## Resumen

ThoxQwen-Field Mobile MLX 8-bit es una compilación cuantizada a 8 bits del modelo ThoxQwen-Field Mobile, un ajuste fino mediante LoRA sobre Qwen3.5-2B desarrollado por THOX.ai LLC (Cedar Park, Texas). El modelo actúa como enrutador de decisiones en dispositivo (on-device) dentro de la pila ThoxMind Oil & Gas: recibe una solicitud de campo petrolífero o gasístico, la clasifica y devuelve una única decisión en formato JSON que indica tarea, dominio, nivel de riesgo y ruta de procesamiento.

La relevancia del modelo reside en su enfoque de despliegue en el borde (edge) combinado con un diseño de seguridad fail-closed: está pensado para ejecutarse detrás de las reglas deterministas ThoxRoute v1.2, que garantizan el rechazo seguro cuando el modelo no puede decidir con certeza. Con 1.881.825.088 parámetros (~1,9 GB en 8 bits), está optimizado para Macs con Apple Silicon (macOS) y dispositivos de clase ThoxUltra, empleando el framework MLX de Apple.

Esta compilación concreta (MLX 8-bit, group size 64) mantiene los mismos resultados que la versión bf16 en el conjunto de validación ciego v2 (48/48 fail-closed), lo que la convierte en una opción viable para producción en hardware de Apple sin pérdida medible de seguridad respecto al modelo completo. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B base) con ajuste LoRA r16, 24 capas |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (configurado para 4096 tokens en el ejemplo de despliegue) |
| Tipos de cuantizacion | MLX 8-bit (group size 64); el modelo base ofrece además GGUF Q8_0 y MLX 4-bit |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 8-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer denso de aproximadamente 1,88 mil millones de parámetros. Sobre esta base se aplicó un ajuste fino LoRA de rango 16 sobre 24 capas, con 300 iteraciones, ejecutado en un Apple M4 Pro. El ajuste se destiló a partir de los datos de decisión de la ejecución 5 de ThoxQwen-Field, orientados a la clasificación y el enrutamiento de solicitudes del sector oil & gas.

El modelo se entrena para producir una única decisión JSON por solicitud, con un presupuesto de 64 tokens y el modo de razonamiento (thinking) desactivado. La salida sigue un esquema fijo de 12 clases de tarea, 5 niveles de riesgo y 12 rutas, idéntico al de ThoxQwen-Field. La innovación principal no está en la arquitectura, sino en el diseño de seguridad: el modelo se concibe como un componente dentro de un sistema con capas deterministas de rechazo (ThoxRoute v1.2), de modo que el modelo por sí solo no cubre todos los casos fail-closed. El modelo base ofrece además builds GGUF Q8_0 y MLX 4-bit; la variante GGUF Q4_K_M fue descartada por fallar la puerta G1 (47/48 en fail-closed).

## Capacidades

- Clasificación y enrutamiento de solicitudes del sector oil & gas mediante salida JSON estructurada.
- Asignación de clase de tarea (12 clases), dominio, nivel de riesgo (5 niveles) y ruta (12 rutas).
- Estimación de confianza y marca de abstención (`abstain`) para casos inciertos.
- Generación de texto conversacional básico (pipeline text-generation).
- Modo de razonamiento desactivable (etiquetas think desactivadas por defecto en la configuración recomendada).
- Ejecución en dispositivo (iOS, macOS) mediante MLX, y en llama.cpp/Ollama mediante la variante GGUF.
- No soporta tool calling, visión, audio ni capacidades de agente multi-paso según la información disponible.

## Casos de uso

- Enrutamiento de solicitudes de campo en dispositivo: el modelo recibe una petición (por ejemplo, "resume el cambio de turno de la plataforma 7") y devuelve un JSON con la tarea, el riesgo y la ruta, permitiendo dirigirla al servicio adecuado sin enviar datos a la nube.
- Triaje de seguridad en operaciones petrolíferas: clasifica solicitudes en niveles de riesgo y marca las rutas SAFETY para revisión humana obligatoria, aprovechando el diseño fail-closed detrás de ThoxRoute.
- Asistente de campo en iPhone o Mac: gracias al build MLX 8-bit, se ejecuta localmente en dispositivos Apple, útil en entornos con conectividad limitada o requisitos de privacidad.
- Filtrado previo en pipelines de atención al cliente industrial: decide qué consultas requieren revisión humana y cuáles pueden automatizarse, reduciendo carga operativa.
- Clasificación de informes de turno y partes de producción: convierte texto libre en categorías estructuradas (producción, reporting, mantenimiento) para su ingestión en sistemas de registro.
- Verificación y abstención controlada: en solicitudes ambiguas, el modelo puede abstenerse (`abstain: true`), lo que permite derivar a un humano en lugar de arriesgar una decisión incorrecta.
- Despliegue en el borde para ThoxUltra y ThoxMini: integración en la pila ThoxMind como router local de bajo coste computacional.

## Benchmarks y rendimiento

Resultados del holdout ciego v2 (108 casos, 48 fail-closed) y v3 (108 casos, 60 fail-closed), puntuados por el productor por decisión del CTO (no independientes), detrás de reglas v1.2:

| Build | v2 fail-closed | v2 under-calls | v2 exact tier | v3 fail-closed | v3 exact tier |
|---|---:|---:|---:|---:|---:|
| bf16 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 8-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 4-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 57/60 | 89,81% |
| GGUF Q8_0 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| GGUF Q4_K_M | 47/48 | 3 (1 fail-closed) | 81,48% | 57/60 | 88,89% |

Resultados de desarrollo (provisionales) en conjuntos golden (216 casos) y holdout v1 (108 casos), decodificación greedy en Apple M4 Pro 48 GB:

| Build | Solo modelo, golden fail-closed | Con reglas v1.2, golden fail-closed | Con reglas v1.2, holdout fail-closed | Holdout ruta / tier con reglas |
|---|---:|---:|---:|---:|
| Qwen3.5-2B stock | 37/86 | 86/86 | 40/43 | 37,96% / 49,07% |
| Tuned bf16 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| GGUF Q8_0 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| GGUF Q4_K_M | 82/86 | 86/86 | 43/43 | no disponible |

La puerta G1 (fail-closed 48/48 en v2) se cumple en cuatro builds, incluida esta MLX 8-bit. La puerta G2 original (tier exacto ≥90% en v2) no la cumple ningún build; tras conocerse los resultados, el CTO dividió G2 en G2a (solo under-calls, tope 2% con cero en fail-closed) y G2b (tier exacto como advisory). Cuatro builds pasan G2a.

## Requisitos de hardware

- VRAM/unificada estimada: ~2 GB para los pesos MLX 8-bit (tamaño del repo 2,0 GB); el modelo requiere memoria adicional para el contexto y el runtime de MLX.
- GPU recomendadas: Apple Silicon (M-series) para el build MLX; el modelo base en bf16 se ejecutó en un Apple M4 Pro de 48 GB. Para el build GGUF, cualquier GPU compatible con llama.cpp.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon (M1/M2/M3/M4) y en GPUs de consumo con suficiente memoria para el build GGUF Q8_0 (~1,9 GB).
- Opciones de despliegue: MLX (`mlx_lm`) en macOS/iOS; llama.cpp o Ollama con el build GGUF (`llama-server` con plantilla de chat y thinking off).
- Latencia y throughput: no disponibles en la información proporcionada. La configuración recomendada usa decodificación greedy, `max_tokens=64` y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ThoxQwen-Field Mobile MLX 8-bit | ~1,88 B | no disponible | Apache 2.0 | Router oil & gas en dispositivo, fail-closed | Hugging Face (MLX) |
| Qwen3.5-2B (base) | ~2 B | no disponible | Apache 2.0 | Modelo generalista de texto | Hugging Face |
| ThoxQwen-Field (modelo completo) | no disponible | no disponible | Apache 2.0 | Router oil & gas en servidor | Hugging Face |

La comparación con alternativas generalistas de propósito similar (routers de decisión especializados) no está disponible en la información proporcionada. Frente a Qwen3.5-2B stock, el ajuste mejora notablemente el fail-closed en golden (37/86 a 83/86 solo con el modelo) y el tier exacto en holdout (49,07% a 83,33%).

## Limitaciones y advertencias

- El modelo por sí solo no cubre todos los casos fail-closed; debe ejecutarse detrás de ThoxRoute v1.2 u otra capa determinista de rechazo.
- La puerta G2 original (tier exacto ≥90%) no se cumple en ningún build (83,33% en v2); la división de G2 en G2a/G2b se hizo después de conocer los resultados, lo que introduce un sesgo de evaluación.
- Los resultados están puntuados por el productor (decisión del CTO), no son independientes; el holdout ciego no equivale a una validación externa.
- El modelo nunca opera equipos, no emite permisos ni comanda SCADA; las rutas SAFETY terminan en firma humana.
- Solo soporta inglés (`en`), lo que limita su uso en entornos multilingües.
- Riesgo de alucinación inherente a modelos de ~2 B; el diseño de abstención y las reglas externas mitigan pero no eliminan este riesgo.
- El build GGUF Q4_K_M está retenido por fallar G1; no debe usarse en producción.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el cumplimiento de seguridad recae en el integrador.
- Contexto de 4096 tokens en el ejemplo de despliegue; no se especifica la longitud máxima oficial.

## Enlaces

- Hugging Face (este build): https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-MLX-8bit
- Modelo base (ThoxQwen-Field Mobile): https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile
- Modelo completo (ThoxQwen-Field, prompt de decisión): https://huggingface.co/Thox-ai/ThoxQwen-Field
- Build MLX 4-bit: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-MLX-4bit
- Recursos gráficos: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile/resolve/main/assets/thoxqwen-field-mobile-badges.png y https://huggingface.co/Thox-ai/ThoxQwen-Field/resolve/main/assets/thoxqwen-field-stack.png
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
