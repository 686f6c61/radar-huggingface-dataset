# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-3bit es una cuantizacion en formato MLX affine de 3 bits del modelo mistralai/Mistral-7B-Instruct-v0.3, publicada por Xylolabs. El objetivo es claro: permitir ejecutar un modelo instruct de 7.248 millones de parametros en equipos Apple Silicon con memoria unificada limitada, reduciendo el peso de los pesos de aproximadamente 14,5 GB en BF16 a 3.390 GB (3,74 bits por peso). Se trata, por tanto, de una pieza de infraestructura de inferencia mas que de un modelo nuevo.

El modelo base es un transformer decoder-only denso de Mistral AI, con vocabulario extendido a 32.768 tokens, tokenizer v3 y soporte nativo de function calling. La cuantizacion emplea una tecnica de Full-Hessian de dos pasadas con OBS (Optimal Brain Surgeon) y reconstruccion por bloques, y aplica un mapa de precision mixta: las proyecciones v del mecanismo de atencion se mantienen en 6 bits, los embeddings y la cabeza LM en 8 bits, y el resto de proyecciones en 3 bits.

Su relevancia actual reside en que ofrece un punto de operacion por debajo de 4,5 bits por peso con metricas de divergencia KL publicadas frente al modelo BF16 de referencia, algo poco habitual en cuantizaciones agresivas para MLX. Con 3.390 GB de pesos, cabe en Macs con 8 GB de memoria unificada, aunque con margen ajustado para el contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral-7B-v0.3), cuantizado en MLX affine |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Mistral-7B-Instruct-v0.3 soporta 32.768 tokens) |
| Tipos de cuantizacion | MLX affine de 3 bits (grupo 64) en proyecciones q/k/o y MLP; 6 bits (grupo 64) en v_proj de las 32 capas; 8 bits (grupo 64) en embeddings y LM head; RMSNorm en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un unico archivo model.safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3: un transformer decoder-only denso con atencion de ventana deslizante y atencion completa alternadas, 32 capas, atencion multi-cabeza con query/key/value agrupadas y RMSNorm. El modelo base fue entrenado por Mistral AI y posteriormente ajustado por instrucciones para dar lugar a la variante Instruct v0.3, que amplia el vocabulario a 32.768 tokens con el tokenizer v3 y anade soporte de function calling. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni los detalles de RLHF o DPO del modelo original.

La innovacion de esta publicacion es el proceso de cuantizacion. Xylolabs aplica una optimizacion OBS (Optimal Brain Surgeon) con Hessiano completo en dos pasadas y reconstruccion por bloques, en lugar de una cuantizacion round-to-nearest. Ademas, introduce un mapa de precision no uniforme que protege las proyecciones v de las 32 capas a 6 bits y mantiene embeddings y LM head a 8 bits, mientras comprime el resto a 3 bits. El resultado son 3,74 bits por peso efectivos y un archivo de 3.390 GB. La evaluacion se realiza comparando la divergencia KL y la tasa de acuerdo top-1 frente a las salidas BF16 del modelo original sobre WikiText-2 y un conjunto held-out.

## Capacidades

- Generacion de texto conversacional multi-turno en formato instruct.
- Razonamiento general y respuesta a instrucciones complejas.
- Generacion de codigo y explicacion de fragmentos de codigo.
- Matematicas basicas y resolución de problemas aritmeticos paso a paso.
- Function calling / tool calling nativo, heredado del modelo base v0.3 (tokenizer v3).
- Soporte de plantillas de chat mediante el tokenizer de Mistral.
- Capacidades multilingues: no detalladas en la informacion disponible; el modelo base tiene cobertura multilingue, pero no se especifican idiomas concretos.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente local en Mac: ejecutar el modelo con mlx-lm en un MacBook con 8 o 16 GB de memoria unificada para tareas de chat y redaccion sin conexion, gracias a los 3.390 GB de pesos.
- Prototipado rapido de aplicaciones conversacionales: usar el modelo como backend local en fase de desarrollo antes de migrar a una API alojada, con la ventaja de no depender de red ni de coste por token.
- Automatizacion de tareas de extraccion y resumen: procesar documentos y correos en local con contexto moderado, aprovechando la ventana del modelo base, sin enviar datos sensibles a terceros.
- Agentes con tool calling en entornos de escritorio: integrar el modelo en un flujo que invoque funciones locales (sistema de archivos, calendario, scripts) mediante el soporte de function calling del modelo base.
- Generacion de codigo asistida en el editor: completar y explicar fragmentos de codigo en un plugin local para macOS, con latencia aceptable en Apple Silicon.
- Educacion y experimentacion: servir de banco de pruebas para estudiar el impacto de la cuantizacion de 3 bits en la calidad de salida, comparando con las variantes de 4, 6 y 8 bits del mismo autor.
- Evaluacion de cuantizaciones en investigacion: utilizar las metricas KL y top-1 publicadas como referencia para validar tecnicas propias de cuantizacion sobre el mismo modelo base.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia (WikiText-2 con 80 fragmentos de 512 tokens; held-out con 40 fragmentos de 512 tokens; token inicial ID 1 por fragmento).

| Cuantizacion | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 (%) | KL held-out | Top-1 held-out (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7.701 | 0.000540 | 98.60 | 0.000732 | 98.65 | 6/7 |
| Xylolabs MLX 6-bit | 5.957 | 0.001894 | 97.90 | 0.002579 | 97.77 | 6/7 |
| Xylolabs MLX 4-bit | 4.203 | 0.021049 | 93.50 | 0.025143 | 93.57 | 6/7 |
| Xylolabs MLX 3-bit | 3.390 | 0.102687 | 86.45 | 0.133357 | 84.07 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La caida de fidelidad de la variante de 3 bits es notable frente a 4 bits: la KL se multiplica por aproximadamente 5 y el acuerdo top-1 baja unos 7 puntos porcentuales.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3.390 GB solo para pesos; con overhead de runtime MLX y cache KV conviene reservar al menos 5-6 GB para contexto corto y 8 GB o mas para contextos largos.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el framework MLX. No es compatible con CUDA ni con GPUs NVIDIA o AMD.
- Cabe en GPU de consumo Apple: si, en equipos con 8 GB de memoria unificada o superior; en 8 GB el margen para contexto es muy limitado.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y API Python), y servidores compatibles con MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 3-bit | 7.248 M | No disponible (base: 32.768) | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face |
| Xylolabs Mistral-7B-Instruct-v0.3 MLX 4-bit | 7.248 M | No disponible (base: 32.768) | MLX safetensors, Apple Silicon | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7.248 M | 32.768 | safetensors, GPU/CPU | Apache 2.0 | Hugging Face |

La comparativa directa mas util es con las otras cuantizaciones del mismo autor: la de 4 bits ocupa 4.203 GB y mantiene un top-1 del 93,50 %, mientras que la de 3 bits ahorra 0,8 GB a costa de bajar al 86,45 %. Para equipos con 8 GB de memoria unificada, la de 3 bits es la unica opcion viable con contexto util. No se dispone de datos de benchmarks de tareas que permitan comparar con alternativas de otros autores.

## Limitaciones y advertencias

- Perdida de calidad medible: la divergencia KL de 0,1027 y el acuerdo top-1 del 86,45 % en WikiText-2 indican una degradacion sustancial frente al modelo BF16; no es adecuada para tareas que exijan alta fidelidad.
- Riesgo de alucinacion: inherente al modelo base y acentuado por la cuantizacion agresiva; conviene validar las salidas en produccion.
- Sesgos: no documentados en la informacion proporcionada; el modelo base hereda los sesgos de sus datos de entrenamiento, no detallados.
- Limitaciones de idioma: no se especifican los idiomas soportados; el rendimiento en castellano no esta garantizado ni medido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Mistral-7B-Instruct-v0.3, que es la obra derivada.
- Dependencia de plataforma: solo funciona en Apple Silicon con MLX; no es desplegable en infraestructura CUDA convencional.
- Contexto efectivo reducido en equipos de 8 GB: la cache KV limita la longitud practica de contexto aunque el modelo base soporte 32.768 tokens.
- Formato de pesos unico: un solo archivo safetensors; no hay versiones GGUF ni ONNX en este repositorio.
- Fecha de publicacion futura en los metadatos (diciembre de 2026), lo que puede indicar un repo reciente con poca validacion comunitaria (0 likes, 252 descargas).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX LM: https://github.com/ml-explore/mlx-lm
- Libreria mistral-inference: https://github.com/mistralai/mistral-inference
