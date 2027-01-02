# sheldonrobinson/tinyteapot-ct2-int8-float16

## Resumen

TinyTeapot CT2 int8_float16 es una exportación a CTranslate2 del modelo `teapotai/tinyteapot`, un modelo de pregunta-respuesta con anclaje en contexto (grounded QA) y RAG de aproximadamente 77 millones de parámetros, destilado a partir de TeapotLLM. Lo publica el usuario sheldonrobinson y está pensado para ejecución en dispositivos de bajos recursos, con un peso de unos 0,1 GB en el repositorio.

La arquitectura subyacente es un encoder-decoder T5 (concretamente, un fine-tune de `google/flan-t5-small`) convertido con `ct2-transformers-converter` (CTranslate2 4.9.5) en cuantización `int8_float16`. El objetivo del modelo es responder de forma breve y fiel a un contexto proporcionado, con una cadena de rechazo explícita cuando la información no está en el contexto.

Su relevancia radica en que ofrece una alternativa muy ligera (decenas de MB) para pipelines de RAG y extracción de información en CPU, con licencia MIT y sin dependencias de GPU. La exportación corrige además un detalle crítico de conversión: activa `add_source_eos: true` en `config.json` para que CTranslate2 añada automáticamente el token `</s>` al final de la entrada del encoder, evitando que el modelo rechace preguntas con respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder), fine-tune de `google/flan-t5-small` |
| Parametros totales | ~77 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8_float16 (esta variante); también int8, int8_bfloat16, bfloat16 y float32 en otros repos |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (no safetensors ni GGUF); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un T5 seq2seq estándar (encoder-decoder) derivado de `google/flan-t5-small`, con ~77 M de parámetros. La versión publicada aquí no introduce cambios arquitectónicos respecto al modelo original `teapotai/tinyteapot`; solo se ha convertido el checkpoint a CTranslate2 con cuantización `int8_float16` y se ha ajustado `add_source_eos: true` en la configuración para preservar el comportamiento del tokenizador de Transformers (que añade `</s>` al final de la secuencia de entrada del encoder).

El modelo original fue destilado a partir de TeapotLLM y está entrenado para pregunta-respuesta anclada en contexto, extracción de información y resumen. Según la model card, el entrenamiento se apoya en los datasets `teapotai/synthqa` y `teapotai/teapot-chat`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto breve y respuestas concisas orientadas a pregunta-respuesta.
- Grounded QA: responde a partir de un contexto explícito incluido en el prompt.
- RAG: pensado para integrarse en pipelines de recuperación y generación.
- Extracción de información y resumen de textos.
- Cadena de rechazo explícita cuando la respuesta no está en el contexto ("I am sorry but I don't have any information on that").
- Soporte de prompt de sistema concatenado con contexto y pregunta.
- Decodificación greedy (`beam_size=1`) que reproduce el comportamiento upstream `do_sample=False`.
- Capacidades multilingües: no disponibles; solo inglés.
- Tool calling / function calling: no disponible.
- Modo de razonamiento (etiquetas think): no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Atención al cliente basada en base de conocimiento: el modelo recibe el contexto recuperado y devuelve respuestas cortas ancladas en ese contexto, con rechazo explícito si la información no está presente, lo que reduce el riesgo de respuestas inventadas.
- Pipelines de RAG en CPU: al pesar ~74 MB y ejecutarse con CTranslate2 en CPU, encaja en entornos sin GPU o en despliegues en el borde (edge) con memoria muy limitada.
- Extracción de información de documentos: extraer campos concretos (fechas, importes, nombres) desde pasajes de texto usando el patrón contexto + pregunta + respuesta corta.
- Resumen de fragmentos: generar resúmenes breves de pasajes cortos en flujos de procesamiento por lotes.
- Asistente de soporte en aplicaciones de escritorio o móviles: inferencia local con decenas de MB de peso y sin necesidad de aceleración hardware.
- Evaluación y prototipado de sistemas RAG: útil como baseline rápido y barato para medir la calidad de la recuperación antes de escalar a modelos mayores.
- Procesamiento por lotes de alto volumen: la huella reducida permite ejecutar muchas peticiones en paralelo en CPU con decodificación greedy.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato medido; el repositorio ocupa ~0,1 GB en `int8_float16`. Al ser un modelo de ~77 M de parámetros, la inferencia puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer (incluidas RTX 3050, RTX 4060 y superiores) puede alojar el modelo sobradamente. No hay requisitos de A100 ni H100.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 1 GB de VRAM libre; también en CPU sin GPU.
- Opciones de despliegue: CTranslate2 (`ctranslate2.Translator`, no `Generator`, por ser encoder-decoder), con `device="cpu"` y `compute_type="int8"` en el ejemplo oficial. Otras variantes del repositorio permiten `int8`, `int8_bfloat16`, `bfloat16` y `float32`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| sheldonrobinson/tinyteapot-ct2-int8-float16 | ~77 M | no disponible | CTranslate2 | MIT | Export int8_float16, ~74 MB |
| teapotai/tinyteapot (upstream) | ~77 M | no disponible | Transformers (T5) | MIT | Modelo original en PyTorch |
| sheldonrobinson/tinyteapot-ct2 (float32) | ~77 M | no disponible | CTranslate2 | MIT | Export sin cuantizar, ~294 MB |
| google/flan-t5-small | ~77 M | no disponible | Transformers (T5) | Apache 2.0 | Modelo base del que deriva |
| sheldonrobinson/tinyteapot-ct2-bfloat16 | ~77 M | no disponible | CTranslate2 | MIT | Variante bfloat16, ~147 MB |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado solo en inglés y con datasets sintéticos, puede reflejar los sesgos de esos datos.
- Riesgo de alucinación: el modelo está optimizado para grounded QA, pero en preguntas límite sin respuesta clara puede ofrecer una conjetura anclada en el contexto en lugar de la cadena exacta de rechazo. La model card indica que este comportamiento es idéntico en todas las cuantizaciones y no se corrige con ajustes de decodificación.
- Alcance limitado: no está pensado para chat abierto ni escritura creativa.
- Idioma: solo inglés; no hay soporte multilingüe.
- Licencia: MIT, permisiva para uso comercial y modificación, igual que el modelo upstream.
- Caveats de producción: es imprescindible usar `ctranslate2.Translator` (no `Generator`) y mantener `add_source_eos: true` en `config.json`; con el valor por defecto (`false`) el modelo tiende a rechazar preguntas que sí tienen respuesta. El tokenizador debe cargarse con `tokenizers` desde `tokenizer.json` y CTranslate2 espera piezas de texto, no ids.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8-float16
- Modelo base: https://huggingface.co/teapotai/tinyteapot
- TeapotLLM: https://huggingface.co/teapotai/teapotllm
- Variante int8: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8
- Variante int8_bfloat16: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8-bfloat16
- Variante bfloat16: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-bfloat16
- Variante float32: https://huggingface.co/sheldonrobinson/tinyteapot-ct2
