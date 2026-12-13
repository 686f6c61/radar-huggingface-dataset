# Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4

## Resumen

Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 es una distribucion cuantizada del modelo de lenguaje Nanbeige4.3-33B, publicada por Xylolabs y optimizada especificamente para su ejecucion sobre aceleradores NPU Tensix de Tenstorrent. El modelo base, desarrollado por el equipo Nanbeige, es un transformer denso de 33.118.977.024 parametros orientado a generacion de texto en ingles y chino. Esta version no altera la arquitectura ni los pesos originales en su semantica, sino que aplica cuantizacion de bloque en formato bfloat4_b sobre las capas de atencion y MLP, manteniendo el resto en bf16.

La relevancia de esta ficha reside en que es una de las pocas distribuciones publicas de un modelo de 33B adaptada al stack de software de Tenstorrent (tt-metal, ttnn, tt-forge), lo que permite desplegar el modelo en hardware NPU alternativo a las GPU de NVIDIA o AMD. El repositorio ocupa 66,3 GB en total, con el conjunto empaquetado BFP4 reducido a 22,07 GB, lo que facilita su transporte y carga en memoria DRAM del acelerador.

La cuantizacion reporta una divergencia media de KL de 0,0702 frente a la version BF16, medida sobre 16.220 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible, y la model card indica explicitamente que aun no hay resultados principales sobre Blackhole (TT-QuietBox 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (family llama segun tags), base Nanbeige4.3-33B |
| Parametros totales | 33.118.977.024 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; resto en bf16; tambien referenciado bfp8 en el codigo de ejemplo |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json e index.json), empaquetado para ttnn |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-33B es un transformer denso de aproximadamente 33,1 mil millones de parametros, etiquetado en el repositorio con la familia "llama" y pipeline de text-generation. La model card de esta distribucion no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card del modelo base y no se incluye aqui.

La innovacion tecnica de esta distribucion es el pipeline de cuantizacion BFP4 desarrollado por Xylolabs (repositorio tensix-bfp-gptq v0.1.0). Se aplica block floating point de 4 bits (bfloat4_b) a las matrices de atencion y MLP, dejando el resto de tensores en bf16. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` que permiten empaquetar las matrices al formato ttnn y verificar el round-trip numerico contra los valores originales. El formato de bloque compartido reduce el peso empaquetado a 22,07 GB, con una perdida medida de KL de 0,0702 respecto a BF16.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Razonamiento general y respuesta a preguntas (el ejemplo de la model card es "What is the capital of France?").
- Inferencia sobre aceleradores Tensix de Tenstorrent mediante ttnn y tt-metal.
- Carga y ejecucion via Transformers 5.22.2 o superior con `device_map="auto"` y dtype bfloat16.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo esta empaquetado para cargarse directamente en DRAM de NPU Tensix mediante ttnn, lo que permite servir generacion de texto en hardware alternativo a GPU sin reentrenar ni reconvertir pesos.
- Prototipado en TT-QuietBox 2: aunque la model card advierte que aun no hay resultados principales en Blackhole, el repositorio incluye instrucciones para empaquetar y verificar matrices en ese entorno, util para equipos que evaluan la plataforma.
- Generacion de texto en ingles y chino: el modelo soporta ambos idiomas de forma nativa, adecuado para asistentes bilingues o pipelines de traduccion y resumen en esos dos idiomas.
- Chat conversacional con plantilla estandar: al usar `apply_chat_template`, se integra en frameworks de servido que esperan el formato de chat de la familia llama, lo que simplifica su incorporacion en APIs existentes.
- Investigacion en cuantizacion de bajo bit: la distribucion incluye metadatos por capa (quant4.json) y scripts de verificacion, lo que la convierte en una referencia practica para estudiar el impacto de BFP4 en un modelo de 33B.
- Evaluacion de calidad post-cuantizacion: la metrica de KL publicada (0,0702 sobre 16.220 posiciones) permite a equipos de ML comparar la fidelidad de esta cuantizacion frente a otras alternativas antes de adoptarla en produccion.

## Benchmarks y rendimiento

La model card solo publica la metrica de fidelidad de cuantizacion, no resultados de tareas estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Tamano empaquetado BFP4 | 22,070 GB |
| Divergencia media KL a BF16 | 0,0702 |
| Corpus de evaluacion KL | 16.220 posiciones (WikiText-2 test + Wikipedia coreano) |
| Resultados en Blackhole (TT-QuietBox 2) | no disponibles aun |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: el conjunto BFP4 empaquetado ocupa 22,07 GB, por lo que se necesita al menos esa cantidad de memoria en el acelerador, mas espacio para el grafo de ejecucion y buffers de atencion. El repo completo pesa 66,3 GB.
- GPU recomendadas: no aplica de forma nativa; el modelo esta pensado para NPU Tensix de Tenstorrent (tt-metal, ttnn, tt-forge). La carga via Transformers con `device_map="auto"` puede ejecutarse en GPU convencionales si se dispone de memoria suficiente para bf16 (aproximadamente 66 GB en bf16), pero no es el objetivo de esta distribucion.
- Cabe en consumer GPU: en bf16 no cabe en GPU de consumo; en BFP4 empaquetado (22 GB) podria caber en GPUs con 24 GB o mas, aunque el formato esta orientado a Tensix y no se garantiza su ejecucion en CUDA.
- Opciones de despliegue: Transformers 5.22.2 o superior, ttnn/tt-metal para Tensix, scripts `pack_tensix.py` y `verify_grid.py` del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-33B (base) | 33,1B | no disponible | Apache 2.0 | safetensors bf16 | Modelo original sin cuantizar |
| Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4 | 33,1B | no disponible | Apache 2.0 | safetensors BFP4 + bf16, Tensix | Esta ficha; KL 0,0702 a BF16 |
| Alternativas de 33B en formato GGUF/AWQ | no disponible | no disponible | no disponible | GGUF, AWQ | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas que permitan una comparativa de rendimiento con modelos similares.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible (KL 0,0702) frente a BF16; en tareas sensibles a la precision numerica puede degradar la calidad respecto al modelo base.
- La model card advierte que no hay resultados principales publicados en Blackhole (TT-QuietBox 2); el rendimiento en esa plataforma no esta validado.
- El modelo solo declara soporte para ingles y chino; no se garantiza calidad en otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar despliegues que dependan de ventanas largas.
- No se detallan sesgos conocidos, tasas de alucinacion ni resultados de evaluacion de seguridad; deben asumirse los del modelo base Nanbeige4.3-33B.
- La licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE del repositorio documenta los cambios realizados; conviene revisarlo antes de redistribuir.
- El formato esta orientado a Tensix; su ejecucion en CUDA no esta garantizada ni documentada.
- El modelo tiene 188 descargas y 0 likes en el momento de la ficha, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-33B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card, dentro del repositorio de Hugging Face)
