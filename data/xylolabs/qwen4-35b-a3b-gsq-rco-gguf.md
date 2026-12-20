# Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B, publicada por Xylolabs para su uso con `llama.cpp`. Se trata de una mezcla de expertos (MoE) de 35.896.231.808 parametros totales con aproximadamente 3.000 millones de parametros activos, disenada para inferencia eficiente en entornos con memoria limitada. El repositorio incluye pesos de precision mixta no uniforme (GSQ-RCO), tablas de n-gramas cuantizadas, la cabeza MTP y un proyector de vision en Q8_0.

El modelo base, Qwen/Qwen4-35B-A3B, emplea una arquitectura hibrida de atencion lineal y atencion dispersa que habilita una ventana de contexto nativa de 1.000.000 de tokens, junto con embeddings de n-gramas que mejoran la calidad sin incrementar el coste computacional ni la memoria del acelerador. La relevancia de esta publicacion reside en que permite ejecutar un modelo de la familia Qwen4 en GPU de consumo o en configuraciones con VRAM reducida, con cuatro niveles de cuantizacion entre 13,386 GB y 16,613 GB de tamano del backbone.

La licencia es Apache-2.0, heredada del modelo base, lo que facilita el uso comercial. El pipeline declarado es image-text-to-text, por lo que el modelo soporta entrada de imagen ademas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atencion hibrida (lineal + dispersa) y embeddings de n-gramas |
| Parametros totales | 35.896.231.808 |
| Parametros activos | A3B (aproximadamente 3.000 millones, segun la denominacion del modelo) |
| Longitud de contexto | 1.000.000 de tokens (nativa, segun la model card del modelo base) |
| Tipos de cuantizacion | IQ3_S (3,50 bpw), IQ3_XXS (3,25 bpw), Q2_K_XL (3,00 bpw), IQ2_S (2,75 bpw); tablas n-grama en Q8_0 e IQ4_NL; proyector de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se construye sobre una arquitectura hibrida que combina atencion lineal y atencion dispersa, lo que reduce de forma drastica la huella de cache y acelera la inferencia en secuencias largas, habilitando el contexto nativo de 1.000.000 de tokens. Ademas incorpora embeddings de n-gramas, una innovacion que mejora la calidad del modelo sin anadir computo ni memoria adicional en el acelerador. La cabeza MTP (multi-token prediction) se incluye en este repositorio, lo que permite decodificacion especulativa.

La cuantizacion GSQ-RCO de Xylolabs aplica asignaciones de precision mixta no uniformes por tensor, documentadas en el directorio `tensor-allocation/`. Las tablas de n-gramas cuantizadas se distribuyen por separado (`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf` de 21,76 GB o `ngram/Qwen4-35B-A3B-ngram-IQ4_NL.gguf` de 11,52 GB) y se cargan mediante la opcion `--ple` de `llama.cpp`. El proyector de vision en Q8_0 ocupa 0,61 GB. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, con el tag `conversational` declarado en el repositorio.
- Razonamiento y modo de pensamiento: la model card del modelo base menciona niveles de esfuerzo de razonamiento mas concisos y mejor separados; las etiquetas think estan presentes en el modelo base.
- Capacidades multimodales de imagen a texto: el pipeline es image-text-to-text y se incluye un proyector de vision Q8_0 para usar con `llama-mtmd-cli`.
- Capacidades agenticas de largo horizonte: la model card del modelo base destaca mejoras sustanciales en tareas que requieren entrega sostenida de trabajo a largo plazo.
- Generacion de codigo, incluido codigo para entregables visuales y creativos (desarrollo frontend, modelado 3D, desarrollo de juegos con herramientas profesionales).
- Eficiencia de tokens: menos rondas de interaccion y razonamiento mas conciso por ronda.
- Contexto largo de hasta 1.000.000 de tokens gracias a la atencion hibrida.
- Soporte de tool calling: no confirmado explicitamente en la informacion disponible, aunque la model card menciona herramientas integradas en la API oficial de Qwen Cloud.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1.000.000 de tokens y su naturaleza conversacional, manteniendo el contexto de interacciones previas sin truncar.
- Analisis de documentos largos en local: con cuantizaciones de 13-16 GB, es posible procesar contratos, informes o bases de codigo completas en una unica pasada de contexto, algo inviable con modelos de contexto estandar.
- Desarrollo frontend y creativo asistido: la model card del modelo base destaca mejoras en codigo para entregables visuales, lo que lo hace adecuado para generar componentes de interfaz, escenas 3D o logica de videojuegos integrada en flujos con herramientas profesionales.
- Agentes autonomos de largo horizonte: la arquitectura esta optimizada para tareas agenticas sostenidas, por lo que puede encadenar multiples pasos de razonamiento y uso de herramientas en flujos de trabajo de conocimiento.
- Procesamiento de imagenes con descripcion textual: gracias al proyector de vision Q8_0 y al pipeline image-text-to-text, puede realizar captioning, respuesta a preguntas sobre imagenes o extraccion de informacion de capturas y diagramas.
- Despliegue en estaciones de trabajo con VRAM limitada: las cuantizaciones IQ2_S (13,386 GB) e IQ3_XXS (15,537 GB) permiten ejecutar el modelo en GPU de consumo de 16-24 GB mediante `llama.cpp`, con perdidas de calidad medidas y acotadas (KL medio de 0,197 y 0,123 respectivamente).
- Investigacion sobre cuantizacion de precision mixta: el repositorio incluye asignaciones por tensor y graficas de divergencia KL, lo que lo convierte en una referencia practica para estudiar el impacto de esquemas GSQ-RCO frente a BF16.

## Benchmarks y rendimiento

La model card proporciona mediciones de divergencia KL frente a BF16 realizadas en NVIDIA H200 con `llama.cpp` (commit `59b7165`, `-ngl 99`) y la tabla de n-gramas Q8_0, sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | bpw | Wiki KL | Chat KL | Held KL | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 16,613 GB | 3,50 | 0,110589 | 0,056566 | 0,127860 | 0,098338 | 6/7 |
| GSQ-RCO IQ3_XXS | 15,537 GB | 3,25 | 0,136445 | 0,069670 | 0,161984 | 0,122700 | 6/7 |
| GSQ-RCO Q2_K_XL | 14,462 GB | 3,00 | 0,177519 | 0,090303 | 0,202761 | 0,156861 | 6/7 |
| GSQ-RCO IQ2_S | 13,386 GB | 2,75 | 0,220928 | 0,113916 | 0,257617 | 0,197487 | 6/7 |

Todas las variantes obtienen 6/7 respuestas correctas en la prueba de respuestas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,4 GB y 16,6 GB para el backbone segun la cuantizacion, mas la tabla de n-gramas (11,52 GB en IQ4_NL o 21,76 GB en Q8_0) y, si se usa vision, 0,61 GB adicionales del proyector.
- GPU recomendadas: NVIDIA H200 para las mediciones de referencia; cualquier GPU con al menos 16-24 GB de VRAM puede ejecutar las variantes IQ2_S e IQ3_XXS.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (por ejemplo RTX 4090) con las cuantizaciones IQ2_S, Q2_K_XL e IQ3_XXS; en tarjetas de 16 GB solo con IQ2_S y margen reducido.
- Opciones de despliegue: `llama.cpp` (`llama-cli` para texto, `llama-mtmd-cli` para imagen con `--mmproj`), y descarga mediante `hf download`. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantizacion GGUF esta pensada para `llama.cpp`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35,9B totales, A3B activos | 1.000.000 tokens | Transformers (BF16) | Apache-2.0 | Hugging Face, API Qwen Cloud |
| Qwen4-35B-A3B-GSQ-RCO IQ3_S | 35,9B totales, A3B activos | 1.000.000 tokens | GGUF, 16,613 GB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-GSQ-RCO IQ2_S | 35,9B totales, A3B activos | 1.000.000 tokens | GGUF, 13,386 GB | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw estan destinadas a configuraciones con memoria limitada y presentan divergencia KL creciente: el Mean KL pasa de 0,098 en IQ3_S a 0,197 en IQ2_S, lo que implica degradacion de calidad medible frente a BF16.
- La tabla de n-gramas debe descargarse y cargarse por separado con `--ple`; sin ella, el modelo no funciona segun lo previsto.
- El uso de vision requiere pasar `--mmproj mmproj-Qwen4-35B-A3B-Q8_0.gguf` a `llama-mtmd-cli`, anadiendo 0,61 GB de memoria.
- Los idiomas soportados no estan documentados en la informacion disponible, por lo que no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o tasas de alucinacion para esta cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026, por lo que la validacion de la comunidad es limitada.
- El tamano total del repositorio (93,9 GB) incluye multiples variantes de cuantizacion; descargar solo los archivos necesarios con `--include`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-gsq-rco-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
