# Xylolabs/Phi-4-mini-reasoning-MLX-4bit

## Resumen

Phi-4-mini-reasoning-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo Phi-4-mini-reasoning de Microsoft, publicada por Xylolabs. Está pensada para ejecutarse con la librería mlx-lm sobre Apple silicon (chips M de Apple), tanto en Mac como en cualquier entorno con MLX. El objetivo es reducir la huella de memoria del modelo base para que pueda caber y ejecutarse en equipos de consumo con memoria unificada.

El paquete ocupa 2,55 GB en pesos, un 38 % menos que la versión de 8 bits del mismo autor (4,08 GB), y conserva una ventana de contexto de 32K tokens segun la propia model card. El modelo base pertenece a la familia Phi-4-mini de Microsoft, orientada a razonamiento con modelos pequeños, y aquí se presenta empaquetado y documentado por un tercero con métricas de degradación frente a BF16.

Es relevante ahora porque permite ejecutar un modelo de razonamiento de la familia Phi-4 en portátiles Apple con memoria unificada sin depender de GPUs dedicadas, y porque el autor publica métricas de fidelidad (KL y Top-1 frente a BF16) que permiten evaluar el coste real de la cuantización a 4 bits. En el momento de redactar esta ficha el repositorio acumula 350 descargas y ningún like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3/Phi-4, tag `phi3` en el repo) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens (segun la model card) |
| Tipos de cuantizacion | 4-bit MLX (pesos de 2,55 GB); existe tambien una version 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors), libreria `mlx`, pipeline `text-generation` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 4 bits del modelo base `microsoft/Phi-4-mini-reasoning`. La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento, ni detalla si hubo RLHF, DPO u otras fases de alineamiento. La informacion disponible indica unicamente que la arquitectura pertenece a la familia Phi-3/Phi-4 (tag `phi3` en el repositorio) y que el pipeline es de generacion de texto con soporte conversacional.

La innovacion relevante de esta ficha concreta es el proceso de cuantizacion a 4 bits en MLX realizado por Xylolabs, no el entrenamiento del modelo. El autor documenta la fidelidad de la cuantizacion mediante divergencia KL y acuerdo Top-1 frente a los pesos BF16 originales, y publica el metodo en `BENCHMARKS.md`. No se han publicado detalles sobre el dataset de calibracion ni sobre el algoritmo concreto de cuantizacion.

## Capacidades

- Generacion de texto conversacional y de un solo turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento en varios pasos, por la naturaleza de la familia Phi-4-mini-reasoning; la model card no detalla si requiere etiquetas think ni como gestionarlas.
- Ejecucion en Apple silicon mediante mlx-lm, con carga directa del repositorio.
- Ventana de contexto de 32K tokens para prompts largos y conversaciones multi-turno.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un modelo de razonamiento en un Mac con Apple silicon: el modelo cabe en 2,55 GB de memoria y se carga con `mlx_lm.generate`, lo que permite trabajar con un modelo de la familia Phi-4 sin GPU dedicada y sin conexion a internet.
- Prototipado de agentes de razonamiento en portatil: con 32K tokens de contexto se pueden mantener cadenas de razonamiento largas y conversaciones multi-turno en un flujo local, útil para desarrolladores que quieren iterar antes de mover el proyecto a un servidor.
- Integracion en aplicaciones de escritorio para macOS: el tamaño de 2,55 GB permite embeber el modelo en una app nativa o en un proceso local gestionado con mlx-lm, evitando costes de API y problemas de privacidad de datos.
- Procesamiento de documentos extensos con razonamiento: con la ventana de 32K tokens, resulta adecuado para tareas de resumen, extraccion estructurada o analisis de documentos de tamaño medio en local.
- Asistencia en tareas de codigo y análisis técnico en local: la familia Phi-4 esta orientada a razonamiento; aunque la model card no detalla benchmarks de código, el modelo encaja en escenarios de autocompletado y depuracion en entornos sin acceso a la nube.
- Evaluación comparativa de cuantizaciones: los datos de KL y Top-1 frente a BF16 que publica el autor permiten usar este repo como referencia para decidir entre 4-bit y 8-bit en un despliegue concreto, en función de la memoria disponible.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a los pesos BF16 de referencia (no benchmarks de tareas como MMLU o HumanEval, que no estan disponibles). Los resultados son:

| Build | Tamaño (GB) | WikiText-2 KL | WikiText-2 Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,55 | 0,9416 | 66,4 % | 0,6028 | 67,5 % |
| Xylolabs MLX 8-bit | 4,08 | 0,0519 | 90,5 % | 0,0524 | 89,2 % |

KL menor indica mayor cercanía a BF16; Top-1 mide el acuerdo sobre el token mas probable. El salto de calidad entre 4-bit y 8-bit es muy grande en estas dos métricas: el 4-bit pierde aproximadamente 24 puntos porcentuales de Top-1 respecto al 8-bit en WikiText-2. No se han publicado resultados de benchmarks estandar de tareas (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada para inferencia: 2,55 GB de pesos en 4-bit; hay que sumar el coste del contexto (hasta 32K tokens) y el de la cache KV, que la model card no cuantifica.
- Entorno objetivo: Apple silicon (chips M1, M2, M3, M4 y superiores) mediante mlx-lm. No esta pensado para GPUs NVIDIA ni para CUDA.
- Memoria unificada recomendada: con 8 GB de memoria unificada deberia caber el modelo con margen reducido; 16 GB o mas es el escenario comodo, especialmente con contextos largos. No hay medidas publicadas de latencia o throughput.
- Opciones de despliegue: `mlx_lm.generate` (linea de comandos) y mlx-lm como libreria. Otros entornos de inferencia como vLLM, llama.cpp, Ollama o TGI no soportan el formato de pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Una version de 8 bits del mismo autor (4,08 GB) esta disponible para equipos con mas memoria y requisitos de fidelidad mas estrictos.

## Comparativa con modelos similares

| Modelo | Tamaño de pesos | Contexto | Formato | Licencia | Fidelidad / rendimiento | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Xylolabs Phi-4-mini-reasoning MLX 4-bit | 2,55 GB | 32K | MLX (safetensors) | MIT | KL 0,9416 en WikiText-2, Top-1 66,4 % | Hugging Face, mlx-lm |
| Xylolabs Phi-4-mini-reasoning MLX 8-bit | 4,08 GB | 32K | MLX (safetensors) | MIT | KL 0,0519 en WikiText-2, Top-1 90,5 % | Hugging Face, mlx-lm |
| Microsoft Phi-4-mini-reasoning (BF16) | 2,55 GB en 4-bit; el tamaño BF16 no se indica en la informacion disponible | 32K | Safetensors | MIT (segun el repo cuantizado) | Referencia de fidelidad | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada, ni de benchmarks de tareas que permitan comparar el rendimiento frente a otras familias de modelos pequenos de razonamiento.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una degradacion notable frente a BF16: segun los datos del autor, la divergencia KL en WikiText-2 sube hasta 0,9416 frente a 0,0519 del build de 8 bits, y el acuerdo Top-1 cae al 66,4 %. Para tareas sensibles a la precision, la version de 8 bits es claramente preferible.
- La model card no indica cuantos idiomas se soportan mas alla de lo que soporte el modelo base, ni se confirma si el español de España esta bien cubierto.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; no hay evaluaciones publicadas de fiabilidad en esta ficha.
- Sesgos conocidos: no disponible en la informacion proporcionada; no hay analisis de sesgos en la model card.
- Solo funciona en entornos MLX (Apple silicon). No se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- El repo es una cuantizacion de terceros: no hay garantia de revisión independiente del proceso, y las unicas metricas de calidad publicadas son las del propio autor.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero conviene verificar la licencia del modelo base en su repositorio original.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamaño del modelo a partir del tamaño del paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-8bit
- Documentacion de metricas de la cuantizacion: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-MLX-4bit/blob/main/BENCHMARKS.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-reasoning-mlx-4bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
