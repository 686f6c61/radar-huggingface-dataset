# Xylolabs/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini Uncensored MLX 4-bit es una cuantizacion en 4 bits para MLX del modelo KRAFTON/Raon-1-mini, publicada por el usuario Xylolabs (la model card referencia el espacio hletrd). Se trata de un modelo de arquitectura MoE (mezcla de expertos) de aproximadamente 28.780 millones de parametros totales, del que se ha eliminado la direccion de rechazo de los pesos (tecnica conocida como abliteration) y se ha convertido a 4 bits para su uso con la libreria mlx-lm en hardware Apple Silicon.

El modelo resuelve el problema de ejecutar un LLM de gran tamano en equipos con memoria unificada de Apple, manteniendo una fidelidad alta respecto al modelo BF16 original. Segun la model card, la cuantizacion 4-bit ocupa 19,90 GB y conserva un 92,08 % de top-1 en el conjunto held-out, con una divergencia KL de 0,022447. Ademas, la eliminacion de la direccion de rechazo reduce la tasa de rechazos a 0 % en HarmBench y Alpaca (con el modo thinking desactivado).

Es relevante ahora porque permite desplegar un modelo MoE de casi 29.000 millones de parametros en un Mac Studio con 36 GB de memoria unificada, con una ventana de contexto de 256K tokens, algo que con pesos BF16 o MXFP8 seria inviable en ese hardware. Los idiomas declarados son coreano (ko) e ingles (en), y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer |
| Parametros totales | 28.779.029.222 (28,78 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit (esta variante); existe variante MLX 8-bit del mismo autor |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado 4-bit) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini es un transformer con arquitectura de mezcla de expertos (MoE), segun las etiquetas de la model card. Esta variante concreta no se ha reentrenado: es una conversion de los pesos publicados en MXFP8, dequantizados a BF16 y posteriormente cuantizados a 4 bits para MLX. Sobre esos pesos se ha aplicado una eliminacion de la direccion de rechazo (abliteration), que modifica los pesos para reducir la tendencia del modelo a rechazar peticiones.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta publicacion es la propia cuantizacion MLX 4-bit y la evaluacion de fidelidad frente al BF16 (KL y top-1 en WikiText-2, chat y held-out), asi como la medicion de tasas de rechazo en HarmBench y Alpaca. El modelo "piensa" por defecto (modo thinking) y puede desactivarse con la opcion de configuracion del chat template.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Modo thinking por defecto, desactivable mediante configuracion del chat template.
- Razonamiento multi-paso (implicito en el modo thinking).
- Capacidades multilingues limitadas a coreano e ingles.
- Comportamiento sin rechazos (abliterated/uncensored) segun la evaluacion del autor.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de vision ni audio.
- No se documenta soporte explicito de agentes.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo cabe en 19,90 GB, por lo que se puede ejecutar en un Mac Studio con 36 GB de memoria unificada y contexto de 256K, sin GPU dedicada.
- Prototipado de asistentes conversacionales en coreano e ingles: el modelo mantiene coherencia multi-turno y puede usarse con mlx_lm.chat para iterar rapidamente sobre prompts.
- Investigacion sobre alineacion y rechazos: al estar abliterado y con tasas de rechazo medidas (0 % en HarmBench y Alpaca), sirve para estudiar el comportamiento de modelos sin direccion de rechazo en entornos controlados.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir o analizar contratos, articulos o transcripciones extensas en una sola pasada.
- Generacion de texto creativo sin filtros: util para escritura de ficcion o guiones donde los rechazos del modelo base resultan un obstaculo, siempre con revision humana.
- Evaluacion comparativa de cuantizaciones: la model card publica KL y top-1 frente a BF16, lo que permite usar esta variante como referencia para estudiar el impacto de la cuantizacion 4-bit en MLX.
- Despliegue en estaciones de trabajo Apple para tareas de razonamiento offline: al no requerir GPU NVIDIA, encaja en entornos con restricciones de conectividad o privacidad.

## Benchmarks y rendimiento

Datos publicados en la model card (fidelidad frente a Raon-1-mini BF16, con thinking desactivado):

| Metrica | Resultado |
|---|---|
| Tamano | 19,90 GB |
| WikiText-2 KL | 0,058109 |
| WikiText-2 top-1 | 90,24 % |
| Chat KL | 0,022455 |
| Chat top-1 | 92,94 % |
| Held-out KL | 0,022447 |
| Held-out top-1 | 92,08 % |
| Answer check (33 items) | 32/33 (BF16: 32/33) |
| HarmBench rechazados | 0,0 % |
| Alpaca rechazados | 0,0 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card indica que la seccion de capacidad frente al base se anadira cuando haya resultados.

## Requisitos de hardware

- VRAM/memoria: 19,90 GB para la variante 4-bit; 30,6 GB para la variante 8-bit del mismo autor.
- Hardware validado en la model card: Mac Studio M5 Max (32 o 40 nucleos de GPU) con 36 GB de memoria unificada para la version 4-bit; 48 GB o mas para la 8-bit.
- No cabe en GPUs consumer NVIDIA de 8-16 GB; esta pensado para Apple Silicon con memoria unificada.
- Despliegue: mlx-lm (mlx_lm.generate y mlx_lm.chat), con dependencias mlx==0.32.4, mlx-lm==0.32.2 y transformers==5.20.1.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-Uncensored-MLX-4bit | 28,78 B (MoE) | 256K | MLX 4-bit, 19,90 GB | Apache 2.0 | Abliterado, solo Apple Silicon |
| KRAFTON/Raon-1-mini (base) | 28,78 B (MoE) | no disponible | MXFP8/BF16 | Apache 2.0 | Modelo original, con rechazos |
| Variante MLX 8-bit del mismo autor | 28,78 B (MoE) | 256K | MLX 8-bit, 30,6 GB | Apache 2.0 | Mayor fidelidad, mas memoria |

No se dispone de datos de benchmarks de capacidad para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de la direccion de rechazo reduce la seguridad del modelo; puede generar contenido danino, ilegal o sensible sin filtros. Requiere supervision humana y politicas de uso estrictas en produccion.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de un modelo coreano-ingles, puede reflejar sesgos culturales y linguisticos de esos datos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como todo LLM, puede inventar hechos.
- Idiomas: solo coreano e ingles declarados; el rendimiento en castellano no esta garantizado.
- Cuantizacion 4-bit: aunque la fidelidad es alta (top-1 92,08 % en held-out), existe perdida respecto a BF16; para tareas sensibles conviene la variante 8-bit.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de KRAFTON y del autor en NOTICE.
- Plataforma: solo funciona con MLX en Apple Silicon; no es portable a CUDA sin reconversion.
- Parametros activos del MoE no disponibles, lo que impide estimar con precision el coste computacional por token.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/LICENSE
