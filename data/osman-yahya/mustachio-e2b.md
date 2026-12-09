# osman-yahya/mustachio-e2b

## Resumen

mustachio-e2b es un ajuste fino mediante LoRA del modelo multimodal google/gemma-4-E2B-it, especializado exclusivamente en invocar las 15 herramientas de la aplicación "feast" en el formato nativo de tool calling de Gemma 4. Lo desarrolla el usuario osman-yahya y se distribuye como bundle LiteRT-LM cuantizado para ejecución on-device, con un tamaño de 2,86 GB (o 2,37 GB en su variante recortada). Se trata, por tanto, de un modelo de propósito muy concreto: no es un chat generalista, sino un componente de agente para una app móvil concreta.

El modelo deriva del checkpoint QAT móvil Gemma 4 E2B, de ahí la nomenclatura "E2B" (effective 2B). Mantiene el vocabulario completo de 262.144 tokens en su versión íntegra y ofrece una variante "trim" que elimina el 27,7% de las filas de embeddings para reducir el peso descargable en 490 MB sin alterar las respuestas. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia radica en dos aspectos: demuestra un patrón de despliegue on-device con LiteRT-LM para tool calling en producción, y documenta con rigor una técnica de poda de vocabulario (basada en frecuencia sobre 3.500 millones de caracteres de turco e inglés) verificada empíricamente sobre 814 turnos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 E2B), ajuste LoRA para tool calling |
| Parametros totales | no disponible (modelo base E2B, "effective 2B") |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 block-wise (block size 32), int8 en la proyeccion de embeddings por capa, activaciones float (`gemma4_mixed48_b32`) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 (licencia Gemma 4 del modelo base) |
| Formato de pesos | LiteRT-LM bundle (`.litertlm`) |
| Tamano del bundle | 2,86 GB (completo) / 2,37 GB (trim) |
| Vocabulario | 262.144 tokens (completo) / 189.433 filas retenidas en trim (72,3%) |
| Modalidad | solo texto (sin backend de vision ni audio) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un checkpoint cuantizado con QAT (quantization-aware training) orientado a despliegue móvil. Sobre esa base se aplica un ajuste fino LoRA para que el modelo emita llamadas a las 15 herramientas de la app feast en el formato nativo de tool calling de Gemma 4, y para que responda a los resultados de las herramientas con frases cortas adoptando la persona "Mustachio". El entrenamiento se limita a ese dominio: la model card indica explícitamente que el modelo solo funciona bien con el prompt, las declaraciones de herramientas y el código de guarda de la app feast.

La innovación técnica destacable no está en el entrenamiento sino en la variante trim. Tres tablas del bundle (embeddings de token, embeddings por capa y capa de salida) tienen una fila por cada uno de los 262.144 tokens y suman el 62% del archivo. El autor seleccionó las 189.433 filas (72,3%) usadas por texto turco e inglés contando 3.500 millones de caracteres de Wikipedia, subtítulos de cine, reseñas, tuits y Reddit en ambos idiomas, y cerró el conjunto bajo las fusiones del tokenizador. Cada fila conservada se copia bit a bit, no se toca ningún peso del transformer y los ids de token se mantienen porque cada tabla queda detrás de un gather de 262.144 entradas. El tokenizador ya no puede producir un token eliminado (se redivide en piezas menores) y el modelo no puede emitirlo (su logit queda fijado en -1e4).

## Capacidades

- Tool calling en el formato nativo de Gemma 4 para las 15 herramientas de la app feast.
- Manejo de turco tal como se escribe, incluidas frases mixtas turco/inglés.
- Respuesta a resultados de herramientas en frases cortas con la persona "Mustachio".
- Generación de texto solo en turco e inglés; acepta otros alfabetos (chino, árabe, cirílico) pero los divide en tokens de nivel de byte y no fue medido en ellos.
- Sin capacidades de visión ni audio: el bundle es solo texto y la model card advierte de no solicitar esos backends.
- No es un modelo de chat generalista ni un asistente de razonamiento o código de propósito amplio.

## Casos de uso

- Asistente de la app feast: el modelo interpreta la petición del usuario en turco o inglés y emite la llamada a la herramienta correcta (buscar plato, filtrar por ingrediente, consultar disponibilidad) en el formato nativo de Gemma 4, que el runtime de la app ejecuta.
- Conversación multi-turno con resultados de herramientas: tras ejecutar una llamada, el modelo recibe el resultado y responde en una o dos frases con la persona Mustachio, cerrando el bucle de agente dentro de la app.
- Despliegue on-device en móvil: el bundle LiteRT-LM de 2,37 GB en su variante trim cabe en el almacenamiento de un teléfono de gama media-alta y se ejecuta con `pip install litert-lm` sin backend de visión ni audio.
- Reducción de coste de distribución: la variante trim recorta 490 MB de descarga y 100 MB de memoria residente (1.779 MB frente a 1.879 MB tras una respuesta de 160 tokens con 4 hilos de CPU) manteniendo respuestas idénticas, lo que abarata la actualización de la app.
- Prototipado de agentes de dominio cerrado: sirve como referencia de cómo ajustar un Gemma 4 E2B con LoRA para un conjunto fijo de herramientas y validar el pipeline completo (prompt, declaraciones, guardas) antes de escalar a más herramientas.
- Evaluación de técnicas de poda de vocabulario: el modelo documenta un método reproducible de recorte de embeddings verificado sobre 814 turnos, útil para equipos que quieran aplicar la misma técnica a otros modelos Gemma 4.
- Inferencia en CPU de escritorio para pruebas: con 4 núcleos fijados decodifica a 10,2-10,3 tok/s, suficiente para probar el comportamiento del agente en CI sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta métricas de despliegue y de equivalencia entre variantes.

| Metrica | Completo | Trim |
|---|---|---|
| Tamano del bundle | 2.862 MB | 2.372 MB |
| Cache XNNPack escrita en la primera carga | 1.310 MB | 1.247 MB |
| Memoria residente tras respuesta de 160 tokens (4 hilos CPU) | 1.879 MB | 1.779 MB |
| Decodificacion (mediana de 8 respuestas, 4 nucleos fijados, CPU de escritorio) | 10,2 tok/s | 10,3 tok/s |
| Respuestas identicas en 814 turnos retenidos (257 por suite, con y sin guarda, mas 300 de dev) | 814/814 | 814/814 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica GPU; el runtime LiteRT-LM está pensado para CPU.
- Memoria residente: 1.879 MB (completo) o 1.779 MB (trim) tras una respuesta de 160 tokens con 4 hilos de CPU.
- Almacenamiento: 2,86 GB o 2,37 GB para el bundle, más 1,31 GB o 1,25 GB de caché XNNPack escrita en la primera carga.
- GPU recomendadas: no disponible; no se documenta despliegue en GPU.
- Cabe en consumer GPU: no aplica; el objetivo es ejecución on-device y en CPU de escritorio.
- Opciones de despliegue: `pip install litert-lm` con el bundle `.litertlm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,2 tok/s (completo) y 10,3 tok/s (trim) en decodificación, mediana de 8 respuestas con 4 núcleos fijados en CPU de escritorio.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. La comparación se limita a características estructurales frente al modelo base.

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| mustachio-e2b | E2B (no disponible) | no disponible | LiteRT-LM int4 | Apache 2.0 | Tool calling de dominio cerrado (feast) |
| google/gemma-4-E2B-it | E2B (no disponible) | no disponible | checkpoint QAT móvil | Gemma 4 / Apache 2.0 | Chat generalista multimodal |
| mustachio-e2b-trim | E2B (no disponible) | no disponible | LiteRT-LM int4, vocabulario podado | Apache 2.0 | Igual que mustachio-e2b con 490 MB menos |

## Limitaciones y advertencias

- El modelo solo funciona bien con el prompt, las declaraciones de herramientas y el código de guarda de la app feast; no debe usarse como chat generalista.
- Solo está medido en turco e inglés. Otros alfabetos se aceptan pero se dividen en tokens de nivel de byte y no se evaluaron.
- La variante trim pierde el 27,7% del vocabulario: el 16,3 por millón de tokens de texto retenido que usaba un token eliminado se redivide en piezas menores, lo que puede degradar ligeramente la tokenización de texto poco frecuente.
- No se han publicado evaluaciones de sesgo, alucinación ni robustez; al ser un ajuste LoRA de dominio cerrado, el riesgo de llamadas a herramientas incorrectas o de respuestas inventadas sobre resultados no está cuantificado.
- El bundle es solo texto: solicitar un backend de visión o audio no está soportado.
- La licencia Apache 2.0 se hereda del modelo base, pero la model card enlaza la licencia Gemma 4; conviene revisar los términos de esa licencia antes de uso comercial.
- El modelo tiene 53 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No se documentan la longitud de contexto, el número exacto de parámetros ni los datos de entrenamiento (volumen de tokens, composición, uso de RLHF/DPO).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/osman-yahya/mustachio-e2b
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Runtime LiteRT-LM: `pip install litert-lm` (no se proporciona URL en la información disponible)
