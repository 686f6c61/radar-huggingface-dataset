# shpongleholic/Qwen4-35B-A3B-Guillotine-160E-GGUF

## Resumen

Qwen4-35B-A3B-Guillotine-160E-GGUF es una version "podada" fisicamente del modelo Qwen4-35B-A3B en cuantizacion UD-IQ4_XS, publicada por el usuario shpongleholic. La poda reduce el numero de expertos activos por capa MoE de 256 a 160 (un -37.5%), recortando el fichero principal de pesos de 20.52 GB a 13.73 GB y mejorando el rendimiento de generacion del modelo original segun el autor. Se distribuye en formato GGUF v3, orientado a inferencia local con llama.cpp, Ollama, LM Studio o PolyStrata.

La tecnica empleada, llamada GGUF Guillotine, opera directamente sobre los bytes del GGUF sin re-cuantizacion ni fine-tuning, de modo que los pesos restantes conservan la precision original. La version v2 (actual) amplia la calibracion a siete dominios que incluyen codigo HTML/CSS/JS y tool calling multi-paso, dos areas que fallaban en la version v1. La ficha cubre una propuesta practica para ejecutar un modelo MoE de ~35 mil millones de parametros en GPUs de consumo de 8-16 GB.

El modelo hereda idiomas y licencia del modelo base (Qwen4-35B-A3B de Alibaba, aunque las etiquetas solo declaran ruso e ingles), y su pipeline es text-generation con soporte conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), podada a 160 expertos por capa (de 256) |
| Parametros totales | ~35B (modelo nominal); 43.987.044.224 segun metadatos del Hub |
| Parametros activos | No disponible (la nomenclatura A3B indica ~3B activos) |
| Longitud de contexto | 32.768 tokens (ejemplo de ejecucion con -c 32768) |
| Tipos de cuantizacion | UD-IQ4_XS (4 bits, imatrix) |
| Idiomas soportados | Ruso, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF v3 (split en 2 ficheros) |

## Arquitectura y entrenamiento

Se trata de un transformer con capas de mezcla de expertos (MoE). El autor no ha reentrenado el modelo: parte de una cuantizacion UD-IQ4_XS de Qwen4-35B-A3B y aplica una poda fisica de expertos por capa (de 256 a 160) mediante slicing directo sobre el fichero GGUF, sin re-cuantizar ni aplicar fine-tuning. Segun la model card, el proceso conserva el 0% de perdida por re-cuantizacion.

La seleccion de expertos a conservar se decide mediante un perfil de importancia (`.prof`) generado con un corpus de calibracion de 7 dominios y 34.458 tokens, que incluye codigo Python, HTML/CSS/JS, tool calling real multi-turno y texto en ruso. Se usa un parametro `max_protect = 0.55` y un suelo generalista de `0.15`. El resultado es un `keep_plan` por capa (fichero `.guillotine.json`) que documenta los IDs exactos de expertos supervivientes, de modo que la poda es reproducible.

El modelo se reparte en dos GGUF: uno de 13.73 GB con el nucleo pruneado (160 expertos/capa) y otro de 11.52 GB con la tabla Engram/PLE intacta, que se lee bajo demanda desde disco. El autor no documenta el proceso original de entrenamiento de Qwen4-35B-A3B (tokens, composicion del dataset, RLHF/DPO), por lo que esa informacion no esta disponible en esta ficha.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Razonamiento con modo "thinking" (etiquetas think), verificado en 5/5 pruebas de logica segun el autor.
- Generacion de codigo Python ejecutable, verificado en 5/5 tests unitarios.
- Generacion de aplicaciones web de un solo fichero (HTML + CSS + JS), verificada con Tetris y Ping-Pong sin bucles.
- Tool calling / function calling multi-paso verificado en 2 y 3 pasos (list_dir, read_file, edit_file, run_command), con 5/5 PASS.
- Razonamiento agéntico multi-paso.
- Soporte conversacional (plantillas Jinja via --jinja).
- Cuantizacion agresiva con imatrix que permite ejecutar el modelo en GPUs consumer de 8 GB.

## Casos de uso

- Inferencia local en GPU consumer: con 13.73 GB de nucleo pruneado en IQ4_XS, el modelo cabe en una RTX 4090 (24 GB) completo, o en una RTX 3060/4060 Ti de 16 GB, o parcialmente en una RTX 2060 Super de 8 GB + 32 GB de RAM. Apropiado para despliegues sin servidor en la nube.
- Asistentes de programacion integrados: genera Python ejecutable y aplicaciones HTML/CSS/JS de un solo fichero, con soporte de tool calling que permite construir agentes que editan ficheros y ejecutan comandos.
- Agentes locales para tareas de sistema: el autor valida tool calls en 2 y 3 pasos sobre funciones tipo list_dir/read_file/edit_file/run_command, utiles para agentes de automatizacion en escritorio.
- Atencion al cliente en ruso o ingles: el modelo conserva capacidades conversacionales multilingues (es/en) y plantilla de chat compatible con llama.cpp, apto para despliegues privados en instalaciones sin conexion.
- Evaluacion de tecnicas de pruning en MoE: el fichero `.guillotine.json` y el `.prof` documentan el plan de poda, lo que permite reproducir el proceso y comparar el impacto frente al modelo original con la misma configuracion de hardware.
- Prototipos de investigacion en entornos con VRAM limitada: sirve como banco de pruebas para estudiar el efecto de reducir expertos activos por capa en modelos MoE, con tests concretos (codigo, logica, tool calling, HTML) incluidos en la model card.

## Benchmarks y rendimiento

Datos publicados por el autor sobre RTX 2060 Super 8 GB + 32 GB DDR4 + SATA SSD:

| Modelo | Nucleo | Tiempo de carga | RAM expertos | Lossless medio / pico | Python (`exec`) | Logica (think) | Tool Calling (2+3 pasos) | HTML+JS |
|---|---:|---:|---:|---:|:---:|:---:|:---:|:---:|
| UD-IQ4_XS original (256E) | 20.52 GB | 53.5 s | 14.7 GB | 51.0 / 62.8 t/s | 5/5 | 5/5 | PASS | PASS |
| Guillotine 160E v1 | 13.73 GB | 31.5 s | 8.0 GB | 61.7 / 76.9 t/s | 5/5 | 5/5 | FAIL | Loopeado |
| Guillotine 160E v2 | 13.73 GB | 32.2 s | 8.0 GB | 61.7 / 76.9 t/s | 5/5 | 5/5 | 5/5 | 0 loops |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son pruebas de evaluación cualitativa y de rendimiento del autor, no comparaciones con otros modelos publicadas por terceros.

## Requisitos de hardware

- VRAM para inferencia: nucleo pruneado de 13.73 GB en IQ4_XS. La tabla Engram/PLE de 11.52 GB se lee bajo demanda desde SSD y no consume VRAM si se usa `-ot per_layer_token_embd=CPU`.
- Cabe integro en GPUs de 16 GB o mas (RTX 4070 Ti Super, RTX 4080, RTX 4090, A100 40/80 GB, H100).
- En RTX 2060 Super 8 GB + 32 GB RAM: ~8 GB de expertos en RAM, ~14.7 GB para el modelo original, ~8 GB tras la poda.
- Despliegue: llama.cpp (llama-server), PolyStrata, LM Studio y Ollama, segun el autor.
- Rendimiento medido: 61.7 t/s de media y 76.9 t/s pico (lossless) en RTX 2060 Super 8 GB con 32 GB DDR4 y SSD SATA, un +21% frente al modelo original (51.0/62.8 t/s).
- Notas de configuración: cargar el `.prof` v2 incluido con PolyStrata, y no usar `--tail-skip` en despliegues de calidad. Con llama-server: `-ngl 99 -fa on -c 32768 --jinja -ot per_layer_token_embd=CPU`.

## Comparativa con modelos similares

| Modelo | Nucleo | Expertos/layer | Contexto | Lossless t/s (mismo HW) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Qwen4-35B-A3B UD-IQ4_XS original | 20.52 GB | 256 | 32K | 51.0/62.8 | Apache-2.0 | Hub (unsloth) |
| Guillotine 160E v2 | 13.73 GB | 160 | 32K | 61.7/76.9 | Apache-2.0 | Hub (shpongleholic) |
| Otros modelos MoE podados | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo existe comparacion directa con el modelo base y con la version v1 del mismo proyecto, ya que el autor no documenta comparativas con otros modelos MoE pruneados.

## Limitaciones y advertencias

- La poda es una modificacion no oficial: la calidad en dominios no cubiertos por el corpus de calibracion (codigo, tool calling, HTML/CSS/JS, ruso) no esta verificada mas alla de las pruebas del autor.
- El modelo original de Qwen4-35B-A3B no ha publicado en esta ficha sus datos de entrenamiento, sesgos conocidos ni comportamiento con contexto largo, por lo que no se pueden listar.
- Idiomas declarados: solo ruso e ingles. Otros idiomas, incluido el castellano, no estan verificados.
- En modo PolyStrata, usar `--tail-skip` junto con la poda puede provocar texto incoherente segun la model card.
- Usar un `.prof` de 256 expertos (sin podar) con el modelo podado invalida la seleccion de expertos y puede degradar el rendimiento.
- El sistema de ecosistema GGUF-Guillotine no esta ampliamente auditado; la model card enlaza a un canal de YouTube y Telegram del autor, no a documentacion revisada por terceros.
- Licencia Apache-2.0 compatible con uso comercial, pero el usuario debe revisar la licencia del modelo base (Qwen4-35B-A3B) y los terminos del repositorio `unsloth/Qwen4-35B-A3B-GGUF`.
- Los benchmarks publicados son cualitativos (5/5 PASS, 0 loops) y no constituyen evaluaciones estandarizadas como MMLU o HumanEval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shpongleholic/Qwen4-35B-A3B-Guillotine-160E-GGUF
- Modelo base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio GGUF Guillotine: https://github.com/disneyyensid6-cmyk/gguf-guillotine
- Video de benchmarks: https://youtu.be/Io_T2bCchyg
- Canal Telegram del autor: https://t.me/ai_svalka
