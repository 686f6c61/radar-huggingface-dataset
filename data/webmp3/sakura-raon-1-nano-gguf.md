# webmp3/Sakura-Raon-1-nano-GGUF

## Resumen

Sakura-Raon-1-nano-GGUF es una cuantización comunitaria en formato GGUF del modelo KRAFTON/Raon-1-nano, desarrollada por el usuario webmp3. No se trata de un modelo original, sino de una redistribución optimizada para inferencia local del checkpoint publicado por KRAFTON. El modelo base cuenta con 3.130.811.440 parámetros (aproximadamente 3,13 mil millones) y está etiquetado con la arquitectura `raon1nano` en llama.cpp, lo que implica que requiere una compilación específica del runtime para funcionar.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de ~3B parámetros en hardware de consumo, con cuatro niveles de cuantización que van desde 2,1 GB (Q4_K_M) hasta 3,4 GB (Q8_0). El autor documenta métricas de fidelidad frente al GGUF F16 original (perplejidad, divergencia KL y porcentaje de coincidencia en el token superior), lo que permite evaluar el compromiso calidad/tamaño de cada variante.

El modelo soporta inglés y chino, se distribuye bajo licencia Apache 2.0 y está orientado a uso conversacional. La información pública disponible no incluye detalles sobre el entrenamiento del modelo base, benchmarks de tareas ni especificaciones de contexto más allá de los 8192 tokens sugeridos en los ejemplos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `raon1nano` (transformer, según etiqueta de llama.cpp; detalles internos no disponibles) |
| Parametros totales | 3.130.811.440 (~3,13 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan `-c 8192` |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (y F16 como fuente) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura interna del modelo base. Lo único que se indica es la etiqueta `raon1nano` que utiliza llama.cpp para identificar la arquitectura, y que los archivos solo funcionan con una compilación de llama.cpp que soporte dicha arquitectura (el repositorio krafton-ai/llama.cpp, en el commit `4d72ff0d45d5795aa4bd9655a77501269b52e1bc`, o una versión oficial posterior que la haya incorporado). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras.

En cuanto al proceso de cuantización, el autor documenta que se trata de una **recuantización de un GGUF existente** (no una conversión desde safetensors/BF16): parte del archivo `raon-1-nano-F16.gguf` del repositorio KRAFTON/Raon-1-nano-gguf. No se ejecutó calibración con matrices de importancia. Las herramientas de llama.cpp se compilaron desde el repositorio de KRAFTON porque ni la rama master ni las releases oficiales incluían aún esta arquitectura. El autor advierte que no revisó el código de terceros utilizado, aunque la compilación y cuantización se ejecutaron en un entorno aislado sin claves de acceso.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Uso como modelo de chat multi-turno (etiqueta `conversational` en Hugging Face).
- Compatible con endpoints OpenAI a través de `llama-server` (`/v1`).
- Ejecutable en llama.cpp, LM Studio y Ollama (con versiones que soporten la arquitectura `raon1nano`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No se documentan capacidades de código o matemáticas de forma específica.

## Casos de uso

- **Prototipado de chatbots locales en inglés o chino**: con Q4_K_M (2,1 GB) el modelo cabe en GPUs de consumo modestas y permite iterar sobre prompts y flujos conversacionales sin depender de APIs externas.
- **Asistentes de escritorio offline**: integrable en aplicaciones de escritorio mediante llama.cpp u Ollama, ofreciendo respuestas conversacionales sin conexión y con requisitos de VRAM mínimos.
- **Servicio de chat compatible con OpenAI**: `llama-server` expone un endpoint `/v1` que permite sustituir llamadas a la API de OpenAI en aplicaciones existentes sin cambiar el código cliente.
- **Evaluación de cuantizaciones en pipelines de investigación**: las métricas de perplejidad y divergencia KL publicadas permiten estudiar el impacto de la cuantización en un modelo de ~3B con datos de referencia en inglés y chino.
- **Generación de texto en entornos con recursos limitados**: el archivo Q4_K_M (2,1 GB) es adecuado para dispositivos con poca memoria, como portátiles sin GPU dedicada que ejecuten llama.cpp en CPU.
- **Pruebas de integración en LM Studio**: el autor indica que el modelo se puede buscar en la pestaña Discover de LM Studio, lo que facilita probarlo en un entorno gráfico antes de desplegarlo en producción.
- **Despliegue educativo y demos**: al ser Apache 2.0 y de tamaño reducido, sirve para talleres y demostraciones sobre cuantización GGUF y despliegue local de LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que no reclama ninguna puntuación de calidad ni benchmark de código salvo los valores medidos que lista.

La única métrica publicada es la desviación frente al GGUF F16 de origen, medida con `llama-perplexity` sobre dos textos de dominio público no usados para calibración (inglés: *Pride and Prejudice*; chino: *Hongloumeng*; 12 ventanas de 512 tokens). La perplejidad del F16 de referencia es 36,585.

| Cuantización | Perplejidad | Ratio frente a la fuente | Divergencia KL media | Mismo token superior |
|---|---:|---:|---:|---:|
| Q4_K_M | 37,940 | 1,0371 ± 0,0057 | 0,03627 | 87,19 % |
| Q5_K_M | 37,135 | 1,0151 ± 0,0034 | 0,01415 | 92,22 % |
| Q6_K | 36,948 | 1,0099 ± 0,0028 | 0,01024 | 92,61 % |
| Q8_0 | 36,629 | 1,0012 ± 0,0011 | 0,00147 | 96,83 % |

El autor advierte que estos números describen únicamente la concordancia con la fuente en esos textos y no constituyen benchmarks de tareas ni dicen nada sobre otros idiomas o tareas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente el tamaño del archivo más el overhead del runtime. Q4_K_M ~2,1 GB, Q5_K_M ~2,6 GB, Q6_K ~2,6 GB, Q8_0 ~3,4 GB. En la práctica, añadir entre 0,5 y 1,5 GB adicionales para contexto y estado de inferencia.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; 6 GB o más para Q8_0 con contexto amplio. No se especifican modelos concretos en la documentación.
- **Cabe en GPU de consumo**: sí, en la mayoría de GPUs modernas de consumo (por ejemplo, gama RTX xx60 y superiores) para las cuantizaciones Q4_K_M y Q5_K_M. También puede ejecutarse en CPU.
- **Opciones de despliegue**: llama.cpp (`llama-cli`, `llama-server`), LM Studio y Ollama. Requiere una versión que soporte la arquitectura `raon1nano`; el autor indica que se compiló desde el repositorio krafton-ai/llama.cpp en el commit `4d72ff0d45d5795aa4bd9655a77501269b52e1bc`.
- **Latencia y throughput**: no disponibles. No se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras alternativas de tamaño similar (por ejemplo, Qwen2.5-3B, Llama-3.2-3B o Gemma-2-2B) ni datos que permitan establecer una comparación objetiva. Por tanto, la comparativa se marca como no disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sakura-Raon-1-nano-GGUF | ~3,13 B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Cuantización comunitaria no oficial**: el autor indica explícitamente que no es una release oficial del autor original. La atribución y licencia corresponden a KRAFTON.
- **Compatibilidad restringida del runtime**: los archivos solo funcionan con compilaciones de llama.cpp que soporten la arquitectura `raon1nano`. Las releases oficiales y la rama master no la incluían en el momento de la cuantización.
- **Sin calibración con matrices de importancia**: el proceso fue una recuantización directa desde F16, lo que puede afectar más a la calidad que una cuantización calibrada, especialmente en Q4_K_M.
- **Idiomas limitados**: solo inglés y chino. No se garantiza un comportamiento correcto en castellano u otros idiomas.
- **Contexto no especificado**: la model card no declara la longitud de contexto nativa; los ejemplos usan 8192 tokens, pero no se confirma que sea el máximo.
- **Riesgo de alucinación**: no se documentan evaluaciones de veracidad ni de sesgos. Como todo modelo generativo, puede producir contenido incorrecto.
- **Sin benchmarks de tareas**: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede evaluar su calidad en tareas concretas a partir de la información publicada.
- **Licencia Apache 2.0**: permite uso comercial, pero el autor de la cuantización no ofrece garantías y remite a la licencia y atribución del modelo original.
- **No probado en LM Studio ni Ollama por el autor**: aunque se ofrecen instrucciones, el autor indica que no ha verificado su funcionamiento en esas plataformas.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/webmp3/Sakura-Raon-1-nano-GGUF
- Modelo base original: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio GGUF del modelo base: https://huggingface.co/KRAFTON/Raon-1-nano-gguf
- Model card del modelo base en el commit usado: https://huggingface.co/KRAFTON/Raon-1-nano-gguf/blob/4534f1f6d767998136f585752fceaa03bb808e38/README.md
- Repositorio de llama.cpp de KRAFTON: https://github.com/krafton-ai/llama.cpp
- Commit específico de llama.cpp: https://github.com/krafton-ai/llama.cpp/commit/4d72ff0d45d5795aa4bd9655a77501269b52e1bc
