# Xylolabs/gemma-4-E4B-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E4B-MLX-4bit` es una cuantizacion a 4 bits en formato MLX del modelo `google/gemma-4-E4B` de Google DeepMind, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon. Se trata de una conversion de pesos orientada a inferencia local en Mac, con un tamano de repositorio de 5,282 GB. La model card del cuantizador indica explicitamente que se han omitido las torres de vision y audio del modelo original, de modo que esta variante es solo de texto.

El modelo base, Gemma 4 E4B, es un transformer denso de la familia Gemma 4 con 4,5B de parametros efectivos (8B contando embeddings), 42 capas, ventana deslizante de 512 tokens, contexto de 128K tokens y vocabulario de 262K. Emplea atencion hibrida que intercala atencion local de ventana deslizante con atencion global completa, con claves y valores unificados y Proportional RoPE en las capas globales para reducir el consumo de memoria en contextos largos.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Gemma 4 en portatiles Apple con memoria unificada, a cambio de una perdida medible de fidelidad frente a los pesos BF16 (KL de 0,026612 en WikiText-2 y 93,049 % de acuerdo top-1). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window + global), claves y valores unificados y Proportional RoPE en capas globales |
| Parametros totales | 4,5B efectivos (8B con embeddings) en el modelo base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | 4 bits (MLX); existe tambien una variante de 8 bits del mismo autor |
| Idiomas soportados | No disponible en la informacion proporcionada (la familia Gemma 4 declara soporte en mas de 140 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX en safetensors (libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y Mixture-of-Experts. La variante E4B es densa, con 42 capas, ventana deslizante de 512 tokens, contexto de 128K tokens y vocabulario de 262K. La innovacion arquitectonica principal es la atencion hibrida: las capas alternan atencion local de ventana deslizante con atencion global completa, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para contener el coste de memoria en contextos largos.

El modelo original es multimodal (texto, imagen, video y audio en E2B, E4B y 12B) y dispone de modos de razonamiento configurables. La model card del cuantizador no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La cuantizacion a 4 bits se ha realizado con el pipeline de Xylolabs (repositorio `tensix-bfp-gptq`), y la model card publica metricas de fidelidad frente a los pesos MLX BF16 en WikiText-2 y en un conjunto held-out.

## Capacidades

- Generacion de texto, razonamiento y codigo en el modelo base; en esta variante solo texto, ya que las torres de vision y audio han sido omitidas.
- Modos de razonamiento configurables (thinking modes) en el modelo base.
- Soporte nativo de function calling y de agentes autonomos segun la documentacion de Gemma 4.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidades multilingues del modelo base (mas de 140 idiomas declarados); no se detalla el subconjunto cubierto tras la cuantizacion.
- Ventana de contexto de 128K tokens, adecuada para tareas de contexto largo.
- Inferencia local en Apple Silicon mediante `mlx-lm`.

## Casos de uso

- Asistente de texto en portatil Mac: ejecucion local con `mlx-lm` en un equipo con memoria unificada, sin depender de la nube, aprovechando los 5,282 GB del repositorio para caber en configuraciones de 8-16 GB.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir o extraer informacion de contratos, informes o transcripciones en una sola pasada, con la atencion hibrida limitando el coste de memoria.
- Generacion de codigo en editor local: integracion como backend de autocompletado o chat de codigo en herramientas de desarrollo para macOS, con el modelo base entrenado en tareas de programacion.
- Prototipado de agentes con function calling: el soporte nativo de llamadas a funciones y del rol `system` permite construir flujos multi-paso en local antes de escalar a modelos mayores.
- Analisis de texto multilingue en local: clasificacion, extraccion y resumen en varios idiomas sin enviar datos sensibles a servicios externos.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de 4 bits frente a 8 bits y BF16 en tareas propias, usando las metricas KL y top-1 publicadas como linea base.
- Chat de atencion al cliente en entornos sin conectividad: despliegue en dispositivos Apple con conversaciones multi-turno gracias al contexto de 128K tokens.

## Benchmarks y rendimiento

La model card del cuantizador publica metricas de fidelidad frente a los pesos MLX BF16 del modelo base:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 5,282 GB | 0,026612 | 93,049 % | 0,022053 | 93,833 % | 6/7 |
| Xylolabs MLX 8-bit | 7,930153 GB | 0,007654 | 96,127 % | 0,007133 | 96,196 % | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 5,3 GB para los pesos en 4 bits, mas la memoria del contexto y del runtime de `mlx-lm`; el consumo real no esta disponible.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y posteriores); la libreria `mlx-lm` no esta pensada para GPU NVIDIA.
- Cabe en Mac con 8 GB de memoria unificada en configuraciones conservadoras; 16 GB o mas es recomendable para contextos largos.
- Despliegue: `mlx-lm==0.32.2` con `mlx_lm.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-MLX-4bit | 4,5B efectivos (8B con embeddings) | 128K | MLX 4 bits | Apache 2.0 | Solo texto; torres de vision y audio omitidas |
| Xylolabs/gemma-4-E4B-MLX-8bit | 4,5B efectivos (8B con embeddings) | 128K | MLX 8 bits | Apache 2.0 | Mismo autor; 7,93 GB; mejor fidelidad (KL 0,007654) |
| google/gemma-4-E4B | 4,5B efectivos (8B con embeddings) | 128K | safetensors BF16 | Apache 2.0 | Modelo base multimodal (texto, imagen, audio) |

No se dispone de datos de rendimiento en tareas para comparar con modelos de otros autores de tamano similar.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de fidelidad medible: KL de 0,026612 y 93,049 % de acuerdo top-1 frente a BF16, con una caida de mas de 3 puntos respecto a la variante de 8 bits.
- Las torres de vision y audio han sido eliminadas: el modelo no procesa imagenes, video ni audio, aunque el modelo base si lo haga.
- Sesgos conocidos: no disponibles en la informacion proporcionada; los modelos de la familia Gemma heredan sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas tras la cuantizacion.
- Idiomas: la model card no detalla la cobertura multilingue tras la cuantizacion; conviene validar en el idioma objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el archivo `NOTICE` del cuantizador.
- Compatibilidad: solo funciona con `mlx-lm` en Apple Silicon; no es directamente utilizable en stacks CUDA.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
