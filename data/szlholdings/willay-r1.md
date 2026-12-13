# SZLHOLDINGS/willay-r1

## Resumen

Willay r1 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. No se trata de un modelo entrenado desde cero, sino de un ajuste fino de bajo rango que modifica el comportamiento del modelo base de 0,5 mil millones de parametros de Alibaba. El repositorio contiene los pesos del adaptador en formato safetensors junto con artefactos de trazabilidad del entrenamiento (recibos de entrenamiento, argumentos, fusion y estado). La licencia declarada es Apache 2.0 y la libreria de referencia es peft.

El modelo se presenta como un "adaptador de contrato gobernado" (governed-contract adapter) medido el 2026-09-08, entrenado sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft segun el recibo de entrenamiento incluido. La model card incluye metricas internas del autor, como una evaluacion de contrato gobernado con puntuacion 0,25 y una bateria de pruebas con resultado 3/6, pero no aporta resultados de benchmarks estandar reconocidos por la comunidad. El nombre "Willay" proviene del quechua y significa "contar, anunciar, informar", segun la propia model card.

Por su tamano (494 millones de parametros totales) y su naturaleza de adaptador sobre un modelo pequeno, Willay r1 esta orientado a experimentacion, prototipado rapido y despliegue en entornos con recursos muy limitados, no a tareas de razonamiento complejo o generacion de codigo en produccion. Su relevancia actual es limitada: se trata de un ajuste nicho con documentacion interna profusa pero escasa validacion externa, y con un numero de descargas bajo (413 en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA (PEFT) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el repositorio publica safetensors del adaptador; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el repositorio ocupa 2,0 GB |

## Arquitectura y entrenamiento

Willay r1 no es un modelo autonomo: es un adaptador de bajo rango (LoRA) que se carga sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con atencion causal estandar y 494 millones de parametros. El adaptador modifica un subconjunto de las matrices del modelo base mediante descomposiciones de rango bajo, lo que permite un ajuste ligero sin reentrenar todos los pesos. La model card indica que el repositorio es de clase MERGED y que existe un proceso de fusion documentado en merge_receipt.json, aunque no se detalla si los pesos publicados corresponden al adaptador puro o a una fusion con el modelo base.

En cuanto a los datos de entrenamiento, el recibo incluido referencia el dataset SZLHOLDINGS/szl-1-doctrine-sft, de contenido no descrito en la informacion disponible. No se especifica el numero de tokens, la composicion del corpus, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas destacables como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La informacion sobre el entrenamiento se limita a artefactos de trazabilidad (training_receipt.json, training_args.json, merge_receipt.json, status.json) cuyo contenido no se reproduce en la model card.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones de complejidad baja, limitado por el tamano del modelo (0,5 B).
- Capacidad multilingue no confirmada: la model card no declara idiomas soportados, aunque el modelo base Qwen2.5 tiene cobertura multilingue conocida.
- Soporte de tool calling / function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de pensamiento (etiquetas think): no documentado.
- Vision, audio u otras modalidades: no soportadas.
- El autor describe el adaptador como orientado a "contrato gobernado" (governed contract), un comportamiento especifico no detallado en la informacion disponible.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: el modelo puede gestionar dialogos de baja complejidad en entornos de desarrollo con recursos minimos, gracias a sus 494 millones de parametros y a su formato de adaptador PEFT facil de cargar con la libreria transformers.
- Experimentacion con ajuste fino LoRA: sirve como ejemplo practico de adaptador publicado con artefactos de trazabilidad (recibos de entrenamiento y fusion), util para equipos que quieran replicar un pipeline de PEFT documentado.
- Evaluacion de tecnicas de gobernanza de contratos: el autor publica una evaluacion especifica (governed_contract_eval) que puede interesar a quienes investiguen verificacion de comportamiento en modelos pequenos, aunque la puntuacion reportada es baja (0,25).
- Despliegue en dispositivos de borde o CPU: al tratarse de un modelo de 0,5 B, es viable ejecutarlo en hardware modesto para tareas de clasificacion, extraccion o generacion de texto breve, siempre que se acepte su calidad limitada.
- Educacion y demostraciones: adecuado para talleres o cursos sobre PEFT, safetensors y publicacion de modelos en Hugging Face, dado el volumen de metadatos y recibos incluidos en el repositorio.
- Base para experimentos de fusion de adaptadores: el merge_receipt.json y la estructura del repositorio permiten estudiar como se documenta la fusion de un LoRA con su modelo base en un flujo reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card incluye unicamente metricas internas del autor:

| Receipt | Resultado | Estado | Modelo/carril |
|---|---|---|---|
| governed_contract_eval_2026-09-08.json | 0,25 | LOCAL_MEASURED | no disponible |
| mass-battery-willay_r1_v2_trained.json | 3/6 | MEASURED | SZLHOLDINGS/willay-r1-v2-trained |
| mass-battery-willay_v2_trained.json | 3/6 | MEASURED | SZLHOLDINGS/willay-v2-trained |

Estos valores no son comparables con benchmarks publicos de la comunidad y no permiten situar el modelo frente a alternativas conocidas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en fp16 requiere aproximadamente 1 GB; en cuantizacion de 8 bits, en torno a 0,5 GB; en 4 bits, alrededor de 0,3 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. Tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM, e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con peft para cargar el adaptador; llama.cpp u Ollama requeririan conversion a GGUF, no documentada en el repositorio; vLLM y TGI son compatibles con el modelo base, pero la integracion del adaptador PEFT debe verificarse.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Willay r1 (SZLHOLDINGS) | 494 M (adaptador sobre Qwen2.5-0.5B-Instruct) | no disponible | Apache 2.0 | Hugging Face, 413 descargas | Adaptador LoRA nicho con documentacion interna; sin benchmarks publicos |
| Qwen2.5-0.5B-Instruct (Alibaba) | 494 M | 32 768 tokens (segun documentacion publica de Qwen2.5) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base original, con evaluaciones publicas y soporte de la comunidad |
| SmolLM2-360M-Instruct (Hugging Face) | 360 M | 8 192 tokens (segun documentacion publica) | Apache 2.0 | Hugging Face | Alternativa pequena con benchmarks publicados |
| TinyLlama-1.1B-Chat (TinyLlama) | 1,1 B | 2 048 tokens (segun documentacion publica) | Apache 2.0 | Hugging Face | Modelo pequeno con comunidad activa y evaluaciones publicas |

La comparativa se limita a parametros, contexto y licencia; no se dispone de datos de rendimiento de Willay r1 que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Alucinacion: con solo 494 millones de parametros, el riesgo de generar informacion falsa o incoherente es alto, especialmente en tareas de conocimiento factual.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el modelo hereda los sesgos del corpus de entrenamiento del modelo base y del dataset szl-1-doctrine-sft, cuyo contenido no se describe.
- Limitaciones de contexto e idioma: no se confirma la longitud de contexto efectiva tras el ajuste ni los idiomas soportados; la model card no los declara.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen2.5-0.5B-Instruct, cuya licencia tambien es Apache 2.0, por lo que no hay conflicto conocido.
- Validacion insuficiente: los unicos resultados publicados son metricas internas del autor (0,25 en contrato gobernado y 3/6 en una bateria de pruebas), sin comparacion con benchmarks estandar ni replicacion externa.
- Documentacion confusa: la model card incluye graficos, insignias y secciones generadas automaticamente con afirmaciones no verificables (por ejemplo, "MEASURED" o "no fabricated numbers") que no sustituyen una evaluacion independiente.
- Uso en produccion: no recomendado para tareas criticas sin una evaluacion propia previa; el numero de descargas y la ausencia de adopcion comunitaria sugieren un modelo experimental.
- Fecha de creacion futura: el repositorio figura creado el 2026-08-28, lo que puede indicar metadatos inconsistentes o un entorno de publicacion automatizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/willay-r1
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub del autor: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento referenciado: https://huggingface.co/SZLHOLDINGS/szl-1-doctrine-sft
- Dataset de benchmarks del autor: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs
- Recibo de evaluacion de contrato gobernado: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/evaluation/governed_contract_eval_2026-09-08.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/adapter-unsloth/training_receipt.json
- Argumentos de entrenamiento: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/training_args.json
- Recibo de fusion: https://huggingface.co/SZLHOLDINGS/willay-r1/blob/main/merge_receipt.json
