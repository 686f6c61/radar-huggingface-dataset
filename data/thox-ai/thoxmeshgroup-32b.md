# Thox-ai/ThoxMeshGroup-32B

## Resumen
ThoxMeshGroup-32B es un empaquetado de Qwen/Qwen3-32B (modelo denso de 32B parámetros de Alibaba Cloud) publicado por Thox-ai. No es un modelo entrenado por THOX: los pesos son idénticos a los del Qwen3-32B original, y el valor añadido consiste en un perfil de sistema orientado a "workgroups" empresariales, un prompt pack y el denominado THOX Knowledge Pack v0.1, distribuidos en formato Ollama/GGUF.

El repositorio de Hugging Face contiene únicamente el empaquetado (Modelfile, manifiesto y documentación); el modelo ejecutable se sirve desde Ollama (`ollama run Thox-ai/thoxmeshgroup-32b`). El archivo publicado en cuantización Q4_K_M ocupa 20,20 GB, con un footprint cargado de 22,61 GB a 8.192 tokens de contexto.

Es relevante por su enfoque de despliegue en entornos empresariales con aislamiento entre grupos (dominios de seguridad separados que requieren permiso explícito para operaciones cruzadas) y por la grounding del conocimiento de la plataforma THOX en su Knowledge Pack, medido en 8/8 en la evaluación propia. Sin embargo, las métricas publicadas provienen de conjuntos pequeños (50 ítems por test) y de una sola ejecución, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-32B) |
| Parametros totales | 32B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (contexto medido en la evaluación; no se especifica la ventana máxima del base) |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (heredada del base; conservar el aviso Apache) |
| Formato de pesos | GGUF / Ollama Modelfile |

## Arquitectura y entrenamiento
La arquitectura es la del Qwen3-32B original: un transformer denso de 32.000 millones de parámetros desarrollado por Alibaba Cloud. THOX no ha entrenado ni ajustado los pesos; el repositorio solo aporta configuración (perfil de sistema, prompt pack, Knowledge Pack y empaquetado para Ollama). Los pesos son byte-idénticos a los de la release upstream de Qwen3-32B, con SHA256 `3291abe70f16ee9682de7bfae08db5373ea9d6497e614aaad63340ad421d6312` para el archivo Q4_K_M.

No se dispone de datos propios sobre tokens de entrenamiento, composición del dataset ni si el base utilizó RLHF o DPO, ya que esta información corresponde al modelo Qwen3-32B y no se detalla en la información proporcionada. La innovación destacable de este paquete es organizativa más que algorítmica: perfiles de sistema para workgroups con aislamiento entre grupos y grounding de respuestas sobre la plataforma THOX mediante el Knowledge Pack v0.1.

## Capacidades
- Generación de texto en inglés con razonamiento de múltiples pasos (thinking mode activado en las evaluaciones).
- Resolución de problemas matemáticos (GSM8K, MATH niveles 1–4).
- Razonamiento de sentido común y científico (ARC-Challenge).
- Tool calling / function calling nativo, con capacidad de abstenerse cuando ninguna herramienta ofrecida es aplicable (100% en el conjunto de 100 preguntas sin herramienta válida).
- Soporte de agentes y razonamiento multi-paso con invocación de herramientas.
- Grounding de respuestas sobre la plataforma THOX mediante el Knowledge Pack v0.1 (8/8 en la evaluación de grounding).
- Aislamiento entre grupos de trabajo (dominios de seguridad) con permiso explícito para operaciones cruzadas.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso
- Atención al cliente empresarial en inglés: el modelo gestiona conversaciones multi-turno con hasta 8.192 tokens de contexto y puede invocar herramientas (consultas a CRM, tickets) mediante function calling nativo, con una tasa de llamada nativa del 100% medida en el conjunto de evaluación.
- Automatización de flujos internos por workgroups: el perfil de sistema aísla dominios de seguridad y exige permiso explícito para trabajo cruzado entre grupos o sedes, adecuado para departamentos con datos compartimentados.
- Asistentes de conocimiento interno sobre THOX: el Knowledge Pack v0.1 permite respuestas ancladas a la documentación de la plataforma, con grounding medido en 8/8 en la evaluación propia.
- Resolución de problemas matemáticos y cuantitativos: con 96% en GSM8K y 66% en MATH L1–4, es adecuado para tareas de cálculo estructurado en inglés dentro de pipelines de análisis.
- Generación de código y automatización con herramientas: el soporte de tool calling y el thinking mode permiten integrarlo en agentes que consulten APIs o ejecuten funciones, aunque la tasa de coincidencia exacta en llamadas es del 66%.
- Despliegue on-premise con Ollama: el archivo Q4_K_M de 20,20 GB se ejecuta en PC o GPU mediante `ollama run`, encajando en entornos empresariales que prefieren inferencia local sin dependencia de la nube.
- Evaluación comparativa de modelos base: al compartir pesos con Qwen3-32B, sirve como referencia reproducible para medir el efecto de la configuración y el Knowledge Pack frente al base.

## Benchmarks y rendimiento
Datos de la evaluación estándar THOX (una ejecución el 2026-12-13, 50 ítems por conjunto, Ollama 0.40.22, thinking activado, semilla por ítem, GPU NVIDIA L40S en AWS). Los conjuntos pequeños implican ±4 puntos a 150 ítems y ±7 a 50 ítems; los valores cercanos deben tratarse como empates.

| Test | Base (Qwen/Qwen3-32B) | ThoxMeshGroup-32B |
|---|---|---|
| GSM8K accuracy | 92,0% | 96,0% |
| MATH L1–4 accuracy | 64,0% | 66,0% |
| ARC-Challenge accuracy | 98,0% | 96,0% |
| Tool calls: native call made | 100,0% | 100,0% |
| Tool calls: exact match | 68,0% | 66,0% |
| No call when no tool fits | 100,0% | 100,0% |
| GSM8K median reply tokens | 1.186 | 1.182 |
| MATH median reply tokens | 2.258 | 2.022 |
| ARC median reply tokens | 464 | 512 |

Métricas adicionales medidas el 2026-11-01: 5,36 tok/s en generación de texto largo y footprint cargado de 22,61 GB a 8.192 tokens de contexto.

## Requisitos de hardware
- VRAM estimada: unos 20,20 GB para el archivo Q4_K_M; footprint cargado de 22,61 GB a 8.192 tokens de contexto.
- GPU recomendadas: NVIDIA L40S (usada en la evaluación); cualquier GPU con al menos 24 GB de VRAM para Q4_K_M.
- No cabe en los dispositivos THOX propios (ThoxMini y ThoxClip tienen 12 GB de RAM), según indica la propia model card.
- En GPU de consumo: cabe en tarjetas con 24 GB o más (por ejemplo, RTX 3090 o RTX 4090) en Q4_K_M; no cabe en tarjetas de 16 GB o menos con esta cuantización.
- Opciones de despliegue: Ollama (probado en la versión 0.40.22), llama.cpp (formato GGUF).
- Latencia y throughput: 5,36 tok/s en generación de texto largo medido el 2026-11-01; no se publican más datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxMeshGroup-32B | 32B denso | 8.192 (medido) | Apache-2.0 | Ollama / GGUF en HF | Pesos Qwen3-32B + configuración THOX |
| Qwen/Qwen3-32B | 32B denso | No disponible en la información | Apache-2.0 | Hugging Face | Modelo base; mismas métricas de referencia |
| Thox-ai/thoxmesh-32b | 32B denso | No disponible | Apache-2.0 | Ollama | Mismo archivo de pesos (SHA256 compartido), distinto nombre y prompt |

No se dispone de datos de otros modelos de 32B comparables en la información proporcionada.

## Limitaciones y advertencias
- No es un modelo entrenado por THOX: los pesos son los de Qwen3-32B; cualquier mejora observada en benchmarks debe atribuirse con cautela a la configuración y al Knowledge Pack, no a un ajuste de pesos.
- Los benchmarks provienen de una sola ejecución con 50 ítems por conjunto y márgenes de error de ±7 puntos; las diferencias frente al base (por ejemplo, 96% frente a 92% en GSM8K) pueden no ser estadísticamente significativas.
- Soporte de idiomas limitado al inglés según la model card.
- Riesgo de alucinación inherente a un modelo de 32B; el grounding solo está medido en 8/8 sobre preguntas del Knowledge Pack, no en dominios abiertos.
- El archivo Q4_K_M (20,20 GB) no cabe en los dispositivos THOX de 12 GB; requiere PC o GPU.
- Licencia Apache-2.0 heredada: es necesario conservar el aviso Apache en redistribuciones; los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) tienen su propia consideración.
- El repositorio de Hugging Face solo contiene empaquetado y documentación; el modelo ejecutable debe obtenerse desde Ollama.
- La cuantización Q4_K_M puede degradar la precisión frente a los pesos en precisión completa del base.
- El contexto medido es de 8.192 tokens; no se especifica en la información la ventana máxima soportada por el base.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/ThoxMeshGroup-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Ollama (modelo relacionado): https://ollama.com/Thox-ai/thoxmesh-32b
- Ejecución en Ollama: `ollama run Thox-ai/thoxmeshgroup-32b`
