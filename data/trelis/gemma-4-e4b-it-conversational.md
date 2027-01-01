# Trelis/gemma-4-E4B-it-conversational

## Resumen

Trelis/gemma-4-E4B-it-conversational es un ajuste fino (fine-tune) orientado a conversaciones telefónicas y voz del modelo google/gemma-4-E4B-it, publicado por Trelis el 29 de noviembre de 2026. El modelo está diseñado para dos roles concretos: interpretar al interlocutor que llama (caller) en simulaciones de práctica, o actuar como asistente conversacional compacto con invocación de herramientas (tool calling) en despliegues de voz.

El repositorio empaqueta los pesos fusionados en BF16 (15,91 GB) junto con cuantizaciones GGUF solo de texto en formatos Q8_0 (7,97 GB), Q6_K (6,17 GB) y Q4_K_M (5,30 GB) para inferencia local con llama.cpp, Ollama o LM Studio. El modelo base pertenece a la familia Gemma 4 de Google, con arquitectura multimodal de imagen-texto, aunque las cuantizaciones GGUF incluidas son específicas para texto.

Es relevante porque demuestra que un modelo de tamaño E4B puede competir en precisión de tool calling y cumplimiento de conversación con un Gemma 4 31B de referencia: en la suite de evaluaciones propia del autor, la versión BF16 obtiene 63/64 llamadas completas correctas y un 91,63 % de precisión en tool calling, frente al 63/64 y 95,18 % del 31B estándar. Además, el modelo está disponible como API hospedada compatible con OpenAI por 0,15 USD de entrada y 0,45 USD de salida por millón de tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4 de Google) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (safetensors), Q8_0, Q6_K, Q4_K_M (GGUF solo texto) y FP8 online en vLLM |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 15,91 GB) y GGUF (7,97 GB Q8_0, 6,17 GB Q6_K, 5,30 GB Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de google/gemma-4-E4B-it, un modelo multimodal que el repositorio etiqueta como *image-text-to-text* y cuya pipeline principal es generación de texto. No se dispone de detalles del número de parámetros, de la composición del dataset de entrenamiento ni de las técnicas de ajuste (RLHF, DPO) en la información proporcionada.

La innovación principal documentada es el proceso de fine-tune orientado a conversación hablada: el autor reporta que la perplejidad sobre un conjunto de validación telefónica hablado de 600 turnos baja de 57,95 en el Gemma 4 E4B-it original a 13,96 en este release. También se evalúa el rol de caller (32 aperturas de dos turnos) y el uso de la herramienta `end_call` con argumento `farewell` para finalizar la llamada.

## Capacidades

- Generación de texto conversacional con turnos multi-ronda en contexto telefónico.
- Invocación de herramientas (tool calling) con esquema definido, incluida la función `end_call`.
- Interpretación del rol de caller: el modelo responde como el interlocutor que llama, siguiendo una ficha de hechos y estilo de habla definidos por el desarrollador.
- Interpretación del rol de asistente: responde como agente de soporte que pregunta y usa herramientas.
- Capacidades multimodales (imagen-texto) inherentes al modelo base, aunque con `--limit-mm-per-prompt '{"image":0,"audio":0}'` en vLLM se puede desactivar para servir solo texto.
- Formato de conversación compatible con la plantilla de chat de Gemma 4 y endpoints estilo OpenAI.
- Capacidad de generar aperturas naturales de conversación (32/32 en la suite de openings en BF16, FP8 y Q8_0).
- Control de repetitividad: 0 runaway (bucle) y 0 bucles de repetición en BF16, FP8, Q8_0 y Q4_K_M.
- No hay datos sobre capacidades de razonamiento matemático, código o visión tras el fine-tune.

## Casos de uso

- Simulación de ventas: el modelo actúa como comprador ficticio con una ficha de necesidades y el comercial practica preguntas. Es adecuado porque las 32 aperturas de dos turnos son correctas en BF16 y el habla es natural (17 palabras por turno de mediana).
- Simulación clínica: el modelo interpreta a un paciente ficticio con un caso revisado por un clínico, respondiendo un turno cada vez con frases habladas. La perplejidad de 13,96 sobre validación telefónica hablada indica un habla ajustada al dominio.
- Asistente de voz de soporte en local: con el GGUF Q4_K_M de 5,30 GB cabe en GPU de consumo y mantiene 62/64 llamadas completas y un 92,14 % de precisión de herramientas, lo que permite desplegarlo con llama.cpp, Ollama o LM Studio en una máquina sin GPU dedicada de centro de datos.
- Integración en contact center con vLLM: el modelo BF16 en vLLM ofrece 63/64 llamadas correctas y 0 llamadas erráticas, sirviendo la API con endpoints compatibles con OpenAI y plugins para LiveKit y Pipecat.
- Evaluación automática de agentes: utilizar el modelo como caller simulado para probar agentes de soporte en pipelines de CI, porque suaviza costes (0,013 USD por llamada aproximados en API hospedada) y ofrece 64 escenarios con semillas controladas.
- Despliegue en pipeline multimodal: con el safetensors BF16 se puede servir en GPU de 48 GB (L40S) con cuantización FP8 online, usando 10,84 GiB de VRAM y dejando espacio para caché KV.
- Atención al cliente bilingüe o multi-idioma: no disponible, ya que no se listan idiomas soportados.

## Benchmarks y rendimiento

Los resultados publicados en la model card se evaluaron sobre tres suites: una suite de 32 escenarios telefónicos con dos semillas (64 llamadas completas de hasta 20 turnos), una suite de replay de tool calling con 789 intentos (263 casos multi-turno x 3 semillas) y un conjunto de validación telefónica hablado de 600 turnos (`val.jsonl`).

| Modelo / precisión | Tool acc /789 (malformados) | Openings /32 | Role /64 | Facts /64 | Goal /64 | Delivery /64 | Whole-call pass /64 | Runaways / rep loops | Palabras/turno mediana |
|---|---|---|---|---|---|---|---|---|---|
| google/gemma-4-31B-it (referencia 31B) | 95,18 % (1) | 32/32 | 64 | 63 | 64 | 64 | 63/64 | 0 / 0 | 21,0 |
| Trelis/gemma-4-31B-it-conversational | 93,16 % (2) | 27/32 | 64 | 64 | 61 | 63 | 61/64 | 0 / 3 | 14,0 |
| Este release BF16 (vLLM) | 91,63 % (0) | 32/32 | 64 | 64 | 63 | 64 | 63/64 | 0 / 0 | 17,0 |
| Este release FP8 (vLLM online) | 91,13 % (1) | 31/32 | 64 | 63 | 64 | 63 | 62/64 | 0 / 1 | 17,0 |
| Este release Q8_0 (GGUF, `-fa off`) | 90,87 % (0) | 32/32 | 64 | 62 | 63 | 64 | 61/64 | 0 / 0 | 19,0 |
| Este release Q4_K_M (GGUF, `-fa off`) | 92,14 % (4) | 30/32 | 64 | 62 | 64 | 64 | 62/64 | 0 / 0 | 19,0 |

Además, la perplejidad sobre el conjunto de validación telefónica hablado es 13,96 para este release frente a 57,95 para google/gemma-4-E4B-it estándar.

## Requisitos de hardware

- VRAM estimada: BF16 requiere 15,91 GB de pesos; FP8 online en vLLM carga en 10,84 GiB de VRAM. Q8_0 ocupa 7,97 GB, Q6_K 6,17 GB y Q4_K_M 5,30 GB.
- GPU recomendadas: el autor reporta que la versión FP8 online en vLLM cabe en una única L40S de 48 GB con margen para caché KV. No se han publicado recomendaciones para A100, H100 ni RTX 4090.
- GPU de consumo: las cuantizaciones Q4_K_M (5,30 GB) y Q6_K (6,17 GB) caben en GPUs de consumo con 8 GB o más de VRAM, aunque no se documenta una lista de modelos concretos.
- Opciones de despliegue: vLLM con BF16 o FP8 online (con `--limit-mm-per-prompt '{"image":0,"audio":0}'`), llama.cpp con `-fa off` en las variantes GGUF, Ollama y LM Studio, además de una API hospedada compatible con OpenAI con plugins para LiveKit y Pipecat.
- Latencia y throughput: no disponible. Solo se reporta la mediana de palabras por turno en las evaluaciones (17 en BF16/FP8, 19 en Q8_0 y Q4_K_M).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la suite propia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-31B-it (stock) | no disponible (modelo de 31B) | no disponible | 95,18 % tool acc, 63/64 whole-call, PPL 57,95* | Apache 2.0 | Hugging Face |
| Trelis/gemma-4-31B-it-conversational | no disponible (modelo de 31B) | no disponible | 93,16 % tool acc, 61/64 whole-call | Apache 2.0 | Hugging Face |
| Este modelo (BF16) | no disponible | no disponible | 91,63 % tool acc, 63/64 whole-call, PPL 13,96 | Apache 2.0 | Hugging Face, API hospedada |
| Este modelo (Q4_K_M) | no disponible | no disponible | 92,14 % tool acc (4 malformados), 62/64 whole-call | Apache 2.0 | Hugging Face |

\* La PPL 57,95 corresponde en la model card al Gemma 4 E4B-it original, no al 31B; los resultados de PPL del 31B no se publican.

## Limitaciones y advertencias

- El fine-tune está muy orientado a conversación hablada por teléfono; el rendimiento puede degradarse en tareas generales de razonamiento, código o matemáticas frente al modelo base.
- Riesgo de alucinación: no se documenta ninguna evaluación de fidelidad factual fuera de las suites telefónicas. En rol de caller el modelo improvisa detalles de la ficha, aunque el `Facts /64` mide 64/64 en BF16.
- Solo se distribuyen cuantizaciones GGUF de texto. Para uso multimodal (imagen o audio) hay que partir del safetensors BF16 con la librería transformers u otras herramientas.
- La evaluación de calidad de las llamadas se hizo con un juez externo (gemini-3.8-flash, `thinking_level="low"`), por lo que los resultados dependen del criterio del juez.
- Los benchmarks proceden del propio autor y no de una evaluación independiente.
- No se listan idiomas soportados; no hay garantía de comportamiento fuera del inglés.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la API hospedada (0,15/0,45 USD por millón de tokens, retención cero de datos) si se despliega en producción.
- La longitud de contexto y el tamaño de parámetros no se detallan en la información disponible; no debe inferirse del tamaño del repositorio (70,7 GB), que incluye todos los formatos.
- En el roster de GGUF Q4_K_M se registraron 4 llamadas a herramientas con sintaxis malformada frente a 0 en Q8_0 y BF16, por lo que para tool calling crítico conviene usar FP8 o cuantización superior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Trelis/gemma-4-E4B-it-conversational
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- API hospedada de Trelis: https://trelis.com/api/conversational-gemma/
- Consola de Trelis: https://console.trelis.com
- Archivo de configuración del caller: https://huggingface.co/Trelis/gemma-4-E4B-it-conversational/blob/main/caller.json
