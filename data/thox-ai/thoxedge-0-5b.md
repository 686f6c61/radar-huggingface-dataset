# Thox-ai/ThoxEdge-0.5B

## Resumen

ThoxEdge-0.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-0.5B-Instruct desarrollado por Thox-ai, orientado a despliegue en dispositivos de borde (edge) y ejecución local. Se trata de un LoRA de rango 32 entrenado sobre un corpus propio de 982 ejemplos de chat, uso de herramientas y factualidad, cuyos pesos se han fusionado (merged) en los pesos base. El modelo hereda la arquitectura transformer decoder-only de Qwen2.5, con aproximadamente 494 millones de parámetros y una ventana de contexto que no se detalla en la información disponible.

El modelo se distribuye tanto en safetensors (988 MB) como en GGUF cuantizado Q4_K_M (398 MB), y está publicado en Ollama bajo el identificador `Thox-ai/thoxedge-0.5b`. Su propuesta de valor es ofrecer un asistente conversacional con soporte de tool calling en un tamaño que cabe holgadamente en hardware de consumo, con licencia Apache-2.0 y un enfoque "local-first".

La relevancia actual radica en su tamaño reducido: menos de 500 millones de parámetros permiten inferencia en CPU y en GPUs de gama baja, lo que lo hace adecuado para asistentes embebidos, aplicaciones de escritorio y escenarios donde la privacidad o la latencia impiden recurrir a la nube. No obstante, sus métricas de razonamiento son modestas (GSM8K 22,0 %, MATH L1-4 28,0 %, ARC-Challenge 37,3 %), coherentes con su escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M / q4 (GGUF); safetensors en precision de entrenamiento |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de la familia Qwen2, y aplica sobre él un ajuste fino mediante LoRA de rango 32. El corpus de entrenamiento es propio de THOX y consta de 982 ejemplos que cubren conversación, uso de herramientas (tool-use) y factualidad. Los adaptadores LoRA se fusionaron posteriormente en los pesos base, de modo que el repositorio contiene los pesos completos y no requiere cargar adaptadores por separado.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO adicionales. La model card indica que el modelo se publica con la condición de "grounding required": las superficies desplegadas deben suministrar los hechos a través de la capa de servicio, ya que los pesos por sí solos no son una fuente fiable de datos factuales sobre THOX. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento aritmético y matemático básico, con resultados limitados (GSM8K 22,0 %).
- Soporte de tool calling / function calling nativo: emite llamadas en el 93,2 % de los prompts con herramienta disponible, aunque el acierto exacto de la llamada es del 14,4 %.
- Capacidad de abstención: en el 86,0 % de los casos en que ninguna herramienta ofrecida es aplicable, no realiza llamada.
- Respuestas breves: mediana de 86 tokens en GSM8K, 234 en MATH y 8 en ARC-Challenge.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistentes embebidos en dispositivos: al ocupar 398 MB en Q4_K_M, puede ejecutarse en CPUs modestas y en dispositivos con poca memoria, ofreciendo conversación local sin conexión a la nube.
- Automatización de tareas con herramientas en escritorio: su soporte de function calling permite invocar APIs locales (sistema de archivos, calendario, comandos) desde una aplicación de escritorio, aceptando la tasa de acierto exacto del 14,4 % como indicador de que requiere validación posterior.
- Enrutamiento y clasificación de intenciones: con respuestas de mediana de 8 tokens en tareas de opción múltiple, es adecuado para clasificar consultas o decidir si se necesita una herramienta antes de derivar a un modelo mayor.
- Prototipado rápido de agentes: sirve para validar pipelines de agentes multi-paso y bucles de tool calling en local antes de escalar a modelos de mayor tamaño.
- Filtrado y preprocesado de texto: generación de resúmenes cortos, reescrituras y normalización de entradas en pipelines de datos, aprovechando su baja latencia en CPU.
- Aplicaciones con requisitos de privacidad: al ejecutarse íntegramente en local, permite procesar texto sensible sin enviarlo a servicios externos, bajo licencia Apache-2.0.
- Educación y demostraciones: útil para enseñar conceptos de fine-tuning, cuantización GGUF y despliegue con Ollama en entornos con hardware limitado.

## Benchmarks y rendimiento

Evaluación estándar THOX ejecutada el 2026-12-13 sobre el modelo publicado en Ollama (ollama 0.40.22, 150 ítems por conjunto, sin modo de razonamiento, semilla por ítem). La columna base figura como "not measured" (no evaluada).

| Test | Base | ThoxEdge-0.5B |
|---|---|---|
| GSM8K accuracy | no medido | 22,0 % |
| MATH L1-4 accuracy | no medido | 28,0 % |
| ARC-Challenge accuracy | no medido | 37,3 % |
| Tool calls: llamada nativa realizada | no medido | 93,2 % |
| Tool calls: coincidencia exacta | no medido | 14,4 % |
| Sin llamada cuando ninguna herramienta aplica | no medido | 86,0 % |
| GSM8K mediana de tokens de respuesta | no medido | 86 |
| MATH mediana de tokens de respuesta | no medido | 234 |
| ARC mediana de tokens de respuesta | no medido | 8 |

Además, la model card reporta GATE49 47/49 en el conjunto de desarrollo de la puerta de factualidad de THOX (media 4,837/5, con 1 fallo grave). El autor advierte que los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50) y medidos en un solo PC, por lo que diferencias cercanas deben tratarse como empates.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en Q4_K_M (398 MB de pesos más overhead de contexto); aproximadamente 1-2 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU sin GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.), así como en iGPU y en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxedge-0.5b`), llama.cpp con el GGUF Q4_K_M, y servidores compatibles con safetensors (transformers, vLLM, TGI) para el formato completo.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño, se espera inferencia en tiempo interactivo incluso en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxEdge-0.5B | ~0,5B | no disponible | Apache-2.0 | HF, Ollama | Fine-tune de Qwen2.5-0.5B con tool calling y benchmarks propios |
| Qwen2.5-0.5B-Instruct | ~0,5B | 32.768 tokens (según documentación pública de Qwen) | Apache-2.0 | HF, Ollama | Modelo base; sin benchmarks comparables en la información disponible |
| SmolLM2-360M-Instruct | ~0,36B | 8.192 tokens (según documentación pública) | Apache-2.0 | HF | Alternativa de escala similar para edge; sin comparación medida aquí |
| Llama 3.2 1B Instruct | ~1,2B | 128.000 tokens (según documentación pública) | Llama 3.2 Community License | HF, Ollama | Mayor tamaño y contexto; licencia con restricciones |

No se dispone de comparaciones medidas entre ThoxEdge-0.5B y estos modelos en la información proporcionada; los datos de contexto y licencia de las alternativas provienen de su documentación pública y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Rendimiento bajo en razonamiento: GSM8K 22,0 % y MATH L1-4 28,0 % limitan su uso en tareas matemáticas o de razonamiento complejo.
- Tool calling poco fiable en precisión: aunque emite llamadas en el 93,2 % de los casos, solo el 14,4 % coincide exactamente con la llamada esperada; requiere validación y reintentos en producción.
- "Grounding required": los pesos no son una fuente fiable de hechos; cualquier dato factual debe suministrarse desde la capa de servicio.
- Riesgo de alucinación inherente a un modelo de 0,5B, especialmente en preguntas factuales abiertas.
- Idiomas: solo inglés según los metadatos; no se garantiza un rendimiento adecuado en castellano.
- Contexto: la longitud de contexto no está documentada en la ficha, lo que dificulta planificar conversaciones largas.
- Entrenamiento con solo 982 ejemplos: corpus muy pequeño, con riesgo de sobreajuste al estilo y dominio de THOX.
- Benchmarks con conjuntos pequeños y una sola ejecución: márgenes de error de ±4 a ±7 puntos; no deben interpretarse como diferencias significativas.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad sobre el despliegue recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxEdge-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Ejecución en Ollama: `ollama run Thox-ai/thoxedge-0.5b`
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- No se han encontrado papers, blogs o demos adicionales en la información disponible.
