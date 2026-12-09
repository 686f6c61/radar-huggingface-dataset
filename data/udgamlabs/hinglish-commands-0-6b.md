# udgamlabs/hinglish-commands-0.6b

## Resumen

Udgam Hinglish Commands 0.6B es un adaptador LoRA experimental desarrollado por Udgam Labs sobre el modelo base Qwen3-0.6B. Su función no es la generación de texto libre, sino el análisis semántico de comandos cortos escritos en inglés o en hinglish romanizado (hindi escrito con alfabeto latino), transformándolos en una estructura jerárquica de intención y ranuras (intent/slot) que una aplicación pueda inspeccionar y convertir a JSON anidado. El adaptador identifica la intención del usuario y sus argumentos preservando el texto original, pero no ejecuta ninguna acción.

El modelo cubre ocho dominios medidos: alarma, eventos, mensajería, música, navegación, recordatorios, temporizador y meteorología. Es relevante como ejemplo de especialización mediante PEFT de un modelo muy pequeño (0,6 mil millones de parámetros) para una tarea de parsing estructurado, con una mejora medida de 44,98 puntos porcentuales en exactitud de árbol completo frente al modelo base con prompting few-shot.

Conviene subrayar que se trata de un componente experimental de parsing, no de un asistente general de lenguas indias. La etiqueta de idioma `hi` en los metadatos no implica validación en hindi devanagari; el alcance real medido es hinglish romanizado y su inglés emparejado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-0.6B |
| Parametros totales | 0,6 mil millones (modelo base); el adaptador LoRA añade un numero no especificado de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-0.6B, no confirmada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi romanizado (hinglish) e ingles; el tag `hi` no implica devanagari validado |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), empaquetado con tokenizer, esquema, configuracion y manifiesto de integridad |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft |
| Tarea (pipeline) | text-generation (uso real: parsing de comandos a estructura intent/slot) |
| Modelo base | Qwen/Qwen3-0.6B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. No se trata de un modelo preentrenado desde cero ni de un fine-tuning completo: los pesos del base permanecen congelados y el adaptador añade matrices de bajo rango. El repositorio raíz es un paquete de integración que incluye el adaptador en `model/`, su tokenizer, el fichero `retrieval_train.jsonl` (ejemplos de recuperación para el prompting few-shot), el esquema de salida, la configuración y un manifiesto de integridad. Requiere descargar por separado el base Qwen fijado a una revisión concreta.

El entrenamiento se orienta a producir salidas en formato de árbol jerárquico de texto con intención TOP y ranuras (por ejemplo, `[IN:GET_EVENT ... [SL:DATE_TIME ...] [SL:CATEGORY_EVENT ...]]`), que el código acompañante convierte a JSON anidado ordenado. La evaluación emplea prompting con cuatro ejemplos recuperados. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO. La innovación principal no es arquitectónica sino de especialización: un adaptador minúsculo que supera ampliamente al base en una tarea de parsing estructurado restringida a ocho dominios.

## Capacidades

- Parsing semántico de comandos cortos en inglés y hinglish romanizado, con extracción de intención y ranuras.
- Producción de salida jerárquica intent/slot en texto, convertible a JSON anidado ordenado mediante el código acompañante.
- Preservación del texto original del usuario dentro de la estructura de salida (source-copy).
- Cobertura de ocho dominios concretos: alarma, evento, mensajería, música, navegación, recordatorio, temporizador y meteorología.
- Alta validez sintáctica de la salida: 99,96 % de tasa de sintaxis válida (diagnóstico de formato, no de exactitud).
- Integración mediante una clase `CommandParser` con carga local (`from_local`) o desde el Hub (`from_hub`) con revisión fijada.
- No soporta tool calling general, ni agentes multi-paso, ni visión, ni audio, ni modo de razonamiento extendido. No ejecuta acciones: solo interpreta.

## Casos de uso

- Asistentes de voz para usuarios de hinglish: el adaptador convierte una frase como "Kya is month koi beer festival he" en una estructura con intención de evento, fecha y categoría, que el backend usa para consultar una API de eventos. Es adecuado porque preserva el texto original y separa los campos de forma inspeccionable.
- Automatización de recordatorios y alarmas: a partir de "kal subah 7 baje alarm laga do", el parser extrae la intención de alarma y el tiempo, y la aplicación programa el temporizador. El modelo es ligero y puede ejecutarse en el mismo dispositivo o servidor de baja capacidad.
- Control de reproducción musical por comandos: "next song chalao" o "play some punjabi music" se traducen a intención de música con argumentos, integrándose en un reproductor que interpreta el JSON resultante.
- Mensajería asistida: comandos como "Rahul ko message bhejo" se parsean a intención de mensajería con destinatario, permitiendo que la app rellene el campo y pida confirmación antes de enviar.
- Navegación por voz en vehículo: "Oahu ke island me events he" se interpreta como consulta de evento con localización, útil en interfaces de manos libres donde el usuario mezcla inglés e hindi.
- Preprocesado en pipelines de NLU: como etapa previa a un sistema de diálogo mayor, el adaptador normaliza comandos cortos a una estructura fija que simplifica el enrutamiento y la validación en el backend.
- Prototipado e investigación de PEFT: sirve como referencia reproducible de cómo un adaptador LoRA de 0,1 GB mejora drásticamente una tarea estrecha sobre un base pequeño, útil para experimentos de especialización con presupuesto mínimo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test de 13.026 filas (6.513 pares inglés/hinglish), con prompting de cuatro ejemplos recuperados. La métrica es exactitud de árbol completo (coincidencia de etiquetas, valores, anidamiento y orden de hijos).

| Modelo / tarea emparejada | Total 13.026 | Hinglish 6.513 | Inglés 6.513 |
|---|---|---|---|
| Qwen3-0.6B + cuatro ejemplos recuperados | 9,90 % | 7,54 % | 12,27 % |
| KingNish Hinglish checkpoint + cuatro ejemplos | 9,19 % | 5,94 % | 12,44 % |
| Respuesta de entrenamiento más cercana, sin cambios | 0,00 % | 0,00 % | 0,00 % |
| Adaptador Udgam seleccionado + cuatro ejemplos | 54,88 % | 46,84 % | 62,92 % |

La mejora sobre el base es de 44,98 puntos porcentuales, con intervalo de confianza del 95 % pareado de [43,93; 46,03]. La vista de sensibilidad con entradas repetidas (12.692 filas) da 54,17 % para Udgam frente a 9,59 % para Qwen. Los ocho dominios mejoran respecto al base con prompting. La tasa de sintaxis válida es del 99,96 %, pero es un diagnóstico de formato, no de exactitud. No se publican resultados de MMLU, HumanEval ni GSM8K, que quedan fuera del alcance de este adaptador.

## Requisitos de hardware

- VRAM estimada: el base Qwen3-0.6B en FP16 ocupa aproximadamente 1,2 GB de pesos; en cuantización de 8 bits alrededor de 0,6 GB y en 4 bits alrededor de 0,4 GB. El adaptador LoRA añade una cantidad marginal. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090 y superiores. También cabe en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, con holgura, incluso en tarjetas de 6-8 GB.
- Opciones de despliegue: el paquete oficial usa una clase `CommandParser` sobre PEFT y Transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT, podría combinarse con el base en frameworks compatibles, pero no está validado por el autor.
- Latencia y throughput: no disponibles en la información proporcionada. La carga requiere descargar el base Qwen fijado a una revisión concreta y el adaptador por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Exactitud árbol completo (total) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Udgam Hinglish Commands 0.6B | 0,6 B (LoRA) | No disponible | Parsing intent/slot hinglish-inglés | 54,88 % | CC-BY-SA-4.0 | Hugging Face, revisión fijada |
| Qwen3-0.6B (base, con prompting) | 0,6 B | No disponible | Generación general | 9,90 % en la misma tarea | Según Qwen3 (no indicada aquí) | Hugging Face |
| KingNish Hinglish checkpoint | No disponible | No disponible | Hinglish | 9,19 % en la misma tarea | No disponible | Hugging Face |

La comparación solo es válida dentro de la tarea de parsing evaluada; el base Qwen3-0.6B es un modelo general mucho más versátil fuera de ella, y el adaptador no debe considerarse superior como modelo de propósito general.

## Limitaciones y advertencias

- Exactitud limitada: 5.877 de 13.026 interpretaciones completas siguen siendo incorrectas incluso con el adaptador. El hinglish es la mitad más débil, con 46,84 % frente al 62,92 % en inglés.
- La tasa de sintaxis válida del 99,96 % no mide corrección semántica; una salida puede ser sintácticamente válida y semánticamente errónea, como muestra el ejemplo de regresión con "island" en la model card.
- El tag `hi` no implica soporte validado de devanagari; el alcance medido es hinglish romanizado e inglés emparejado.
- Cobertura restringida a ocho dominios; fuera de ellos el comportamiento no está evaluado.
- No ejecuta acciones: cualquier integración debe validar las interpretaciones antes de conectarlas a acciones reales.
- La licencia CC-BY-SA-4.0 impone atribución y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial y la distribución de adaptaciones.
- Requiere el paquete completo (adaptador, tokenizer, ejemplos de recuperación y esquema); cargar solo los pesos con un prompt arbitrario no reproduce la interfaz evaluada.
- Riesgo de alucinación y de sesgos no cuantificados en la información disponible.
- Modelo marcado como experimental por el propio autor; no apto para producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/udgamlabs/hinglish-commands-0.6b
- Repositorio fuente del wrapper: https://github.com/udgamlabs/hinglish-commands-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
