# Xylolabs/granite-3.3-8b-base-MLX-8bit

## Resumen

Xylolabs/granite-3.3-8b-base-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo base ibm-granite/granite-3.3-8b-base de IBM, publicada por Xylolabs para su ejecucion en Apple Silicon. No se trata de un modelo nuevo, sino de una conversion de pesos orientada al framework MLX de Apple, que permite cargar y ejecutar el modelo de forma nativa en chips de la serie M mediante memoria unificada. El modelo subyacente es un transformer decoder-only de 8.170.835.968 parametros (aproximadamente 8,17 mil millones), entrenado por IBM bajo licencia Apache 2.0.

La relevancia de esta publicacion radica en que ofrece una alternativa de cuantizacion de 8 bits con perdida de calidad muy baja respecto al modelo de referencia en BF16: la model card reporta una divergencia KL media de 0,000957 en WikiText-2 y un 98,05 % de acuerdo en el token top-1, lo que la situa practicamente al nivel del original. El repositorio ocupa 8,7 GB y esta pensado para Mac con memoria unificada de 16 GB en adelante, con ventanas de contexto de 8K a 32K segun el equipo.

El modelo base es un modelo de tipo base, es decir, no ha sido ajustado para seguir instrucciones ni para conversacion, por lo que su uso natural es la continuacion de texto y el ajuste fino posterior. La ficha se centra en la version cuantizada y en las caracteristicas documentadas por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base ibm-granite/granite-3.3-8b-base); cuantizacion MLX de 8 bits |
| Parametros totales | 8.170.835.968 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens segun hardware (8K en equipos de 16 GB); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits afina con grupo de 64, normas/escalas/sesgos en BF16; existe version hermana de 4 bits (OBS) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de IBM perteneciente a la familia Granite 3.3, con 8,17 mil millones de parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; al tratarse de un modelo base, lo habitual es que no incluya ajuste por preferencias, pero este dato no se confirma en la documentacion disponible.

La innovacion tecnica de esta publicacion es la cuantizacion: se aplica cuantizacion afina de 8 bits con grupo de 64 y se mantienen las normas, escalas y sesgos en BF16 para preservar la precision. El autor reporta que la version de 4 bits utiliza calibracion OBS (Optimal Brain Surgeon) basada en Hessiano, mientras que la de 8 bits se evalua con divergencia KL en BF16. La evaluacion se realiza contra la referencia en BF16 sobre WikiText-2 y prosa reservada, midiendo divergencia KL media y acuerdo top-1.

## Capacidades

- Generacion de texto y continuacion de texto: al ser un modelo base, su funcion principal es completar y continuar secuencias, no mantener dialogos instruidos.
- Razonamiento y conocimiento general: hereda las capacidades del modelo Granite 3.3 base de IBM, aunque no se detallan en la informacion disponible.
- Codigo y matematicas: no se documentan capacidades especificas en la informacion proporcionada.
- Tool calling / function calling: no disponible para un modelo base sin ajuste de instrucciones.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el modelo es exclusivamente de texto.
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte de cuantizacion de 8 bits y 4 bits.

## Casos de uso

- Ajuste fino sobre dominio especifico: al ser un modelo base de 8,17 B con licencia Apache 2.0, se puede reentrenar o hacer LoRA sobre corpus propios (legal, medico, industrial) para tareas de continuacion y clasificacion, partiendo de una cuantizacion de 8 bits que conserva el 98 % del acuerdo top-1 del original.
- Generacion de texto asistida en local en Mac: con 16 GB de memoria unificada se puede ejecutar con contexto de 8K para autocompletado, redaccion o resumenes en un portatil Apple, sin depender de la nube.
- Prototipado rapido en equipos de desarrollo con Apple Silicon: el formato MLX permite cargar el modelo con `mlx_lm.generate` en una sola linea, lo que acelera la experimentacion con prompts y temperaturas antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16, de modo que el modelo sirve como referencia para medir el impacto de la cuantizacion de 8 bits frente a la de 4 bits en tareas de generacion.
- Pipeline de generacion de datos sinteticos: un modelo base de este tamano puede emplearse para generar grandes volumenes de texto de dominio que luego se filtran y se usan para entrenar modelos mas pequenos, aprovechando la licencia permisiva.
- Investigacion en eficiencia de inferencia: el par 8 bits/4 bits del mismo modelo permite estudiar el compromiso entre tamano (8,68 GB frente a 5,99 GB) y calidad (KL 0,000957 frente a 0,0234), util para publicaciones sobre cuantizacion.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de cuantizacion frente a la referencia en BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | MLX 8 bits | MLX 4 bits (OBS) |
|---|---:|---:|
| Tamano | 8,68 GB | 5,99 GB |
| WikiText-2 KL | 0,000957 | 0,023402 |
| WikiText-2 top-1 | 98,05 % | 92,66 % |
| Held-out KL | 0,001078 | 0,019255 |
| Held-out top-1 | 97,97 % | 92,45 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,68 GB de pesos; en la practica el autor indica que cabe en equipos de 16 GB de memoria unificada con contexto de 8K, y de 24 GB en adelante con contexto de 32K.
- GPU recomendadas: chips Apple Silicon (serie M) con memoria unificada de 16, 24, 36, 48, 64, 128 o 256 GB segun la tabla del autor (MacBook Air, Mac mini, MacBook Pro, Mac Studio, Mac Studio Ultra).
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada; no se documenta soporte para GPU NVIDIA en esta publicacion, que esta orientada a MLX.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/granite-3.3-8b-base-MLX-8bit | 8,17 B | 8K-32K segun hardware | MLX 8 bits (safetensors) | Apache 2.0 | Hugging Face, 64 descargas |
| Xylolabs/granite-3.3-8b-base-MLX-4bit | 8,17 B | 8K-32K segun hardware | MLX 4 bits (OBS) | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.3-8b-base | 8,17 B | No disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face (modelo original) |

No se dispone en la informacion proporcionada de comparativas con otros modelos de tamano similar (por ejemplo, Llama 3.1 8B o Mistral 7B) en terminos de rendimiento en tareas.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversacion de forma fiable; para uso conversacional requiere ajuste fino o un modelo instruct derivado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la informacion disponible.
- Idiomas: no se especifica la cobertura linguistica en la informacion proporcionada; no se debe asumir un rendimiento multilingue sin evaluacion previa.
- Contexto limitado por hardware: en equipos de 16 GB el contexto practico se reduce a 8K tokens, frente a los 32K en configuraciones de 24 GB o mas.
- Dependencia de plataforma: el formato MLX esta disenado para Apple Silicon; no es directamente portable a CUDA ni a CPU generica sin conversion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de atribucion y verificar las condiciones del modelo base.
- La cuantizacion introduce una perdida minima pero no nula (KL 0,000957 en WikiText-2); para tareas sensibles a la precision conviene validar contra el modelo en BF16.
- No se documentan sesgos conocidos especificos en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-MLX-8bit
- Version hermana de 4 bits: https://huggingface.co/Xylolabs/granite-3.3-8b-base-MLX-4bit
- Modelo base de IBM: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md (dentro del repositorio del modelo)
