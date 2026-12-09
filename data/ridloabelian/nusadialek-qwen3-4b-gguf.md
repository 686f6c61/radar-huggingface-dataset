# ridloabelian/nusadialek-qwen3-4b-gguf

## Resumen

NusaDialek-4B v1.0 es un modelo de generacion de texto derivado de Qwen/Qwen3-4B-Instruct-2507 mediante un ajuste fino con LoRA (r=32, alpha=64) orientado a lenguas y registros de Indonesia y el archipielago nusantaro: indonesio (id), javanes (jv), sundanes (su), minangkabau (min), banjar (ban), batak toba (bbc), bugis (bug), banjar-hulu (bjn) y bew. Lo publica el usuario ridloabelian en Hugging Face bajo licencia Apache 2.0, y su interes principal es cubrir registros de cortesia que los modelos multilingues genericos suelen ignorar, en concreto el javanes *krama inggil* y el sundanes *lemes*.

El repositorio distribuido es una cuantizacion GGUF `Q4_K_M` (2,33 GB) del modelo fusionado, mas un adaptador LoRA en GGUF `F16` (126 MB) y un `Modelfile` para Ollama. Esta pensado para ejecucion local con llama.cpp y Ollama, no para servir en infraestructura de gran escala con pesos safetensors. El modelo base Qwen3-4B-Instruct-2507 aporta la ventana de contexto larga y las capacidades de instruccion, mientras que el LoRA anade el comportamiento dialectal y de code-switching.

La relevancia actual viene de su enfoque en evaluacion sobre datos no vistos (n=400): el autor reporta mejoras medibles en traduccion (chrF++ de 34,52 a 40,36), precision en registros de cortesia (de 0,0 % a 37,5 %), cumplimiento estricto de JSON para casos de uso de pymes (de 0,0 % a 90,2 %) y QA con abstención (de 57,6 % a 68,5 %). Son cifras del propio autor, no replicadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507), ajuste fino LoRA r=32, alpha=64 |
| Parametros totales | 66.060.288 (dato de safetensors del repo; el base Qwen3-4B tiene aproximadamente 4 000 millones, no disponible el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507; el autor no la declara) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (modelo fusionado); LoRA en GGUF `F16` |
| Idiomas soportados | id, jv, su, min, ban, bbc, bug, bjn, bew |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13097); adaptador LoRA GGUF F16; `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3 en su variante Instruct de julio de 2025. Sobre esa base se aplica un adaptador LoRA con rango 32 y alpha 64, entrenado por el autor sobre un corpus dialectal nusantaro no detallado en la model card. El resultado se fusiona y se convierte a GGUF `Q4_K_M` con llama.cpp build b13097, generando el fichero standalone de 2,33 GB. Tambien se publica el adaptador LoRA sin fusionar en GGUF `F16` (126 MB), lo que permite aplicarlo sobre el base original.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado. La model card menciona un `Modelfile` con plantilla ChatML de Qwen3 y un system prompt especifico de NusaDialek, lo que sugiere que el comportamiento dialectal se refuerza tambien en inferencia mediante prompting. No se documentan innovaciones de decodificacion (especulativa, atencion lineal) propias de este derivado.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en indonesio y en nueve lenguas regionales del archipielago.
- Traduccion entre indonesio y lenguas nusantaras, con mejora reportada de chrF++ de 34,52 a 40,36 sobre datos no vistos.
- Produccion de registros de cortesia: javanes *krama inggil* y sundanes *lemes*, con precision reportada del 37,5 % (frente a 0,0 % del base).
- Code-switching controlado y salida JSON estricta para escenarios de pymes, con tasa de cumplimiento reportada del 90,2 %.
- QA con fundamento y abstención: el modelo puede declinar responder cuando la evidencia es insuficiente (68,5 % de acierto reportado).
- Soporte de conversacion multiturno mediante plantilla ChatML y `Modelfile` de Ollama.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no documentadas especificamente para este derivado; heredables del base Qwen3-4B-Instruct-2507 pero no verificadas.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Atencion al cliente en indonesio y javanes: el modelo puede mantener conversaciones multiturno con registro de cortesia adecuado (*krama inggil*) en entornos de servicio al cliente en Java, donde el trato formal es requisito social.
- Traduccion y localizacion de contenidos: traduccion de documentacion, menus o materiales divulgativos del indonesio a javanes, sundanes, minangkabau o banjar, con la mejora de chrF++ reportada sobre el base.
- Generacion de JSON para pymes: extraccion estructurada de pedidos, fichas de producto o datos de contacto en formato JSON estricto, apropiado por la tasa de cumplimiento reportada del 90,2 %.
- Asistentes de QA documental con abstención: sistemas de preguntas y respuestas sobre corpus locales que deben admitir "no lo se" cuando la evidencia no alcanza, gracias a la metrica de grounded QA + abstention del 68,5 %.
- Despliegue en hardware de consumo: al ser GGUF `Q4_K_M` de 2,33 GB, cabe en portatiles y mini-PC con GPU integrada o modesta, util para prototipos y demos locales sin coste de API.
- Educacion y preservacion linguistica: generacion de ejercicios, glosas y material didactico en lenguas regionales con registros de cortesia, aprovechando el ajuste especifico en *krama inggil* y *lemes*.
- Investigacion en dialectologia computacional: banco de pruebas para estudiar code-switching y registros de cortesia en lenguas austronesias, con la posibilidad de aplicar el LoRA F16 sobre el base para experimentos controlados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto no visto de n=400. No se han replicado de forma independiente y no se dispone de comparaciones con otros modelos en la informacion proporcionada.

| Metrica | Base (Qwen3-4B-Instruct-2507) | NusaDialek-4B v1.0 |
|---|---:|---:|
| Translation chrF++ | 34,52 | 40,36 |
| Precision en *krama inggil* y *lemes* | 0,0 % | 37,5 % |
| Code-switch UMKM JSON strict pass | 0,0 % | 90,2 % |
| Grounded QA + abstention | 57,6 % | 68,5 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion `Q4_K_M` (2,33 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3050, RTX 4060, RTX 4090, A100 y H100 funcionan sobradamente. Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna y en muchas integradas con suficiente memoria compartida.
- Opciones de despliegue: Ollama (`ollama run hf.co/ridloabelian/nusadialek-qwen3-4b-gguf:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), y cualquier runtime compatible con GGUF (LM Studio, llama-cpp-python, text-generation-webui). vLLM y TGI no estan soportados de forma nativa para este formato sin conversion a safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NusaDialek-4B v1.0 | ~4 000 M (base) | No disponible | id, jv, su, min, ban, bbc, bug, bjn, bew | Apache 2.0 | GGUF |
| Qwen3-4B-Instruct-2507 | ~4 000 M | No disponible | Multilingue amplio | Apache 2.0 | Safetensors, GGUF |
| SeaLLM (variantes regionales) | 7B-13B | No disponible | Lenguas del sudeste asiatico | No disponible | Safetensors |
| Salamandra (variantes) | 2B-7B | No disponible | Lenguas ibericas y europeas | Apache 2.0 | Safetensors, GGUF |

La comparacion directa con modelos especializados en lenguas nusantaras es limitada: la mayoria de alternativas regionales (SeaLLM, Sailor, etc.) se centran en indonesio estandar y no cubren registros de cortesia como *krama inggil* o *lemes*. Frente al base Qwen3-4B-Instruct-2507, NusaDialek mejora en las metricas dialectales reportadas pero puede degradar ligeramente el rendimiento general en tareas ajenas al dominio, algo no cuantificado en la informacion disponible.

## Limitaciones y advertencias

- Las metricas de la model card son autoinformadas por el autor sobre n=400 y no han sido replicadas de forma independiente.
- La precision en *krama inggil* y *lemes* es del 37,5 %: dos de cada tres respuestas en registro de cortesia pueden ser incorrectas, lo que desaconseja su uso sin revision humana en contextos formales.
- El ajuste fino sobre un dominio estrecho puede degradar capacidades generales del base (razonamiento, codigo, matematicas); no se han publicado evaluaciones que lo cuantifiquen.
- No se documentan sesgos especificos, pero al entrenar sobre lenguas regionales con corpus limitados es probable la infrarrepresentacion de variantes dialectales minoritarias dentro de cada lengua.
- Riesgo de alucinacion en traduccion y en generacion de JSON: la tasa de cumplimiento estricto del 90,2 % implica un 9,8 % de fallos en formato.
- La ventana de contexto efectiva no se declara; el autor no confirma si se conserva la del base o se trunca durante el ajuste.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de evaluacion independiente hace recomendable una validacion propia antes de desplegar en produccion.
- El formato GGUF esta pensado para inferencia local; para servir a escala con vLLM o TGI habria que convertir los pesos a safetensors o usar el LoRA sobre el base original.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Adaptador LoRA de origen: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-lora
- llama.cpp (runtime de conversion e inferencia): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
