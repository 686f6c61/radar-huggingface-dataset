# Thox-ai/ThoxEdge-0.8B

## Resumen

ThoxEdge-0.8B es un modelo de generación de texto de 0,8 mil millones de parámetros desarrollado por Thox-ai, un ajuste fino (SFT mediante QLoRA, con pesos fusionados en bf16) sobre la base Qwen/Qwen3.5-0.8B de Alibaba. Está orientado a despliegue en dispositivo (on-device) y en el borde (edge), con conversión a GGUF y soporte de Ollama y llama.cpp como vías principales de ejecución. Se distribuye bajo licencia Apache-2.0 y está pensado para entornos local-first donde el modelo corre en el propio equipo del usuario.

El modelo parte de la familia Qwen3.5 y se entrena con el dataset propio Thox-ai/thox-factory-sft-v5 (corpus de 982 filas según la model card). La propuesta de valor es un modelo pequeño, ligero (529 MB en Q4_K_M) y con plantilla de conversación y de llamada a herramientas, que responde a partir de hechos canónicos de THOX y declina lo que no ha publicado. Su relevancia actual radica en la combinación de tamaño mínimo, licencia permisiva y compatibilidad directa con Ollama, lo que facilita su integración en aplicaciones locales sin infraestructura GPU dedicada.

La información publicada por el autor es heterogénea: los benchmarks estándar de THOX (GSM8K, MATH, ARC-Challenge y llamadas a herramientas) están medidos sobre un único run, mientras que otras afirmaciones de la model card no se han re-medido. El modelo declara únicamente inglés como idioma soportado y un tamaño de contexto que no se explicita en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag qwen3_5_text); ajuste SFT con QLoRA fusionado en bf16 |
| Parametros totales | 752.393.024 (metadatos del Hub); repo de 7,0 GB con pesos en varios formatos |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (529 MB), Q8_0 (812 MB); pesos completos en bf16 (safetensors, 1,50 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M y Q8_0), Modelfile de Ollama |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen3.5 (tag de arquitectura `qwen3_5_text`), con 752 millones de parámetros según los metadatos del Hub. Sobre la base Qwen/Qwen3.5-0.8B, THOX entrenó un adaptador LoRA con cuantización QLoRA usando su propio dataset de instrucciones (Thox-ai/thox-factory-sft-v5, corpus de 982 filas según la model card) y posteriormente fusionó el adaptador en los pesos base en bf16. El resultado se publica tanto en safetensors como en conversiones GGUF (Q4_K_M y Q8_0) junto con un Modelfile de Ollama.

El entrenamiento es de tipo SFT (supervised fine-tuning); la model card no menciona RLHF ni DPO. El modelo se distribuye en modo "thinking-off" según la descripción del autor, es decir, sin modo de razonamiento extendido activado por defecto. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de su identificador. La model card incluye notas del fundador y de la Chief Agentic Officer sobre política de publicación y ausencia de restricciones artificiales en el contenido generado, pero no aportan detalles técnicos adicionales sobre el proceso de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat y de llamada a herramientas.
- Razonamiento aritmético y matemático básico: GSM8K 17,3 % y MATH niveles 1–4 37,3 % en la evaluación estándar del autor.
- Razonamiento de sentido común y científico a nivel básico: ARC-Challenge 54,7 %.
- Llamada a funciones (tool calling / function calling) con formato nativo: 51,4 % de llamadas nativas realizadas y 13,7 % de coincidencia exacta sobre 146 prompts retenidos.
- Abstención ante herramientas no aplicables: 100 % de no-llamada cuando ninguna herramienta ofrecida encaja (100 preguntas de control).
- Respuestas breves: mediana de 70 tokens en GSM8K, 122 en MATH y 9 en ARC, lo que reduce el coste de generación en dispositivos limitados.
- Despliegue local-first: compatible con Ollama y llama.cpp; pesos GGUF listos para usar.
- No se declaran capacidades de visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistentes conversacionales locales en escritorio: el modelo cabe en 529 MB en Q4_K_M y se ejecuta vía `ollama run Thox-ai/thoxedge-0.8b`, lo que permite integrar un chatbot en una aplicación de escritorio sin conexión a la nube ni GPU dedicada.
- Automatización de respuestas sobre una base de conocimiento cerrada: su comportamiento de declinar lo no publicado (100 % de no-llamada cuando no hay herramienta aplicable) lo hace adecuado para asistentes que deben ceñirse a hechos canónicos de un producto o documentación interna.
- Enrutamiento de llamadas a herramientas en pipelines de agentes: con un 51,4 % de llamadas nativas correctas en formato, puede usarse como primer nivel de decisión (qué herramienta invocar) en arquitecturas multi-agente, dejando la ejecución a modelos mayores.
- Clasificación y respuesta breve en entornos de bajos recursos: sus medianas de 9–122 tokens de salida permiten procesar grandes volúmenes de consultas cortas en CPU o en dispositivos embebidos con latencia baja.
- Prototipado rápido de aplicaciones de IA generativa: al ser Apache-2.0 y estar disponible en GGUF, sirve para validar flujos de conversación y tool calling antes de migrar a modelos mayores de la misma familia.
- Filtrado y preprocesado en el borde: puede generar respuestas cortas y estructuradas (por ejemplo, extracción de intención o normalización de texto) en pasarelas locales antes de enviar la petición a un modelo remoto, reduciendo coste y latencia de red.

## Benchmarks y rendimiento

Resultados de la evaluación estándar de THOX publicados por el autor (un único run del 2026-12-13, 150 ítems por conjunto, Ollama 0.40.22, thinking on, seed por ítem, prompt de sistema plano). El autor indica que la columna base no está medida y que la incertidumbre es de ±4 puntos a 150 ítems y ±7 a 50 ítems.

| Test | Base Qwen3.5-0.8B | ThoxEdge-0.8B |
|---|---|---|
| GSM8K (accuracy) | no medido | 17,3 % |
| MATH niveles 1–4 (accuracy) | no medido | 37,3 % |
| ARC-Challenge (accuracy) | no medido | 54,7 % |
| Tool calls: llamada nativa realizada | no medido | 51,4 % |
| Tool calls: coincidencia exacta | no medido | 13,7 % |
| No llamada cuando no encaja herramienta | no medido | 100,0 % |
| GSM8K mediana de tokens de respuesta | no medido | 70 |
| MATH mediana de tokens de respuesta | no medido | 122 |
| ARC mediana de tokens de respuesta | no medido | 9 |

Además, la model card cita una puerta de desarrollo interna (GATE49) con 46/49 en el conjunto de desarrollo, sin detallar la composición de esa prueba. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6–1,0 GB en Q4_K_M y 1,0–1,5 GB en Q8_0, incluyendo overhead de contexto; los pesos completos en bf16 requieren unos 1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer: sí, en todas las GPU modernas con al menos 2 GB de VRAM; también en dispositivos integrados y en CPU.
- Opciones de despliegue: Ollama (probado en la versión 0.40.22 según el autor), llama.cpp, transformers con safetensors; no se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma explícita; la brevedad de las respuestas (9–122 tokens de mediana) sugiere latencias bajas en hardware consumer, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxEdge-0.8B | 752 M | no disponible | Apache-2.0 | Hugging Face, Ollama, GGUF | SFT sobre Qwen3.5-0.8B; GSM8K 17,3 %, tool calling nativo 51,4 % |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | Apache-2.0 (según base) | Hugging Face | Modelo base del que deriva; benchmarks no medidos en la información disponible |
| Alternativas de ~1 B en formato GGUF | no disponible | no disponible | variable | Hugging Face | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda limitada a la fila del modelo base, cuyos resultados no están medidos.

## Limitaciones y advertencias

- Rendimiento limitado por el tamaño: 17,3 % en GSM8K y 13,7 % de coincidencia exacta en tool calling indican que no es adecuado para tareas de razonamiento complejo o de invocación precisa de herramientas en producción sin supervisión.
- Riesgo de alucinación: aunque el modelo declina cuando no hay herramienta aplicable, no hay datos sobre su tasa de afirmaciones falsas en texto libre; el tamaño reducido aumenta este riesgo.
- Idioma: solo se declara inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide planificar conversaciones largas o documentos extensos.
- Evaluación limitada: los benchmarks provienen de un único run con conjuntos pequeños (±4 puntos de incertidumbre) y el modelo base no fue evaluado; las afirmaciones de la sección "About this model" no se re-midieron.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de la base Qwen3.5-0.8B y de los datos de entrenamiento propios de THOX antes de un despliegue en producción.
- Modo thinking-off: el modelo se distribuye sin razonamiento extendido por defecto; activar modos de razonamiento no está documentado en la información disponible.
- Madurez: el proyecto tiene pocas descargas (1040) y likes (2), y la model card mezcla notas corporativas con datos técnicos, lo que reduce la trazabilidad de algunas afirmaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxEdge-0.8B
- Adaptador LoRA de la Wave C: https://huggingface.co/Thox-ai/ThoxEdge-0.8B-WaveC
- Dataset de SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ejecución en Ollama: `ollama run Thox-ai/thoxedge-0.8b`
