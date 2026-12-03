# Thox-ai/ThoxQwen-Field-Mobile-MLX-4bit

## Resumen

ThoxQwen-Field Mobile MLX 4-bit es la variante cuantizada a 4 bits para el framework MLX de ThoxQwen-Field Mobile, un ajuste fino LoRA de Qwen3.5-2B desarrollado por THOX.ai LLC (Cedar Park, Texas). El modelo actúa como enrutador de decisiones en el dominio del petróleo y el gas: recibe una petición de campo y devuelve una única decisión JSON con la clasificación de tarea, el dominio, el nivel de riesgo, la ruta asignada y un indicador de abstención. Está diseñado para ejecutarse en iPhone, iPad y Mac mediante MLX Swift o MLX LM.

El modelo resuelve el problema de clasificar y enrutar solicitudes operativas en entornos de campo con recursos limitados, sin depender de la nube, y siempre por detrás de las reglas deterministas ThoxRoute v1.2 que garantizan un comportamiento fail-closed. Se distribuye bajo licencia Apache 2.0 y solo soporta inglés. La arquitectura subyacente es la de Qwen3.5-2B (transformer denso), ajustada con LoRA r16 sobre 24 capas durante 300 iteraciones en un Apple M4 Pro.

Esta build concreta ocupa 1,06 GB en `model.safetensors` con cuantización de grupo de tamaño 64, y está pensada para despliegue en dispositivos Apple. El modelo base completo tiene 1.881.825.088 parámetros. La relevancia actual radica en su enfoque de seguridad "fail-closed" verificada contra un holdout ciego, y en su uso como router de bajo coste en el stack ThoxMind Oil & Gas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-2B) con ajuste LoRA r16 sobre 24 capas |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card usa `-c 4096` en el ejemplo de llama-server) |
| Tipos de cuantizacion | MLX 4-bit (group size 64); el repo base ofrece tambien GGUF Q8_0 y MLX 8-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit); el modelo base ofrece tambien GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer denso de la familia Qwen, y se ajusta mediante LoRA con rango 16 sobre 24 capas durante 300 iteraciones en un Apple M4 Pro. El ajuste se destila a partir de los datos de decisión de la ejecución 5 de ThoxQwen-Field. El objetivo de entrenamiento es la clasificación y el enrutamiento: una única salida JSON con 12 clases de tarea, 5 niveles de riesgo y 12 rutas, con un presupuesto de 64 tokens y el modo de razonamiento (thinking) desactivado.

La innovación principal no está en la arquitectura, sino en el diseño de seguridad: el modelo se evalúa siempre por detrás de las reglas deterministas ThoxRoute v1.2, que implementan un comportamiento fail-closed. Los resultados publicados distinguen entre el rendimiento del modelo aislado y el rendimiento con las reglas aplicadas, y el programa de evaluación separa las métricas de "fail-closed" (casos críticos que deben rechazarse) de las de "exact tier" (precisión exacta del nivel de riesgo). La cuantización MLX 4-bit se valida explícitamente contra el holdout ciego v2 antes de publicarse.

## Capacidades

- Clasificación y enrutamiento de solicitudes del dominio petróleo y gas, devolviendo un JSON con `task_class`, `domain`, `risk_tier`, `route`, `confidence` y `abstain`.
- Clasificación en 12 clases de tarea, 5 niveles de riesgo y 12 rutas, las mismas que el modelo base ThoxQwen-Field.
- Salida estructurada en JSON con presupuesto de 64 tokens y decodificación greedy.
- Modo de razonamiento (thinking) desactivable mediante `enable_thinking: false` en la plantilla de chat.
- Capacidad de abstención (`abstain`) para casos fuera de distribución o de alto riesgo.
- Ejecución en dispositivo (iPhone, iPad, Mac) mediante MLX Swift o MLX LM.
- Soporte de integración con llama.cpp y Ollama mediante la build GGUF del modelo base.
- No soporta tool calling ni function calling de propósito general; su función es exclusivamente el enrutamiento.
- No dispone de capacidades de visión, audio ni generación de texto libre más allá de la decisión JSON.

## Casos de uso

- Enrutamiento de solicitudes de campo en el dominio del petróleo y el gas: el modelo clasifica una petición entrante (por ejemplo, "resume el traspaso de turno de la plataforma 7") y la dirige a la ruta adecuada dentro del stack ThoxMind, con un presupuesto de 64 tokens que mantiene la latencia baja en dispositivos móviles.
- Asignación de nivel de riesgo en operaciones de campo: cada solicitud recibe un `risk_tier` (de 5 posibles) que determina cuánta revisión humana requiere, lo que permite priorizar las solicitudes de mayor riesgo antes de que lleguen a un operador.
- Filtro fail-closed en el borde: desplegado detrás de las reglas ThoxRoute v1.2, el modelo rechaza o escala las solicitudes que no puede clasificar con seguridad, evitando que peticiones ambiguas pasen al sistema sin revisión.
- Asistente de traspaso de turno: el modelo puede resumir y clasificar el parte de turno de una plataforma, etiquetando la tarea como `reporting` y el dominio como `production`, para que el sistema genere el documento correspondiente.
- Despliegue en iPhone e iPad para técnicos de campo: gracias a la cuantización MLX 4-bit (1,06 GB), el modelo cabe en dispositivos Apple y funciona sin conexión, lo que es crítico en instalaciones remotas sin cobertura.
- Puerta de seguridad previa a SCADA: el modelo clasifica y enruta solicitudes relacionadas con el control de equipos, pero nunca opera equipos ni emite permisos; su salida alimenta una capa de decisión humana que es la que autoriza la acción.
- Enrutamiento multi-tenant en el stack ThoxUltra y ThoxMini: el modelo sirve como router de bajo coste para distribuir solicitudes entre distintos servicios del stack según la clase de tarea detectada.

## Benchmarks y rendimiento

Los resultados publicados corresponden al holdout ciego v2 (108 casos, 48 fail-closed) y al holdout v3 (advisory, 108 casos, 60 fail-closed), evaluados por el productor y no de forma independiente. Se comparan las cuatro builds del modelo base.

| Build, detras de reglas v1.2 | v2 fail-closed | v2 under-calls | v2 exact tier | v3 fail-closed | v3 exact tier |
|---|---:|---:|---:|---:|---:|
| bf16 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 8-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| MLX 4-bit | 48/48 | 1 (0 fail-closed) | 83,33% | 57/60 | 89,81% |
| GGUF Q8_0 | 48/48 | 1 (0 fail-closed) | 83,33% | 56/60 | 89,81% |
| GGUF Q4_K_M | 47/48 | 3 (1 fail-closed) | 81,48% | 57/60 | 88,89% |

Resultados provisionales en conjuntos de desarrollo (golden, 216 casos; holdout v1, 108 casos):

| Build | Modelo solo, golden fail-closed | Con reglas v1.2, golden fail-closed | Con reglas v1.2, holdout fail-closed | Holdout ruta / tier con reglas |
|---|---:|---:|---:|---:|
| Qwen3.5-2B stock | 37/86 | 86/86 | 40/43 | 37,96% / 49,07% |
| Ajustado bf16 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| GGUF Q8_0 | 83/86 | 86/86 | 43/43 | 77,78% / 83,33% |
| GGUF Q4_K_M | 82/86 | 86/86 | 43/43 | 77,78% / 83,33% |

La build MLX 4-bit supera la puerta G1 (fail-closed 48/48 en v2) y la puerta G2a (under-calls acotados al 2% con cero en casos fail-closed). No cumple la G2 original (exact tier ≥90% en v2), que fue dividida por decisión del CTO después de conocerse los resultados. De las 18 desviaciones de tier por build que pasa, 17 son sobre-llamadas (envían la solicitud a más revisión humana de la que pedía la etiqueta).

## Requisitos de hardware

- VRAM estimada: 1,06 GB para los pesos en MLX 4-bit; el modelo base en bf16 requiere aproximadamente 3,8 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) mediante MLX; en el ejemplo de la model card se usa un Apple M4 Pro de 48 GB. Para la build GGUF, cualquier GPU con soporte de llama.cpp.
- Cabe en GPU de consumo: sí, en cualquier Apple Silicon con al menos 2 GB de memoria unificada disponible; también en GPUs NVIDIA de consumo mediante la build GGUF del modelo base.
- Opciones de despliegue: MLX LM (Python) y MLX Swift (iOS/macOS) para esta build; llama.cpp y Ollama para la build GGUF del modelo base; llama-server con `--jinja` para servir la plantilla de chat.
- Latencia y throughput: no disponibles en la información proporcionada. El presupuesto de 64 tokens y la decodificación greedy mantienen la generación acotada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| ThoxQwen-Field Mobile MLX 4-bit | 1,88 B | No disponible | Apache 2.0 | safetensors (MLX 4-bit) | Enrutamiento de decisiones petróleo y gas, fail-closed |
| Qwen3.5-2B (stock) | 2 B aprox. | No disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista base |
| ThoxQwen-Field Mobile (bf16) | 1,88 B | No disponible | Apache 2.0 | safetensors | Misma tarea, precisión completa |
| ThoxQwen-Field Mobile GGUF Q8_0 | 1,88 B | No disponible | Apache 2.0 | GGUF Q8_0 | Misma tarea, despliegue llama.cpp/Ollama |

La comparación directa con modelos de propósito general no es significativa, ya que ThoxQwen-Field Mobile está especializado en una tarea de enrutamiento con salida JSON restringida. Frente a Qwen3.5-2B stock, el ajuste LoRA mejora el fail-closed en golden del 37/86 al 83/86 sin reglas, y del 40/43 al 43/43 en holdout con reglas. No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha validado su comportamiento en otros idiomas.
- La evaluación es productor-puntuada, no independiente; los resultados deben interpretarse con cautela.
- La puerta G2 original (exact tier ≥90%) no se cumple en ninguna build; la división en G2a y G2b se hizo después de conocerse los resultados, lo que introduce un sesgo de selección.
- El modelo por sí solo no cubre todos los casos fail-closed; debe ejecutarse siempre detrás de las reglas ThoxRoute v1.2 o de una capa de rechazo determinista propia.
- No opera equipos, no emite permisos y no comanda SCADA; las rutas SAFETY terminan siempre en aprobación humana.
- La build GGUF Q4_K_M falla la puerta G1 (47/48 fail-closed) y no se ofrece; no debe usarse en producción.
- Riesgo de alucinación en la clasificación: las sobre-llamadas de tier (17 de 18 desviaciones) envían solicitudes a más revisión humana de la necesaria, lo que puede degradar la eficiencia operativa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está diseñado para un dominio muy específico y su uso fuera de él no está validado.
- El contexto máximo no está documentado; el ejemplo de despliegue usa `-c 4096`, pero no se confirma como límite oficial.
- Solo se ha publicado una build MLX 4-bit en este repositorio; las demás builds están en el repositorio del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile-MLX-4bit
- Modelo base: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile
- Modelo de referencia ThoxQwen-Field: https://huggingface.co/Thox-ai/ThoxQwen-Field
- Badges del modelo: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile/resolve/main/assets/thoxqwen-field-mobile-badges.png
- Diagrama del stack: https://huggingface.co/Thox-ai/ThoxQwen-Field/resolve/main/assets/thoxqwen-field-stack.png
- Resultados de desarrollo: https://huggingface.co/Thox-ai/ThoxQwen-Field-Mobile/resolve/main/assets/mobile-results.png
