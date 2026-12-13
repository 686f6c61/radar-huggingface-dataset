# sunear/AuroraCounsel

## Resumen

AuroraCounsel es un sistema de asistencia en salud mental en chino que combina un clasificador de sentimiento basado en bert-base-chinese con dos modelos Qwen2 de 7B parámetros organizados en una arquitectura multiagente de enrutamiento dinámico. Lo desarrolla el usuario sunear y se publica en Hugging Face como un repositorio de 29,8 GB que incluye pesos en safetensors, código de servicio (FastAPI en el puerto 6006) e interfaz Gradio. El sistema implementa la terapia racional emotiva conductual (REBT) como lógica de prompting y separa la generación en dos roles: un módulo consejero (AC-Reflect) que razona sobre emociones negativas y un módulo guía (AC-Guide) que produce la respuesta empática final.

El problema que aborda es el de dar respuestas de acompañamiento psicológico con mayor control estructural que un chatbot monolítico: un clasificador detecta primero el tono emocional y, solo si es negativo, se activa el razonamiento profundo del consejero antes de responder. Esto reduce latencia y coste computacional en turnos positivos, donde el modelo principal contesta directamente. La arquitectura es un transformer decoder-only estándar (Qwen2) sin innovaciones de atención, con enrutamiento a nivel de sistema y no dentro del modelo.

La relevancia actual es limitada y debe interpretarse con cautela: el repositorio no declara licencia, no tiene descargas ni likes, no incluye datos de benchmarks y su model card advierte que es una herramienta auxiliar que no sustituye a un profesional sanitario. Es un proyecto de investigación aplicada más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) en dos instancias de 7B + clasificador BERT (bert-base-chinese + MLP) |
| Parametros totales | Aproximadamente 14B en los dos modelos Qwen2 (2 x 7B) mas el clasificador BERT |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos publicados son bf16 |
| Idiomas soportados | No disponible en metadatos; el contenido y los ejemplos de la model card estan en chino |
| Licencia | No disponible |
| Formato de pesos | safetensors (router.bin para el clasificador de emociones) |

## Arquitectura y entrenamiento

El sistema se compone de tres módulos con enrutamiento dinámico. AC-Sense es un clasificador de sentimiento binario (negativo/positivo) construido sobre bert-base-chinese con una cabeza MLP, cuyos pesos se guardan en `router.bin`. AC-Reflect es un Qwen2 de 7B que actúa como consejero y genera un razonamiento estructurado sobre la situación emocional del usuario. AC-Guide es otro Qwen2 de 7B que produce la respuesta final siguiendo la lógica de la terapia racional emotiva conductual (REBT), con prompts de sistema predefinidos y sustituibles.

El flujo es: el clasificador etiqueta el turno; si la emoción es negativa se invoca al consejero y su salida se inyecta como contexto de razonamiento en el modelo guía, que emite la respuesta con etiquetas think para exponer el proceso. Si la emoción es positiva, el modelo guía responde directamente. El entrenamiento no está documentado: la model card menciona un dataset de cadenas de pensamiento que no se ha abierto y que solo aparece como ejemplo en el repositorio, y no se especifican número de tokens, composición del corpus ni si hubo RLHF o DPO. La innovación técnica es de orquestación (enrutamiento por emoción y modos de ejecución: pensamiento completo, pensamiento adaptativo y salida directa), no de arquitectura del modelo base.

## Capacidades

- Generación de texto conversacional en chino con estilo empático y estructura propia de la REBT.
- Clasificación de sentimiento binaria en tiempo real con puntuación de confianza (ejemplo de la model card: etiqueta "negativo" con confianza 0,9631).
- Razonamiento multi-paso explícito mediante etiquetas think, con el proceso de pensamiento devuelto en el campo `thinking` de la API.
- Tres modos de operación: pensamiento completo, pensamiento adaptativo (activa el consejero solo con emoción negativa) y salida directa.
- Gestión de sesiones multi-turno con historial consultable y borrable mediante API (`/session/{session_id}`).
- Servicio HTTP con FastAPI y documentación interactiva en `/docs`, además de streaming por SSE en `/chat/stream`.
- Interfaz Gradio con exportación de conversaciones a JSON.
- Detección de escenarios de crisis (autolesión, ideación suicida) con derivación a ayuda profesional presencial, según la model card.
- No se documentan capacidades de tool calling, visión, audio ni multilingüismo más allá del chino.

## Casos de uso

- Triaje emocional en primera línea: el endpoint `/sentiment` permite clasificar mensajes entrantes y decidir si requieren intervención reforzada, con una latencia baja al usar solo BERT.
- Acompañamiento conversacional con razonamiento explícito: en modo pensamiento adaptativo, el sistema solo activa el consejero de 7B ante emociones negativas, lo que ahorra cómputo en turnos neutros o positivos.
- Prototipado de investigación en psicología computacional: la separación entre módulo de análisis y módulo de respuesta facilita estudiar por separado el razonamiento y la formulación empática.
- Integración en aplicaciones de bienestar con API REST: el servicio FastAPI en el puerto 6006 con endpoints de sesión e historial se puede conectar a un frontend o a un bot de mensajería.
- Formación y simulación de entrevistas clínicas: el modo de pensamiento completo expone la cadena de razonamiento REBT, útil como material didáctico supervisado.
- Demostraciones interactivas con Gradio: la interfaz permite probar modos, temperatura y prompts de sistema sin escribir código, adecuada para validación con usuarios en fases tempranas.
- Detección de crisis con derivación: el sistema incorpora reglas para redirigir a recursos profesionales cuando detecta riesgo, lo que sirve como capa de seguridad en despliegues de acompañamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al menos 32 GB para los pesos en bf16 de los dos modelos de 7B, según indica la propia model card; el clasificador BERT añade una fracción mínima.
- GPU recomendadas: A100 de 40 u 80 GB, H100, o dos GPU de 24 GB con reparto mediante `device_map="auto"`.
- No cabe en una GPU de consumo de 24 GB en bf16; requeriría cuantización a 8 o 4 bits (no documentada por el autor) para intentarlo en una RTX 4090, y aun así el margen sería ajustado.
- Opciones de despliegue: el repositorio incluye FastAPI (`src/api.py`) y Gradio (`src/chat.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El enrutamiento por emoción reduce el coste en turnos positivos al evitar la segunda pasada del consejero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuroraCounsel | ~14B (2 x 7B) + BERT | No disponible | Multiagente REBT con clasificador de emociones | No disponible | Hugging Face, 0 descargas |
| Qwen2-7B-Instruct | 7B | 32K (según versión) | Chat generalista | Apache 2.0 (versión base) | Amplia, con benchmarks publicados |
| ChatGLM3-6B | 6B | 8K | Chat bilingüe chino-inglés | Model license propia | Amplia, con benchmarks publicados |
| Baichuan2-7B-Chat | 7B | 4K-8K | Chat en chino | Licencia propia con restricciones | Amplia |

La comparación directa no es posible en rendimiento porque AuroraCounsel no publica evaluaciones; frente a los modelos base, su valor diferencial es la orquestación y el prompting REBT, no la calidad intrínseca del modelo de lenguaje.

## Limitaciones y advertencias

- No declara licencia, lo que impide determinar si el uso comercial está permitido; debe tratarse como no apto para producción hasta aclararlo.
- No hay benchmarks ni evaluación clínica publicada; el rendimiento real en tareas de salud mental es desconocido.
- Riesgo de alucinación relevante en un dominio sensible: respuestas plausibles pero incorrectas en materia psicológica pueden causar daño.
- El sistema está orientado al chino; no se documenta soporte multilingüe ni calidad en castellano.
- La model card advierte explícitamente que no sustituye a un profesional sanitario y que los casos de crisis deben derivarse a atención presencial.
- El dataset de cadenas de pensamiento no está abierto, lo que impide auditar la composición de los datos de entrenamiento y sus posibles sesgos.
- El repositorio tiene cero descargas y cero likes, sin validación comunitaria; es un proyecto incipiente.
- Requiere al menos 32 GB de VRAM en bf16, lo que limita su despliegue a hardware de centro de datos o a configuraciones multi-GPU.
- La privacidad se declara como local (sin subida de datos), pero el servicio HTTP expuesto en 0.0.0.0 no documenta autenticación ni cifrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunear/AuroraCounsel
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
