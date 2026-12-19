# Thox-ai/ThoxMesh-MoE-30B

## Resumen

ThoxMesh-MoE-30B es un empaquetado de configuración sobre los pesos del modelo Qwen3-30B-A3B de Alibaba Cloud, publicado por Thox-ai bajo licencia Apache-2.0. No se trata de un modelo entrenado por THOX: los pesos son byte a byte idénticos a los del lanzamiento upstream, y el trabajo del autor consiste en un perfil de sistema denominado MeshStack, un paquete de conocimiento versionado (Knowledge Pack v0.1) y el empaquetado en formato GGUF para su ejecución con Ollama y llama.cpp. El modelo base es un transformer de mezcla de expertos (MoE) con aproximadamente 30.000 millones de parámetros totales y unos 3.000 millones activos por token.

La relevancia de esta ficha radica en que ilustra una categoría creciente de publicaciones en Hugging Face: derivados de "configuración" que redistribuyen pesos ajenos con ajustes de prompt, plantillas y cuantizaciones. El autor es explícito al indicar que no hay entrenamiento ni inferencia distribuida, y que el modelo no está cualificado para el hardware propio de THOX (los dispositivos ThoxMini y ThoxClip disponen de 12 GB de RAM, insuficientes para el archivo Q4_K_M de 18,56 GB). El repositorio de Hugging Face ocupa 0,0 GB porque solo contiene la tarjeta y los activos; el archivo ejecutable se sirve desde Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), heredada de Qwen3-30B-A3B |
| Parametros totales | ~30B (modelo base Qwen3-30B-A3B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (archivo publicado, 18,56 GB) |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y Ollama); el repositorio de Hugging Face no contiene pesos |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-30B-A3B: un transformer con capas de mezcla de expertos en las que cada token activa aproximadamente 3.000 millones de parámetros de un total de unos 30.000 millones. Esta dispersión explica el rendimiento en CPU relativamente alto frente a un modelo denso de 32B. THOX no ha entrenado ni ajustado los pesos: el modelo card declara explícitamente "PACKAGING ONLY" y que los pesos son byte a byte idénticos al lanzamiento upstream de Alibaba Cloud.

El trabajo de THOX se limita a un perfil de sistema MeshStack (orientado a preguntas de enrutamiento y expansión entre nodos), un Knowledge Pack v0.1 y el empaquetado en GGUF. La evaluación publicada se realizó con la etiqueta *thinking* activada, semilla por ítem, 50 ítems por conjunto, sobre Ollama 0.40.22 y una instancia AWS con NVIDIA L40S. El autor advierte que los conjuntos pequeños implican márgenes de ±4 puntos a 150 ítems y ±7 a 50 ítems, por lo que las diferencias cercanas deben interpretarse como empates. No se detallan datos de entrenamiento, composición del dataset ni técnicas de RLHF o DPO, ya que corresponden al modelo base y no se documentan aquí.

## Capacidades

- Generación de texto y razonamiento de tipo cadena de pensamiento (modo *thinking* activado en las evaluaciones).
- Resolución de problemas matemáticos (GSM8K, MATH niveles 1-4) y preguntas de conocimiento científico (ARC-Challenge).
- Llamada a funciones (*tool calling*) nativa, con una tasa del 58 % de llamada nativa y 44 % de coincidencia exacta en el conjunto de evaluación.
- Capacidad de abstenerse de llamar a una herramienta cuando ninguna encaja (100 % en el conjunto de evaluación).
- Enrutamiento de solicitudes completas entre nodos según la especificación MeshStack (conceptual; el build no realiza inferencia distribuida).
- Respuestas de longitud reducida en comparación con el base (791 frente a 855 tokens medianos en GSM8K).
- Soporte multilingüe: únicamente inglés según la etiqueta del modelo.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con llamada a funciones para consultar sistemas internos; la tasa de abstención del 100 % cuando ninguna herramienta aplica reduce las llamadas erróneas en producción.
- Asistencia matemática y educativa: con un 92 % en GSM8K y un 66 % en MATH niveles 1-4, es adecuado para tutores que resuelven problemas escolares paso a paso y explican el razonamiento.
- Enrutamiento de solicitudes en arquitecturas multi-nodo: el perfil MeshStack está diseñado para responder preguntas sobre expansión y enrutamiento de peticiones completas entre nodos, útil en documentación interna de infraestructuras distribuidas.
- Automatización de agentes con herramientas: la combinación de tool calling nativo y abstención controlada permite integrar el modelo en pipelines de agentes que deben decidir cuándo invocar una API y cuándo responder directamente.
- Generación de respuestas concisas en entornos con presupuesto de tokens: la reducción de longitud mediana (468 frente a 525 tokens en ARC) lo hace adecuado para sistemas donde el coste por token de salida es crítico.
- Despliegue en estaciones de trabajo con GPU: al ejecutarse mediante Ollama con un archivo Q4_K_M de 18,56 GB, puede desplegarse en un PC con GPU de gama alta para tareas de razonamiento y clasificación sin depender de la nube.
- Evaluación comparativa de derivados de configuración: sirve como caso de estudio para investigadores que analizan cómo los ajustes de prompt y empaquetado afectan al rendimiento sin modificar los pesos.

## Benchmarks y rendimiento

Evaluación estándar de THOX (2026-12-13, Ollama 0.40.22, modo *thinking*, 50 ítems por conjunto, NVIDIA L40S):

| Prueba | Base (Qwen3-30B-A3B) | ThoxMesh-MoE-30B |
|---|---|---|
| GSM8K (exactitud) | 96,0 % | 92,0 % |
| MATH L1-4 (exactitud) | 68,0 % | 66,0 % |
| ARC-Challenge (exactitud) | 94,0 % | 92,0 % |
| Tool calls: llamada nativa | 56,0 % | 58,0 % |
| Tool calls: coincidencia exacta | 40,0 % | 44,0 % |
| Sin llamada cuando no aplica herramienta | 100,0 % | 100,0 % |
| GSM8K: tokens medianos de respuesta | 855 | 791 |
| MATH: tokens medianos de respuesta | 1.396 | 1.346 |
| ARC: tokens medianos de respuesta | 525 | 468 |

Rendimiento adicional declarado por el autor (medido el 2026-11-01, no re-medido para esta página): 53,75 tok/s en generación de texto largo, huella cargada de 14,99 GB, *factory smoke* 3/3 y *Knowledge Pack grounding* 8/8. El autor advierte que las diferencias cercanas deben tratarse como empates dados los tamaños de muestra.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa 18,56 GB en disco y la huella cargada declarada es de 14,99 GB; se recomienda al menos 20-24 GB de VRAM o RAM para ejecución holgada.
- GPU recomendadas: NVIDIA L40S (utilizada en la evaluación), A100, H100 o RTX 4090 (24 GB) para el archivo Q4_K_M.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB); no cabe en GPU de 16 GB ni en los dispositivos THOX (ThoxMini y ThoxClip con 12 GB de RAM).
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxmesh-moe-30b`), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput: 53,75 tok/s en generación de texto largo según medición del autor en un host compartido (2026-11-01).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMesh-MoE-30B | ~30B totales / ~3B activos | no disponible | 92,0 % | Apache-2.0 | Ollama, GGUF |
| Qwen/Qwen3-30B-A3B (base) | ~30B totales / ~3B activos | no disponible | 96,0 % | Apache-2.0 | Hugging Face, Ollama |
| Thox-ai/thoxmesh-agent-30b | ~30B totales / ~3B activos | no disponible | no disponible | Apache-2.0 | Ollama (mismo archivo SHA256) |

El modelo comparte pesos con `thoxmesh-agent-30b` (mismo SHA256 `58574f2e94b99fb9…`); la diferencia entre ambas páginas es el nombre, el prompt de sistema y los ajustes. Frente al base Qwen3-30B-A3B, el derivado pierde entre 2 y 4 puntos en las pruebas de razonamiento y gana entre 2 y 4 puntos en llamada a herramientas, con respuestas más cortas.

## Limitaciones y advertencias

- No es un modelo entrenado por THOX: los pesos son idénticos a Qwen3-30B-A3B; cualquier mejora o degradación proviene del prompt de sistema, la plantilla y los ajustes de ejecución.
- El modelo card declara explícitamente que no realiza inferencia distribuida y que no está cualificado para el hardware de THOX.
- Tamaños de muestra pequeños (50 ítems por conjunto) con márgenes de ±7 puntos; las diferencias cercanas no son estadísticamente significativas.
- Solo inglés según la etiqueta del modelo; no se documenta soporte multilingüe.
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente en esta ficha.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de un empaquetado de pesos ajenos conviene verificar las condiciones del modelo base Qwen3-30B-A3B.
- El repositorio de Hugging Face no contiene pesos (0,0 GB); la ejecución depende de Ollama, lo que introduce una dependencia externa para la reproducibilidad.
- El rendimiento de 53,75 tok/s se midió en un host compartido y puede no ser representativo de otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-MoE-30B
- Ollama (mismo archivo): https://ollama.com/Thox-ai/thoxmesh-agent-30b
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
