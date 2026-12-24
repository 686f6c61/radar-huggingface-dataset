# Thox-ai/ThoxMesh-Open-14B

## Resumen

ThoxMesh-Open-14B es un paquete de despliegue publicado por Thox-ai (THOX), no un modelo entrenado desde cero. Se compone de los pesos originales de Qwen/Qwen3-14B (Alibaba Cloud, Apache-2.0) junto con un perfil de sistema propio («MeshStack expansion profile») y un paquete de conocimiento versionado («THOX Knowledge Pack v0.1», ocho temas anclados). El autor indica de forma explícita que no ha entrenado los pesos y que estos son byte a byte idénticos a los de la publicación original.

El problema que aborda es de empaquetado y evaluación más que de modelado: distribuir un build listo para Ollama, con ajustes de plantilla y prompt de sistema orientados a enrutamiento de peticiones (routing) y a responder preguntas sobre MeshStack sin inventar estado operativo. El repositorio de Hugging Face contiene la tarjeta y el empaquetado; el archivo ejecutable se descarga mediante Ollama con la etiqueta `Thox-ai/thoxmesh-open-14b`.

El interés práctico en diciembre de 2026 reside en las métricas publicadas por THOX el 12 de diciembre de 2026 con el archivo Q4_K_M (9,28 GB): 90,0 % en GSM8K, 74,7 % en MATH niveles 1–4, 94,0 % en ARC-Challenge, 100 % de emisión de llamada nativa a herramienta y 61,0 % de coincidencia exacta en llamadas a función sobre 146 prompts retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen3 (arquitectura base de Qwen/Qwen3-14B; sin detalles adicionales en la informacion disponible) |
| Parametros totales | 14B |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | Contexto de pruebas publicado: 8.192 tokens (huella de 10,49 GB con 8.192 de contexto); ventana nativa del base no detallada en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (9,28 GB / 9.276.184.896 B) |
| Idiomas soportados | Ingles (campo `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (distribuido via Ollama `Thox-ai/thoxmesh-open-14b`; el repo HF contiene empaquetado y tarjeta, no los pesos) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen/Qwen3-14B, un transformer decoder-only de 14.000 millones de parámetros. La tarjeta no aporta detalles de capas, dimensión de modelo, mecanismo de atención ni ventana de contexto nativa, y tampoco incluye datos sobre el entrenamiento original de Qwen3-14B (número de tokens, composición del corpus, uso de RLHF o DPO). Todo eso queda fuera de la información proporcionada.

THOX no realizó entrenamiento ni ajuste de los pesos: el trabajo declarado consiste en un perfil de sistema (prompt de sistema y ajustes de ejecución), un «Knowledge Pack v0.1» con ocho temas anclados, la cuantización GGUF Q4_K_M y la documentación. El archivo SHA256 es `a8cc1361f3145dc01f6d77c6c82c9116b9ffe3c97b34716fe20418455876c40e` y es compartido con la página `Thox-ai/thoxhuman-reason-14b`, que sirve exactamente el mismo archivo bajo otro nombre, prompt de sistema y ajustes. La evaluación publicada se ejecutó con un prompt de sistema plano (sustituyendo la persona propia de la página) y con el modo de razonamiento activado.

## Capacidades

- Generación de texto en inglés con razonamiento explícito (modo de pensamiento activado durante las evaluaciones; la tarjeta menciona etiquetas think).
- Razonamiento aritmético y matemático de nivel escolar y competitivo: los resultados publicados cubren GSM8K y MATH niveles 1–4.
- Razonamiento de sentido común y científico elemental: evaluado con ARC-Challenge.
- Llamada a funciones y herramientas: el 100 % de los 146 prompts retenidos emitieron llamada nativa y el 100 % de los 100 prompts sin herramienta aplicable no emitieron llamada (comportamiento de abstención correcto).
- Recomendación de enrutamiento de peticiones completas («whole-request routing only») según el perfil de sistema configurado.
- Respuestas ancladas a un paquete de conocimiento de ocho temas (grounding 8/8 declarado por el autor), orientado a preguntas de MeshStack y expansión.
- Abstención declarada ante la verificación de estado operativo en vivo que el modelo no puede observar.
- Multilingüe: no disponible; la tarjeta declara solo inglés.

## Casos de uso

- Asistente local en estación de trabajo con Ollama: `ollama run Thox-ai/thoxmesh-open-14b` sobre un PC con GPU, usando el archivo Q4_K_M de 9,28 GB para tareas de razonamiento y matemáticas sin salida a red.
- Integración como router de peticiones: el modelo recomienda enrutar la solicitud completa a un destino, lo que encaja en capas de tráfico previas a un orquestador donde se necesita una decisión binaria y explicable, no una cadena de agentes.
- Evaluación de fiabilidad en llamadas a funciones: el dato de 100 % de abstención cuando ninguna herramienta encaja es útil para desplegar el modelo en pipelines donde una llamada espuria cuesta dinero o provoca efectos laterales.
- Soporte interno sobre un corpus cerrado: el Knowledge Pack v0.1 de ocho temas anclados sirve para respuestas de documentación de producto (MeshStack) con grounding declarado, evitando el coste de montar un sistema RAG completo para un conjunto pequeño de temas.
- Banca de pruebas de razonamiento en local: con 90,0 % en GSM8K y 74,7 % en MATH L1–4 reproducibles con semilla por ítem en ollama 0.40.20, el build sirve como referencia fija en pruebas de regresión de prompts y plantillas.
- Prototipado de asistentes de análisis numérico: tareas de resolución de problemas con respuesta mediana de 1.076 tokens (GSM8K) y 2.010 tokens (MATH) permiten estimar coste y latencia antes de pasar a modelos mayores.
- Clasificación de peticiones con motivo de descarte documentado: el perfil declara que el modelo rechaza verificar estado en vivo inaccesible, lo que aporta un comportamiento conservador implícito en flujos de solo lectura.

## Benchmarks y rendimiento

Evaluación estándar THOX del 12 de diciembre de 2026 sobre el modelo publicado en Ollama: 150 ítems por conjunto, ollama 0.40.20, razonamiento activado, semilla por ítem, prompt de sistema plano. El autor advierte de ±4 puntos a 150 ítems y ±7 a 50, y que no hay columna del base evaluado.

| Metrica | Q4_K_M ThoxMesh-Open-14B |
|---|---|
| GSM8K (exactitud) | 90,0 % |
| MATH niveles 1–4 (exactitud) | 74,7 % |
| ARC-Challenge (exactitud) | 94,0 % |
| Llamada a herramienta nativa emitida | 100,0 % (146 prompts) |
| Llamada a herramienta con coincidencia exacta | 61,0 % (146 prompts) |
| Sin llamada cuando ninguna herramienta aplica | 100,0 % (100 prompts) |
| Tokens medianos de respuesta en GSM8K | 1.076 |
| Tokens medianos de respuesta en MATH | 2.010 |
| Tokens medianos de respuesta en ARC | 402 |
| Velocidad de generación | 25,25 tok/s en texto largo (medido el 2026-11-01 en host compartido) |
| Huella en memoria | 10,49 GB con contexto de 8.192 tokens |
| Grounding del Knowledge Pack | 8/8 declarado por el autor |

No hay datos de MMLU, HumanEval ni comparativas oficiales con Qwen3-14B base en la información disponible.

## Requisitos de hardware

- VRAM/RAM necesaria: 9,28 GB de archivo Q4_K_M; huella de 10,49 GB con contexto de 8.192 tokens. Para GPU, al menos 12 GB de VRAM permiten cargar el archivo con holgura de contexto; con 10 GB queda muy justo.
- GPU recomendadas: NVIDIA Ampere/Ada o superiores de 16 GB o más (RTX 4080, RTX 4090, RTX 3090) para ejecución en GPU; A100 40/80 GB y H100 solo si se desea batching o mayor contexto, ya que el archivo es de 9,28 GB.
- GPU de consumo: sí, cabe en RTX 4090 (24 GB) y en RTX 3090 (24 GB) con contexto de 8.192; en RTX 4060 Ti de 16 GB también entra. En tarjetas de 8 GB no entra y requeriría descarga parcial a RAM y una cuantización inferior, no publicada.
- Equipos THOX: el autor indica expresamente que no está dimensionado para dispositivos THOX (ThoxMini y ThoxClip tienen 12 GB de RAM); se ejecuta en PC o GPU mediante Ollama.
- Despliegue: Ollama (probado en ollama 0.40.20) con `ollama run Thox-ai/thoxmesh-open-14b`; el formato GGUF lo hace compatible con llama.cpp. No hay datos publicados de vLLM, TGI ni Ollama en batching con concurrencia.
- Latencia y throughput: 25,25 tok/s en generación de texto largo (medido el 2026-11-01 en un host compartido no especificado); a esa velocidad, respuestas medianas de 2.010 tokens en MATH implican unos 80 segundos de generación por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMesh-Open-14B | 14B | 8.192 (pruebas) | GSM8K 90,0 %; MATH L1–4 74,7 %; ARC-C 94,0 %; exactitud en tool calls 61,0 % | Apache-2.0 | GGUF via Ollama |
| Qwen/Qwen3-14B (base) | 14B | No disponible | No evaluado en la tarjeta («not measured») | Apache-2.0 | Pesos originales |
| Thox-ai/thoxhuman-reason-14b | 14B | 8.192 (pruebas) | Mismo archivo (SHA256 identico); mismas metricas | Apache-2.0 | GGUF via Ollama |

No hay en la información disponible comparaciones con modelos de la misma categoría de otras familias (Llama, Mistral, Gemma de ~14B); la única alternativa real documentada es Qwen3-14B sin perfil de THOX, cuyo rendimiento no fue medido según el autor.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son idénticos a Qwen3-14B; cualquier mejora atribuida a THOX procede del prompt de sistema, los ajustes de ejecución y el Knowledge Pack, no de un ajuste de pesos.
- Duplicidad de artefacto: la página `Thox-ai/thoxhuman-reason-14b` sirve el mismo archivo SHA256 con otro nombre y ajustes; mezclar configuraciones entre páginas invalida las métricas publicadas.
- Sin línea base: el autor no midió Qwen3-14B base con el mismo protocolo, por lo que no se puede cuantificar cuánto aporta el perfil frente al modelo original.
- Muestras pequeñas: 150 ítems por conjunto con ±4 puntos de error y 146 prompts de función; con 61,0 % de coincidencia exacta en llamadas, el margen real es amplio.
- Multilingüe: solo inglés declarado; el castellano no está soportado oficialmente.
- Alucinación: es un LLM de 14B en cuantización de 4 bits; el perfil pide declinar la verificación de estado operativo en vivo, pero no hay evaluación de tasas de alucinación más allá del grounding 8/8 autodeclarado.
- Sin inferencia distribuida ni enrutamiento real: el modelo «recomienda» enrutamiento, no ejecuta distribución entre nodos.
- Hardware: el build Q4_K_M de 9,28 GB supera la RAM de los dispositivos THOX (12 GB) y exige PC o GPU; no hay cuantizaciones más pequeñas publicadas para equipos de 8 GB.
- Licencia Apache-2.0 permisiva para uso comercial, pero incluye marcas y perfil propietarios de THOX (MeshStack, Knowledge Pack v0.1) cuya reutilización fuera del paquete no está descrita.
- El repositorio de Hugging Face pesa 0,0 GB, es decir, no contiene pesos: requiere descargar el archivo desde Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-Open-14B
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxmesh-open-14b
- Build hermano con los mismos pesos: https://ollama.com/Thox-ai/thoxhuman-reason-14b
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
