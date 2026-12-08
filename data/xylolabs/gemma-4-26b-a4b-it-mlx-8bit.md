# Xylolabs/gemma-4-26B-A4B-it-MLX-8bit

## Resumen

Gemma-4-26B-A4B-it-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo google/gemma-4-26B-A4B-it, publicada por Xylolabs. El sufijo "A4B" del nombre indica que el modelo original es una arquitectura de mezcla de expertos (MoE) con aproximadamente 26 mil millones de parametros totales y unos 4 mil millones activos por token, aunque la model card no detalla la configuracion de expertos. Esta version esta pensada especificamente para ejecutarse con la libreria mlx-lm sobre Apple Silicon.

El paquete incluye unicamente los pesos de texto: la torre de vision del modelo original ha sido eliminada deliberadamente, por lo que el modelo resultante es solo de generacion de texto. El repositorio ocupa 26,8 GB y declara 25.233.053.440 parametros en sus ficheros safetensors. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia practica es que permite ejecutar un modelo de 26B parametros MoE en equipos Apple con memoria unificada de 128 GB o mas, manteniendo una fidelidad de cuantizacion alta (KL de 0,005 frente al BF16 de referencia y un 97,60% de acuerdo top-1). Es, por tanto, una opcion para desarrollo local en macOS con requisitos de memoria elevados pero sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el sufijo A4B del modelo base; detalles de configuracion no disponibles |
| Parametros totales | 25.233.053.440 (segun safetensors) |
| Parametros activos | Aproximadamente 4B (inferido del sufijo A4B); cifra exacta no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe una variante 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B-it, una variante instruct de la familia Gemma 4 con arquitectura de mezcla de expertos: el nombre A4B indica activacion de aproximadamente 4 mil millones de parametros sobre un total de unos 26 mil millones, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card de esta cuantizacion no aporta informacion sobre el dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original de Google y no se reproducen aqui.

La innovacion tecnica de esta publicacion es el proceso de conversion y cuantizacion a 8 bits para MLX. El autor reporta metricas de fidelidad frente a una referencia BF16 en formato GGUF de llama.cpp sobre texto con plantilla de chat: divergencia KL de 0,005099 y acuerdo top-1 del 97,60%. La model card incluye tambien graficas de KL y top-1 por tamano de fichero y una comparacion con la variante 4-bit (KL 0,076783, top-1 90,142%). Se elimino la torre de vision del modelo original, por lo que la arquitectura efectiva es solo de texto.

## Capacidades

- Generacion de texto conversacional con plantilla de chat instruct.
- Razonamiento y respuesta a instrucciones, heredado del modelo base instruct.
- Generacion de codigo y matematicas: capacidad esperable del modelo base, aunque no se documentan benchmarks en esta ficha.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no documentadas; el listado de idiomas figura como no disponible.
- Vision: no soportada, la torre de vision fue eliminada en esta conversion.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Desarrollo local en macOS: ejecutar el modelo con mlx-lm sobre un Mac con 128 GB o mas de memoria unificada, usando el comando de la model card como punto de partida para prototipos de generacion de texto.
- Asistentes conversacionales de escritorio: integrar el modelo en aplicaciones nativas de macOS que necesiten conversaciones multi-turno con hasta 32K tokens de contexto, sin depender de servicios en la nube.
- Procesamiento de documentos largos en local: resumen y extraccion de informacion sobre textos que quepan en la ventana de 32K tokens, aprovechando la cuantizacion 8-bit para mantener calidad cercana al BF16.
- Generacion de codigo en entornos de desarrollo: usar el modelo como asistente de programacion dentro de editores o scripts en Apple Silicon, con la ventaja de no enviar codigo a terceros.
- Investigacion y evaluacion de cuantizaciones: servir como referencia 8-bit para comparar fidelidad (KL, top-1) frente a la variante 4-bit y frente a otros formatos como GGUF en estudios de compresion de modelos.
- Prototipado de pipelines de texto en equipos de ciencia de datos con hardware Apple: validar flujos de generacion, clasificacion o extraccion antes de migrar a despliegues en GPU, dado el coste cero de licencia y la disponibilidad local.
- Fine-tuning o evaluacion comparativa: usar los pesos cuantizados como base para experimentos que no requieran la maxima precision, comparando resultados con el modelo original.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a una referencia BF16 GGUF de llama.cpp sobre texto con plantilla de chat, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Xylolabs MLX 8-bit | Xylolabs MLX 4-bit |
|---|---:|---:|
| Tamano | 26,81 GB | 14,47 GB |
| Divergencia KL | 0,005099 | 0,076783 |
| Acuerdo top-1 | 97,60% | 90,142% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 26,8 GB de pesos; con overhead de ejecucion conviene disponer de al menos 32 GB de memoria unificada, aunque la model card solo lista configuraciones de 128 GB, 256 GB y 512 GB.
- Hardware recomendado por el autor: Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta conversion, que depende de MLX y por tanto de Apple Silicon.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere un Mac con memoria unificada alta.
- Despliegue: mlx-lm version 0.32.2 o superior, con el comando `mlx_lm.generate`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Contexto maximo indicado en la tabla de hardware: 32K tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-MLX-8bit | 25,2B totales / ~4B activos | 32K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face, 243 descargas |
| Xylolabs/gemma-4-26B-A4B-it-MLX-4bit | 25,2B totales / ~4B activos | 32K | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 25,2B totales / ~4B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face (modelo base) |

La comparativa se limita a las variantes del mismo modelo base porque la informacion disponible no incluye otros modelos de la misma categoria con datos verificables. La diferencia principal entre las tres es el formato y la precision: la version 8-bit ofrece mayor fidelidad (KL 0,005 frente a 0,077 de la 4-bit) a cambio de casi el doble de tamano en disco.

## Limitaciones y advertencias

- Solo texto: la torre de vision fue eliminada, por lo que no admite entradas de imagen.
- Exclusivo de Apple Silicon: depende de mlx-lm y no puede desplegarse en GPU NVIDIA, AMD ni en CPU convencional con este formato.
- Requisito de memoria elevado: 26,8 GB de pesos implican equipos con memoria unificada grande; no es viable en Macs de gama media.
- Idiomas no documentados: no hay listado oficial de idiomas soportados en esta cuantizacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Tool calling y modo thinking: no confirmados en esta conversion; conviene verificar su funcionamiento antes de usarlos en produccion.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el fichero LICENSE y revisarse el NOTICE del autor por la conversion y cuantizacion.
- Fidelidad de cuantizacion: aunque el KL es bajo (0,005), no es identico al modelo original; para tareas sensibles a la precision conviene validar contra el BF16.
- Fecha de publicacion futura respecto a la informacion de referencia: verificar la vigencia de los enlaces y del modelo base antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (comparativa completa): https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit/blob/main/BENCHMARKS.md
