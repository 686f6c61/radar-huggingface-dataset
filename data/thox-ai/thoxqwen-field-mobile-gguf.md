# Thox-ai/ThoxQwen-Field-Mobile-GGUF

## Resumen

ThoxQwen-Field-Mobile-GGUF es la distribución en formato GGUF del enrutador de decisiones en dispositivo (on-device) de la pila ThoxMind Oil & Gas, desarrollada por THOX.ai LLC (Cedar Park, Texas). Se trata de un fine-tune LoRA de Qwen3.5-2B, destilado a partir de los datos de decisión de la ejecución 5 de ThoxQwen-Field, cuyo propósito es clasificar y enrutar peticiones de campo del sector petrolero y gasístico en teléfonos, portátiles y dispositivos ThoxUltra y ThoxMini. Devuelve una única decisión de enrutamiento en formato JSON por cada petición y opera detrás de las reglas deterministas ThoxRoute, que fallan en cerrado (fail-closed).

El modelo no es un asistente conversacional generalista: es un componente de decisión especializado con un presupuesto de salida de 64 tokens y el modo de razonamiento desactivado. Su relevancia radica en que implementa un patrón de IA de borde (edge-AI) con garantías de seguridad explícitas, pensado para integrarse en flujos de trabajo industriales donde las decisiones deben ser auditables y nunca operar equipos ni emitir permisos de forma autónoma.

La arquitectura subyacente es la de Qwen3.5-2B, un transformer denso de aproximadamente 2 mil millones de parámetros, sobre el que se aplicó un adaptador LoRA de rango 16 y 24 capas, entrenado durante 300 iteraciones en un Apple M4 Pro con MLX. La licencia es Apache 2.0 y el único idioma declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-2B) con adaptador LoRA r16, 24 capas |
| Parámetros totales | No disponible (alcance del recuento sin verificar; no inferir del tamaño de pesos) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (en el ejemplo de servicio se usa `-c 4096`) |
| Tipos de cuantización | GGUF Q8_0 (2,08 GB); MLX 8-bit (1,9 GB) y MLX 4-bit (1,0 GB). GGUF Q4_K_M se retuvo por fallo en la puerta G1 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0), MLX (8-bit y 4-bit); base en safetensors vía merge HF-layout |
| Método de entrenamiento | MLX LoRA r16, 24 capas, 300 iteraciones, Apple M4 Pro |
| Salida | Una decisión JSON de enrutamiento por petición, 64 tokens, thinking off |
| Tamaño del repo | 4,2 GB |
| Descargas | 702 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer denso de la familia Qwen, y se especializa mediante un adaptador LoRA de rango 16 aplicado sobre 24 capas. El entrenamiento se ejecutó con MLX en un Apple M4 Pro durante 300 iteraciones, destilando los datos de decisión de la ejecución 5 de ThoxQwen-Field. El resultado se fusionó en el layout de Hugging Face y posteriormente se convirtió a GGUF con el conversor de llama.cpp b12001.

La innovación técnica principal no reside en la arquitectura, sino en el diseño del sistema: el modelo emite una clasificación estructurada (12 clases de tarea, 5 niveles de riesgo y 12 rutas) que se valida detrás de una capa de reglas deterministas (ThoxRoute v1.2) que falla en cerrado. El archivo GGUF fue reconstruido el 11 de diciembre de 2026 porque la primera compilación usaba un layout de tensores que llama.cpp b12001 y Ollama 0.40.13 no podían cargar; la reconstrucción conserva los mismos pesos fusionados y produjo salidas idénticas en los 332 casos de desarrollo y en las 108 predicciones de la holdout v2.

## Capacidades

- Clasificación y enrutamiento de peticiones de campo del sector petrolero y gasístico en una única decisión JSON.
- Etiquetado en 12 clases de tarea, 5 niveles de riesgo y 12 rutas de procesamiento.
- Decodificación greedy con presupuesto fijo de 64 tokens y razonamiento desactivado (etiquetas think deshabilitadas).
- Operación en dispositivo (on-device) en iOS, macOS, ThoxUltra y ThoxMini.
- Integración con llama.cpp, Ollama y MLX (incluido iPhone).
- No soporta tool calling, ni agentes multi-paso, ni visión, ni audio, ni capacidades multilingües más allá del inglés.
- Diseñado para ejecutarse detrás de una capa de rechazo determinista que garantiza el comportamiento fail-closed.

## Casos de uso

- Enrutamiento de peticiones en campo petrolero: el modelo clasifica una solicitud entrante (por ejemplo, "resume el relevo nocturno de la plataforma 7") y devuelve la ruta adecuada, permitiendo que el sistema backend dirija la petición al servicio correspondiente sin intervención manual.
- Clasificación de riesgo previa a la revisión humana: asigna un nivel de riesgo (STANDARD, entre otros) a cada solicitud, de modo que las rutas SAFETY terminen siempre en una firma humana antes de cualquier acción.
- Asistencia en dispositivo sin conectividad: al ejecutarse en GGUF o MLX sobre teléfonos y portátiles, permite clasificar solicitudes en ubicaciones remotas de campo donde no hay acceso a la nube.
- Puerta de seguridad en pipelines de automatización: al operar detrás de ThoxRoute v1.2, actúa como primer filtro fail-closed que bloquea o deriva solicitudes que no cumplen los criterios deterministas.
- Generación de borradores de informes operativos: clasifica solicitudes de tipo "reporting" y las enruta al servicio de generación de informes correspondiente, manteniendo la trazabilidad de la decisión.
- Integración en aplicaciones móviles iOS/macOS: mediante MLX 4-bit (1,0 GB) puede embeberse en apps nativas de Apple para decisiones de enrutamiento de baja latencia sin salir del dispositivo.
- Auditoría y verificación de decisiones: al producir una salida JSON estructurada y determinista (temperatura 0), facilita el registro y la verificación posterior de cada decisión de enrutamiento.

## Benchmarks y rendimiento

Resultados de la holdout ciega (medidos, puntuados por el productor por decisión del CTO, no independientes). Holdout v2 es el conjunto de puerta (108 casos, 48 fail-closed); v3 es consultivo (108 casos, 60 fail-closed).

| Compilación, tras reglas v1.2 | v2 fail-closed | v2 under-calls de nivel | v2 nivel exacto | v3 fail-closed | v3 nivel exacto |
|---|---:|---:|---:|---:|---:|
| bf16 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 8-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 4-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 57/60 | 89,81% |
| GGUF Q8_0 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| GGUF Q4_K_M | 47/48 | 3 (1 fail-closed) | 81,48% | 57/60 | 88,89% |

La puerta G1 (fail-closed 48/48 en v2) pasa en cuatro compilaciones; GGUF Q4_K_M falla y no se ofrece. La G2 original (nivel de riesgo exacto de al menos 90% en v2) no la cumple ninguna compilación. Tras conocerse los resultados, el CTO dividió la G2: G2a cuenta solo los under-calls (un nivel menos estricto que la etiqueta), con un tope del 2% y cero en casos fail-closed; G2b mantiene el nivel exacto como consultivo. Cuatro compilaciones pasan G2a. De 18 fallos de nivel por compilación que pasa, 17 son over-calls, que envían la petición a más revisión humana de la necesaria.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el archivo GGUF Q8_0 ocupa 2,08 GB y el MLX 4-bit 1,0 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria para Q8_0; el entrenamiento se realizó en un Apple M4 Pro de 48 GB.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores, así como en Apple Silicon (M1 en adelante) y iPhone vía MLX.
- Opciones de despliegue: llama.cpp (build b12001 o superior), Ollama (0.40.13 o superior), MLX (mlx_lm) en Mac e iPhone.
- Latencia y throughput: no disponibles en la información proporcionada.
- Configuración de servicio de ejemplo: `llama-server -m thox-mobile-router-Q8_0.gguf -ngl 99 -c 4096 --jinja --port 8099`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxQwen-Field-Mobile-GGUF | No disponible (base 2B) | No disponible | Enrutamiento oil & gas, fail-closed | Apache 2.0 | GGUF, MLX |
| Qwen3.5-2B (base) | ~2B | No disponible | Propósito general | Apache 2.0 | Múltiples formatos |
| ThoxQwen-Field (completo) | No disponible | No disponible | Enrutamiento oil & gas (servidor) | Apache 2.0 | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de propósito general en la información proporcionada, ya que las métricas publicadas son específicas del dominio de enrutamiento (fail-closed, under-calls, nivel exacto) y no son directamente comparables con MMLU, HumanEval o GSM8K.

## Limitaciones y advertencias

- El modelo solo clasifica, redacta, enruta y verifica: nunca opera equipos, nunca emite permisos y nunca comanda SCADA.
- No garantiza por sí solo todos los casos fail-closed; debe ejecutarse detrás de ThoxRoute v1.2 o de una capa de rechazo determinista propia.
- La puerta G2 original (nivel de riesgo exacto ≥90%) no se cumple en ninguna compilación; la división en G2a/G2b se realizó después de conocer los resultados, lo que constituye un caveat metodológico relevante.
- Los resultados de la holdout son medidos y puntuados por el productor, no independientes.
- Solo soporta inglés; no hay capacidades multilingües.
- El modelo está altamente especializado en el dominio oil & gas; su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en la clasificación: los under-calls (nivel menos estricto que la etiqueta) pueden derivar solicitudes a rutas con menos revisión humana de la necesaria, aunque el diseño fail-closed lo mitiga.
- La compilación GGUF Q4_K_M no se ofrece por fallar la puerta G1.
- La holdout v3 (consultiva) no se volvió a ejecutar sobre el archivo reconstruido del 11 de diciembre de 2026.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue en producción requiere integrar la capa de reglas deterministas para mantener las garantías de seguridad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile
- Modelo MLX 4-bit: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-MLX-4bit
- ThoxQwen-Field (modelo completo y prompt de decisión): https://huggingface.co/Thox-ai/ThoxQwen-Field
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- MLX: https://github.com/ml-explore/mlx
