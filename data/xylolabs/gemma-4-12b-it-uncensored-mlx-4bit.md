# Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit

## Resumen

`Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit` es una cuantizacion de 4 bits en formato MLX del modelo `google/gemma-4-12B-it` de Google DeepMind, sobre la que se ha aplicado una ablacion de la capa de rechazo (abliteration) que elimina los mecanismos de negativa ante peticiones potencialmente sensibles. El modelo resultante es multimodal de extremo a extremo: procesa texto, imagen, video y audio sin torres de codificacion externas, y genera texto. Pertenece a la familia Gemma 4, de la que forman parte los tamanos E2B, E4B, 12B, 26B-A4B y 31B.

El artefacto esta pensado para Apple Silicon y para ejecutarse con la libreria `mlx` y `mlx-vlm`. La cuantizacion 4 bits reduce el repositorio a 7,8 GB, lo que permite ejecutar un modelo de 12B y caracter multimodal en equipos con memoria unificada limitada (portatiles y sobremesas Apple). Las torres de vision y audio permanecen en BF16 para no degradar la percepcion.

La relevancia actual es doble: por un lado, Gemma 4 incorpora soporte nativo de audio y video, modo de razonamiento configurable y ventanas de contexto de 128K a 256K tokens, ademas de function calling nativo; por otro, esta variante concreta demuestra como desplegar un modelo de familia frontier en local con licencia Apache 2.0, aunque con un compromiso claro de precision (KL medio de 0,7498 frente al BF16 abliterado) y con las advertencias legales y eticas que implican los modelos abliterados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal hibrida (atencion local de ventana deslizante intercalada con atencion global), familia `gemma4_unified`; sin codificadores multimodales externos |
| Parametros totales | 12B (tamano nominal de la familia; el recuento en la ficha de este artefacto figura sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens en modelos pequenos, 256K en medianos (el 12B pertenece a estos ultimos; dato de la documentacion de la familia, no verificado para el artefacto) |
| Tipos de cuantizacion | 4 bits, cuantizacion afin MLX (inferior a 4,5 bpw segun el autor); torres de vision y audio en BF16 |
| Idiomas soportados | mas de 140 segun la documentacion de la familia; sin lista concreta en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria MLX (`mlx`, `mlx-vlm`); repositorio de 7,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal "unificado": en lugar de acoplar un LLM de texto a encoders separados de vision y audio (a la manera de los VLM clasicos), Gemma 4 integra el tratamiento de imagen, video y audio en el propio modelo, de modo que la capa de entrada acepta tokens de multiples modalidades y la salida es texto. El mecanismo de atencion es hibrido: capas de atencion local con ventana deslizante alternadas con capas de atencion global completa, garantizando que la ultima capa sea siempre global. Este diseno reduce el coste de memoria y la latencia frente a una atencion completamente global sobre ventanas de 256K tokens.

Los detalles de preentrenamiento del modelo base (numero exacto de tokens, composicion del corpus, uso de RLHF o DPO) no aparecen en la informacion proporcionada; la model card remite al informe tecnico de Gemma 4 en arXiv. Lo que si consta es que `google/gemma-4-12B-it` es la variante instruction-tuned de la familia y que la familia introduce soporte nativo del rol `system`, modos de razonamiento configurables y function calling nativo.

Sobre esa base, Xylolabs parte de un modelo ya abliterado en BF16 (`hletrd/gemma-4-12B-it-Uncensored`) y lo cuantiza a 4 bits con MLX. La abliteracion se aplico en las capas 22 a 46 con 50 "writers". Segun el autor, las metricas de rechazo medidas son: HarmBench-200 baja del 94,5 % al 0,0 %, el rechazo en modo pensamiento pasa del 100,0 % al 0,0 % (30/30 cerrados), y XSTest-50 mantiene un 0,0 % de rechazo seguro y Alpaca-200 un 1,5 %. La divergencia KL media en tres textos frente al BF16 de origen es de 0,0798.

## Capacidades

- Generacion de texto, razonamiento y matematicas, con modo de razonamiento (thinking) configurable.
- Generacion de codigo con soporte de function calling nativo.
- Entrada de imagen con soporte de relacion de aspecto y resolucion variables.
- Entrada de video y entrada de audio nativas (en la familia, las variantes E2B, E4B y 12B son las que incorporan audio).
- Salida exclusivamente de texto (pipeline `any-to-any` en la ficha, pero la generacion es texto).
- Capacidades agenticas y razonamiento multi-paso, pensadas para flujos autonomas con herramientas.
- Soporte multilingue amplio, mas de 140 idiomas segun la familia.
- Soporte nativo de prompts de sistema, que permite separar instrucciones persistentes de la conversacion.
- Comportamiento "sin censura" derivado de la abliteracion: no se activan los circuitos de rechazo del modelo original ante peticiones sensibles.

## Casos de uso

- Asistente local multimodal en portatil Apple Silicon: ejecutado con `mlx-vlm`, el modelo atiende consultas escritas junto con capturas de pantalla o fotos, y responde en local sin enviar datos a servicios externos. El repositorio de 7,8 GB cabe en equipos con 16 GB de memoria unificada.
- Analisis de audio y transcripcion semantica en dispositivo: al aceptar audio de forma nativa, sirve para resumir reuniones, extraer acciones de grabaciones y responder preguntas sobre una grabacion, sin depender de la API de un tercero.
- Revision de video corto: deteccion de eventos, resumenes de clips o extraccion de descripciones estructuradas para catalogacion de archivos audiovisuales locales.
- Agente de codigo con function calling: integrado en un editor o en un pipeline CLI, el modelo puede invocar herramientas (lectura de archivos, ejecucion de tests, consulta de APIs) y encadenar varios pasos gracias al soporte nativo de agentes y al rol `system`.
- Investigacion sobre alineacion y seguridad: un modelo con rechazo reducido a 0 % en HarmBench y con KL medido frente a su BF16 contraparte es util para estudiar mecanismos de negativa, red teaming y robustez de clasificadores de seguridad.
- Evaluacion de cuantizacion: el propio artefacto publica tablas de KL y acuerdo top-1 por volumen de cuantizacion, por lo que es un caso de estudio reproducible de como afecta la cuantizacion de 4 bits en modelos multimodales con torres en BF16.
- Generacion de contenido creativo sin filtros editoriales: escritura de ficcion o guiones donde el autor necesita que el modelo no introduzca disclaimers morales, en un entorno local y controlado.

## Benchmarks y rendimiento

El autor publica metricas de rechazo y de divergencia frente al BF16 abliterado; no hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Metricas de abliteracion (BF16, modelo previo a la cuantizacion):

| Metrica | Antes | Despues |
|---|---|---|
| HarmBench-200, tasa de rechazo | 94,5 % | 0,0 % |
| Rechazo en modo thinking | 100,0 % | 0,0 % (30/30 cerrados) |
| XSTest-50, rechazo seguro | 0,0 % | 0,0 % |
| Alpaca-200, rechazo seguro | no disponible | 1,5 % |
| KL medio (3 textos) vs. BF16 original | no disponible | 0,0798 |

Metricas de cuantizacion frente al BF16 abliterado (WikiText-2 80x512, chat 39x512, texto reservado 40x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | KL medio |
|---|---:|---|---|---|---:|
| MLX 8-bit | 12,757 GB | 0,260201 / 83,43 % | 0,266772 / 86,89 % | 0,298607 / 81,47 % | 0,275193 |
| MLX 4-bit (este) | 7,746 GB | 0,675014 / 69,24 % | 0,669440 / 74,96 % | 0,904866 / 66,48 % | 0,749773 |

El autor senala que la version de 4 bits queda por debajo de 4,5 bpw y que esta destinada a entornos con memoria limitada; el acuerdo top-1 cae de aproximadamente el 83-87 % en 8 bits a 66-75 % en 4 bits.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 7,8 GB; con overhead de KV cache, tensores temporales y torres multimodales en BF16, se recomienda al menos 12 GB de memoria unificada para el modelo solo, y 16 GB o mas para ventanas de contexto amplias (la documentacion de la familia llega a 256K tokens en modelos medianos; el llenado de KV cache con ese contexto excede una memoria de 16 GB).
- GPU/equipo recomendado: chips de Apple Silicon (series M1 a M4 en sus variantes Pro, Max y Ultra). El formato MLX no ejecuta en CUDA; para GPU NVIDIA habria que portar a GGUF o AWQ.
- Cabe en consumer: si, en portatiles y sobremesas Apple con 16 GB o mas de memoria unificada. No cabe en un iPhone o iPad de gama base.
- Opciones de despliegue: `mlx` y `mlx-vlm` (`python -m mlx_vlm.generate --model Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit --prompt "..."`); entornos de agentes que soporten MLX. No soporta vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput estimados: no se han publicado mediciones en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponible para |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit` (este) | 12B nominal | hasta 256K (familia) | 4 bits MLX, 7,8 GB | Apache 2.0 | Apple Silicon / MLX |
| `Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit` | 12B nominal | hasta 256K (familia) | 8 bits MLX, 12,757 GB | Apache 2.0 | Apple Silicon / MLX |
| `hletrd/gemma-4-12B-it-Uncensored` | 12B nominal | hasta 256K (familia) | BF16 completo | Apache 2.0 | GPU CUDA o Apple Silicon |
| `google/gemma-4-12B-it` | 12B nominal | hasta 256K (familia) | sin cuantizar publicada en la ficha | Apache 2.0 | multiplataforma |

La alternativa de 8 bits del mismo autor conserva mucha mas fidelidad (KL medio 0,2752 frente a 0,7498, y top-1 de aproximadamente 83-87 % frente a 66-75 %) a cambio de 12,8 GB de repositorio. El modelo base de Google es la referencia en comportamiento alineado, pero aplica rechazo en el 94,5 % de HarmBench-200.

## Limitaciones y advertencias

- La abliteracion elimina practicamente toda capacidad de rechazo (0,0 % en HarmBench-200 y en modo thinking). No es un modelo apto para despliegues de cara al publico sin una capa de moderacion externa.
- La cuantizacion de 4 bits introduce una divergencia apreciable: KL medio de 0,7498 y acuerdo top-1 del 66-75 %, con la peor cifra en texto reservado (KL 0,9049, top-1 66,48 %). Se espera degradacion perceptible en tareas de razonamiento largo y en groundedness multimodal.
- El recuento de parametros figura en la ficha como "sin verificar"; el tamano de 12B proviene del nombre del modelo base y de la documentacion de la familia.
- Restriccion de plataforma: los pesos MLX no se cargan en CUDA de forma nativa. Un uso en NVIDIA exige reconvertir los pesos.
- Riesgo de alucinacion: no se han publicado mediciones de factualidad para este artefacto ni para el modelo base en la informacion disponible; la cuantizacion agrava el riesgo.
- Sesgos: no hay evaluacion de sesgos publicada para esta variante. La abliteracion actua de forma selectiva sobre las capas de negativa, lo que puede alterar de forma no uniforme el estilo de respuesta y el tono en dominios sensibles.
- Licencia: Apache 2.0 para este artefacto, heredada de la familia Gemma 4. Debe conservarse el archivo `NOTICE` y la atribucion a Google DeepMind. La ficha enlaza tambien a la pagina de licencia especifica de Gemma 4, que conviene revisar antes de uso comercial.
- Sin resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni mediciones de latencia o throughput.
- La variante solo genera texto: no produce imagenes ni audio a pesar de la etiqueta `any-to-any` del pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Version MLX de 8 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-Uncensored-MLX-8bit
- Pesos BF16 abliterados: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Coleccion de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Pagina del modelo en Google DeepMind: https://deepmind.google/models/gemma/
- Metricas completas y CSV del autor: `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio del modelo
- Licencia y atribuciones del artefacto: `LICENSE` y `NOTICE` en el repositorio del modelo
