# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit

## Resumen

Aion 1.0 Instruct 2.3B MLX 4-bit es una version cuantizada a 4 bits del modelo microsoft/Aion-1.0-Instruct-2.3B, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX (mlx-lm). El modelo original es un instructivo conversacional de 2.3B parametros orientado a generacion de texto, con soporte de ocho idiomas (ingles, aleman, espanol, portugues, italiano, frances, chino y japones) y una ventana de contexto de 32K tokens segun la tabla de recomendacion de hardware de la model card.

La relevancia de esta version concreta reside en el compromiso entre tamano y fidelidad numerica: el artefacto ocupa 1.64 GB en disco y, segun las metricas del autor frente a los pesos BF16 evaluados en float32 sobre chat reservado y WikiText-2, obtiene una divergencia KL media de 0.01738 y un acuerdo top-1 del 94.17%. Frente a la variante de 8 bits (2.43 GB, KL 0.00047, top-1 98.96%) sacrifica precision numerica a cambio de unos 800 MB de ahorro de memoria.

Se distribuye bajo licencia MIT, con el codigo de modelo portado por Xylolabs en el archivo aion_instruct.py, que mlx-lm solo carga si se pasa el flag --trust-remote-code. En el momento de la consulta acumula 715 descargas y 1 like en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2.3B (segun el ID del modelo y su base; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens (segun la tabla de recomendacion de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX); existe tambien una variante 8-bit del mismo autor |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors), con codigo de modelo en aion_instruct.py |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base microsoft/Aion-1.0-Instruct-2.3B (tipo de transformer, atencion, composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF o DPO). Tampoco se indica si se trata de un modelo denso o de mezcla de expertos. Lo unico documentado es que el modelo es de tipo instructivo y conversacional, con ajuste orientado a chat.

El trabajo de Xylolabs consiste en la cuantizacion de los pesos a MLX 4-bit y en el port del codigo del modelo a aion_instruct.py, necesario para que mlx-lm cargue la arquitectura original. La model card reporta metricas de fidelidad de la cuantizacion frente a los pesos BF16: divergencia KL media de 0.01738 y acuerdo top-1 del 94.17% sobre texto mixto de chat reservado y WikiText-2. No se documenta ninguna innovacion de decodificacion especulativa, atencion lineal ni otras tecnicas de aceleracion.

## Capacidades

- Generacion de texto en modo conversacional, con formato de chat instructivo.
- Razonamiento y generacion de codigo o matematicas: no se documentan evaluaciones especificas en la informacion disponible.
- Soporte multilingue en ocho idiomas: ingles, aleman, espanol, portugues, italiano, frances, chino y japones.
- Contexto de hasta 32K tokens, adecuado para conversaciones multi-turno y documentos de longitud media.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito (etiquetas think): no disponibles en la informacion proporcionada.
- Ejecucion local en Apple Silicon mediante MLX (mlx-lm 0.32.2 o superior).

## Casos de uso

- Asistente conversacional local en portatil Apple Silicon: con 1.64 GB de pesos y 32K de contexto, el modelo cabe holgadamente en equipos con 36 GB de memoria unificada o menos y permite mantener conversaciones multi-turno sin conexion a la nube, con coste marginal nulo por token.
- Atencion al cliente multilingue: el soporte de ocho idiomas permite atender consultas en espanol, frances, aleman, italiano, portugues, ingles, chino y japones desde un unico despliegue, reduciendo el numero de modelos en produccion.
- Generacion de texto y resumenes en aplicaciones de escritorio: integrado via mlx-lm en una app macOS o un script de linea de comandos, el modelo puede resumir y redactar documentos o correos en local, util cuando no se pueden enviar datos a servicios externos.
- Prototipado rapido de pipelines de chat: por su tamano reducido y su licencia MIT, es adecuado para sustituir modelos mayores en pruebas de integracion, evaluaciones de prompts o desarrollo de interfaces antes de migrar a un modelo mayor en produccion.
- Procesado por lotes en Mac Studio: la recomendacion del autor para Mac Studio con memoria unificada de 96 a 512 GB indica un uso previsto de inferencia local a escala de banco de pruebas o servidor pequeno, con carga de 1.64 GB por instancia.
- Aprendizaje y docencia: el par de cuantizaciones 4-bit y 8-bit con metricas KL y top-1 publicadas lo convierte en un caso practico para ilustrar el efecto de la cuantizacion sobre la fidelidad de un modelo.
- Traduccion y asistencia de redaccion entre los ocho idiomas soportados, siempre que la calidad se valide con evaluaciones propias, ya que no hay benchmarks multilingues publicados.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a los pesos BF16 evaluados en float32 sobre chat reservado y WikiText-2:

| Cuantizacion | Tamano | KL media (texto mixto) | Acuerdo top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 1.64 GB | 0.01738 | 94.17% |
| Xylolabs MLX 8-bit | 2.432078712 GB | 0.00047 | 98.96% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 1.64 GB de pesos en MLX 4-bit, mas el coste del contexto KV cache; el autor recomienda configuraciones desde 36 GB de memoria unificada, cifra que cubre de sobra los pesos y deja margen amplio para el contexto de 32K.
- GPU recomendadas segun la model card: Mac Studio M5 Max, MacBook Pro 14 pulgadas M5 Max (GPU de 32 o 40 nucleos), Mac Studio M5 Ultra (96 a 512 GB de memoria unificada).
- Compatibilidad con GPU consumer: no aplica directamente; MLX esta orientado a Apple Silicon. No hay informacion sobre soporte en CUDA ni en GPU NVIDIA.
- Opciones de despliegue: mlx-lm (version 0.32.2 recomendada por el autor), con el comando mlx_lm.generate y el flag --trust-remote-code obligatorio para cargar aion_instruct.py. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion y tamano | Metricas publicadas | Licencia |
|---|---|---|---|---|---|
| Aion 1.0 Instruct 2.3B MLX 4-bit (Xylolabs) | 2.3B | 32K | MLX 4-bit, 1.64 GB | KL 0.01738, top-1 94.17% frente a BF16 | MIT |
| Aion 1.0 Instruct 2.3B MLX 8-bit (Xylolabs) | 2.3B | 32K | MLX 8-bit, 2.432078712 GB | KL 0.00047, top-1 98.96% frente a BF16 | MIT |
| microsoft/Aion-1.0-Instruct-2.3B (modelo base) | 2.3B | no disponible | BF16 | referencia de las metricas anteriores | no disponible en la informacion proporcionada |

No se dispone de datos de otros modelos de la misma categoria para comparar en la informacion proporcionada. Dentro de la propia familia, la eleccion 4-bit frente a 8-bit supone ahorrar alrededor de 790 MB a cambio de un acuerdo top-1 un 4.79% menor y una divergencia KL unas 37 veces mayor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; conviene evaluarlos con datos propios antes de usar el modelo en dominios sensibles.
- Riesgo de alucinacion: no se publican evaluaciones de veracidad ni de descarte de informacion inventada en la model card.
- Contexto e idioma: la ventana de 32K proviene de la tabla de recomendacion de hardware, no de una especificacion tecnica de arquitectura; no hay benchmarks por idioma para los ocho soportados.
- Requisito de codigo remoto: mlx-lm solo carga aion_instruct.py si se pasa --trust-remote-code, lo que implica ejecutar codigo del repositorio del autor; conviene auditar ese archivo antes de su uso en entornos compartidos.
- Compatibilidad restringida a MLX: no se documentan formatos GGUF ni soporte para CUDA, vLLM, Ollama o TGI, por lo que no es migrable directamente a servidores Linux con GPU NVIDIA.
- Licencia: MIT, permisiva y compatible con uso comercial, incluyendo redistribucion y modificacion; aun asi, el modelo base y el codigo portado deberian revisarse para confirmar sus condiciones.
- Parametros no verificados: el recuento de 2.3B proviene del identificador del modelo y no esta verificado; las cifras de VRAM no deben inferirse de el.
- Metricas de cuantizacion agregadas: las cifras KL y top-1 son medias sobre texto mixto de chat y WikiText-2, no una medida por tarea; tareas con vocabulario tecnico o codigo pueden degradarse mas.
- Repositorio con actividad muy baja (715 descargas, 1 like) y creado en noviembre de 2026: conviene validar la integridad de los artefactos antes de su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/aion-1.0-instruct-2.3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit/blob/main/BENCHMARKS.md
- Grafica de divergencia KL: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit/resolve/main/accuracy-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit/blob/main/LICENSE
