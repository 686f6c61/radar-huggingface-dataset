# Sayankotor/qwen35-35b-a3b-FastKron-mixed

## Resumen

Sayankotor/qwen35-35b-a3b-FastKron-mixed es una cuantizacion experimental del modelo Qwen/Qwen3.5-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen. El checkpoint aplica un esquema mixto denominado FastKron K2K4: pesos de expertos enrutados a 2 bits y proyecciones del cuerpo del modelo a 4 bits, reduciendo el repositorio a 12 GB frente a los aproximadamente 70 GB que ocuparia el modelo BF16 de 35B parametros.

El modelo base es multimodal (image-text-to-text) y esta orientado a generacion de texto y conversacion, con soporte de tool calling y capacidades de razonamiento propias de la familia Qwen3.5. La relevancia de esta variante reside en el runtime CUDA "eager" incluido en el propio repositorio, que permite ejecutar el modelo cuantizado en una unica A100 de 80 GB con una aceleracion de aproximadamente 2,2x frente a BF16 en generacion greedy.

Se trata de un checkpoint de muy baja adopcion (13 descargas, 0 likes en el momento de la consulta) publicado por un autor individual, sin model card completa ni licencia declarada, por lo que debe tratarse como material de investigacion y no como un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (qwen3_5_moe), multimodal image-text-to-text |
| Parametros totales | 35B (modelo base Qwen3.5-35B-A3B); 5.947.737.456 parametros en los pesos almacenados del checkpoint cuantizado |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta FastKron K2K4: 2 bits en expertos enrutados, 4 bits en proyecciones del cuerpo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, con codigo personalizado (custom_code) y runtime CUDA propio |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-35B-A3B es un transformer de tipo mixture-of-experts con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B. La variante FastKron-mixed no reentrena el modelo: aplica cuantizacion post-entrenamiento con un esquema mixto K2K4 en el que los expertos enrutados se almacenan a 2 bits y las proyecciones del cuerpo (attention y capas densas) a 4 bits. El checkpoint incluye tokenizer, chat template, configuracion de generacion y parametros de cuantizacion.

El repositorio incorpora un runtime CUDA "eager" con codigo fuente, cargador de modelo, instrucciones de compilacion y un ejemplo de generacion. Segun el autor, en una A100-SXM4-80GB con batch 1 y generacion greedy de 32 tokens nuevos, el runtime optimizado tarda 1,147 s con un prompt de 5 tokens y 1,568 s con un prompt de 2048 tokens, frente a 2,562 s y 2,855 s en BF16. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base utilizo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredados del modelo base Qwen3.5-35B-A3B.
- Capacidad multimodal image-text-to-text (entrada de imagenes y texto), segun el pipeline declarado en el Hub.
- Soporte de tool calling y function calling, propio de la familia Qwen3.5.
- Capacidades de agente y razonamiento multi-paso.
- Ejecucion eficiente en memoria gracias a la cuantizacion K2K4 y al runtime CUDA incluido.
- No se dispone de informacion detallada sobre capacidades multilingues, modo thinking ni otras capacidades especificas de esta variante cuantizada.

## Casos de uso

- Investigacion en cuantizacion extrema de MoE: el checkpoint sirve para evaluar la perdida de calidad de un esquema K2K4 (2 bits en expertos, 4 bits en cuerpo) frente al modelo BF16, comparando perplejidad y calidad de generacion en tareas controladas.
- Despliegue en una unica A100-80GB: el runtime eager incluido permite ejecutar un modelo de 35B parametros en una GPU de 80 GB con latencias de 1,1-1,6 s para 32 tokens, adecuado para entornos de investigacion con hardware limitado.
- Prototipado de asistentes conversacionales: el checkpoint incluye chat template y configuracion de generacion, por lo que puede usarse como base para experimentos de dialogo multi-turno antes de decidir si migrar a un modelo mayor o a una cuantizacion menos agresiva.
- Evaluacion de pipelines multimodales: al declarar image-text-to-text, permite probar flujos de vision-lenguaje en entornos de laboratorio, aunque la cuantizacion a 2 bits en expertos puede degradar la calidad y requiere validacion.
- Benchmarking de runtimes CUDA personalizados: el repositorio incluye codigo fuente, script de compilacion y tablas de benchmarks con cinco longitudes de prompt, util para comparar el runtime FastKron frente a vLLM, llama.cpp u otras alternativas.
- Educacion y analisis de tecnicas de cuantizacion: el checkpoint y su runtime documentan de forma reproducible como se aplica un esquema mixto K2K4 a un MoE, lo que lo convierte en material didactico para cursos o talleres de optimizacion de inferencia.
- Experimentos de agentes con tool calling: el modelo base soporta function calling, por lo que puede integrarse en prototipos de agentes que requieran un modelo grande pero con presupuesto de VRAM restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta mediciones de latencia del runtime eager en A100-SXM4-80GB, batch 1, generacion greedy de 32 tokens nuevos:

| Longitud de prompt | FastKron K2K4 (runtime eager) | BF16 (referencia) | Aceleracion |
|---|---|---|---|
| 5 tokens | 1,147 s | 2,562 s | ~2,23x |
| 2048 tokens | 1,568 s | 2,855 s | ~1,82x |

El autor indica que existen tablas con cinco longitudes de prompt medidas en `eager_runtime/benchmarks/tables.md`, pero no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 12,0 GB, por lo que el checkpoint cuantizado cabe en GPUs de 16-24 GB dejando margen para KV cache y activaciones, aunque el runtime oficial esta pensado para A100.
- GPU recomendadas: A100-SXM4-80GB es la unica configuracion validada por el autor; el runtime requiere CUDA 12.6 (`CUDA_HOME=/usr/local/cuda-12.6`).
- Cabe en GPU consumer: previsiblemente si en RTX 4090 (24 GB) y GPUs de 24 GB o mas, pero no hay validacion publicada ni soporte oficial en el runtime incluido.
- Opciones de despliegue: runtime CUDA eager propio del repositorio (build con `install_env.sh` y `build.sh`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` complica la integracion con frameworks estandar de transformers.
- Latencia y throughput estimados: 1,147 s para 32 tokens nuevos con prompt de 5 tokens y 1,568 s con prompt de 2048 tokens en A100-SXM4-80GB, batch 1, greedy (aproximadamente 28 y 20 tokens/s respectivamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sayankotor/qwen35-35b-a3b-FastKron-mixed | 35B totales / 3B activos (5,95B almacenados) | no disponible | FastKron K2K4 (2/4 bits) | no disponible | Hugging Face, 13 descargas |
| Qwen/Qwen3.5-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | BF16 | no disponible | Hugging Face, oficial |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 35B totales / 3B activos | no disponible | 4-8 bits tipicos | segun autor | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se dispone de datos de benchmarks ni de otros checkpoints comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint ni la del modelo base en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido.
- Cuantizacion agresiva: 2 bits en expertos enrutados y 4 bits en el cuerpo pueden degradar notablemente la calidad frente al BF16; no hay evaluaciones publicadas de perplejidad ni de benchmarks que cuantifiquen la perdida.
- Riesgo de alucinacion: al ser una cuantizacion extrema de un modelo conversacional, el riesgo de alucinacion puede aumentar; se recomienda validacion humana en cualquier uso real.
- Adopcion minima: 13 descargas y 0 likes indican que el checkpoint no ha sido ampliamente probado por la comunidad; no hay evidencia de estabilidad en produccion.
- Runtime propietario: el codigo CUDA incluido esta pensado para A100 con CUDA 12.6; no hay soporte documentado para otras GPUs ni para frameworks estandar como vLLM o llama.cpp.
- Idiomas y contexto no documentados: no se especifican idiomas soportados ni longitud de contexto en la informacion disponible.
- Modelo multimodal con cuantizacion: la parte de vision puede verse afectada por la cuantizacion; no hay validacion publicada de calidad en tareas image-text-to-text.
- Fecha de creacion futura (2026-07-25) y actualizacion (2026-12-14): metadatos que deben verificarse antes de confiar en el estado del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Sayankotor/qwen35-35b-a3b-FastKron-mixed
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Runtime eager y benchmarks (referenciados en la model card): `eager_runtime/README.md` y `eager_runtime/benchmarks/tables.md` dentro del repositorio.
