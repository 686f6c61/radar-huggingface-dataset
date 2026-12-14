# Omega-Factory/Gemma-4-31B-it-Turbo-GGUF

## Resumen

Gemma-4-31B-it-Turbo-GGUF es una distribucion cuantizada y estructuralmente podada de google/gemma-4-31B-it-qat-q4_0-unquantized, publicada por Omega-Factory. El modelo base es un transformer denso multimodal (texto e imagen) de aproximadamente 30.700 millones de parametros, con 60 capas y un ancho de FFN de 21504, entrenado por Google y liberado bajo licencia Apache 2.0. Esta build concreta reduce el footprint en disco de 61,41 GB (BF16) a 23,13 GB en la variante recomendada Q4_K_M, un 62,3 % menos, mediante poda estructural de las capas feed-forward seguida de cuantizacion.

La relevancia de esta ficha esta en que permite ejecutar un modelo multimodal de ~31B en hardware de una sola GPU de gama alta o en configuraciones consumer con cuantizaciones agresivas, manteniendo una ventana de contexto declarada de 262.144 tokens. El autor publica una matriz de precision con verificacion SHA-256 por fichero y evaluaciones pareadas (McNemar) frente al modelo base BF16, lo que facilita decidir que cuantizacion usar en produccion.

Es importante senalar que la model card advierte de que el campo `base_model_relation` del Hub no contempla la relacion "pruned", por lo que se declara como `quantized`; la derivacion real combina poda de capas FFN y cuantizacion posterior. El modelo se distribuye en formato GGUF para llama.cpp, con un proyector multimodal separado en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision), 60 capas, FFN width 21504 |
| Parametros totales | 30.697.345.596 (metadatos Hub); 31.273.086.512 segun la model card del autor |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (declarada por el autor) |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q3_K_M; proyector multimodal en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj BF16 para vision |
| Tamano en disco | 32,64 GB (Q8_0), 23,13 GB (Q4_K_M), 19,47 GB (Q3_K_M); repo total 76,4 GB |
| Modelo base | google/gemma-4-31B-it-qat-q4_0-unquantized (rev 1e4d8beecacb) |
| Pipeline | image-text-to-text |
| Metodo de compresion | Poda estructural de capas FFN + cuantizacion |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 60 capas con un ancho de feed-forward de 21504, disenado para entrada multimodal de texto e imagen. La variante publicada por Omega-Factory aplica una poda estructural de las capas feed-forward del modelo denso original y despues cuantiza el resultado en formato GGUF. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

La innovacion tecnica destacable de esta build es el proceso de compresion documentado: cada fichero va ligado a un SHA-256 y a una evaluacion pareada frente al BF16 original, con recuento de "broke/fixed" por item (McNemar) para medir la fidelidad de la cuantizacion mas alla de la precision agregada. La model card incluye tambien un proyector multimodal (`mmproj`) separado en BF16, necesario para el pipeline de vision con `llama-mtmd-cli`. La cuantizacion Q4_K_M se presenta como la opcion recomendada por equilibrio entre tamano y fidelidad.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens declarados).
- Comprension de imagenes: pipeline image-text-to-text con proyector multimodal BF16 incluido.
- Razonamiento matematico y resolucion de problemas tipo GSM8K y MATH-500 (evaluado por el autor).
- Razonamiento de sentido comun y preguntas de opcion multiple (ARC-Challenge).
- Capacidades de codigo: no verificadas con benchmarks en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (`language: en`).
- Modo thinking: la model card no lo menciona de forma explicita para esta build.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens de ventana, el modelo puede mantener conversaciones o procesar documentos extensos (informes, expedientes, bases de codigo) sin truncar, usando Q4_K_M en una GPU de gama alta.
- Analisis de imagenes y documentos escaneados: el pipeline image-text-to-text con `llama-mtmd-cli` permite describir fotos, extraer informacion de capturas o interpretar diagramas, util para tareas de soporte y documentacion.
- Razonamiento matematico asistido: los resultados en GSM8K (98,5 % en Q4_K_M) y MATH-500 (47,5 %) lo hacen adecuado para tutoria, verificacion de calculos y generacion de explicaciones paso a paso en entornos educativos.
- Evaluacion de calidad y moderacion de contenido: la ventana larga y la capacidad de razonamiento permiten clasificar y resumir grandes volumenes de texto con criterios complejos, desplegado con `llama-server` como endpoint compatible.
- Prototipado local en estaciones de trabajo: con Q3_K_M (19,47 GB) cabe en GPUs consumer de 24 GB, lo que permite iterar en local sin depender de la nube para pruebas de concepto multimodales.
- Despliegue en infraestructura propia con llama.cpp: `llama-server` expone una API HTTP que puede integrarse en pipelines internos, con offload completo a GPU (`-ngl 99`) y Flash Attention activada (`-fa on`).
- Generacion aumentada por recuperacion (RAG) sobre corpus grandes: el contexto de 262.144 tokens reduce la necesidad de trocear documentos, simplificando el pipeline de recuperacion en aplicaciones de busqueda semantica.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion pareada de 200 items por tarea, decodificacion greedy con `temperature = 0.0`, `seed = 42`):

| Variante | ARC-MC | GSM8K | MATH-500 | Tamano en disco |
|---|---:|---:|---:|---:|
| Base-BF16 | 98,50 % | 98,00 % | 48,50 % | 61,41 GB |
| Q8_0 | 98,50 % (+0,00 pp) | 98,50 % (+0,50 pp) | 47,50 % (-1,00 pp) | 32,64 GB |
| Q4_K_M (recomendada) | 98,00 % (-0,50 pp) | 98,50 % (+0,50 pp) | 47,50 % (-1,00 pp) | 23,13 GB |
| Q3_K_M | 99,00 % (+0,50 pp) | 98,00 % (+0,00 pp) | 51,50 % (+3,00 pp) | 19,47 GB |

Intervalos de confianza al 95 % para Q4_K_M frente a BF16: ARC-MC [-1,48; 0,48], GSM8K [-0,48; 1,48], MATH-500 [-4,40; 2,40]. El autor advierte que las diferencias positivas en una muestra de 200 preguntas son varianza de evaluacion y no una mejora real sobre BF16. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor advierte que el tamano en disco no equivale a VRAM; el consumo real depende de arquitectura, backend, batch y longitud de contexto. Como referencia, Q4_K_M ocupa 23,13 GB en disco y Q3_K_M 19,47 GB, a los que hay que sumar el KV cache (que crece con el contexto, especialmente a 262.144 tokens) y el proyector multimodal BF16.
- GPU recomendadas: el autor indica que la build fue evaluada en una NVIDIA H200. Para Q4_K_M se recomienda una GPU con 48 GB o mas (A6000, L40S, A100 80 GB, H100) si se quiere contexto largo; con contexto reducido puede caber en 24 GB.
- GPU consumer: Q3_K_M (19,47 GB) es la unica variante que cabe con holgura en GPUs de 24 GB como la RTX 4090 o la RTX 3090, siempre con contexto limitado por el KV cache.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli` para vision), Ollama (`ollama run hf.co/Omega-Factory/Gemma-4-31B-it-Turbo-GGUF`) y descarga directa via `huggingface-cli`. No se mencionan vLLM ni TGI en la informacion disponible.
- Parametros recomendados: `-ngl 99 -fa on` para offload completo con Flash Attention; `temperature = 0.6-0.7`, `min_p = 0.01` para chat interactivo; `temperature = 0.0`, `seed = 42` para evaluacion determinista.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Gemma-4-31B-it-Turbo-GGUF (Q4_K_M) | ~30,7B | 262.144 | GGUF | Apache 2.0 | Poda FFN + cuantizacion; multimodal; evaluado en H200 |
| google/gemma-4-31B-it-qat-q4_0-unquantized (BF16) | ~31,3B | 262.144 | safetensors | Apache 2.0 | Modelo base sin poda; 61,41 GB; referencia de fidelidad |
| Otras builds GGUF del mismo base | ~31B | 262.144 | GGUF | Apache 2.0 | No disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a variantes de cuantizacion del mismo autor.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no se debe asumir calidad en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks publicados no miden factualidad.
- La ventana de 262.144 tokens es una declaracion del autor; el KV cache a esa longitud puede exceder la VRAM disponible en GPUs consumer y degradar el rendimiento.
- La build aplica poda estructural de capas FFN ademas de cuantizacion; aunque las evaluaciones pareadas no muestran diferencias significativas en las tareas medidas, el comportamiento en prompts fuera de distribucion puede diferir del BF16.
- El campo `base_model_relation` del Hub esta declarado como `quantized` por limitacion del esquema, no porque la derivacion sea solo cuantizacion; conviene leer la seccion de procedencia de la model card antes de auditar la build.
- La licencia Apache 2.0 se acompania de un enlace a la licencia de Gemma 4 de Google; verificar los terminos especificos de uso comercial del modelo base antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad sobre esta build.
- No se confirma soporte de tool calling ni de modo thinking en la informacion disponible; no asumir estas capacidades en pipelines de agentes.
- El autor advierte que el tamano en disco no es un requisito de VRAM medido; validar el pico de memoria real con perfilado antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omega-Factory/Gemma-4-31B-it-Turbo-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Pagina de release y benchmarks del autor: https://omega-factory.ai/models/gemma-4-31b-it-turbo-gguf-v1
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
