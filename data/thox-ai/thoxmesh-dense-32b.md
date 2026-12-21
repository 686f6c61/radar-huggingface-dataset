# Thox-ai/ThoxMesh-Dense-32B

## Resumen

ThoxMesh-Dense-32B es una build de enrutamiento de la familia ThoxMesh de THOX.ai construida sobre los pesos del modelo denso Qwen/Qwen3-32B de Alibaba Cloud. No se trata de un modelo entrenado por THOX: los pesos son byte-idénticos a los de Qwen3-32B y el trabajo del autor se limita a un perfil de sistema, un paquete de conocimiento versionado (THOX Knowledge Pack v0.1), empaquetado en Modelfile de Ollama y documentación. La arquitectura es, por tanto, la de Qwen3-32B: un transformer denso de 32.000 millones de parámetros que activa todos ellos en cada token.

El modelo está pensado para responder preguntas sobre enrutamiento y expansión de MeshStack, recomendar enrutamiento de peticiones completas y declinar verificar estado operativo en vivo que no puede observar. Se distribuye como archivo GGUF cuantizado Q4_K_M de 20,20 GB, ejecutable con `ollama run Thox-ai/thoxmesh-dense-32b`, y comparte pesos con la variante Thox-ai/thoxmesh-32b publicada en Ollama.

Su relevancia actual es limitada pero ilustrativa: muestra un patrón creciente de "modelos empaquetados" que reutilizan pesos abiertos de terceros y añaden capas de configuración y conocimiento específico de dominio, sin entrenamiento adicional. Para desarrolladores resulta útil como ejemplo de cómo distribuir un asistente especializado sobre una base abierta con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-32B) |
| Parametros totales | 32B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (medido en la evaluación del autor); contexto nativo de Qwen3-32B no disponible en la ficha |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado, 20,20 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (heredada de Qwen3-32B) |
| Formato de pesos | GGUF / Ollama Modelfile |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-32B, un transformer denso de 32.000 millones de parámetros. Al ser un modelo denso, activa la totalidad de los parámetros en cada token, lo que implica un coste por token mayor que el de variantes MoE de huella similar (como la build sparse 30B-A3B de la misma familia). THOX no ha entrenado los pesos: el repositorio contiene únicamente el empaquetado (Modelfile, manifiesto y Knowledge Pack) y la model card; los pesos se descargan de la base fijada en Ollama.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si Qwen3-32B utilizó RLHF, DPO u otras técnicas de alineamiento, ya que la ficha no lo detalla. La única capa añadida por THOX es un perfil de sistema (MeshStack expansion system profile) y el THOX Knowledge Pack v0.1, que actúa como material de grounding para preguntas de dominio. El archivo publicado está cuantizado a Q4_K_M y su SHA256 es `3291abe70f16ee9682de7bfae08db5373ea9d6497e614aaad63340ad421d6312`.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de pensamiento activado durante la evaluación (etiquetas think).
- Resolución de problemas matemáticos de nivel escolar y de competición (GSM8K, MATH niveles 1-4).
- Razonamiento científico y de sentido común (ARC-Challenge).
- Soporte de tool calling / function calling nativo, con capacidad de no invocar ninguna herramienta cuando ninguna aplica (100% en el conjunto de evaluación).
- Capacidades de agente de un solo paso: recomienda enrutamiento de peticiones completas en el contexto de MeshStack.
- Grounding sobre el THOX Knowledge Pack v0.1 para preguntas de enrutamiento y expansión (8/8 en la evaluación del autor).
- Configuración explícita para declinar la verificación de estado operativo en vivo que no puede observar.
- Multilingüismo: limitado a inglés según la etiqueta de idioma de la ficha.

## Casos de uso

- Asistente de documentación de MeshStack: el modelo responde preguntas sobre enrutamiento y expansión apoyándose en el Knowledge Pack v0.1, con grounding medido de 8/8 en el conjunto de evaluación del autor.
- Enrutamiento de peticiones en pipelines internos: puede recomendar el enrutamiento de una petición completa entre servicios o modelos, integrándose en un orquestador que consuma su salida estructurada.
- Generación de código y automatización con herramientas: el soporte de function calling nativo (100% de invocación nativa, 66% de coincidencia exacta en el conjunto de 146 prompts) permite integrarlo en flujos que requieran llamar a APIs.
- Resolución de problemas matemáticos en entornos educativos o de análisis: 96% en GSM8K y 66% en MATH niveles 1-4 lo hacen adecuado para asistencia en ejercicios de nivel medio.
- Evaluación comparativa de builds empaquetados: sirve como referencia para medir el efecto de un perfil de sistema y un Knowledge Pack sobre los pesos base de Qwen3-32B, dado que el autor publica resultados pareados base vs. build.
- Despliegue local en estación de trabajo con GPU: el archivo Q4_K_M de 20,20 GB se ejecuta con Ollama en PC o GPU, útil para pruebas de concepto sin depender de APIs externas.
- Asistente con rechazo controlado: la configuración para declinar estado operativo en vivo lo hace apto para escenarios donde se prefiere una abstención explícita a una respuesta inventada.

## Benchmarks y rendimiento

Evaluación estándar THOX, ejecutada el 2026-12-13 sobre el modelo publicado en Ollama, 50 ítems por conjunto, ollama 0.40.22, thinking activado, semilla por ítem y prompt de sistema plano (sustituyendo la persona del modelo). Hardware: instancia AWS con NVIDIA L40S. Márgenes declarados: ±4 puntos a 150 ítems y ±7 a 50.

| Test | Base (Qwen/Qwen3-32B) | ThoxMesh-Dense-32B |
|---|---|---|
| GSM8K accuracy | 92,0% | 96,0% |
| MATH L1-4 accuracy | 64,0% | 66,0% |
| ARC-Challenge accuracy | 98,0% | 96,0% |
| Tool calls: native call made | 100,0% | 100,0% |
| Tool calls: exact match | 68,0% | 66,0% |
| No call when no tool fits | 100,0% | 100,0% |
| GSM8K median reply tokens | 1.186 | 1.182 |
| MATH median reply tokens | 2.258 | 2.022 |
| ARC median reply tokens | 464 | 512 |

El propio autor advierte que, con 50 ítems por conjunto, las diferencias cercanas deben tratarse como empates. En la medición del 2026-11-01 se registraron 5,39 tok/s en generación de texto largo y una huella cargada de 22,61 GB a 8.192 tokens de contexto.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 20,20 GB en disco; la huella cargada medida es de 22,61 GB a 8.192 tokens de contexto.
- GPU recomendadas: el autor midió sobre NVIDIA L40S; por tamaño, caben también A100 40GB/80GB, H100 y GPUs de consumo de 24 GB solo con margen muy ajustado o cuantizaciones menores (no publicadas).
- GPU de consumo: no cabe en GPUs de 16 GB ni en las 12 GB de los dispositivos THOX (ThoxMini y ThoxClip); en RTX 4090 de 24 GB encaja con poco margen y sin contexto extendido.
- Dispositivos THOX: el autor indica explícitamente que no está dimensionado para ellos; el archivo Q4_K_M supera la RAM de cualquier dispositivo THOX.
- Opciones de despliegue: Ollama (probado en 0.40.22), llama.cpp (formato GGUF) y cualquier runtime compatible con GGUF; no se mencionan vLLM ni TGI.
- Latencia y throughput: 5,39 tok/s en generación de texto largo (medido el 2026-11-01); no se publican más datos de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMesh-Dense-32B | 32B denso | 8.192 (medido) | 96,0% | Apache-2.0 | Ollama / GGUF |
| Qwen/Qwen3-32B (base) | 32B denso | No disponible en la ficha | 92,0% | Apache-2.0 | Hugging Face |
| Thox-ai/thoxmesh-32b | 32B denso (mismos pesos) | No disponible | Mismos resultados (pesos compartidos) | Apache-2.0 | Ollama |

Frente a Qwen3-32B, la build de THOX difiere únicamente en configuración y Knowledge Pack, con mejoras dentro del margen de error en GSM8K y MATH y un ligero descenso en ARC-Challenge y en coincidencia exacta de tool calls. Frente a la variante sparse 30B-A3B de la misma familia, el autor señala que la densa es más lenta por token a huella similar. No se dispone de comparativas con otros modelos de 32B en la información proporcionada.

## Limitaciones y advertencias

- Los pesos son idénticos a Qwen3-32B: no hay entrenamiento adicional de THOX, por lo que los sesgos y limitaciones del modelo base se heredan íntegramente.
- Riesgo de alucinación en preguntas de dominio fuera del Knowledge Pack v0.1; el grounding medido (8/8) corresponde a un conjunto muy pequeño.
- El modelo está configurado para declinar la verificación de estado operativo en vivo; no debe usarse como fuente de verdad sobre sistemas en producción.
- Idioma: solo inglés según la etiqueta de la ficha; el rendimiento en castellano no está evaluado.
- Contexto medido de 8.192 tokens; el contexto nativo de Qwen3-32B no se detalla en la ficha.
- Los benchmarks se basan en 50 ítems por conjunto, con márgenes de ±7 puntos; las diferencias pequeñas no son concluyentes.
- Licencia Apache-2.0 heredada: es obligatorio conservar el aviso de Apache; los elementos propios de THOX (perfil de sistema, knowledge pack, empaquetado) quedan bajo su propia titularidad.
- No está cualificado en hardware THOX y no realiza inferencia distribuida.
- El modelo no está dimensionado para dispositivos de 12 GB de RAM; requiere PC o GPU.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-Dense-32B
- Ollama (variante con pesos compartidos): https://ollama.com/Thox-ai/thoxmesh-32b
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
