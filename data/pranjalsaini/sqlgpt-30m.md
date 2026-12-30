# pranjalsaini/SQLGPT-30M

## Resumen

SQLGPT-30M es un modelo de lenguaje decoder-only de tipo GPT, entrenado desde cero por el usuario pranjalsaini sobre el conjunto de datos WikiSQL para la tarea concreta de generar consultas SQL a partir de preguntas en lenguaje natural. Con aproximadamente 30 millones de parametros, una dimension de embedding de 512, 8 capas de transformer y 8 cabezas de atencion, se posiciona como un modelo pequeno y especializado, disenado para ejecutarse en hardware muy modesto.

El modelo emplea un tokenizador BPE de GPT-2 (`tiktoken`) con un vocabulario de 50.257 tokens y una longitud de contexto de 512 tokens. No cuenta con capa de embedding de salida atada al de entrada (`untied`) ni sesgos en las proyecciones QKV. Su utilidad principal es convertir preguntas con esquemas estilo WikiSQL en consultas SQL, mediante un formato de prompt de instruccion (`### Instruction:` / `### SQL:`) o un formato base (`Question:` / `SQL:`).

Su relevancia radica en la posibilidad de desplegar un generador de SQL extremadamente ligero en entornos con recursos limitados (CPU, GPUs de consumo o dispositivos embebidos) sin depender de modelos de miles de millones de parametros. Es un modelo de nicho, con 55 descargas en el momento de la consulta, licencia MIT y distribucion en pesos PyTorch (`pytorch_model.bin`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM head, untied) |
| Parametros totales | Aproximadamente 30 millones |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos PyTorch en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estandar con normalizacion pre-LN (`LayerNorm` previa a atencion y a la red feed-forward), activacion GELU aproximada via tanh, red feed-forward con expansion de factor 4 (512 -> 2048 -> 512), y dropout de 0,1. Las proyecciones QKV no tienen sesgo (`QKV bias: False`). La administracion posicional es mediante embeddings posicionales aprendidos. El token de fin de secuencia y de relleno es `<|endoftext|>` (id 50256).

El entrenamiento se realizo integramente desde cero sobre el dataset WikiSQL (`shahrukhkhan/wikisql`), orientado a la generacion de SQL a partir de preguntas en ingles. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF, DPO o instruccion explicita, aunque la model card menciona un formato de prompt "instruction-tuned" ademas del formato base. No se describen innovaciones tecnicas destacables mas alla del ajuste especifico al dominio y el uso de una implementacion propia (`GPT` class) compatible con los pesos publicados.

## Capacidades

- Generacion de consultas SQL a partir de preguntas en lenguaje natural en ingles.
- Funcionamiento optimo sobre esquemas con estructura estilo WikiSQL (una sola tabla, operaciones SELECT, WHERE, agregaciones simples).
- Soporte de dos formatos de prompt: instructivo (`### Instruction:` / `### SQL:`) y base (`Question:` / `SQL:`).
- Generacion autoregresiva con control de EOS (`<|endoftext|>`).
- Modelo determinista de proposito general limitado: no documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de razonamiento explicito.
- Capacidad multilingue no disponible (solo ingles).
- No documentadas capacidades de vision, audio u otras modalidades.

## Casos de uso

- **Generacion de SQL para consultas de negocio sobre tablas planas**: el modelo traduce preguntas como "List employees with salary greater than 50000" a consultas SELECT con clausulas WHERE, aprovechando su entrenamiento sobre WikiSQL.
- **Asistentes de consulta en aplicaciones de BI internas**: integracion en herramientas donde el usuario escribe una pregunta y el modelo devuelve un SQL acotado a un esquema sencillo, con latencia minima al tener solo 30 millones de parametros.
- **Prototipado rapido en entornos de investigacion**: util como baseline ligero para experimentos de text-to-SQL en CPU, permitiendo ciclos de iteracion rapidos sin necesidad de GPUs.
- **Ejecucion en dispositivos con recursos muy limitados**: despliegue en portatiles, Raspberry Pi o CPUs sin GPU, dado el escaso consumo de memoria del modelo.
- **Filtrado o autocompletado de consultas**: uso como componente generativo previo a un validador SQL y a un motor de bases de datos, reduciendo carga sobre modelos mayores.
- **Generacion de datos sinteticos de entrenamiento**: producir pares pregunta-SQL para ampliar datasets de text-to-SQL en tareas de bajo presupuesto.
- **Integracion educativa**: demostracion de un pipeline completo text-to-SQL entrenado desde cero, con codigo de carga e inferencia incluido en la model card.

## Benchmarks y rendimiento

La model card declara un `model-index` con el nombre `SQLGPT-30M` pero con la lista de resultados vacia. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

No se dispone de cifras de ejecucion exacta, HumanEval, MMLU, GSM8K, Spider ni WikiSQL test accuracy declaradas por el autor en la informacion proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con aproximadamente 30 millones de parametros, en punto flotante de 32 bits ocupa ~120 MB de pesos; en float16 ~60 MB. La KV cache para 512 tokens con 8 capas y 512 dimensiones es muy reducida (unos pocos MB). Cabe holgadamente en cualquier GPU comercial.
- **GPU recomendadas**: cualquier GPU con al menos ~1 GB de memoria libre es suficiente (GTX 1050, RTX 2060, RTX 3060, RTX 4090, A100, H100). El modelo esta disenado mas para CPU que para GPU de gran escala.
- **Cabe en GPU de consumo**: si, en practicamente todas las consumer GPU disponibles, e incluso en CPUs modernas con inferencia en PyTorch.
- **Opciones de despliegue**: la model card proporciona una implementacion PyTorch propia (`GPT` class) que carga `pytorch_model.bin` desde Hugging Face Hub. No se documentan conversiones a GGUF, ONNX, ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SQLGPT-30M | ~30M | 512 | Text-to-SQL (WikiSQL) | MIT | Hugging Face (`pranjalsaini/SQLGPT-30M`) |
| SQLGPT-15M | ~15M | 512 (segun repos hermanos del autor) | Text-to-SQL (WikiSQL) | MIT (presumible, misma familia) | Hugging Face (`pranjalsaini/SQLGPT-15M`) |
| SQLGPT-10M | ~10M | 512 (segun repos hermanos del autor) | Text-to-SQL (WikiSQL) | MIT (presumible, misma familia) | Hugging Face (`pranjalsaini/SQLGPT-10M`) |

No se dispone en la informacion proporcionada de comparativas detalladas con otros modelos de text-to-SQL de la misma categoria en parametros, contexto y rendimiento. La comparativa se limita a los modelos hermanos del mismo autor.

## Limitaciones y advertencias

- **Nicho muy restringido**: entrenado sobre WikiSQL, por lo que su rendimiento fuera de esquemas simples de una sola tabla (joins, subconsultas, esquemas complejos tipo Spider) sera previsiblemente pobre.
- **Solo ingles**: no soporta castellano ni otros idiomas en la informacion disponible.
- **Contexto corto (512 tokens)**: limita el tamano del esquema y de la pregunta que pueden incluirse en el prompt, lo que restringe casos de uso con multiples tablas o descripciones extensas.
- **Riesgo de alucinacion**: como todo modelo generativo entrenado en un dominio acotado, puede producir columnas y tablas inexistentes o SQL sintacticamente valido pero semanticamente incorrecto.
- **Bajo volumen de uso**: 55 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia empirica publica sobre robustez, sesgos y calidad.
- **Sesgos**: no documentados explicitamente; el dataset de entrenamiento WikiSQL puede introducir sesgos propios del dominio y del idioma.
- **Licencia MIT**: permite uso comercial sin restricciones relevantes, aunque conviene verificar la licencia del dataset subyacente WikiSQL para casos de redistribucion.
- **Sin benchmarks publicados**: no hay cifras oficiales de exact match ni execution accuracy declaradas por el autor.
- **Caveat de la implementacion**: la carga de pesos requiere usar la clase `GPT` incluida en la model card (con configuracion y tokenizador descargados del repo), ya que no es un formato compatible directamente con bibliotecas estandar como `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/pranjalsaini/SQLGPT-30M
- Repositorios relacionados del autor: https://huggingface.co/pranjalsaini/SQLGPT-10M y https://huggingface.co/pranjalsaini/SQLGPT-15M
- Dataset WikiSQL referenciado por la model card: https://huggingface.co/datasets/shahrukhkhan/wikisql
