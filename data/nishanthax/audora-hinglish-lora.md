# Nishanthax/audora-hinglish-lora

## Resumen

Audora Hinglish LoRA es un adaptador LoRA de rango 8 entrenado por Audora (India) sobre el modelo base Mistral-7B-Instruct-v0.2. Su objetivo es especializar un modelo de 7.000 millones de parámetros en tareas breves de trabajo en hinglish (mezcla de hindi y inglés escrita en alfabeto latino) y en devanagari: porcentajes, tablas, conversiones de unidades y tiempo, correos electrónicos y explicaciones rápidas. No es un modelo completo, sino un adaptador PEFT que requiere cargar el modelo base para poder ejecutarse.

El adaptador se entrenó con 1.666 ejemplos escritos específicamente para el proyecto, sin conversaciones de usuarios ni datos raspados de la web. Según las mediciones publicadas por el autor sobre un conjunto de retención de 50 ítems de tarea y 30 de tono, el adaptador eleva la tasa de acierto del 42 % (modelo base) al 78 %, multiplica por nueve la puntuación de tono (9/30 frente a 1/30) y reduce el tiempo mediano de respuesta de 12,5 s a 4,3 s.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos generalistas: la conversación utilitaria en hinglish con respuestas en el mismo registro lingüístico del usuario. Al ser un adaptador de rango bajo, el coste de almacenamiento y distribución es mínimo y puede combinarse con cuantización de 4 bits para ejecutarse en una GPU de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Mistral-7B-Instruct-v0.2; rank 8, alpha 16, modulos `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Parametros totales | Adaptador LoRA de rango 8 sobre un modelo base de 7.000 millones de parametros; numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Mistral-7B-Instruct-v0.2) |
| Tipos de cuantizacion | 4 bits NF4 con `BitsAndBytesConfig` (configuracion documentada en la model card); `float16` sin cuantizar si hay memoria suficiente |
| Idiomas soportados | Hindi (`hi`) y ingles (`en`), con salida en hinglish romanizado o en devanagari |
| Licencia | MIT para el adaptador y los datos del proyecto; el modelo base se distribuye bajo Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` junto con `adapter_config.json` (formato PEFT/safetensors) |

## Arquitectura y entrenamiento

El adaptador inyecta matrices de bajo rango (rank 8, alpha 16) en las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base Mistral-7B-Instruct-v0.2. No se modifican ni se replican los pesos del modelo base: la inferencia consiste en cargar Mistral-7B-Instruct-v0.2 y superponer el adaptador mediante `PeftModel.from_pretrained`. El entrenamiento se realizó con la librería PEFT y el adaptador se publica en formato safetensors.

El conjunto de entrenamiento consta de 1.666 ejemplos escritos a medida para el proyecto, según el autor sin conversaciones de usuarios ni datos raspados. La model card no detalla la composición del dataset, el número de tokens procesados ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se especifica el entorno de entrenamiento (hardware, hiperparámetros de optimización, épocas). El autor documenta además que la aritmética en la demo y en Audora se resuelve mediante un verificador determinista escrito en código, de modo que los resultados numéricos mostrados son exactos; esta capa no forma parte del adaptador en sí.

## Capacidades

- Generación de texto en hinglish romanizado y en devanagari, respondiendo en el sistema de escritura que solicite el usuario.
- Cálculo de porcentajes y operaciones aritméticas sencillas orientadas a preguntas de trabajo.
- Construcción de tablas de datos a partir de instrucciones breves.
- Conversión de unidades y de intervalos de tiempo.
- Redacción de correos electrónicos breves.
- Explicaciones concisas de conceptos, en registro conversacional.
- Ajuste de tono: la model card reporta una puntuación de tono de 9/30 frente a 1/30 del modelo base sobre 30 ítems de evaluación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.

## Casos de uso

- Atención al cliente en hindi e inglés: el adaptador responde en el mismo registro lingüístico que el usuario (hinglish o devanagari), lo que reduce la fricción en soporte de primer nivel para usuarios de India. Su tasa de acierto del 78 % en tareas breves lo hace adecuado para consultas de porcentajes, conversiones y correos.
- Automatización de consultas de nómina o facturación: preguntas del tipo «500 ka 18 % kitna hota hai?» se resuelven con el adaptador y, si se combina con el verificador aritmético determinista descrito por el autor, con resultados numéricos exactos.
- Generación de tablas de referencia rápida: el modelo produce tablas en hinglish para materiales de formación interna, listas de precios o comparativas de producto en mercados hispanohablantes de hindi.
- Redacción de correos comerciales breves: ideal para equipos que necesitan borradores de correo en hinglish con un tono profesional en menos de 5 segundos por respuesta (4,3 s medianos medidos).
- Conversión de unidades en contextos logísticos o de obra: el modelo traduce unidades de longitud, peso y tiempo en respuestas de una línea, útil en interfaces de chat o formularios asistidos.
- Despliegue en GPU de consumo: al requerir 4 bits en 16 GB y liberar el adaptador como safetensors de rango 8, es posible empaquetarlo en una aplicación de escritorio o en un servicio interno de baja concurrencia.
- Base para especializaciones verticales: la guía de ajuste incluida (`GUIDE.md`) permite reentrenar el adaptador sobre filas propias y republicarlo, lo que facilita adaptarlo a dominios como seguros, banca o comercio electrónico sin partir del modelo base completo.

## Benchmarks y rendimiento

El autor publica mediciones propias sobre un conjunto de retención de 50 ítems de tarea y 30 ítems de tono, evaluados el 16 de diciembre de 2026 con el mismo arnés de prueba:

| Metrica | Adaptador | Base sin adaptador |
|---|---|---|
| Tasa de acierto en tarea | 39/50 (78 %) | 21/50 (42 %) |
| Tiempo mediano de respuesta | 4,3 s | 12,5 s |
| Puntuacion de tono | 9/30 | 1/30 |

El autor informa además de un tiempo hasta el primer token de 464 ms y de un tiempo mediano de 3,3 s por respuesta en la demo alojada en Hugging Face Spaces. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) del adaptador ni del modelo base en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa un espacio mínimo (repositorio de 0,0 GB). Con el modelo base en 4 bits NF4 y el adaptador, se cabe en una GPU de 16 GB, según la model card.
- En `float16` sin cuantizar, la model card indica que es necesario disponer de más memoria; no se publica una cifra concreta.
- GPU recomendadas: el autor documenta una GPU de 16 GB (por ejemplo, RTX 4060 Ti de 16 GB, RTX 4080, RTX 4090 o A100/H100) para 4 bits. En tarjetas de 24 GB o superiores se puede ejecutar en `float16`.
- Cabe en GPU de consumo: sí, al menos en tarjetas de 16 GB con cuantización de 4 bits.
- Opciones de despliegue: PEFT + Transformers con `BitsAndBytesConfig` es el camino documentado. vLLM, llama.cpp, Ollama y TGI no aparecen en la información proporcionada, por lo que no se certifica compatibilidad con ellos.
- Latencia y throughput: 4,3 s medianos por respuesta en el arnés del autor, 464 ms hasta el primer token, 3,3 s medianos en la demo. No se han publicado cifras de throughput bajo carga concurrente.

## Comparativa con modelos similares

No hay en la información disponible comparativas directas frente a otros adaptadores o modelos para hinglish. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Audora Hinglish LoRA | Adaptador rango 8 sobre Mistral-7B | No disponible (heredado del base) | MIT (adaptador) / Apache-2.0 (base) | Hugging Face, demo en Spaces |
| Mistral-7B-Instruct-v0.2 (base) | 7.000 millones | No disponible en esta ficha | Apache-2.0 | Hugging Face |
| Modelos Hinglish comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador solo se ejecuta con el modelo base `mistralai/Mistral-7B-Instruct-v0.2`; no funciona de forma independiente. La redistribución de los pesos combinados implica mantener las obligaciones de atribución y licencia de Apache-2.0 del modelo base.
- El entrenamiento se hizo con 1.666 ejemplos y está orientado a tareas breves (porcentajes, tablas, conversiones, correos, explicaciones cortas). El comportamiento fuera de ese repertorio no está medido y no se han publicado resultados en benchmarks generales.
- La evaluación se limita a 50 ítems de tarea y 30 de tono, un tamaño de muestra reducido que puede sobreestimar o infravalorar el rendimiento real.
- La aritmética exacta reportada por el autor se obtiene mediante un verificador determinista externo escrito en código; sin ese verificador, no hay garantía de precisión en cálculos complejos.
- Solo se documentan hindi e inglés. No hay garantía de generalización a otros idiomas ni de que el tono se mantenga fuera del hinglish o el devanagari.
- Riesgo de alucinación inherente a los modelos de 7.000 millones de parámetros y al uso de LoRA de rango bajo; no se han publicado tasas de alucinación.
- La demo en Spaces y las métricas de latencia del autor pueden variar en otras infraestructuras.
- No se documentan sesgos conocidos ni comportamientos dañinos específicos del adaptador; la ausencia de información no implica ausencia de sesgo.
- El repositorio tiene 0 likes y 107 descargas en el momento de la consulta, además de un tamaño de 0,0 GB; la trazabilidad de los artefactos es limitada y no se publican detalles de hiperparámetros de entrenamiento.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Nishanthax/audora-hinglish-lora
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Demo en Spaces: https://huggingface.co/spaces/Nishanthax/audora-hinglish-demo
- Guía de ajuste fino (`GUIDE.md`): https://huggingface.co/Nishanthax/Audora/blob/main/GUIDE.md
- Modelos relacionados del autor: https://huggingface.co/Nishanthax/voltron-64m y https://huggingface.co/Nishanthax/Audora-FromScratch
