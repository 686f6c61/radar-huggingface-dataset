# prithivMLmods/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B es un modelo de razonamiento denso de 9.197 millones de parametros desarrollado por Ornith AI y publicado bajo licencia MIT. Se distribuye aqui en formato GGUF mediante el repositorio de cuantizaciones mantenido por prithivMLmods, lo que permite su ejecucion en llama.cpp, Ollama y otros runtimes compatibles con este formato. El modelo esta disenado para inferencia en una sola GPU e incluso para despliegue en dispositivos edge, manteniendo capacidades de razonamiento encadenado y uso de herramientas.

La arquitectura deriva de las lineas de Qwen3.5 y Gemma-4, con preentrenamiento continuado, mid-training y aprendizaje por refuerzo. Una de sus caracteristicas distintivas es un bucle interno de auto-mejora que sintetiza dinamicamente nuevas tareas de entrenamiento y optimiza los rollouts de solucion, alejandose de los datasets estaticos curados por humanos. El modelo funciona de forma nativa como razonador chain-of-thought, separando las deliberaciones intermedias (etiquetas think) de la salida final.

La ventana de contexto nativa es de 262.144 tokens, ampliable hasta 1M mediante escalado YaRN RoPE. El autor reporta resultados destacados en benchmarks agenticos como SWE-bench Verified (70,6%) y GPQA Diamond (86,4%), lo que situa a este modelo de 9B en un rango de rendimiento poco habitual para su tamano. El repositorio GGUF incluye un amplio abanico de cuantizaciones desde IQ3_XXS (4,15 GB) hasta BF16 (18,4 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (linaje Qwen3.5 / Gemma-4), con razonamiento chain-of-thought y tool calling XML estructurado |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1M con escalado YaRN RoPE |
| Tipos de cuantizacion | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q5_K_XL (y superiores segun la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9B parametros cuya arquitectura hereda elementos de Qwen3.5 y Gemma-4. El entrenamiento combina preentrenamiento continuado, una fase de mid-training y aprendizaje por refuerzo. La innovacion mas destacada que declara el autor es un bucle de auto-mejora end-to-end: el modelo sintetiza nuevas tareas de entrenamiento, descubre harnesses de ejecucion efectivos y optimiza los rollouts de solucion de forma dinamica, en lugar de depender exclusivamente de datos estaticos curados por humanos.

El modelo incorpora razonamiento chain-of-thought nativo con separacion entre deliberacion intermedia (etiquetas think) y respuesta final, ademas de tool calling estructurado con parseo XML compatible con la API de OpenAI y con runtimes de agentes como vLLM, SGLang, Ollama y llama.cpp. La extension de contexto se realiza mediante YaRN RoPE, lo que permite pasar de 262.144 a 1M tokens. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento encadenado con modo de pensamiento separado de la salida final.
- Generacion de codigo y resolucion de tareas de ingenieria de software, con resultados reportados en SWE-bench Verified y Terminal-Bench 2.1.
- Razonamiento cientifico y de nivel experto, con resultados en GPQA Diamond.
- Tool calling / function calling estructurado con parseo XML, compatible con la API de OpenAI.
- Soporte de agentes y razonamiento multi-paso, con integracion en runtimes como vLLM, SGLang, Ollama y llama.cpp.
- Capacidades multimodales de entrada imagen-texto (pipeline declarado image-text-to-text).
- Capacidades multilingues limitadas al ingles segun la model card.
- Contexto largo de 262K tokens nativos, ampliable a 1M con YaRN.

## Casos de uso

- Agentes de ingenieria de software: el modelo puede resolver issues y generar parches en repositorios reales, apoyandose en su rendimiento declarado en SWE-bench Verified (70,6%) y en el soporte de tool calling para ejecutar comandos y tests en pipelines de CI/CD.
- Automatizacion de terminal y operaciones: con resultados en Terminal-Bench 2.1, es adecuado para agentes que interpretan salidas de shell, encadenan comandos y verifican resultados en entornos controlados.
- Asistente de razonamiento cientifico: su puntuacion en GPQA Diamond (86,4%) lo hace util para tareas de fisica, quimica y biologia de nivel experto donde se requiere deliberacion paso a paso.
- Atencion al cliente con contexto largo: la ventana de 262K tokens permite gestionar conversaciones multi-turno con historiales extensos o documentacion adjunta sin truncar.
- Procesamiento de documentos e imagenes: al declarar pipeline image-text-to-text, puede emplearse en extraccion de informacion de capturas, formularios o figuras combinadas con texto.
- Despliegue en edge y movil: las cuantizaciones de 3 y 4 bits (desde 4,15 GB) permiten ejecutar el modelo en dispositivos con RAM limitada mediante llama.cpp u Ollama.
- Integracion en pipelines de agentes con APIs OpenAI: el tool calling XML estructurado facilita conectarlo a orquestadores existentes sin adaptadores adicionales.
- Analisis de codigo y revision de PRs: puede razonar sobre diffs largos gracias al contexto extendido y emitir explicaciones estructuradas.

## Benchmarks y rendimiento

| Benchmark | Resultado reportado |
|---|---|
| SWE-bench Verified | 70,6% |
| GPQA Diamond | 86,4% |
| Terminal-Bench 2.1 | Mencionado sin cifra en la informacion disponible |
| MCP-Atlas | Mencionado sin cifra en la informacion disponible |

No se han publicado en la informacion disponible resultados numericos para MMLU, HumanEval o GSM8K, ni comparaciones directas con modelos de referencia en esos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: BF16 ~18,4 GB; Q5_K_XL ~8,04 GB; Q5_K_M ~6,67 GB; Q4_K_M ~5,83 GB; IQ4_XS ~5,4 GB; IQ3_M ~4,61 GB; IQ3_XXS ~4,15 GB.
- GPU recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 o cuantizaciones altas con contexto moderado; RTX 3090/4080 para Q4-Q5; GPUs de 8 GB para cuantizaciones de 3-4 bits.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q3/IQ3 o Q4, y en 24 GB con BF16.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, SGLang y text-generation-inference (tags declarados por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B | 9,2B denso | 262K (1M con YaRN) | MIT | GGUF, safetensors | Razonamiento y agentes; SWE-bench Verified 70,6% |
| Qwen3.5 (familia) | No disponible | No disponible | No disponible | No disponible | Linaje arquitectonico del modelo; datos concretos no disponibles |
| Gemma-4 (familia) | No disponible | No disponible | No disponible | No disponible | Linaje arquitectonico del modelo; datos concretos no disponibles |

No se dispone en la informacion proporcionada de cifras verificables de modelos comparables de la misma categoria para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como modelo generativo con razonamiento chain-of-thought, puede producir deliberaciones plausibles pero incorrectas, especialmente en tareas de codigo o datos facticos.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Contexto extendido: la ampliacion a 1M tokens mediante YaRN puede degradar la calidad respecto al contexto nativo de 262K; conviene validar en el caso de uso concreto.
- Licencia MIT: permite uso comercial, pero el repositorio GGUF es una cuantizacion de terceros (prithivMLmods), por lo que conviene verificar la integridad de los pesos frente al modelo base ornith-ai/Ornith-1.5-9B.
- Produccion: los benchmarks reportados proceden del autor del modelo; no se han verificado de forma independiente en la informacion disponible.
- Cuantizaciones de 3 bits: pueden degradar notablemente el razonamiento y el tool calling; se recomienda IQ4_XS o superior para tareas agenticas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Archivo BF16: https://huggingface.co/prithivMLmods/Ornith-1.5-9B-GGUF/blob/main/Ornith-1.5-9B.BF16.gguf
- Archivo IQ4_XS: https://huggingface.co/prithivMLmods/Ornith-1.5-9B-GGUF/blob/main/Ornith-1.5-9B.IQ4_XS.gguf
- Archivo Q4_K_M: https://huggingface.co/prithivMLmods/Ornith-1.5-9B-GGUF/blob/main/Ornith-1.5-9B.Q4_K_M.gguf
