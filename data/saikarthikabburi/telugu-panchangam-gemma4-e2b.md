# saikarthikabburi/telugu-panchangam-gemma4-e2b

## Resumen

Telugu Panchangam Gemma 4 E2B es un ajuste fino de `google/gemma-4-E2B` publicado por el usuario `saikarthikabburi`, especializado en responder preguntas sobre el panchangam telugu (calendario astrológico hindú: rahu kalam, tithi, nakshatra, etc.) en telugu, inglés y telugu romanizado. El modelo no conoce los cálculos astronómicos por sí mismo: su función es emitir una llamada a herramienta en un formato propio y, una vez recibido el resultado de un motor de cálculo externo, redactar la respuesta final en el idioma de la pregunta.

El proyecto se plantea como la versión grande de `saikarthikabburi/telugu-panchangam-44m`, un modelo de 44M entrenado desde cero sobre las mismas conversaciones. El ajuste fino se hizo sobre el modelo base Gemma 4 E2B mediante LoRA, eliminando los codificadores de visión y audio (0,47B de parámetros) y recortando el vocabulario de 262.144 a 93.822 tokens. El repositorio ocupa 5,8 GB y los pesos se distribuyen en safetensors con el LoRA fusionado en los pesos bfloat16 originales.

Es relevante porque ilustra un patrón de despliegue muy concreto: modelos pequeños ajustados para *tool calling* determinista sobre dominios con cálculos verificables, donde la precisión no depende del modelo sino de un motor externo y el modelo solo actúa como enrutador y generador de respuesta. El autor reporta un 91-92% de aciertos en un conjunto de 145 preguntas escritas a mano, con un consumo de 5,8 GB de VRAM en bfloat16 y 8,2 segundos por respuesta en 4-bit sobre una RTX 4050 de portátil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, `gemma4_text`); ajuste con LoRA fusionado en los pesos base |
| Parametros totales | No especificado en la model card; el repo pesa 5,8 GB y los pesos en bfloat16 ocupan 5,8 GB de VRAM |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 y 4-bit con `bitsandbytes` (NF4); no se mencionan GGUF ni AWQ |
| Idiomas soportados | Telugu (te), inglés (en) y telugu romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (los pesos ocupan 5,8 GB en bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B`, un transformer decoder-only de la familia Gemma 4. Sobre esa base se aplicó un ajuste fino con LoRA sobre conversaciones del proyecto `telugu-panchangam-llm`. Respecto al modelo base, la ficha del autor indica tres cambios: se eliminan los codificadores de visión y audio (0,47B parámetros), se recorta el vocabulario de 262.144 a 93.822 tokens conservando lo necesario para telugu, inglés y telugu romanizado, y se sustituye la plantilla de chat de Gemma por un formato de conversación propio del proyecto.

El entrenamiento se hizo con el LoRA activo sobre los pesos de Gemma en 4-bit, lo que según el autor produce un comportamiento ligeramente distinto al del fichero publicado, donde el LoRA se fusionó en los pesos bfloat16 originales. El autor reporta que esta fusión reduce el acierto de 134/145 a 132/145 preguntas. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

Una innovación práctica del diseño es el protocolo de herramienta: el modelo emite un token especial `tool_call` seguido de un JSON (`{"date":"tomorrow","city":"hyderabad","fields":["rahu_kalam"]}`), que se ejecuta en un motor Python externo (`telugu_llm.agent.tool`) y cuyo resultado se devuelve al modelo para generar la respuesta final. El sistema exige un mensaje de sistema con el formato exacto `today: 2026-12-20 (Sunday). default city: hyderabad`.

## Capacidades

- Generación de texto conversacional en telugu, inglés y telugu romanizado, con respuesta en el idioma de la pregunta (100% de acierto reportado en la categoría de idioma).
- Tool calling / function calling mediante un protocolo propio con token especial `tool_call` y argumentos JSON.
- Consulta de datos de panchangam: rahu kalam, fechas y horas, con 15 ciudades cubiertas (13 de Andhra Pradesh y Telangana más Chennai y Bengaluru).
- Gestión de small talk sin invocar la herramienta (100% en las 10 preguntas de esa categoría del conjunto de evaluación).
- Capacidad de rechazar preguntas fuera de dominio (94% en las 16 preguntas de rechazo).
- No soporta visión ni audio: los codificadores correspondientes fueron eliminados en el ajuste.
- No está diseñado para conversaciones multiturno largas: el autor indica que gestiona una pregunta a la vez.

## Casos de uso

- Asistente de panchangam en una aplicación móvil o web: el modelo recibe la pregunta del usuario en telugu o inglés, emite la llamada a la herramienta, un motor Python calcula rahu kalam o tithi para la fecha y ciudad, y el modelo redacta la respuesta en el idioma original. Es adecuado porque separa el cálculo astronómico (verificable) de la generación de lenguaje.
- Integración en un bot conversacional de templo o servicio religioso: el personal o los fieles preguntan por horarios de ceremonias, y el modelo responde solo cuando la herramienta confirma el dato, reduciendo el riesgo de inventar horas.
- Enrutador de intenciones en un pipeline de agentes: el modelo actúa como primer eslabón que detecta si una pregunta requiere datos de calendario y emite el JSON de consulta, que un sistema posterior valida y ejecuta.
- Generación de respuestas multilingües en una API de consulta de calendario: con 100% de acierto reportado en inglés y 94% en telugu, puede servir como capa de lenguaje natural sobre una base de datos de panchangam.
- Prototipado de asistentes de dominio restringido en hardware de consumo: al caber en 4-bit en una GPU de portátil (8,2 s por respuesta en una RTX 4050), permite validar el flujo completo de tool calling sin infraestructura de servidor.
- Evaluación de técnicas de fusión de LoRA: el proyecto documenta la diferencia entre mantener el LoRA separado (134/145) y fusionarlo en bfloat16 (132/145), lo que sirve como caso de estudio reproducible para equipos que despliegan modelos ajustados.
- Filtro de seguridad por rechazo: el modelo declina preguntas fuera de ámbito (horóscopos, por ejemplo), lo que permite usarlo en un chat con restricciones de dominio aunque el autor señala que en una ocasión respondió a una pregunta de horóscopo con rahu kalam en vez de rechazarla.

## Benchmarks y rendimiento

El autor publica resultados sobre 145 preguntas escritas a mano, ninguna usada en entrenamiento, comparando el modelo con el `telugu-panchangam-44m` entrenado desde cero sobre los mismos datos:

| Métrica | Este modelo | Modelo 44M |
|---|---:|---:|
| Respuesta correcta (119 preguntas con respuesta) | 92% | 82% |
| Declina cuando debe (16 preguntas) | 94% | 69% |
| Small talk sin llamar a la herramienta (10 preguntas) | 100% | 100% |
| Responde en el idioma de la pregunta | 100% | 100% |
| Las 145 preguntas gestionadas correctamente | 134 (92%) | 118 (81%) |
| Segundos por respuesta, RTX 4050 portátil | 8,2 (4-bit) | 2,4 |

Desglose por idioma (respuestas correctas): telugu 94%, inglés 100%, telugu romanizado 80%, mixto 100%.

Con el LoRA fusionado en los pesos bfloat16 (versión publicada en el repositorio) el resultado baja a 132 de 145 (91%), tanto en bfloat16 como en 4-bit. El autor advierte que "correcto" significa que todos los tiempos y nombres son exactos y que no se ha inventado ningún horario, y que las categorías pequeñas oscilan varios puntos por pregunta.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,8 GB en bfloat16 (dato del autor); en carga 4-bit con `bitsandbytes` NF4 el requisito es sustancialmente menor, aunque no se indica la cifra exacta.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16; el autor ha medido el rendimiento en una RTX 4050 de portátil, lo que confirma que cabe en GPU de consumo con cuantización 4-bit.
- Cabe en GPU de consumo: sí, con 4-bit; en bfloat16 requiere al menos 6 GB.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"`, y `bitsandbytes` para 4-bit. El autor indica compatibilidad con endpoints (`endpoints_compatible`), pero no menciona vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: 8,2 segundos por respuesta en 4-bit sobre una RTX 4050 de portátil (modelo publicado), frente a 2,4 segundos del modelo de 44M. No se publica throughput en lote.
- Configuración 4-bit exacta indicada por el autor: `BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=torch.bfloat16, llm_int8_skip_modules=["embed_tokens", "lm_head", "per_layer_model_projection"])`.

## Comparativa con modelos similares

| Modelo | Base | Tamaño | Contexto | Rendimiento (145 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| telugu-panchangam-gemma4-e2b | google/gemma-4-E2B + LoRA | No especificado (5,8 GB repo) | No disponible | 132/145 (91%), 8,2 s/resp | Apache 2.0 | Hugging Face |
| telugu-panchangam-44m | Desde cero | 44M | No disponible | 118/145 (81%), 2,4 s/resp | No disponible en la información | Hugging Face |
| google/gemma-4-E2B | Modelo base | E2B | No disponible | No evaluado para panchangam | Gemma | Hugging Face |

La comparativa se limita a los tres modelos con relación directa en la información disponible. Frente al 44M, el Gemma 4 E2B ajustado gana 11 puntos de acierto global pero es 3,4 veces más lento y consume mucho más memoria; frente al Gemma 4 E2B base, la diferencia es la especialización en tool calling para panchangam, obtenida a costa de eliminar los encoders multimodales y el vocabulario original.

## Limitaciones y advertencias

- El modelo no sabe panchangam: sin la herramienta externa no cabe fiarse de ninguna hora o fecha que escriba.
- Errores ortográficos en la pregunta pueden provocar un rechazo: "rahukalm eppudu", "panchangm cheppu" y `రాహుకాళం ఎప్పుడు` obtuvieron "sorry, I can't answer that"; 4 de sus 11 fallos fueron de este tipo.
- Puede malinterpretar la pregunta y responder con seguridad: el ejemplo del autor es que "sankranti roju (jan 14)" se interpretó como 14 de octubre. Recomienda mostrar la llamada a la herramienta junto con la respuesta.
- En una ocasión respondió a una pregunta de horóscopo con rahu kalam en lugar de declinar.
- La herramienta cubre solo 15 ciudades: 13 de Andhra Pradesh y Telangana, más Chennai y Bengaluru.
- Los panchangams varían entre tradiciones y editores: antes de usar una hora para una ceremonia hay que verificarla con un sacerdote o un panchangam impreso.
- El ajuste fino solo enseñó esta tarea: las demás preguntas recaen en el comportamiento del modelo base de Gemma, que no ha recibido ajuste de instrucciones ni de seguridad.
- El mensaje de sistema debe coincidir exactamente con el formato `today: 2026-12-20 (Sunday). default city: hyderabad`; el modelo solo se entrenó con esa forma.
- Gestiona una pregunta a la vez, no conversaciones multiturno largas.
- La plantilla de chat es propia del proyecto, no la de Gemma, por lo que el despliegue estándar con la plantilla de la familia Gemma no es correcto.
- La licencia Apache 2.0 del repositorio no exime de verificar las condiciones del modelo base `google/gemma-4-E2B`, cuyas condiciones de uso no se detallan en la información disponible.
- Tamaño de parámetros no especificado en la model card; la propia ficha advierte de que el recuento de parámetros del repositorio no está verificado, por lo que no debe inferirse VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saikarthikabburi/telugu-panchangam-gemma4-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Modelo hermano de 44M: https://huggingface.co/saikarthikabburi/telugu-panchangam-44m
- Proyecto en GitHub (motor de cálculo y librería): https://github.com/abburisaikarthik/telugu-panchangam-llm
