# Stella475/santos-dumont-v16c

## Resumen

Santos-Dumont v16c es un ajuste fino por QLoRA de Qwen3-14B orientado a un asistente de voz en portugués con la persona histórica de Alberto Santos-Dumont, desarrollado por Stella Tecnología (etiqueta `stella-tecnologia`). El modelo parte del checkpoint de producción sd-v2 (Qwen3 14B) y se entrenó sobre 4.107 ejemplos revisados frase a frase con hechos verificados en fuentes primarias (*My Airships*, *Dans l'air*, *L'Aérophile* 1907, *Flight* 1909, entre otras).

Su relevancia es de nicho: no es un modelo de propósito general, sino un componente de producción para un asistente de voz con tool calling nativo (formato Qwen3 / OpenAI `tools`) sobre seis herramientas concretas (`consultar_frota`, `status_sistema`, `relatorio_operacional_frota`, `agenda`, `consultar_wiki`, `hora_atual`). El repo distribuye el modelo fusionado en GGUF Q8_0 (15,7 GB) y el adaptador LoRA en PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-14B) con ajuste QLoRA (r=32, α=64) y fusión posterior |
| Parametros totales | 14B (heredados de Qwen/Qwen3-14B; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens en la configuración de producción (`-c 65536`); máxima nativa no indicada |
| Tipos de cuantizacion | Q8_0 (GGUF); el adaptador LoRA se distribuye en PEFT para remezclar |
| Idiomas soportados | Portugués (`pt`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`sd-v3lab-v16c.Q8_0.gguf`) y adaptador PEFT (`lora-v3lab-v16c/`); también safetensors (tag del repo) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-14B, un transformer denso de 14.000 millones de parámetros. El ajuste se realizó con QLoRA en configuración r=32, α=64, learning rate 5e-5, 3 épocas, longitud máxima de 1280 tokens y semilla 42, sobre 4.107 ejemplos revisados manualmente frase a frase. Los datos de entrenamiento combinan conocimiento biográfico e histórico verificado en fuentes primarias con ejemplos de tool calling y respuestas cortas aptas para síntesis de voz.

El entrenamiento se hizo en formato ChatML sin system prompt, lo que implica que el modelo no espera instrucciones de sistema. Para uso de voz se recomienda añadir al final de la pregunta una instrucción explícita de concisión ("máximo 2 frases, sin asteriscos, sin puntos suspensivos"). El modo de razonamiento extendido de Qwen3 se desactiva en producción mediante `enable_thinking: false` en los kwargs de la plantilla de chat.

## Capacidades

- Generación de texto conversacional en portugués con persona histórica fija (Alberto Santos-Dumont).
- Tool calling nativo en formato Qwen3 / OpenAI `tools`, entrenado específicamente para seis funciones: `consultar_frota`, `status_sistema`, `relatorio_operacional_frota`, `agenda`, `consultar_wiki` y `hora_atual`.
- Respuestas optimizadas para voz: el modelo reduce la longitud media de respuesta de 77 a 26 palabras respecto al checkpoint base sd-v2.
- Coherencia temporal histórica: entrenado para rechazar eventos posteriores a 1932 (año de fallecimiento de Santos-Dumont), con 100% en el test de anacronismo.
- Razonamiento aritmético básico (87% en el test congelado de 30 preguntas).
- Capacidad multilingüe limitada al portugués según la model card.

## Casos de uso

- Asistente de voz interno de Stella Tecnología: el modelo está diseñado para servir respuestas breves (26 palabras de media) con `llama-server` y una instrucción de concisión al final del turno, lo que encaja con síntesis de voz en tiempo real.
- Consulta de estado de flota: mediante la herramienta `consultar_frota` y `relatorio_operacional_frota`, el modelo puede responder preguntas operativas sobre vehículos con datos inyectados por function calling.
- Gestión de agenda: la herramienta `agenda` permite crear y consultar eventos desde voz, con el modelo actuando como capa de interpretación de la intención del usuario.
- Consulta de conocimiento histórico: la herramienta `consultar_wiki` más el ajuste biográfico permiten responder preguntas sobre aviación pionera y la vida de Santos-Dumont con hechos verificados en fuentes primarias.
- Monitorización de sistemas: con `status_sistema`, el asistente puede informar del estado de servicios internos en respuestas cortas aptas para audio.
- Atención en portugués con contexto largo: la ventana de 65.536 tokens permite mantener conversaciones multi-turno extensas o adjuntar documentación operativa sin truncar el historial.

## Benchmarks y rendimiento

Resultados publicados por el autor en su test congelado (misma métrica para los tres checkpoints, 15/12/2026):

| Prueba | original (sd-v2) | v7 | v16c |
|---|---|---|---|
| Hechos (132 respuestas) | 45% | 57% | 81% |
| Aritmética (30) | 37% | 50% | 87% |
| Herramientas (12) | 58% | 67% | 75% |
| Anacronismo (6) | 50% | 83% | 100% |
| Palabras por respuesta | 77 | 40 | 26 |

Además, el autor reporta un 97% en un comprobador de desarrollo (73 hechos, 5 muestras a temperatura 0,8) y 71/72 en decodificación voraz. No hay benchmarks públicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el GGUF Q8_0 (15,7 GB): aproximadamente 16-18 GB solo para pesos, más la caché KV. Con `--cache-type-k q8_0 --cache-type-v q8_0` y contexto de 65.536 tokens la caché añade varios GB adicionales.
- GPU recomendadas: A100 40 GB, H100, o GPUs de consumo con 24 GB (RTX 4090) si se reduce el contexto o se cuantiza más agresivamente.
- En consumer GPU: cabe en RTX 4090 (24 GB) con contexto moderado; en GPUs de 16 GB habría que bajar de Q8_0 a Q4/Q5.
- Despliegue: `llama.cpp` / `llama-server` es el runtime de producción según la model card, con `-ngl 99 -fa on` y cuantización de caché KV a q8_0. Compatible con endpoints (`endpoints_compatible` en los tags del repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Santos-Dumont v16c | 14B | 65.536 (config. prod.) | Apache 2.0 | Hugging Face (Stella475) | Ajuste LoRA sobre Qwen3-14B, solo portugués, persona y tools específicos |
| Qwen/Qwen3-14B (base) | 14B | No disponible en la ficha | Apache 2.0 | Hugging Face | Modelo generalista multilingüe; sin persona ni tools pre-entrenados |
| sd-v2 (checkpoint previo) | 14B | No disponible | Apache 2.0 | Interno de Stella Tecnología | Versión anterior; 45% en hechos frente a 81% de v16c |

## Limitaciones y advertencias

- Erra aproximadamente 1 de cada 5 hechos cuando la pregunta se sale de las formulaciones vistas en entrenamiento.
- Sin la herramienta `hora_atual`, puede inventar la fecha u hora actual; el sistema de voz debe inyectarla por reloj.
- Persona histórica: rechaza eventos posteriores a 1932, lo que impide usar el modelo para preguntas sobre hechos contemporáneos.
- Uso interno de Stella Tecnología; el autor indica explícitamente que no es un modelo de propósito general.
- Solo portugués; no hay soporte declarado de otros idiomas.
- Entrenado sin system prompt en ChatML: introducir uno puede degradar el comportamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está afinado para un dominio y conjunto de herramientas muy concretos.
- Riesgo de alucinación en tool calling si el esquema de herramientas no coincide con los seis nombres entrenados.

## Enlaces

- Hugging Face: https://huggingface.co/Stella475/santos-dumont-v16c
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
