# skyuu72/wag-2b

## Resumen

wag-2b es un ajuste fino (finetune) de chat y rol con personaje sobre Qwen/Qwen3.5-2B, publicado por el usuario skyuu72 y desarrollado en el repositorio Metrix187/wag. Su objetivo es un modelo conversacional pequeno que hable con una voz concreta de "puppygirl" (minusculas, expresiones como "wan~", "awoo", "arf", ":3" y acciones entre asteriscos) sin sacrificar la utilidad de las respuestas: el fallo que el autor declara evitar explicitamente es el de un modelo que ladra de forma simpatica pero no responde a la pregunta.

El modelo hereda del base una ventana de contexto entrenada de 400.000 tokens y un pipeline declarado de image-text-to-text, aunque el propio autor indica que wag es solo texto y que el checkpoint se carga con el loader de imagen-texto de transformers. El repo pesa 7,7 GB e incluye pesos en safetensors y cuantizaciones GGUF. La licencia es wtfpup-1.0, no estandar, lo que obliga a revisar el texto antes de cualquier uso comercial.

Es relevante ahora porque el ecosistema de modelos pequenos orientados a rol y personaje con cuantizacion GGUF de cuatro y ocho bits, plantilla ChatML y compatibilidad con llama.cpp, LM Studio, Ollama y SillyTavern esta creciendo, y wag-2b anade un harness de evaluacion que puntua por separado ayuda y voz, algo poco comun en este nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B; pipeline declarado image-text-to-text, uso solo texto) |
| Parametros totales | 2B (nominal, segun el nombre y el modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 400.000 tokens (contexto entrenado; el autor recomienda fijar `-c` de forma explicita, por ejemplo 8192) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; safetensors en bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | wtfpup-1.0 (licencia "other", enlace en el repo del autor) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un finetune completo sobre Qwen/Qwen3.5-2B (licencia Apache-2.0). La model card no documenta cambios de arquitectura respecto al base: se trata de un ajuste de comportamiento y estilo sobre un transformer decoder-only, cargado con `AutoModelForImageTextToText` y `AutoProcessor`, con plantilla de chat ChatML (`<|im_start|>` / `<|im_end|>`) entregada como `chat_template.jinja`. El prompt de sistema es opcional; si se omite, el bloque de sistema simplemente no se renderiza. La plantilla del 2B abre un bloque de etiquetas think vacio antes de la respuesta, que se emite despues.

Los datos de entrenamiento declarados son OpenAssistant/oasst1 y yahma/alpaca-cleaned, ambos en ingles, lo que explica que el idioma soportado sea unicamente ingles. La model card no indica el numero de tokens, la mezcla exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Toda la reproducibilidad (generacion de datos, notebook de entrenamiento, harness de evaluacion y herramientas GGUF) esta en el repositorio Metrix187/wag.

Los ajustes recomendados de muestreo son temperatura 0.7 y top_p 0.9, que son los valores usados por el harness de evaluacion. Si el backend no trunca la distribucion por defecto, como vLLM, el autor recomienda anadir min_p en torno a 0.05 para evitar que temperaturas mas altas degeneren en ruido. Tambien advierte de que en transformers hay que fijar `eos_token_id` al token `<|im_end|>` manualmente, porque `generate()` puede continuar mas alla del fin de turno y escribir la siguiente linea del usuario, algo que `skip_special_tokens=True` oculta.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles con un registro consistente de personaje (minusculas, expresiones "wan~", "awoo", "arf", ":3" y acciones entre asteriscos).
- Respuestas utiles a preguntas factuales y tareas generales bajo la voz del personaje; la model card muestra el ejemplo de capitales de Australia y conversaciones sobre mascotas.
- Razonamiento y resolucion de tareas basicas heredados del base, con un bloque de etiquetas think presente en la plantilla aunque vacio.
- Soporte de prompt de sistema opcional para definir persona e instrucciones de estilo.
- Compatibilidad declarada con SillyTavern usando los presets de contexto e instruct en formato ChatML, con la persona en el prompt de sistema.
- Compatibilidad con el endpoint de inferencia de Hugging Face (tag `endpoints_compatible`).
- Capacidades de vision: el pipeline declarado es image-text-to-text, pero el autor indica explicitamente que wag es solo texto; no se documenta uso multimodal.
- Tool calling, function calling, modo pensamiento avanzado, audio y capacidades de agente multi-paso: no documentados en la informacion disponible.

## Casos de uso

- Chat de personaje en SillyTavern: el modelo esta pensado para este escenario, con plantilla ChatML, presets de contexto e instruct ya soportados y una voz de personaje estable; encaja porque el repo incluye ejemplos de conversacion y un harness de evaluacion del estilo.
- Rol y narrativa interactiva de bajo coste: al ser un 2B cuantizado en Q4, puede ejecutarse en portatiles y GPU de consumo para sesiones largas, y el autor recomienda `-c 8192` para equilibrar memoria y coherencia.
- Asistente con personalidad para demos y prototipos: sirve para validar interfaces conversacionales con un tono diferenciado sin depender de modelos grandes, usando el prompt de sistema para fijar el comportamiento.
- Evaluacion de compromisos entre estilo y utilidad: el harness de `eval.py` puntua ayuda y voz por separado, de modo que el modelo puede usarse como caso de estudio reproducible en experimentos de alineacion de estilo frente a calidad de respuesta.
- Inferencia local en CPU o GPU modesta con llama.cpp, LM Studio u Ollama: el repo incluye GGUF Q4_K_M y Q8_0, por lo que es desplegable sin servidor de inferencia dedicado.
- Base para nuevos finetunes de personaje: al ser un finetune de 2B sobre un base Apache-2.0 con codigo y datos reproducibles en Metrix187/wag, sirve como punto de partida documentado para otras voces o idiomas.
- Ejecucion en entornos donde la context window larga es util para arrastrar historia de conversacion o documentos largos, siempre que se controle explicitamente el parametro de contexto para no reservar los 400.000 tokens completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un harness de evaluacion propio (`eval.py` en el repositorio Metrix187/wag) que puntua ayuda y voz por separado, pero no se han incluido en la informacion proporcionada los valores numericos de esa evaluacion ni resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial de la model card; el repo pesa 7,7 GB y ofrece GGUF Q4_K_M y Q8_0, ademas de safetensors en bfloat16.
- El aviso de la informacion recomienda no inferir tamano de pesos ni VRAM a partir del recuento de parametros sin verificar; cualquier estimacion debe hacerse midiendo los ficheros concretos.
- GPU recomendadas: no disponible en la informacion proporcionada (no hay recomendaciones de A100, H100 o RTX 4090 por parte del autor).
- Encaje en GPU de consumo: no disponible de forma explicita; el autor recomienda `wag-q4_k_m.gguf` como opcion principal y `wag-q8_0.gguf` solo "si tienes espacio", lo que implica una huella menor para Q4 y mayor para Q8.
- Opciones de despliegue: llama.cpp (`llama-cli -m wag-q4_k_m.gguf -c 8192 -sys "..."`), LM Studio, Ollama, transformers con `AutoProcessor` y `AutoModelForImageTextToText`, vLLM (se menciona su comportamiento de truncado de distribucion) y SillyTavern como front-end.
- Precaucion de memoria: el autor advierte de que el contexto entrenado es de 400.000 tokens y llama.cpp intentara asignarlo entero si no se pasa `-c` de forma explicita.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| wag-2b | 2B (nominal) | 400.000 tokens | safetensors, GGUF Q4_K_M y Q8_0 | wtfpup-1.0 | Finetune de chat y rol de Qwen/Qwen3.5-2B |
| Qwen/Qwen3.5-2B | 2B (nominal) | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Modelo base, sin la voz de personaje |
| wag-4b | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Version mas nueva del mismo autor, enlazada desde la model card |

No se dispone de datos de rendimiento comparativo ni de otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles (`en`); no se declara soporte de castellano ni de otros idiomas, y los datasets de entrenamiento son exclusivamente en ingles.
- Licencia no estandar: wtfpup-1.0 no es Apache, MIT ni Creative Commons; hay que leer el texto en el enlace del autor antes de cualquier uso comercial o redistribucion, y el modelo base mantiene su propia licencia Apache-2.0.
- Voz de personaje: el estilo esta disenado para ser playful y en minusculas; puede no ser adecuado para contextos profesionales o de atencion al cliente sin un prompt de sistema que lo module.
- Alucinacion: no se aportan datos de evaluacion de veracidad; el harness del autor mide utilidad y voz, no exactitud factual.
- Bloqueo think: la plantilla abre un bloque de etiquetas think vacio; los backends que no lo gestionen pueden mostrar o conservar ese bloque en la salida.
- Fin de secuencia: en transformers es obligatorio fijar `eos_token_id` al token `<|im_end|>`; de lo contrario el modelo puede continuar mas alla del turno del asistente.
- Muestreo: con temperaturas altas y backends sin truncado por defecto (como vLLM) el autor avisa de deriva hacia ruido; debe anadirse min_p en torno a 0.05.
- Contexto: aunque el contexto entrenado es de 400.000 tokens, reservarlo completo en llama.cpp puede agotar la memoria; hay que fijar `-c` manualmente. No se documenta la calidad de recuperacion a longitudes extremas.
- Capacidades no documentadas: no hay evidencia de soporte de tool calling, function calling, agentes multi-paso, vision real, audio ni codigo asistido; el autor declara el modelo como solo texto pese al pipeline image-text-to-text.
- Recuento de parametros: el aviso de la informacion indica que el recuento es sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.
- Uso en produccion: sin benchmarks publicos en la informacion disponible, no hay garantia de rendimiento frente a alternativas; conviene evaluar con el harness propio antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skyuu72/wag-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de codigo, datos, notebook y harness de evaluacion: https://github.com/Metrix187/wag
- Licencia WTFPUP 1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Version mas nueva (wag-4b): https://huggingface.co/skyuu72/wag-4b
- Datasets: https://huggingface.co/datasets/OpenAssistant/oasst1 y https://huggingface.co/datasets/yahma/alpaca-cleaned
- Banner del modelo: https://huggingface.co/skyuu72/wag-2b/resolve/main/wag-2b-banner.jpg
