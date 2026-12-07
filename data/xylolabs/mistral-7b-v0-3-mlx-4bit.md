# Xylolabs/Mistral-7B-v0.3-MLX-4bit

## Resumen

Xylolabs/Mistral-7B-v0.3-MLX-4bit es una cuantizacion en 4 bits del modelo Mistral-7B-v0.3 de Mistral AI, empaquetada en el formato MLX para su ejecucion nativa en Apple Silicon. No se trata de un modelo nuevo, sino de una redistribucion optimizada de los pesos originales: el autor (Xylolabs) aplica cuantizacion de 4 bits y publica los pesos en safetensors compatibles con la libreria `mlx-lm`, reduciendo el tamano del repositorio a 4,2 GB frente a los aproximadamente 14,5 GB del modelo en BF16.

El modelo base, Mistral-7B-v0.3, es un transformer decoder-only denso de 7.248 millones de parametros con una ventana de contexto de 32K tokens y licencia Apache-2.0. Esta version cuantizada conserva la arquitectura y el vocabulario del original, pero sacrifica precision numerica a cambio de un footprint de memoria mucho menor, lo que permite ejecutarlo en equipos Apple con memoria unificada de forma local y sin dependencia de GPU dedicadas.

La relevancia de esta ficha radica en su utilidad practica para desarrolladores que trabajan en macOS: es una via directa para desplegar un modelo de 7B con contexto largo en portatiles y estaciones Apple Silicon, con un coste de calidad medido y documentado por el autor (divergencia KL frente a BF16). Es importante senalar que no es un modelo afinado ni alineado adicionalmente: hereda el comportamiento, los sesgos y las capacidades del Mistral-7B-v0.3 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (segun la model card) |
| Tipos de cuantizacion | 4-bit (esta version); existe tambien una variante 8-bit del mismo autor |
| Idiomas soportados | no disponible (la model card no especifica lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX); repositorio de 4,2 GB |
| Libreria de inferencia | mlx-lm (MLX) |
| Modelo base | mistralai/Mistral-7B-v0.3 |
| Relacion con el base | quantized |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3: un transformer decoder-only denso con atencion por grupos (GQA) y las innovaciones propias de la familia Mistral 7B, como la ventana de contexto de 32K tokens en la version v0.3. Esta publicacion no entrena ni afina el modelo: unicamente aplica cuantizacion de 4 bits sobre los pesos originales y los convierte al formato MLX. Por tanto, los datos de entrenamiento, el numero de tokens y el proceso de alineacion (RLHF/DPO) son los del modelo base y no se detallan en la informacion disponible de esta ficha.

La innovacion tecnica de este repositorio es la cuantizacion en si y la evaluacion de su impacto. El autor publica metricas de divergencia KL y acuerdo top-1 frente a una referencia BF16, tanto sobre WikiText-2 como sobre un conjunto held-out, lo que permite cuantificar la perdida de calidad introducida por el paso a 4 bits. No se documenta en la informacion disponible si se emplea decodificacion especulativa, atencion lineal u otras optimizaciones de inferencia mas alla de la propia libreria MLX.

## Capacidades

- Generacion de texto autoregresiva en el mismo rango de capacidades que Mistral-7B-v0.3 (redaccion, resumen, respuesta a preguntas).
- Razonamiento y matematicas de nivel 7B, limitado por el modelo base y por la perdida de precision de la cuantizacion.
- Generacion de codigo, heredada del modelo base; no hay datos especificos de esta cuantizacion sobre HumanEval u otros benchmarks de codigo.
- Contexto largo de hasta 32K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Soporte multilingue heredado del modelo base; la lista concreta de idiomas no esta disponible en esta ficha.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Inferencia local en Mac: ejecutar un modelo de 7B con contexto de 32K directamente en un Mac con Apple Silicon usando `mlx-lm`, sin GPU dedicada ni servicios en la nube, gracias a los 4,2 GB de pesos.
- Prototipado rapido en portatil: validar prompts, plantillas y flujos conversacionales en local antes de mover la carga a un entorno de servidor, con un coste de calidad medido (KL de 0,017 frente a BF16).
- Procesamiento de documentos largos: resumir o extraer informacion de contratos, informes o articulos que quepan en la ventana de 32K tokens, aprovechando el contexto extendido del modelo base.
- Asistente de redaccion offline: generar borradores y reescrituras en entornos sin conectividad o con requisitos de privacidad, manteniendo los datos en el dispositivo.
- Educacion e investigacion: estudiar el efecto de la cuantizacion 4-bit comparando directamente esta version con la 8-bit del mismo autor y con la referencia BF16, usando las metricas publicadas.
- Generacion de codigo en local: autocompletar y explicar fragmentos de codigo en un flujo de desarrollo en macOS, con la salvedad de que no hay benchmarks especificos de codigo para esta cuantizacion.
- Base para experimentos de cuantizacion: servir como punto de partida reproducible para medir divergencia KL y acuerdo top-1 en pipelines propios.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a una referencia BF16 (no benchmarks de tareas como MMLU o GSM8K, que no estan disponibles en la informacion proporcionada):

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 4,20 GB | 7,70 GB |
| WikiText-2 KL | 0,017051 | 0,000401 |
| WikiText-2 top-1 | 93,00% | 98,68% |
| Held-out KL | 0,016665 | 0,000544 |
| Held-out top-1 | 92,97% | 98,59% |

Los datos muestran que la version 4-bit mantiene un acuerdo top-1 cercano al 93% respecto a BF16, con una divergencia KL de aproximadamente 0,017, mientras que la 8-bit se acerca al 98,6% con una KL dos ordenes de magnitud menor. No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos 4-bit ocupan 4,2 GB; con overhead de contexto y cache de atencion, se recomienda un minimo practico de 8 GB de memoria unificada para contextos moderados y 16 GB o mas para aprovechar los 32K tokens.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta disenado para Apple Silicon (M1, M2, M3, M4 y posteriores). La model card lista equipos con 128, 256 y 512 GB de memoria unificada, aunque el modelo cabe en configuraciones mucho menores.
- Cabe en consumer: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; en GPU consumer NVIDIA no es el formato nativo (requeriria conversion a GGUF u otro formato).
- Opciones de despliegue: `mlx-lm` (libreria oficial para ejecutar estos pesos); no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI para este repositorio concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Formato |
|---|---|---:|---:|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 7,25B | 32K | 4,20 GB | Apache-2.0 | MLX safetensors |
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 7,25B | 32K | 7,70 GB | Apache-2.0 | MLX safetensors |
| mistralai/Mistral-7B-v0.3 (BF16) | 7,25B | 32K | ~14,5 GB | Apache-2.0 | safetensors |

La comparativa directa mas relevante es con la variante 8-bit del mismo autor y con el modelo base en BF16: la 4-bit ofrece el menor footprint (4,2 GB) a costa de una mayor divergencia KL (0,017 frente a 0,0004 de la 8-bit). No se dispone de datos de rendimiento en tareas estandar que permitan comparar con otros modelos de 7B de la competencia.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: la divergencia KL de 0,017 y el acuerdo top-1 del 93% implican que las salidas pueden diferir del modelo BF16, especialmente en tareas sensibles a la precision numerica.
- Sesgos heredados: al no haber afinado ni alineado adicionalmente, el modelo conserva los sesgos del Mistral-7B-v0.3 original, que no se documentan en esta ficha.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion puede agravarlo en contextos largos o dominios especializados.
- Idiomas: la lista de idiomas soportados no esta disponible; el rendimiento multilingue es el del modelo base y no se ha verificado para esta cuantizacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio, que documenta los cambios respecto al modelo original.
- Dependencia de plataforma: el formato MLX esta orientado a Apple Silicon; en otros entornos requiere conversion previa.
- Contexto: aunque se anuncian 32K tokens, el rendimiento real en contextos muy largos no se ha medido en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de benchmarks del repositorio: BENCHMARKS.md y accuracy-by-size.csv (incluidos en el propio repositorio de Hugging Face)
