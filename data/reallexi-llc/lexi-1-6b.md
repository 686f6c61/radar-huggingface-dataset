# Reallexi-llc/lexi-1.6B

## Resumen

Lexi 1.6B es un checkpoint base de 1.637.309.952 parametros publicado por Reallexi LLC bajo el identificador `Reallexi-llc/lexi-1.6B`. Se presenta como un modelo independiente de generacion de texto, con pesos, configuracion y tokenizador incluidos para inferencia o entrenamiento adicional. Su origen declarado es el modelo Qwen2.5-1.5B-Instruct, sobre el que se ha aplicado un proceso de entrenamiento o ajuste propio mediante la plataforma Reallexi AI Model Builder.

El modelo se distribuye en formato `safetensors` con arquitectura compatible con `qwen2` en `transformers`, lo que permite cargarlo con el ecosistema estandar de Hugging Face y con servidores compatibles con TGI. El autor lo marca explicitamente como `trained_needs_quality_review`, es decir, entrenado pero pendiente de revision de calidad antes de su despliegue.

Su relevancia actual es limitada pero identificable: se trata de un checkpoint pequeno (1,6B parametros, repositorio de 3,3 GB) orientado a conversacion y generacion de texto, con un caso de uso claro en entornos con recursos reducidos. La informacion publicada es escasa: no hay licencia explicita, no se declaran idiomas soportados y no se publican benchmarks comparativos, por lo que cualquier evaluacion en produccion debe hacerse localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), segun `config.json` y tags del Hub |
| Parametros totales | 1.637.309.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de transformers (no verificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "Copyright (c) 2026 Reallexi LLC. All rights reserved.") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen2, un transformer decoder-only con atencion causal estandar. El identificador de arquitectura en `config.json` se mantiene compatible con la carga en `transformers`, segun indica el propio autor. El checkpoint deriva de `Qwen/Qwen2.5-1.5B-Instruct`, aunque el recuento de parametros publicado (1.637.309.952) difiere del de 1.5B nominal del modelo upstream, lo que sugiere modificaciones en la configuracion o en el vocabulario/embeddings durante el proceso de "healing".

El entrenamiento se realizo en la plataforma Reallexi AI Model Builder, descrita como local-first. La unica evidencia cuantitativa publicada es la perdida en un conjunto held-out de 2.040 tokens: 3,8243 antes del proceso de healing y 3,1936 despues. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado. El autor remite a `model_surgery.json` para la evidencia de linaje y verificacion.

## Capacidades

- Generacion de texto y conversacion, segun el pipeline declarado (`text-generation`) y los tags `conversational`.
- Herencia potencial de las capacidades de Qwen2.5-1.5B-Instruct (razonamiento basico, codigo y matematicas), aunque no verificadas ni documentadas en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado conversacional local: el checkpoint puede cargarse en `transformers` y usarse para generar respuestas en un chatbot de pruebas con un solo GPU de consumo, dado su tamano de 1,6B parametros y 3,3 GB de pesos.
- Evaluacion de calidad previa a despliegue: el propio autor marca el modelo como pendiente de revision, por lo que un caso de uso realista es ejecutar el archivo `test-and-compare.html` y comparar contra el modelo upstream Qwen2.5-1.5B-Instruct antes de adoptarlo.
- Generacion de texto en entornos con VRAM limitada: al caber en GPUs de 8 GB o menos con cuantizacion, es adecuado para tareas de resumen o redaccion en equipos de desarrollo sin aceleradores de gran capacidad.
- Base para ajuste adicional: al distribuirse como checkpoint base con pesos y tokenizador completos, sirve como punto de partida para fine-tuning supervisado en dominios especificos.
- Integracion en pipelines TGI: el tag `text-generation-inference` y `endpoints_compatible` indica compatibilidad con despliegues gestionados de Hugging Face, util para servir el modelo como endpoint de generacion.
- Experimentacion con linaje de modelos: el archivo `model_surgery.json` permite auditar el proceso de derivacion desde Qwen2.5-1.5B-Instruct, util en estudios de reproducibilidad de checkpoints derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida held-out sobre 2.040 tokens:

| Metrica | Valor |
|---|---|
| Held-out loss antes de healing | 3,8243 |
| Held-out loss despues de healing | 3,1936 |

No hay comparacion con MMLU, HumanEval, GSM8K ni otros conjuntos estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,3 GB en fp16/bf16 para los pesos; con cuantizacion de 8 bits rondaria 1,7 GB y con 4 bits alrededor de 0,9 GB, mas el overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; A100, H100 o RTX 4090 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien en GPUs integradas con cuantizacion agresiva.
- Opciones de despliegue: `transformers` (libreria declarada), Text Generation Inference (tag `text-generation-inference`), y en principio llama.cpp, Ollama o vLLM si se convierte a GGUF o se valida la compatibilidad con Qwen2 (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lexi 1.6B | 1.637.309.952 | no disponible | no disponible (copyright Reallexi LLC) | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (upstream) | 1.500.000.000 aprox. | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica de Qwen) | Hugging Face, ampliamente usado |
| Gemma 2 2B | 2.600.000.000 aprox. | 8.192 tokens (segun documentacion publica de Google) | Gemma Terms of Use | Hugging Face |
| Llama 3.2 1B | 1.200.000.000 aprox. | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; el modelo Lexi no declara contexto ni licencia. El rendimiento comparativo no esta disponible porque Lexi no publica benchmarks.

## Limitaciones y advertencias

- Estado de calidad: el autor lo etiqueta como `trained_needs_quality_review`; no debe desplegarse en produccion sin evaluacion previa en tareas representativas.
- Licencia: no se declara una licencia abierta; la model card indica "All rights reserved", lo que impide asumir uso comercial sin autorizacion explicita de Reallexi LLC.
- Idiomas: no se declaran idiomas soportados, por lo que el comportamiento multilingue es desconocido.
- Contexto: no se publica la longitud de contexto, lo que dificulta planificar tareas de contexto largo.
- Riesgo de alucinacion: no evaluado; al ser un checkpoint derivado con perdida held-out de 3,1936, la fidelidad factual no esta verificada.
- Sesgos: no documentados.
- Trazabilidad: depende de `model_surgery.json` y de la plataforma Reallexi AI Model Builder para auditar el proceso; sin esos artefactos no se puede reproducir el entrenamiento.
- Adopcion: 0 descargas y 0 likes en el Hub en el momento de la consulta, sin evidencia de uso comunitario ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Reallexi-llc/lexi-1.6B
- Modelo upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Plataforma de entrenamiento: https://llm.reallexi.io
- Archivo de comparacion local: `test-and-compare.html` (referenciado en la model card, sin URL absoluta disponible)
- Evidencia de linaje: `model_surgery.json` (referenciado en la model card, sin URL absoluta disponible)
