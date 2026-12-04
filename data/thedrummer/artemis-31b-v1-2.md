# TheDrummer/Artemis-31B-v1.2

## Resumen

Artemis 31B v1.2 es un ajuste fino (fine-tune) del modelo google/gemma-4-31B-it, desarrollado por TheDrummer, un creador conocido en la comunidad de modelos de rol (roleplay) y escritura creativa. El modelo parte de los 31.273.088.876 parámetros del Gemma 4 31B instruct y se distribuye en formato safetensors (62,6 GB de repositorio), lo que lo sitúa en la categoría de modelos densos de gran tamano pensados para despliegue en GPU de gama alta o cuantizados en consumer.

El objetivo declarado del autor es mejorar la prosa, la coherencia narrativa y el seguimiento de personajes y trama respecto al Gemma 4 base, manteniendo intactas las capacidades generales del modelo original: razonamiento con modo thinking, tool calling y uso generalista. La model card recoge testimonios de probadores que destacan la fidelidad al bloque de razonamiento y la consistencia en contextos de hasta 100k tokens.

Es relevante ahora porque demuestra que los ajustes finos comunitarios sobre modelos base abiertos pueden competir, en tareas de escritura y rol, con modelos de mayor tamano, y porque mantiene el soporte de plantilla de chat de Gemma 4 en modo thinking y non-thinking. Existe una versión GGUF publicada por bartowski y un "MTP Speed Booster" del propio autor para acelerar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de google/gemma-4-31B-it) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible de forma oficial; los probadores citan uso estable a 20k-32k y un caso de 100k |
| Tipos de cuantizacion | safetensors en BF16/FP16 (repo original); GGUF disponible en bartowski/TheDrummer_Artemis-31B-v1.2-GGUF |
| Idiomas soportados | no disponible (heredados del modelo base Gemma 4) |
| Licencia | no disponible en la informacion proporcionada |
| Formato de pesos | safetensors (original); GGUF (version de terceros) |

## Arquitectura y entrenamiento

El modelo es un fine-tune sobre google/gemma-4-31B-it, por lo que conserva la arquitectura transformer densa del base, con sus mecanismos de atencion y su plantilla de chat especifica de Gemma 4, que admite modo thinking y non-thinking. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card no detalla el proceso de ajuste.

La innovacion practica documentada no esta en la arquitectura sino en el ajuste: el autor publica un "MTP Speed Booster" (Artemis-31B-v1.2-MTP) que acelera la inferencia, presumiblemente mediante decodificacion especulativa con cabezas de prediccion multi-token, aunque advierte que puede afectar a las respuestas. Tambien se enlazan hojas de samplers colaborativos, lo que indica que el ajuste es sensible a los parametros de muestreo.

## Capacidades

- Generacion de texto y escritura creativa: prosa narrativa y dialogo orientados a ficcion y roleplay, con mejora reportada frente al Gemma 4 base.
- Razonamiento con modo thinking: el bloque de razonamiento extrae detalles relevantes y la respuesta final se mantiene fiel a el, segun los probadores.
- Seguimiento de contexto largo: consistencia de personajes y trama citada a 20k-32k tokens y un caso limpio a 100k.
- Tool calling / function calling: conservado del modelo base; un probador confirma que las llamadas a herramientas siguen funcionando.
- Uso generalista: mantiene capacidades de proposito general del Gemma 4 31B instruct.
- Modo non-thinking: disponible mediante la plantilla de Gemma 4.
- Multilingue: no confirmado en la informacion disponible; depende del modelo base.

## Casos de uso

- Roleplay y ficcion interactiva: el modelo esta ajustado especificamente para conversaciones multi-turno con personajes consistentes, con seguimiento de detalles a 20k-32k tokens, lo que reduce la necesidad de regenerar o editar respuestas.
- Escritura creativa asistida: generacion de prosa y dialogo con estilo mas humano que el base, util para borradores de narrativa, guiones o dialogos de videojuegos.
- Agentes conversacionales con memoria larga: su adherencia al escenario en contextos extensos lo hace adecuado para asistentes que deben recordar hechos de conversaciones anteriores.
- Pipelines con tool calling: al conservar las llamadas a funciones del base, puede integrarse en flujos que consultan APIs o ejecutan acciones estructuradas.
- Simulacion de personajes para pruebas de UX: util para validar sistemas de dialogo o motores de juegos narrativos con interlocutores sinteticos coherentes.
- Generacion con modo thinking para tareas que requieren razonamiento trazable: el bloque de pensamiento permite auditar el razonamiento antes de la respuesta final en escenarios de analisis narrativo o planificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye testimonios cualitativos de probadores (comparaciones subjetivas con GLM 5.1 y otros ajustes de Gemma 4), sin metricas numericas tipo MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 62 GB solo para pesos, mas overhead de KV cache; requiere GPU de 80 GB (A100, H100) o multi-GPU.
- Cuantizacion GGUF: la version de bartowski permite Q4/Q5/Q6/Q8; en Q4 el modelo ronda los 18-20 GB, viable en RTX 4090 (24 GB) con contexto moderado.
- Consumer GPU: cabe en RTX 4090 y GPUs de 24 GB en cuantizaciones Q4/Q5; en Q3 un probador reporta unos 5 tokens/s en hardware no especificado.
- Despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors en GPU de datacenter; el MTP Speed Booster puede usarse para acelerar la decodificacion.
- Latencia y throughput: no disponibles de forma oficial; el unico dato es el reporte cualitativo de ~5 t/s en una configuracion cuantizada no detallada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artemis 31B v1.2 | 31,3B denso | no disponible (uso estable 20k-32k reportado) | Fine-tune de rol y escritura sobre Gemma 4 31B | no disponible | HF (safetensors) y GGUF (bartowski) |
| google/gemma-4-31B-it | 31B denso | el del modelo base | Instruct generalista | la del modelo base | HF |
| GLM 5.1 | no disponible | no disponible | Generalista de mayor tamano | no disponible | citado en testimonios, sin datos verificables |

La comparacion con GLM 5.1 procede unicamente de opiniones de probadores recogidas en la model card y no de benchmarks; no debe tomarse como dato objetivo.

## Limitaciones y advertencias

- Sesgos: no documentados; al heredar el base Gemma 4, arrastra los sesgos de sus datos de entrenamiento, no evaluados en esta ficha.
- Alucinacion: riesgo presente como en cualquier LLM; el modo thinking reduce pero no elimina respuestas inventadas.
- Contexto e idioma: la longitud de contexto oficial no esta publicada; los datos de uso a 20k-32k y 100k son reportes cualitativos de terceros. El soporte multilingue no esta confirmado.
- Licencia: no disponible en la informacion proporcionada; es imprescindible verificar los terminos de Gemma 4 y del autor antes de uso comercial.
- Samplers: el autor advierte que puede requerir ajuste de parametros de muestreo; los valores por defecto pueden dar resultados inconsistentes.
- MTP Speed Booster: el propio autor indica que puede afectar a las respuestas; no usar en produccion sin validacion.
- Uso generalista: aunque se conserva, el ajuste esta orientado a rol y escritura; para tareas tecnicas conviene comparar con el base.

## Enlaces

- Modelo original: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- GGUF (bartowski): https://huggingface.co/bartowski/TheDrummer_Artemis-31B-v1.2-GGUF
- MTP Speed Booster: https://huggingface.co/TheDrummer/Artemis-31B-v1.2-MTP
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Discord del autor (BeaverAI): https://discord.gg/BeaverAI
- Patreon del autor: https://www.patreon.com/TheDrummer
- Enlaces del autor: https://linktr.ee/thelocaldrummer
- API serverless (Kitani): https://kitani.ai/
- Hojas de samplers colaborativos: https://docs.google.com/spreadsheets/d/1wil6YEHTnQP3DO9EF35ImQMY3lbmRt5_ns-LJavUqwQ
- Formulario para compartir samplers: https://docs.google.com/forms/d/e/1FAIpQLSfeiOeLbNt-xc8tr0BopJ4KawMm3YrLGD5mYLjZqg8ehl35BQ/viewform
