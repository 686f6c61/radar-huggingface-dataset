# Xylolabs/granite-4.2-30b-MLX-8bit

## Resumen

granite-4.2-30b-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon del modelo ibm-granite/granite-4.2-30b de IBM, publicada por Xylolabs mediante la libreria MLX. No se trata de un modelo nuevo, sino de una conversion de pesos que permite ejecutar un modelo de aproximadamente 29.300 millones de parametros en equipos Mac con memoria unificada, manteniendo una fidelidad muy alta respecto a la referencia en BF16.

La relevancia de esta ficha reside en que el modelo base no esta documentado en la informacion disponible: la model card del repositorio se limita a describir el proceso de cuantizacion, los resultados de divergencia KL y los requisitos de hardware. Por tanto, los datos de arquitectura, entrenamiento, contexto nativo o capacidades del modelo original deben considerarse no disponibles salvo lo que se puede inferir de los metadatos.

La cuantizacion usa aritmetica afin de 8 bits con grupo de 64, manteniendo normas, escalas y sesgos en BF16. El repositorio ocupa 31,1 GB y esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial siempre que se respeten las condiciones de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base granite-4.2-30b de IBM; no se detalla en la informacion) |
| Parametros totales | 29.276.770.304 (29,28 mil millones) |
| Parametros activos | no disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card (contexto soportado en la cuantizacion) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base granite-4.2-30b. Lo unico verificable es que el checkpoint cuantizado conserva 29.276.770.304 parametros y que la cuantizacion se aplica sobre las matrices lineales con aritmetica afin de 8 bits y grupo de 64, mientras que las normas, escalas y sesgos se mantienen en BF16 para preservar la estabilidad numerica.

El proceso de calibracion documentado menciona una variante de 4 bits con calibracion Hessian OBS (mixed affine 4/6/8 bits) publicada en paralelo, pero el checkpoint de 8 bits no detalla el dataset de calibracion ni el numero de tokens de entrenamiento original. No hay informacion sobre RLHF, DPO ni composicion del corpus de preentrenamiento.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es text-generation y el tag conversational aparece en los metadatos del repositorio.
- Razonamiento y codigo: no se documentan capacidades especificas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Ejecucion local en Apple Silicon mediante MLX: capacidad verificada por la libreria y el comando de ejemplo de la model card.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo cabe en equipos de 48 GB o mas y permite generar texto sin conexion usando `mlx_lm.generate`, lo que resulta util para prototipado y demos en portatiles Apple Silicon.
- Evaluacion de calidad de cuantizaciones: con una divergencia KL media de 0,004315 en WikiText-2 y un 97,45% de acuerdo top-1, sirve como referencia para comparar otras tecnicas de cuantizacion sobre el mismo modelo base.
- Desarrollo de asistentes conversacionales en local: el tag conversational y el pipeline de generacion de texto permiten construir chatbots de escritorio que no envian datos a la nube.
- Procesamiento de documentos largos en local: con 32K de contexto en la configuracion de hardware documentada, se pueden resumir o extraer informacion de documentos extensos en un Mac Studio.
- Fine-tuning ligero o adaptacion posterior: al estar en safetensors y Apache 2.0, se puede usar como punto de partida para ajustes con LoRA en entornos MLX, aunque no se documenta soporte oficial.
- Benchmarking de hardware Apple: util para medir throughput y latencia de un modelo de ~29B en distintas configuraciones de memoria unificada (48, 64, 128 y 256 GB).

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 8-bit | MLX 4-bit OBS (referencia) |
|---|---|---|
| Tamano | 31,11 GB | 21,52 GB |
| WikiText-2 KL | 0,004315 | 0,053661 |
| WikiText-2 top-1 | 97,45% | 90,90% |
| Held-out KL | 0,002718 | 0,031955 |
| Held-out top-1 | 97,95% | 93,08% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 31,11 GB de pesos; con overhead de ejecucion se recomienda un minimo de 48 GB de memoria unificada.
- Equipos soportados segun la model card: MacBook Pro o Mac mini con 48 GB, MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, ya que el formato es MLX para Apple Silicon; no se documenta conversion a CUDA.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-4.2-30b-MLX-8bit | 29,28B | 32K | MLX safetensors 8-bit | Apache 2.0 | KL 0,0043 en WikiText-2 |
| Xylolabs/granite-4.2-30b-MLX-4bit | 29,28B | 32K | MLX safetensors 4/6/8-bit mixto | Apache 2.0 | 21,52 GB, KL 0,0537 |
| ibm-granite/granite-4.2-30b | 29,28B | no disponible | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinacion ni evaluaciones de seguridad del modelo base.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- El contexto de 32K aparece asociado a la tabla de hardware; no se confirma si es el contexto nativo del modelo base o una limitacion de la configuracion de ejecucion.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia y las condiciones del modelo base ibm-granite/granite-4.2-30b antes de desplegarlo en produccion.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estandar para CUDA en este repositorio.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- La fecha de creacion indicada (2026-12-04) es futura respecto a la mayoria de referencias habituales; conviene verificar la integridad y procedencia de los pesos antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Variante 4-bit emparejada: https://huggingface.co/Xylolabs/granite-4.2-30b-MLX-4bit
- Repositorio de herramientas Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
