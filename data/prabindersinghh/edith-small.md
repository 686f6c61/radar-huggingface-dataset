# prabindersinghh/EDITH-Small

## Resumen

EDITH-Small es un modelo de lenguaje de 0,6B parámetros especializado en function calling para asistentes de voz en dispositivo. Lo desarrolla el autor independiente prabindersinghh como componente de acción del proyecto de código abierto EDITH, un asistente que se ejecuta en AirPods. Dado un enunciado hablado y una lista de herramientas disponibles, el modelo genera una única llamada a función (crear un recordatorio, iniciar navegación, enviar un mensaje para confirmación) o responde en texto plano cuando ninguna herramienta encaja.

El modelo parte de Qwen3-0.6B y ha sido ajustado específicamente para la tarea de speech-to-action function calling, con especial énfasis en el benchmark Google Mobile Actions de llamadas a función en dispositivo. Su relevancia actual radica en que demuestra que un modelo de menos de 1.000 millones de parámetros puede alcanzar tasas de acierto competitivas en function calling estructurado, habilitando asistentes de voz locales sin dependencia de la nube. El checkpoint publicado está en precisión completa (fp32) y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parámetros totales | 596.049.920 (≈0,6B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint publicado en fp32; el autor menciona conversión a MLX para iPhone) |
| Idiomas soportados | inglés (hinglish en progreso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); conversión MLX para iPhone |

## Arquitectura y entrenamiento

EDITH-Small es un fine-tune de Qwen3-0.6B, un transformer decoder-only de 596 millones de parámetros. El autor no publica detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La tarea objetivo es la generación de llamadas a función en formato JSON delimitadas por etiquetas `tool_call`, usando la plantilla de chat de Qwen3 con `enable_thinking=False` y decodificación greedy, tal como se indica en la model card.

La innovación principal no está en la arquitectura sino en el ajuste especializado: el modelo produce una única llamada a función a partir de una transcripción de voz y un esquema de herramientas, y devuelve texto plano cuando ninguna herramienta es adecuada. El autor menciona que el checkpoint publicado es exactamente el que genera los resultados reportados y que los pesos están en fp32. No se detallan técnicas como decodificación especulativa, atención lineal ni mecanismos híbridos.

## Capacidades

- Generación de llamadas a función estructuradas en formato JSON con etiquetas `tool_call`.
- Function calling de un solo turno con esquemas de herramientas arbitrarios.
- Speech-to-action: acepta transcripciones de voz (evaluado con Whisper-small sobre audio de auriculares) y produce la acción correspondiente.
- Respuesta en texto plano cuando ninguna herramienta disponible encaja con la petición.
- Soporte de tool calling mediante la plantilla de chat de Qwen3.
- Capacidad multilingüe limitada al inglés (hinglish en desarrollo).
- Diseñado para ejecución en dispositivo (portátil con GPU o CPU; iPhone mediante conversión a MLX).
- No se mencionan capacidades de visión, audio nativo, razonamiento multi-paso ni modo thinking activado.

## Casos de uso

- Asistente de voz en auriculares: el modelo recibe la transcripción de una petición hablada y una lista de herramientas del sistema (calendario, mensajes, navegación) y devuelve la llamada a función correspondiente. Su tamaño de 0,6B permite ejecutarlo localmente en un iPhone vía MLX sin enviar audio a la nube.
- Creación de eventos y recordatorios por voz: integrado en una app de calendario, el modelo convierte "pon una reunión de equipo el miércoles a las 2" en una llamada `create_calendar_event` con título y fecha ISO 8601, usando la fecha actual inyectada en el mensaje de sistema.
- Envío de mensajes con confirmación: el modelo genera la llamada a función para preparar un mensaje y el asistente pide confirmación al usuario antes de enviarlo, aprovechando que el modelo puede devolver texto plano cuando falta información.
- Navegación manos libres: a partir de una petición hablada, el modelo selecciona la herramienta de navegación y extrae el destino como argumento, ejecutándose en el propio dispositivo durante la conducción.
- Automatización de acciones móviles en dispositivo: el modelo alcanza un 94,2% de exact match en Google Mobile Actions (961 ítems), lo que lo hace adecuado para pipelines de acciones del sistema operativo donde la latencia y la privacidad son críticas.
- Evaluación y prototipado de function calling en entornos con recursos limitados: con 596M parámetros y licencia Apache 2.0, sirve como base para experimentar con esquemas de herramientas propios en portátiles o CPUs sin GPU dedicada.
- Integración en pipelines de voz con Whisper: el modelo puntúa un 87,2% de función correcta sobre audio real de auriculares transcrito por Whisper-small, por lo que puede encadenarse con un ASR local para asistentes completamente offline.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | EDITH-Small | Comparativa |
|---|---|---|---|
| Google Mobile Actions (eval split, 961 ítems) | Exact match (scoring de Google) | 94,2% | EDITH-Tiny 91,8%; FunctionGemma 90,3% (arXiv 2609.25373) / 85% (cifra publicada); Qwen3-0.6B no disponible |
| Berkeley Function Calling Leaderboard, single-turn (13 categorías) | Media no ponderada, mismo harness | 71,5% | Qwen3-0.6B 66,7% |
| EarBench-Voice (SLURP test, audio de auriculares, Whisper-small) | Función correcta / comando completo | 87,2% / 66,3% | Qwen3-0.6B 13,8% / 7,2% |
| EarBench-Voice con transcripciones gold | Función correcta / comando completo | 94,3% / 86,0% | no disponible |

Notas del autor sobre la metodología: en BFCL se usa la media no ponderada de las 13 categorías single-turn (no el Overall oficial, que incluye multi-turn y pruebas agénticas); en un checkpoint anterior con la misma métrica, EDITH-Small obtuvo 70,1% frente a 67,6% de Qwen3-0.6B, 63,9% de Hammer2.1-0.5B y 63,0% de xLAM-2-1B. EDITH-Small lidera a Qwen3-0.6B en 10 de las 13 categorías y empata en una.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en fp32 ocupa aproximadamente 2,4 GB (tamaño del repo); en fp16/bf16 serían unos 1,2 GB y en cuantización de 4 bits alrededor de 0,4 GB (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 3-4 GB de VRAM para fp32 (por ejemplo, RTX 3060, RTX 4060); en fp16 cabe en GPUs de 2 GB o en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna; también en CPU para inferencia con Transformers.
- Opciones de despliegue: Transformers (soporte oficial), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub), conversión a MLX para iPhone; no se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. El autor afirma que es "lo bastante rápido para sentirse instantáneo" en iPhone, sin cifras concretas.
- El autor indica que el modelo corre en "portátil con GPU o CPU (Transformers)" y en iPhone mediante conversión a MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Mobile Actions | BFCL single-turn | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EDITH-Small | 0,6B | no disponible | 94,2% | 71,5% | Apache 2.0 | Hugging Face |
| EDITH-Tiny | 270M | no disponible | 91,8% | no disponible | no disponible | Hugging Face |
| FunctionGemma (Google) | 270M | no disponible | 90,3% / 85% | no disponible | no disponible | no disponible |
| Qwen3-0.6B | 0,6B | no disponible | no disponible | 66,7% | Apache 2.0 | Hugging Face |
| Hammer2.1-0.5B | 0,5B | no disponible | no disponible | 63,9% (checkpoint anterior) | no disponible | no disponible |
| xLAM-2-1B | 1B | no disponible | no disponible | 63,0% (checkpoint anterior) | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3-0.6B hereda los sesgos del modelo base.
- Riesgo de alucinación: el modelo puede generar llamadas a función con argumentos incorrectos o incompletos; el autor recomienda usar decodificación greedy y la plantilla de chat de Qwen3 con `enable_thinking=False` para reproducir el comportamiento de entrenamiento.
- Limitaciones de contexto o idioma: solo inglés (hinglish en progreso); la longitud de contexto no está documentada. El modelo está entrenado para un único turno y una única llamada a función, no para razonamiento multi-paso ni conversaciones agénticas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución; al ser un fine-tune de Qwen3-0.6B, aplican también las condiciones de la licencia del modelo base (Apache 2.0).
- Caveats para producción: los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index). El BFCL reportado no es el Overall oficial del leaderboard. El modelo está orientado a function calling de un solo turno; no debe usarse como chatbot generalista ni para tareas de razonamiento complejo. El checkpoint está en fp32 (2,4 GB), lo que puede requerir cuantización para despliegues en dispositivo. El número de descargas (43) y likes (1) indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prabindersinghh/EDITH-Small
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo hermano EDITH-Tiny: https://huggingface.co/prabindersinghh/EDITH-Tiny
- Repositorio de la app EDITH (open source): https://github.com/prabindersinghh/edith-airpods
- Dataset Google Mobile Actions: https://huggingface.co/datasets/google/mobile-actions
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Dataset SLURP (base de EarBench-Voice): https://huggingface.co/datasets/slurp
- Paper citado sobre FunctionGemma: arXiv 2609.25373 (referenciado en la model card)
