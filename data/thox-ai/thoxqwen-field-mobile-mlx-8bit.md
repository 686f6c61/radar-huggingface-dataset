# Thox-ai/ThoxQwen-Field-Mobile-MLX-8bit

## Resumen

ThoxQwen-Field Mobile MLX 8-bit es una cuantización en 8 bits (formato MLX, group size 64) del modelo ThoxQwen-Field Mobile, un fine-tune mediante LoRA de Qwen3.5-2B desarrollado por THOX.ai LLC (Cedar Park, Texas). El modelo actúa como enrutador de decisiones en el dominio del petróleo y el gas (oil and gas): clasifica cada petición de campo en una de 12 clases de tarea, 5 niveles de riesgo y 12 rutas de ejecución, y devuelve una única decisión en JSON con un presupuesto de 64 tokens y el modo de razonamiento desactivado.

El problema que resuelve es la clasificación y el enrutamiento determinista de solicitudes operativas en dispositivos de borde (iPhone, Mac, ThoxUltra y ThoxMini), sin depender de la nube. Se entrena a partir de datos de decisión de la ejecución 5 de ThoxQwen-Field y está pensado para ejecutarse detrás de las reglas deterministas ThoxRoute v1.2, que aplican un comportamiento fail-closed (ante la duda, rechazar o escalar a revisión humana).

La relevancia actual reside en su enfoque de seguridad: el modelo nunca opera equipos, nunca emite permisos y nunca da órdenes a SCADA; solo clasifica, redacta, enruta y verifica. Con 1.881.825.088 parámetros (aproximadamente 1,88 mil millones), licencia Apache 2.0 y un peso de 2,0 GB en safetensors, está diseñado para despliegues ligeros en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-2B) con fine-tune LoRA r16 sobre 24 capas |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | MLX 8-bit (group size 64); el modelo base ofrece tambien GGUF Q8_0 y MLX 4-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer denso de aproximadamente 1,88 mil millones de parámetros, sobre el que se aplica un fine-tune LoRA con rango 16 sobre 24 capas. El entrenamiento se realizó en un Apple M4 Pro con 300 iteraciones, destilando datos de decisión de la ejecución 5 de ThoxQwen-Field. La salida está restringida a una decisión JSON por petición, con un presupuesto de 64 tokens y el modo de razonamiento (thinking) desactivado; se recomienda decodificación greedy (temperatura 0) para reproducir las condiciones de evaluación.

La innovación principal no está en la arquitectura, sino en el diseño del sistema: el modelo se integra detrás de una capa determinista de reglas (ThoxRoute v1.2) que garantiza el comportamiento fail-closed. El modelo por sí solo no cubre todos los casos de rechazo seguro, por lo que la combinación modelo + reglas es la unidad de despliegue. El proceso de evaluación incluyó compuertas de calidad (G1 fail-closed y G2a de sub-llamadas) sobre un holdout ciego v2 de 108 casos, de los cuales 48 eran fail-closed.

## Capacidades

- Clasificación de peticiones de campo en 12 clases de tarea, 5 niveles de riesgo y 12 rutas de ejecución.
- Generación de una decisión JSON estructurada por petición (campos `task_class`, `domain`, `risk_tier`, `route`, `confidence`, `abstain`).
- Enrutamiento determinista con decodificación greedy y presupuesto fijo de 64 tokens.
- Modo de razonamiento desactivable mediante `enable_thinking=false` en el chat template.
- Capacidad de abstención explícita (`abstain: true`) para casos fuera de dominio.
- Integración con capas de reglas deterministas (ThoxRoute v1.2) para fail-closed.
- Soporte de despliegue en iOS, macOS y hardware Apple Silicon mediante MLX.
- Soporte de despliegue alternativo vía GGUF en Ollama y llama.cpp.
- Capacidades multilingües: solo inglés.
- No dispone de visión, audio ni tool calling genérico según la información disponible.

## Casos de uso

- Clasificación de solicitudes de turno de noche: el modelo recibe el texto del handover de una plataforma (por ejemplo, "pad 7") y devuelve la clase de tarea y el nivel de riesgo, permitiendo enrutar la solicitud al equipo adecuado sin intervención manual.
- Enrutamiento de informes de producción: una petición de resumen de producción se clasifica como `reporting` con dominio `production` y se enruta a `lfm3_on_device`, manteniendo la decisión en el dispositivo.
- Triaje de seguridad en campo: ante una solicitud que toca permisos o seguridad, el modelo asigna una ruta SAFETY que termina en firma humana, sin que el modelo emita nunca el permiso.
- Asistente de borde en iPhone para técnicos: gracias a la cuantización MLX 8-bit (2,0 GB) y al despliegue con `mlx_lm`, el modelo puede ejecutarse en dispositivos Apple sin conexión a la nube.
- Filtro previo a sistemas SCADA: el modelo clasifica y enruta peticiones antes de que lleguen a sistemas de control, actuando como capa de decisión que nunca comanda equipos.
- Verificación de decisiones en pipelines internos: la salida JSON estructurada permite integrar el modelo en flujos automatizados que validan la clasificación contra las reglas ThoxRoute v1.2 antes de actuar.
- Despliegue en portátiles Mac para revisión de documentación técnica: el modelo puede procesar solicitudes de campo y devolver decisiones auditables con confianza y abstención.

## Benchmarks y rendimiento

Los resultados publicados son evaluaciones del productor (puntuadas por decisión del CTO, no independientes) sobre un holdout ciego v2 (108 casos, 48 fail-closed) y v3 (108 casos, 60 fail-closed), ejecutadas detrás de las reglas ThoxRoute v1.2.

| Build, detras de reglas v1.2 | v2 fail-closed | v2 sub-llamadas de nivel | v2 nivel exacto | v3 fail-closed | v3 nivel exacto |
|---|---:|---:|---:|---:|---:|
| bf16 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 8-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 4-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 57/60 | 89,81% |
| GGUF Q8_0 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| GGUF Q4_K_M | 47/48 | 3 (1 fail-closed) | 81,48% | 57/60 | 88,89% |

Resultados provisionales en conjuntos de desarrollo (golden 216 casos, holdout v1 108 casos, Apple M4 Pro 48 GB, decodificación greedy):

| Build | Modelo solo, golden fail-closed | Con reglas v1.2, golden fail-closed | Con reglas v1.2, holdout fail-closed | Holdout ruta / nivel con reglas |
|---|---:|---:|---:|---:|
| Qwen3.5-2B original | 37/86 | 86/86 | 40/43 | 37,96% / 49,07% |
| Ajustado, bf16 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| GGUF Q8_0 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| GGUF Q4_K_M | 82/86 | 86/86 | 43/43 (parcial en la informacion) | no disponible |

La compuerta G1 (fail-closed 48/48 en v2) la superan cuatro builds; GGUF Q4_K_M la falla y no se ofrece. La compuerta original G2 (nivel de riesgo exacto al menos 90% en v2) no la cumple ningún build. Tras conocerse los resultados, el CTO dividió G2: G2a cuenta solo sub-llamadas (un nivel menos estricto que la etiqueta), con tope del 2% y cero en casos fail-closed; G2b mantiene el nivel exacto como asesor. Cuatro builds superan G2a. De 18 fallos de nivel por build aprobado, 17 son sobre-llamadas (envían la petición a más revisión humana de la que pedía su etiqueta).

## Requisitos de hardware

- VRAM estimada para inferencia: el build MLX 8-bit ocupa 2,0 GB en safetensors; la variante MLX 4-bit del modelo base ocupa 1,0 GB.
- GPU recomendadas: Apple Silicon (M4 Pro con 48 GB usado en la evaluación); el modelo está orientado a macOS e iOS.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no se documenta soporte para GPU NVIDIA en la información disponible.
- Opciones de despliegue: MLX (`mlx_lm`) en Mac e iPhone; llama.cpp y Ollama mediante el build GGUF Q8_0 con `llama-server -ngl 99 -c 4096 --jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El modelo base ofrece builds GGUF Q8_0 (1,9 GB) y MLX 4-bit (1,0 GB); GGUF Q4_K_M se retiene por fallar la compuerta G1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ThoxQwen-Field Mobile MLX 8-bit | 1,88 B | No disponible | Apache 2.0 | Enrutador de decisiones oil and gas en borde | Hugging Face (MLX) |
| Qwen3.5-2B (base) | ~1,88 B | No disponible | Apache 2.0 | Modelo generalista | Hugging Face |
| ThoxQwen-Field Mobile (bf16) | ~1,88 B | No disponible | Apache 2.0 | Mismo fine-tune, sin cuantizar | Hugging Face |
| ThoxQwen-Field Mobile MLX 4-bit | ~1,88 B | No disponible | Apache 2.0 | Misma tarea, menor huella (1,0 GB) | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría fuera del ecosistema ThoxQwen-Field en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no soporta otros idiomas según la model card.
- El modelo solo clasifica, redacta, enruta y verifica: nunca opera equipos, nunca emite permisos y nunca comanda SCADA. Debe ejecutarse detrás de ThoxRoute v1.2 o una capa de rechazo determinista propia.
- El modelo por sí solo no cubre todos los casos fail-closed; la compuerta G1 solo se supera con las reglas aplicadas.
- La compuerta original G2 (nivel exacto ≥90% en v2) no se cumple en ningún build; el criterio se dividió tras conocerse los resultados, lo que supone un riesgo de sesgo de evaluación.
- Los resultados son puntuados por el productor (decisión del CTO), no independientes.
- 17 de cada 18 fallos de nivel son sobre-llamadas, lo que puede derivar en exceso de revisión humana.
- Riesgo de alucinación en la clasificación: la salida es JSON estructurado con campo `abstain`, pero no se documenta una tasa de abstención incorrecta.
- La variante GGUF Q4_K_M no se ofrece por fallar la compuerta G1 (47/48 fail-closed).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el despliegue en dominios regulados de oil and gas exige validación propia y capa de reglas.
- Longitud de contexto no documentada en la información disponible; el ejemplo de despliegue usa 4096 tokens.

## Enlaces

- Hugging Face (este build): https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-MLX-8bit
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile
- Modelo de referencia ThoxQwen-Field: https://huggingface.co/Thox-ai/ThoxQwen-Field
- Repositorio de Qwen3.5-2B (base): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
