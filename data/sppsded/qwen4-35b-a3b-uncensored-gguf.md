# sppsded/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantizacion en formato GGUF de una variante "uncensored" (mediante tecnicas de abliteration) del modelo Qwen4-35B-A3B de Qwen, preparada por AtomicChat y redistribuida en el repositorio de Hugging Face del usuario sppsded. El modelo base es un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B del identificador. La variante elimina o reduce los mecanismos de rechazo del modelo original, lo que la hace relevante para desarrolladores que necesitan un modelo local sin filtros de contenido para tareas de investigacion, generacion creativa o analisis sin restricciones.

El repositorio incluye cuantizaciones dinamicas de AtomicChat (AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS y otras hasta ocho formatos) en dos versiones, v1.8 (original) y v6 (actual, con un Repair LoRA separado). El pipeline declarado es image-text-to-text, por lo que el modelo base soporta entrada de imagenes ademas de texto. La licencia declarada es Apache 2.0. El tamano del repositorio es de 517,5 GB, lo que refleja la multiplicidad de cuantizaciones y versiones alojadas.

La relevancia actual radica en la posibilidad de ejecutar un modelo MoE de 35B con solo 3B de parametros activos en hardware de consumo mediante llama.cpp, manteniendo capacidades multimodales y un contexto presumiblemente amplio, aunque los datos concretos de contexto y entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun la nomenclatura A3B del identificador; detalles de capas no disponibles |
| Parametros totales | 35.000 millones (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | Aproximadamente 3.000 millones (segun la nomenclatura A3B; sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS y otros formatos AD (ocho formatos en total segun la model card); tambien safetensors BF16, FP8 y NVFP4 en la version 1.8, y MLX 4-bit en un repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors, MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 3B pese a la capacidad representacional de un modelo de 35B. Al tratarse de una variante "uncensored" generada mediante abliteration, se han modificado los pesos del modelo original para reducir la probabilidad de respuestas de rechazo, probablemente mediante la identificacion y supresion de direcciones de activacion asociadas al comportamiento de negativa.

La cuantizacion utiliza el metodo imatrix (importance matrix) de llama.cpp, que calibra la perdida de precision por capa para preservar el rendimiento en formatos de baja precision como IQ2 e IQ3. La version v6 incorpora un Repair LoRA separado que, segun la model card, reduce el numero de tokens de salida en un 19,1% y el tiempo de ejecucion en un 17,1% frente a la version 1.8 en 2.400 ejecuciones emparejadas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Capacidad multimodal de entrada: el pipeline declarado es image-text-to-text, por lo que acepta imagenes junto con texto.
- Comportamiento "uncensored": menor probabilidad de rechazo ante solicitudes que el modelo original filtraria, gracias a la abliteration.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible, aunque es habitual en la familia Qwen.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles; no se especifican idiomas soportados.
- Modo de pensamiento (thinking): no confirmado en la informacion disponible.
- Ejecucion local mediante llama.cpp y Atomic Chat, con cuantizaciones desde 2 bits hasta 4 bits o mas.

## Casos de uso

- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido narrativo que aborde temas sensibles sin las restricciones del modelo original, aprovechando la abliteration para evitar rechazos innecesarios en contextos creativos legitimos.
- Investigacion sobre seguridad y alineacion: estudio del comportamiento de modelos abliterated frente a modelos alineados, comparando tasas de rechazo y calidad de respuesta en conjuntos de prompts controlados.
- Asistente local multimodal: analisis de imagenes y texto en entornos sin conexion, usando la capacidad image-text-to-text del pipeline declarado y la ejecucion via llama.cpp en hardware de consumo.
- Procesamiento de documentos tecnicos con imagenes: extraccion de informacion de capturas, diagramas o tablas combinadas con texto, aprovechando la ventana de contexto del modelo base (longitud no disponible) y la eficiencia del MoE con 3B activos.
- Despliegue en estaciones de trabajo con GPU de consumo: ejecucion de un modelo de 35B en formato IQ3 o IQ4 en GPUs con 16-24 GB de VRAM, gracias a los 3B parametros activos que reducen el coste computacional por token.
- Evaluacion comparativa de cuantizaciones: uso de las ocho variantes AD (IQ2_XS a IQ4_XS) para medir el impacto de la precision en tareas concretas antes de elegir un formato de produccion.
- Prototipado de agentes conversacionales sin restricciones de contenido: integracion en pipelines de chat donde el filtrado del modelo base interfiere con la tarea, con la advertencia de que el soporte de tool calling no esta confirmado.

## Benchmarks y rendimiento

La model card proporciona datos comparativos entre versiones del propio modelo, no benchmarks estandar:

| Metrica | v6 con Repair LoRA | v1.8 | Diferencia |
|---|---|---|---|
| Tokens de salida (2.400 ejecuciones emparejadas) | Base | Base | -19,1% en v6 |
| Tiempo de ejecucion (2.400 ejecuciones emparejadas) | Base | Base | -17,1% en v6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. Como referencia orientativa no confirmada, un modelo MoE de 35B en cuantizacion IQ2_XS ocuparia del orden de 10-12 GB, en IQ3_S del orden de 15-17 GB y en IQ4_XS del orden de 19-21 GB, mas overhead de contexto KV; estos valores son estimaciones basadas en el tamano nominal y no en datos del repositorio.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano de cuantizacion, una RTX 4090 (24 GB) podria ejecutar formatos IQ3/IQ4; GPUs de 16 GB como RTX 4080 o 4060 Ti 16GB podrian ejecutar IQ2/IQ3; A100 y H100 son sobredimensionadas para este modelo pero validas para despliegue de alta concurrencia.
- Cabe en GPU de consumo: probablemente si, en formatos IQ2 e IQ3, segun las estimaciones anteriores; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Atomic Chat (cliente del cuantizador), y presumiblemente cualquier runtime compatible con GGUF como Ollama o LM Studio; vLLM y TGI no se mencionan para GGUF en la informacion disponible.
- Latencia y throughput: no disponibles; solo se indica la mejora relativa del 17,1% en tiempo de v6 con Repair frente a v1.8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored GGUF (este) | 35B totales / ~3B activos (MoE) | No disponible | Apache 2.0 | GGUF, safetensors, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | No disponible | Apache 2.0 (presumible) | safetensors |
| Otras variantes uncensored de Qwen (p. ej. de la coleccion AtomicChat) | Variable | No disponible | Apache 2.0 | GGUF, MLX |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoria en la informacion proporcionada. La comparativa se limita a parametros, licencia y formatos disponibles.

## Limitaciones y advertencias

- La abliteration reduce los rechazos del modelo, pero no elimina los sesgos subyacentes del modelo base; puede aumentar la probabilidad de generar contenido danino o inexacto sin advertencia.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el modelo base Qwen4-35B-A3B no tiene datos de benchmarks en la informacion disponible.
- La cuantizacion en 2 y 3 bits (IQ2_XS, IQ2_XXS, IQ3_S) degrada la calidad respecto a BF16/FP8; la model card no cuantifica esta perdida.
- La licencia Apache 2.0 permite uso comercial, pero la variante uncensored no incluye clausulas de uso responsable; el usuario asume la responsabilidad del contenido generado.
- El recuento de parametros no esta verificado y el tamano del repositorio (517,5 GB) incluye multiples cuantizaciones, por lo que no debe inferirse el tamano de un shard concreto a partir de el.
- El soporte de tool calling, agentes y modo de pensamiento no esta confirmado; no asumir su disponibilidad en produccion sin verificar.
- Los idiomas soportados no estan declarados; el rendimiento multilingue no esta garantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La version v6 requiere descargar y aplicar un Repair LoRA separado para obtener las mejoras de rendimiento reportadas; usar v6 sin el LoRA no equivale al benchmark publicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sppsded/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio original del cuantizador: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Coleccion Uncensored de AtomicChat: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Version MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Repair LoRA (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- API de AIMLAPI: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
