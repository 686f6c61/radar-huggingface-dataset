# Xylolabs/ERNIE-5.5-Flash-Preview-GGUF

## Resumen

Xylolabs/ERNIE-5.5-Flash-Preview-GGUF es la version cuantizada en formato GGUF del modelo ERNIE-5.5-Flash-Preview de Baidu, preparada por Xylolabs para su ejecucion con llama.cpp. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 279.591.615.959 parametros totales, orientado a generacion de texto y conversacion en ingles y chino. La conversion elimina la cabeza de borrador DSpark del modelo original y ofrece cinco niveles de cuantizacion (de Q3_K_M a IQ1_M) con matriz de importancia (imatrix) incluida.

El repositorio ocupa 525,6 GB y cada cuantizacion se divide en cinco partes. La relevancia de esta publicacion radica en que permite ejecutar localmente un modelo MoE de casi 280.000 millones de parametros en hardware de consumo o estaciones de trabajo con VRAM limitada, a costa de una degradacion medible de la fidelidad respecto a los pesos originales (KL de 0,16 en Q3_K_M hasta 1,12 en IQ1_M). La licencia Apache 2.0 heredada de Baidu facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 279.591.615.959 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 32768) |
| Tipos de cuantizacion | Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS, IQ1_M (con imatrix) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5 partes por cuantizacion) + chat_template.jinja |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Baidu con cerca de 279.600 millones de parametros totales. No se dispone de informacion sobre el numero de parametros activos por token, la composicion del dataset de entrenamiento, el volumen de tokens ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal de esta version es la cuantizacion con matriz de importancia: Xylolabs incluye un fichero imatrix de 1,10 GB que permite cuantizaciones de baja precision (IQ2_XXS, IQ1_M) con menor perdida de fidelidad. Ademas, se ha eliminado la cabeza de borrador DSpark del modelo original y se requiere una compilacion especifica de llama.cpp (pull request #31925, commit `7d9d5c35`). Se incluye una plantilla de chat Jinja para el formateo de conversaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Razonamiento y respuesta a instrucciones (pipeline text-generation).
- Cuantizacion optimizada para llama.cpp con soporte de llama-server.
- Formateo de chat mediante plantilla Jinja integrada.
- No se documentan tool calling, function calling, capacidades de agente, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de gran escala: para equipos con estaciones de trabajo de 80-140 GB de VRAM que quieran ejecutar un modelo de cerca de 280.000 millones de parametros sin infraestructura de datacenter, usando IQ3_XXS o Q3_K_M como compromiso entre tamano y fidelidad.
- Atencion al cliente bilingue ingles-chino: el modelo cubre ambos idiomas de forma nativa, lo que permite gestionar conversaciones en mercados asiaticos y angloparlantes con un unico despliegue en llama-server.
- Prototipado y evaluacion en entornos de investigacion: las cinco cuantizaciones permiten estudiar la relacion entre precision de pesos y calidad de salida (KL de 0,16 a 1,12) sin acceso a los pesos completos.
- Despliegue en entornos con restricciones de licencia: la licencia Apache 2.0 permite su integracion en productos comerciales y su redistribucion, algo relevante frente a modelos con licencias restrictivas.
- Generacion de texto conversacional offline: el formato GGUF y llama-cli/llama-server permiten ejecutar el modelo sin conexion a servicios en la nube, util en entornos con requisitos de privacidad.
- Servidores de inferencia CPU+GPU hibridos: llama.cpp permite descargar capas a CPU (-ngl) para ajustar la VRAM necesaria, util cuando no se alcanza la memoria requerida por el cuantiz completo.

## Benchmarks y rendimiento

Metricas de fidelidad frente a los pesos originales publicadas por Xylolabs:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q3_K_M | 138,51 GB | 0,159302 | 88,93 % | 0,034455 | 93,82 % | 0,064832 | 91,10 % |
| IQ3_XXS | 127,23 GB | 0,225180 | 86,94 % | 0,050677 | 92,61 % | 0,101372 | 87,88 % |
| Q2_K | 108,21 GB | 0,451899 | 80,26 % | 0,099800 | 88,94 % | 0,197415 | 83,57 % |
| IQ2_XXS | 82,84 GB | 0,781156 | 72,97 % | 0,251677 | 84,04 % | 0,370447 | 78,00 % |
| IQ1_M | 72,97 GB | 1,119074 | 66,62 % | 0,404082 | 79,51 % | 0,622966 | 70,45 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 73 GB (IQ1_M) y 139 GB (Q3_K_M) solo para pesos; anadir la KV cache segun contexto (el ejemplo usa 32768 tokens).
- Cabe en GPUs de datacenter como A100 80 GB (solo los cuantiz IQ1_M e IQ2_XXS con KV cache reducida) y H100 80 GB; escenarios de 128-140 GB requieren multiples GPUs o configuraciones tipo H200/MI300.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) salvo con offload masivo a CPU y penalizacion de latencia.
- Despliegue con llama.cpp: llama-server o llama-cli, compilacion con `-DGGML_CUDA=ON` o el backend correspondiente, y opcion `--jinja` con la plantilla incluida.
- Se requiere la compilacion con el pull request #31925 (commit `7d9d5c35`) de llama.cpp por las caracteristicas MoE del modelo.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables (parametros, contexto, rendimiento o licencia) en la informacion proporcionada, por lo que la comparativa no esta disponible.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: IQ1_M queda en 66,62 % de acuerdo top-1 en WikiText-2 frente al modelo original; solo Q3_K_M supera el 88 %.
- La cabeza de borrador DSpark se ha eliminado, por lo que no se preserva esa funcionalidad del modelo original.
- Requiere una version concreta de llama.cpp no integrada en la rama principal en el momento de la publicacion (pull request #31925), lo que complica despliegues en produccion.
- Idiomas limitados a ingles y chino; no hay evidencia de rendimiento en castellano en la informacion disponible.
- El modelo es de generacion de texto; no se documentan capacidades multimodales, tool calling ni agentes.
- Riesgo de alucinacion y sesgos no evaluados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial y redistribucion, pero la responsabilidad sobre el modelo base es de Baidu.
- El repositorio de 525,6 GB exige almacenamiento considerable; conviene descargar solo la cuantizacion deseada con el patron de `hf download`.

## Enlaces

- Modelo GGUF: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/ernie-5.5-flash-preview-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request requerido: https://github.com/ggml-org/llama.cpp/pull/31925
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
