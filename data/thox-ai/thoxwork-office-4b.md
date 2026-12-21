# Thox-ai/ThoxWork-Office-4B

## Resumen

ThoxWork-Office-4B es una distribución de Qwen3-4B empaquetada por Thox-ai para su uso como asistente de oficina y gestión de conocimiento corporativo en dispositivos locales. No se trata de un modelo entrenado por Thox: los pesos son los de Qwen/Qwen3-4B (4.000 millones de parámetros, licencia Apache 2.0) y la aportación del autor se limita al empaquetado (Modelfile de Ollama, manifiesto, perfil de sistema y un Knowledge Pack versionado). El propio autor lo etiqueta como "configuration-derived" y advierte explícitamente de que no ha entrenado los pesos.

La relevancia del modelo radica en su enfoque local-first y on-device: se distribuye como archivo GGUF cuantizado en Q4_K_M de 2,50 GB, pensado para ejecutarse en hardware modesto, concretamente los dispositivos ThoxMini y ThoxClip (SoC Allwinner A733 con 12 GB de RAM), con una ventana de contexto de 32.768 tokens y un pico de memoria medido de 7.427 MB. Incluye una evaluación propia ("THOX standard evaluation") sobre razonamiento matemático, ARC-Challenge y llamadas a funciones, con resultados publicados pero limitados a un único conjunto de 150 ítems por prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B; detalles de capas y atención no disponibles en la model card) |
| Parametros totales | 4B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuración de despliegue en dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 2,50 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada del modelo base; conservar el aviso Apache) |
| Formato de pesos | GGUF / Ollama Modelfile |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer denso de 4.000 millones de parámetros desarrollado por el equipo Qwen (Alibaba). La model card de ThoxWork-Office-4B no detalla la configuración interna del modelo base (número de capas, cabezas de atención, dimensión oculta) ni los datos de entrenamiento originales de Qwen3-4B; esos datos no están disponibles en la información proporcionada.

Lo relevante desde el punto de vista de entrenamiento es que Thox-ai no ha realizado ningún ajuste sobre los pesos. El repositorio contiene únicamente el empaquetado: un Modelfile de Ollama, un manifiesto, un perfil de sistema extraído del "THOX Work MeshGroup Model Kit" y un Knowledge Pack versionado. El autor indica que el archivo servido es idéntico (mismo SHA256 `3e4cb14174460404e7a233e531675303b2fbf7749c02f91864fe311ab6344e4f`) al de otra publicación suya, Thox-ai/thoxagent-core-4b, y que las mediciones corresponden a esos pesos compartidos evaluados una sola vez. No se menciona RLHF, DPO ni ninguna técnica de alineación adicional aplicada por Thox.

## Capacidades

- Generación de texto en inglés con soporte de modo de razonamiento (thinking activado en las evaluaciones, con etiquetas think).
- Razonamiento matemático: 88,0% en GSM8K y 75,3% en MATH niveles 1–4 según la evaluación del autor.
- Razonamiento de sentido común y conocimiento científico: 88,7% en ARC-Challenge.
- Llamadas a funciones (tool calling) en formato nativo: 41,8% de llamadas nativas realizadas y 29,5% de coincidencia exacta sobre 146 prompts retenidos.
- Abstención ante herramientas no aplicables: 100,0% de no-llamada en 100 preguntas donde ninguna herramienta ofrecida encajaba.
- Asistencia documental y de conocimiento corporativo mediante el Knowledge Pack empaquetado (grounding 8/8 según medición del autor del 2026-11-01).
- Ejecución local en dispositivos con 12 GB de RAM mediante Ollama y llama.cpp.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- No se declaran capacidades de visión, audio ni agentes multi-paso autónomos.

## Casos de uso

- Asistencia documental interna en oficina: el modelo se usa con el Knowledge Pack empaquetado para responder preguntas sobre documentación corporativa versionada, con grounding verificado en 8/8 según el autor. Es adecuado porque el empaquetado incluye el perfil de sistema y el conocimiento sin requerir conexión a servicios externos.
- Atención al usuario en entornos con requisitos de privacidad: al ejecutarse en local sobre dispositivos ThoxMini o ThoxClip con 32.768 tokens de contexto, permite conversaciones multi-turno sin enviar datos a la nube, algo crítico en dominios empresariales con grupos aislados.
- Automatización de tareas administrativas con llamadas a funciones: el modelo puede invocar herramientas nativas (41,8% de llamadas realizadas) para operaciones como consulta de calendario o recuperación de registros, aunque la tasa de coincidencia exacta (29,5%) exige validación en producción.
- Razonamiento matemático y cálculo en hojas de cálculo o informes: con 88,0% en GSM8K y 75,3% en MATH L1–4, es apto para resolver problemas aritméticos y algebraicos de complejidad media en herramientas ofimáticas, siempre que se acepten respuestas largas (mediana de 1.045–1.438 tokens).
- Filtrado y enrutado de peticiones: la tasa del 100,0% de no-llamada cuando ninguna herramienta encaja lo hace útil como clasificador previo que decide si una petición requiere invocar una función o responder directamente.
- Despliegue en kioscos o terminales de oficina sin GPU: con 2,50 GB de archivo y 15,32 tok/s medidos en CPU para texto largo, puede ejecutarse en equipos de bajo consumo para consultas puntuales.
- Evaluación comparativa de configuraciones: al compartir pesos con thoxagent-core-4b, sirve para medir el efecto de distintos perfiles de sistema y Knowledge Packs sobre un mismo modelo base.

## Benchmarks y rendimiento

Evaluación estándar de THOX realizada el 2026-12-03 sobre el modelo publicado en Ollama (ollama 0.40.17, thinking activado, semilla por ítem, 150 ítems por conjunto, prompt de sistema plano). La columna del modelo base no está medida.

| Prueba | Base Qwen3-4B | ThoxWork-Office-4B |
|---|---|---|
| Exactitud GSM8K | no medida | 88,0% |
| Exactitud MATH L1–4 | no medida | 75,3% |
| Exactitud ARC-Challenge | no medida | 88,7% |
| Tool calls: llamada nativa realizada | no medida | 41,8% |
| Tool calls: coincidencia exacta | no medida | 29,5% |
| No llamada cuando ninguna herramienta encaja | no medida | 100,0% |
| Mediana de tokens de respuesta en GSM8K | no medida | 1.045 |
| Mediana de tokens de respuesta en MATH | no medida | 1.438 |
| Mediana de tokens de respuesta en ARC | no medida | 970 |

El autor advierte de que los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50) y medidos en un único PC, por lo que diferencias cercanas deben tratarse como empates. Las cifras de grounding (8/8) y rendimiento (15,32 tok/s en CPU, 3,89 GB de huella) proceden de una medición anterior del 2026-11-01 y no se volvieron a medir para esta ficha.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo Q4_K_M ocupa 2,50 GB; el pico de memoria medido en dispositivo THOX es de 7.427 MB con contexto de 32.768 tokens.
- GPU recomendadas: no se especifican GPU dedicadas; el diseño apunta a CPU y aceleradores integrados (SoC Allwinner A733).
- Compatibilidad con GPU de consumo: no hay datos publicados sobre RTX 4090, RTX 3090 u otras; por tamaño (4B en Q4_K_M) cabría en cualquier GPU con 4–6 GB de VRAM, pero no está verificado en la model card.
- Dispositivos objetivo declarados: ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM), ambos con Ollama `Thox-ai/thoxwork-office-4b:latest`.
- Opciones de despliegue: Ollama (probado en 0.40.17) y llama.cpp; el formato es GGUF.
- Rendimiento: 15,32 tok/s en generación de texto largo medido en CPU (2026-11-01); no se publican cifras de latencia ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxWork-Office-4B | 4B | 32.768 | Apache 2.0 | Ollama, GGUF | Empaquetado de Qwen3-4B; GSM8K 88,0%, MATH L1–4 75,3%, ARC-C 88,7% |
| Qwen/Qwen3-4B | 4B | No disponible en la información | Apache 2.0 | Hugging Face | Modelo base; sin resultados medidos en la evaluación THOX |
| Thox-ai/thoxagent-core-4b | 4B | No disponible | Apache 2.0 | Ollama | Mismos pesos (SHA256 idéntico), distinto perfil de sistema |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer comparaciones de rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son exactamente los de Qwen3-4B; cualquier mejora atribuida proviene del perfil de sistema, el Knowledge Pack y los ajustes de despliegue, no de ajuste de pesos.
- Tasa de tool calling baja: solo el 29,5% de coincidencia exacta en 146 prompts; no es fiable para automatizaciones que dependan de argumentos precisos sin validación posterior.
- Respuestas largas: medianas de 970 a 1.438 tokens en tareas de razonamiento, lo que incrementa coste y latencia en producción.
- Evaluación limitada: 150 ítems por prueba, un único PC, una sola ejecución y sin columna base medida; los intervalos de confianza son amplios.
- Idioma: solo inglés declarado; no hay evidencia de rendimiento en castellano.
- Contexto: 32.768 tokens es la configuración de los dispositivos THOX; no se documenta la longitud máxima nativa del modelo base.
- Licencia: Apache 2.0 heredada; es obligatorio conservar el aviso Apache. Los elementos propios de THOX (perfil de sistema, Knowledge Pack, empaquetado) tienen su propia consideración.
- Riesgo de alucinación: no se han publicado métricas de fidelidad fuera del conjunto de grounding 8/8, insuficiente para garantizar respuestas fiables en dominios corporativos.
- Aislamiento de seguridad: el autor indica que los grupos corporativos son dominios aislados y que las peticiones entre sitios requieren concesiones de política explícitas y transporte autenticado; esto es una advertencia de despliegue, no una garantía del modelo.
- Repositorio de solo empaquetado: el repositorio de Hugging Face no contiene los pesos, solo el Modelfile, el manifiesto y la documentación; los pesos se descargan desde el modelo base fijado por Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxWork-Office-4B
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxwork-office-4b
- Modelo relacionado (mismos pesos): https://ollama.com/Thox-ai/thoxagent-core-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
