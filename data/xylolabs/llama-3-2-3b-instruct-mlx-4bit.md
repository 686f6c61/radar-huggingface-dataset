# Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit

## Resumen

Llama-3.2-3B-Instruct-MLX-4bit es una cuantizacion a 4 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para ejecucion sobre Apple Silicon mediante la libreria mlx-lm. Se trata de un modelo de generacion de texto conversacional de 3.000 millones de parametros en su version original, orientado a instrucciones, que aqui se distribuye como pesos safetensors cuantizados con un tamano de repositorio de 1,9 GB (1,850 GB de pesos segun la model card).

Su relevancia practica radica en la eficiencia de la cuantizacion: segun los datos del autor, este archivo de 4 bits obtiene una divergencia KL media de 0,0433 y una coincidencia Top-1 del 89,5 % frente a la referencia BF16 en WikiText-2, chat y prosa reservada, lo que representa una KL media un 60 % inferior a la de otro archivo de 4 bits de tamano similar publicado por otro autor. La model card indica que los pesos caben junto con una ventana de contexto de 32K en 16 GB de memoria unificada.

El modelo hereda la licencia Llama 3.2 y esta destinado a desarrolladores que quieran inferencia local de bajo consumo en Mac con chip Apple Silicon, sin depender de GPUs discretas ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo de la familia Llama 3.2 (no disponible el detalle de capas y dimensiones en la informacion proporcionada) |
| Parametros totales | 3B (modelo base meta-llama/Llama-3.2-3B-Instruct); el recuento de parametros del archivo cuantizado no esta verificado |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32K segun la model card (compatible con 16 GB de memoria unificada junto a los pesos) |
| Tipos de cuantizacion | 4 bits (menos de 4,5 bits por peso); el autor publica tambien variantes de 3, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License y Acceptable Use Policy) |
| Formato de pesos | safetensors (formato de modelo MLX para mlx-lm) |

## Arquitectura y entrenamiento

El archivo es una conversion y cuantizacion del modelo meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros ajustado para seguir instrucciones. Xylolabs no publica en la informacion disponible el detalle del metodo de cuantizacion aplicado (por ejemplo, tipo de agrupacion, calibracion o esquema de escalas), aunque el repositorio asociado en GitHub se denomina tensix-bfp-gptq, lo que sugiere el uso de tecnicas de cuantizacion post-entrenamiento basadas en GPTQ.

La cuantizacion se evalua frente a los pesos BF16 originales midiendo la divergencia KL media y la coincidencia Top-1 en tres conjuntos: WikiText-2, conversaciones de chat y prosa reservada. Con 1,850 GB de pesos, el archivo de 4 bits mantiene una KL media de 0,0433 y un Top-1 del 89,5 %, frente a la variante de 3 bits (0,1044 y 84,8 %) y las de 6 y 8 bits (0,0025 y 97,4 %; 0,0015 y 98,2 % respectivamente). No se detalla en la informacion proporcionada el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto conversacional con seguimiento de instrucciones, heredada del ajuste Instruct del modelo base.
- Razonamiento y respuesta multi-turno en tareas generales de lenguaje natural.
- Generacion de codigo y tareas de programacion basicas propias de un modelo de 3B ajustado a instrucciones.
- Capacidades multilingues: no disponibles como lista en la informacion proporcionada (el modelo base Llama 3.2 declara soporte multilingue, pero este archivo no lo detalla).
- Ejecucion local en Apple Silicon via mlx-lm, con carga directa desde Hugging Face.
- Integracion en flujos de agentes de programacion mediante el prompt de inicio rapido incluido en la model card.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling especifico ni modo de razonamiento extendido.

## Casos de uso

- Asistentes conversacionales locales en Mac: con 1,850 GB de pesos y soporte de hasta 32K de contexto en 16 GB de memoria unificada, el modelo permite mantener conversaciones multi-turno en un portatil Apple Silicon sin conexion a la nube.
- Prototipado de aplicaciones de chat con mlx-lm: la instalacion se reduce a `pip install -U mlx-lm` y un unico comando `mlx_lm.generate`, lo que facilita validar prompts y plantillas de chat antes de escalar a modelos mayores.
- Generacion de texto en entornos con recursos restringidos: al ocupar menos de 1,9 GB en disco y ejecutarse en memoria unificada, es adecuado para demos, pruebas de integracion y entornos de desarrollo sin GPU dedicada.
- Automatizacion interna con agentes de codigo: la model card incluye un prompt listo para que un agente descargue y ejecute el modelo, util en pipelines de evaluacion o generacion de borradores de codigo en local.
- Comparacion de calidades de cuantizacion: investigadores interesados en el efecto de 3, 4, 6 y 8 bits sobre la distribucion de probabilidades pueden usar las cuatro variantes del autor y sus metricas KL y Top-1 como referencia reproducible.
- Servicio de resumen y reescritura de documentos cortos en local: el contexto de 32K permite procesar articulos o informes completos en una sola pasada sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente a BF16:

| Archivo | Tamano (GB) | KL media | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs 3-bit | 1,680 | 0,1044 | 84,8 % |
| Xylolabs 4-bit (este archivo) | 1,850 | 0,0433 | 89,5 % |
| Xylolabs 6-bit | 2,766 | 0,0025 | 97,4 % |
| Xylolabs 8-bit | 3,414 | 0,0015 | 98,2 % |

Segun la model card, la KL media del archivo de 4 bits es aproximadamente un 60 % inferior a la de otro archivo de 4 bits de tamano similar publicado por otro autor. No se proporciona la tabla comparativa completa con esos terceros en la informacion disponible.

## Requisitos de hardware

- Memoria: 1,850 GB de pesos; la model card indica que caben con 32K de contexto en 16 GB de memoria unificada.
- Plataforma: Apple Silicon con soporte MLX (Mac con chip de la serie M); los pesos son de formato MLX y no se describe ejecucion en CUDA en la informacion disponible.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato de este archivo esta orientado a memoria unificada de Apple Silicon.
- Opciones de despliegue: mlx-lm mediante `mlx_lm.generate`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este archivo concreto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3B (base) | 32K | 4 bits MLX | llama3.2 | Hugging Face, mlx-lm |
| Xylolabs Llama-3.2-3B-Instruct-MLX-3bit | 3B (base) | 32K (no detallado para la variante) | 3 bits MLX | llama3.2 | Hugging Face |
| Xylolabs Llama-3.2-3B-Instruct-MLX-6bit | 3B (base) | 32K (no detallado para la variante) | 6 bits MLX | llama3.2 | Hugging Face |
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3B (base) | 32K (no detallado para la variante) | 8 bits MLX | llama3.2 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas de rendimiento frente a cuantizaciones de terceros aparte de la mencion cualitativa a un archivo de 4 bits de otro autor con una KL media superior en torno al 60 %.

## Limitaciones y advertencias

- Alucinacion: como modelo de 3B cuantizado a 4 bits, la fidelidad de las salidas es inferior a la de la version BF16; la coincidencia Top-1 del 89,5 % implica que cerca de una decima parte de las decisiones de siguiente token difieren de la referencia.
- Sesgos: no hay informacion sobre evaluaciones de sesgo ni sobre el dataset de ajuste instructivo en la informacion proporcionada.
- Idiomas: el archivo no declara la lista de idiomas soportados; debe verificarse antes de usarlo en produccion multilingue.
- Licencia: se aplican la Llama 3.2 Community License y la Acceptable Use Policy, con las restricciones de uso comercial y de redistribucion que establece el titular del modelo base; el uso comercial requiere cumplir dicha licencia.
- Plataforma: los pesos estan en formato MLX y requieren Apple Silicon y mlx-lm; no se describe su uso en ecosistemas CUDA.
- Contexto: el contexto de 32K declarado se apoya en disponer de 16 GB de memoria unificada; con menos memoria habra que reducir la ventana.
- Produccion: el autor no publica latencias, throughput ni resultados de benchmarks de calidad, y el recuento de parametros del archivo cuantizado no esta verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Guia de ejecucion en model zoo del autor: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mlx-4bit/
- Repositorio de assets y cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 3 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Graficas de precision: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit/resolve/main/accuracy-top1-dark.png
