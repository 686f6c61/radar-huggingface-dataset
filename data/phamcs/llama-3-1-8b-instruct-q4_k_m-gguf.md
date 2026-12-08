# phamcs/Llama-3.1-8B-Instruct-Q4_K_M-GGUF

## Resumen

Esta ficha describe `phamcs/Llama-3.1-8B-Instruct-Q4_K_M-GGUF`, una cuantizacion en formato GGUF del modelo `meta-llama/Llama-3.1-8B-Instruct` de Meta, publicada por el usuario phamcs. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de los pesos originales a 4 bits (esquema Q4_K_M) mediante la herramienta `gguf-my-repo`, pensada para su uso con llama.cpp y ecosistemas compatibles (Ollama, LM Studio, servidores GGUF). El objetivo es permitir la inferencia del modelo en hardware mas modesto reduciendo el peso del repositorio a unos 4,9 GB frente a los aproximadamente 16 GB de los pesos en BF16.

El modelo base es un transformer decoder-only denso de 8.030.261.312 parametros (8B), desarrollado por Meta y publicado el 23 de julio de 2024 bajo la Llama 3.1 Community License. Esta version Instruct incorpora ajuste por instrucciones y esta optimizada para dialogos multi-turno, con una ventana de contexto de 128.000 tokens en el modelo original. Soporta oficialmente ocho idiomas (ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) y es compatible con tool calling y agentes.

La relevancia de esta publicacion concreta es practica: ofrece una version ligeramente comprimida del Llama 3.1 8B Instruct lista para ejecutarse en GPU de consumo y en CPU, con la calidad del modelo original a cambio de una perdida de precision moderada. Es util para prototipado local, despliegues en el borde y entornos donde el espacio o la VRAM son limitados. No obstante, conviene senalar que el repositorio presenta cero descargas y cero likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.312 (8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base (no verificado en esta cuantizacion) |
| Tipos de cuantizacion | Q4_K_M (4 bits, esquema K-quant medium) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de la familia Llama 3.1, con 8B de parametros y atencion por cabezas agrupadas (GQA) para reducir el coste de memoria de la cache KV en contextos largos. Meta entreno Llama 3.1 sobre mas de 15 billones de tokens (dato publico del modelo base, no especifico de esta cuantizacion), con un pipeline que incluye preentrenamiento, ajuste supervisado, rechazo de muestras y optimizacion por preferencias humanas (RLHF/DPO). La version Instruct esta afinada para seguir instrucciones y mantener conversaciones multi-turno.

Esta publicacion concreta no entrena nada: toma los pesos de `meta-llama/Llama-3.1-8B-Instruct` y los convierte a GGUF con cuantizacion Q4_K_M, que mantiene los tensores mas sensibles en mayor precision y comprime el resto. El resultado ocupa unos 4,9 GB en disco. No hay informacion en la model card sobre calibracion, dataset de cuantizacion ni evaluacion de la perdida de calidad introducida por la compresion.

## Capacidades

- Generacion de texto y razonamiento general en ocho idiomas.
- Generacion y explicacion de codigo en lenguajes populares (Python, JavaScript, etc.).
- Razonamiento matematico basico y resolucion de problemas de varios pasos.
- Soporte de tool calling y function calling en el modelo base (formato de plantilla de chat de Llama 3.1).
- Capacidad de agente y razonamiento multi-paso, adecuada para pipelines con herramientas externas.
- Conversacion multi-turno con contexto largo (hasta 128.000 tokens en el modelo original).
- Instrucciones de sistema personalizables mediante el rol `system` de la plantilla de chat.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de atencion al cliente local: se puede desplegar con Ollama o llama.cpp en un servidor modesto para gestionar conversaciones multi-turno con contexto de hasta 128.000 tokens, manteniendo los datos en la infraestructura propia.
- Generacion de codigo en entornos de desarrollo: integrado en asistentes de IDE o scripts de CLI, el modelo puede completar funciones, explicar errores y proponer refactorizaciones, con la ventaja de ejecutarse en una sola GPU de consumo.
- Prototipado rapido de agentes: gracias al soporte de tool calling del modelo base, sirve para construir flujos de agente que consultan APIs, bases de datos o buscadores en fases de prueba sin coste de API.
- Procesamiento de documentos largos: con la ventana de 128.000 tokens del modelo original, es adecuado para resumir contratos, informes o transcripciones extensas en local, siempre que la cuantizacion conserve el contexto completo (no verificado).
- Traduccion y localizacion entre los ocho idiomas soportados, especialmente en pares ingles-espanol, ingles-aleman y similares, para tareas internas de documentacion.
- Despliegue en el borde o en portatiles: al ocupar unos 4,9 GB, cabe en equipos con 8 GB de RAM/VRAM y permite asistentes offline en portatiles con GPU integrada o CPU.
- Educacion e investigacion: util para experimentar con tecnicas de prompting, evaluacion de cuantizaciones y comparativas de rendimiento sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de la perdida de calidad respecto al modelo original en BF16.

## Requisitos de hardware

- VRAM estimada: en torno a 5-6 GB para cargar los pesos Q4_K_M mas la cache KV; con contexto largo la cache crece y puede requerir 10-16 GB o mas segun la longitud de la secuencia.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas para contextos cortos; para contextos de decenas de miles de tokens se recomienda 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con GGUF; no es compatible directamente con vLLM o TGI sin conversion a otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phamcs/Llama-3.1-8B-Instruct-Q4_K_M-GGUF | 8B | 128.000 (base) | GGUF Q4_K_M | Llama 3.1 Community | Hugging Face (0 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128.000 | safetensors BF16 | Llama 3.1 Community | Hugging Face (oficial) |
| Mistral-7B-Instruct-v0.3 | 7B | 32.000 | safetensors, GGUF | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 131.072 | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para esta cuantizacion concreta. Frente a Mistral y Qwen, la ventaja de Llama 3.1 es su contexto de 128.000 tokens y su ecosistema, mientras que las alternativas Apache 2.0 ofrecen mayor libertad de uso comercial.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de precision respecto a BF16; no hay evaluacion publicada del impacto en calidad.
- Riesgo de alucinacion inherente al modelo base, especialmente en tareas factuales y contextos largos.
- El contexto de 128.000 tokens no esta verificado en esta cuantizacion; la cache KV puede agotar la memoria en secuencias muy largas.
- La licencia Llama 3.1 Community impone obligaciones: incluir el aviso de licencia, mostrar "Built with Llama" y solicitar permiso a Meta si se superan 700 millones de usuarios activos mensuales.
- El repositorio tiene cero descargas y cero likes, sin validacion de la comunidad ni garantia de mantenimiento por parte del autor.
- El autor es un tercero no afiliado a Meta; no hay garantia de que la conversion sea fiel al modelo original.
- No soporta vision, audio ni modo de razonamiento extendido.
- El rendimiento multilingue es desigual; los idiomas con menos datos de entrenamiento pueden degradarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phamcs/Llama-3.1-8B-Instruct-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Documentacion de Llama 3.1: https://llama.meta.com/doc/overview
- Politica de uso aceptable: https://llama.meta.com/llama3_1/use-policy
- Descarga de Llama: https://llama.meta.com/llama-downloads
- Herramienta de cuantizacion gguf-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
