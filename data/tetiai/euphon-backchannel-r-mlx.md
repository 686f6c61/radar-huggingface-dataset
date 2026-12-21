# tetiai/euphon-backchannel-r-mlx

## Resumen

Euphon Backchannel-R para MLX es la version optimizada para Apple silicon de Euphon Backchannel-R 1.0, un clasificador de texto de 60,96 millones de parametros disenado para decidir que reaccion de "escucha activa" (backchannel) debe emitir un agente de voz tras lo que el usuario acaba de decir. El modelo lee el texto acumulado de la conversacion y devuelve una de 14 reacciones posibles (por ejemplo, empatia) en 98 idiomas, integrándose en sistemas de turn-taking conversacional.

Lo desarrolla tetiai y se publica bajo licencia Apache 2.0, con pesos en formato MLX safetensors en tres precisiones (16, 8 y 4 bits). Su relevancia actual radica en que resuelve un problema muy especifico de los agentes de voz: cuando interrumpir o responder con un "mm-hmm" o un comentario breve sin pisar al hablante, de forma multilingue y con latencias de decenas de milisegundos en hardware de consumo.

El modelo es un fine-tune de mmBERT-small (MIT) y se distribuye como paquete Python (`euphon-backchannel-r`) mas pesos MLX, de modo que la logica de manejo de texto, la regla "careful" y la reaccion tardia residen en el paquete y solo la red neuronal se ejecuta en MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de mmBERT-small, encoder tipo transformer) |
| Parametros totales | 60.963.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16 bits (model.safetensors, 121,9 MB), 8 bits (68,7 MB), 4 bits (38,2 MB) |
| Idiomas soportados | 98 idiomas (etiqueta multilingual) |
| Licencia | Apache 2.0 (modelo base mmBERT-small bajo MIT) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de mmBERT-small, un encoder multilingue tipo transformer, y se ha ajustado para una tarea de clasificacion de texto con 14 clases de reaccion de escucha. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esa informacion se remite a la model card del modelo original `tetiai/euphon-backchannel-r`.

La innovacion practica de esta variante es la portabilidad a Apple silicon: los pesos se han convertido a MLX y se ofrecen en tres precisiones con verificacion de equivalencia frente al modelo en coma flotante. Segun la model card, en 60 textos de test retenidos la reaccion coincide al 100 % en las tres precisiones; en macOS 15 sobre los 65 textos cortos de `reference.json` la coincidencia es del 100 % en 16 y 8 bits y del 89 % en 4 bits, con latencias de 42, 25 y 10 ms por texto respectivamente.

## Capacidades

- Clasificacion de texto en 14 clases de reaccion de backchannel (escucha activa) para agentes de voz.
- Procesamiento incremental: el objeto `reactor` acepta un contexto inicial (`start`) y texto adicional (`push`) antes de emitir la reaccion (`react`).
- Soporte multilingue en 98 idiomas.
- Integracion con reglas de turn-taking: la regla "careful" y la reaccion tardia se gestionan en el paquete `euphon-backchannel-r`.
- Ejecucion nativa en Apple silicon mediante MLX, con cuantizacion a 4 y 8 bits.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes multi-paso ni vision.

## Casos de uso

- Agentes de voz en atencion al cliente: el clasificador decide si emitir una reaccion breve de empatia o confirmacion mientras el usuario habla, mejorando la naturalidad del turn-taking sin interrumpir.
- Asistentes conversacionales multilingues: al cubrir 98 idiomas, un mismo despliegue puede gestionar usuarios en distintos idiomas sin modelos separados por lengua.
- Sistemas de transcripcion en tiempo real: integrado tras un ASR, el modelo recibe el texto parcial acumulado y sugiere backchannels apropiados con latencias de 10-42 ms en Mac.
- Aplicaciones de salud o soporte emocional: la clase de empatia permite detectar momentos en los que el usuario comparte una situacion delicada (por ejemplo, una hospitalizacion) y responder en consecuencia.
- Prototipado en portatiles Apple: al caber en 38-122 MB y ejecutarse en MLX, permite desarrollar y validar pipelines de voz localmente sin GPU dedicada.
- Evaluacion de calidad conversacional: usar las 14 clases como etiquetas para analizar grabaciones y medir la frecuencia y adecuacion de los backchannels en un corpus.

## Benchmarks y rendimiento

| Metrica | 16 bits | 8 bits | 4 bits |
|---|---|---|---|
| Coincidencia con el modelo original (60 textos retenidos, MLX en Linux) | 100 % | 100 % | 100 % |
| Coincidencia en `reference.json` (65 textos, macOS 15) | 100 % | 100 % | 89 % |
| Latencia por texto (macOS 15, GitHub Actions) | 42 ms | 25 ms | 10 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 121,9 MB en 16 bits, 68,7 MB en 8 bits y 38,2 MB en 4 bits de pesos; el consumo total es minimo y cabe en cualquier equipo.
- GPU recomendadas: Apple silicon (M1 o superior) es el objetivo principal por el uso de MLX; no se requiere GPU dedicada.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple silicon; en Linux se ha verificado MLX con los mismos resultados de coincidencia.
- Opciones de despliegue: MLX (`load_reactor()` del paquete `euphon-backchannel-r`), con descarga de pesos via `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 42, 25 y 10 ms por texto en 16, 8 y 4 bits respectivamente (medido en macOS 15 sobre GitHub Actions).

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Se trata de un clasificador especializado de backchannel conversacional, una categoria muy nicho sin alternativas publicas conocidas en los datos disponibles.

## Limitaciones y advertencias

- Es un clasificador de 14 clases, no un modelo generativo: no puede producir respuestas libres ni razonamiento.
- La cuantizacion a 4 bits reduce la coincidencia con el modelo original al 89 % en el conjunto de referencia, frente al 100 % en 8 y 16 bits.
- La model card no detalla sesgos, datos de entrenamiento ni evaluacion por idioma; el rendimiento en los 98 idiomas declarados puede variar y no esta cuantificado.
- La logica de turn-taking (regla "careful", reaccion tardia) depende del paquete `euphon-backchannel-r`, por lo que el comportamiento completo no esta contenido solo en los pesos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base mmBERT-small es MIT y debe respetarse su aviso (`THIRD_PARTY_NOTICES.md`).
- Las mediciones de latencia y coincidencia se han realizado en entornos concretos (macOS 15 en GitHub Actions, MLX en Linux) y pueden no trasladarse a otros hardware o versiones.

## Enlaces

- Hugging Face: https://huggingface.co/tetiai/euphon-backchannel-r-mlx
- Modelo base: https://huggingface.co/tetiai/euphon-backchannel-r
- Paquete PyPI: https://pypi.org/project/euphon-backchannel-r/
