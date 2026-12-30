# Xylolabs/Hy4.1-flash-MLX-4bit

## Resumen

Hy4.1-flash-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal Hy4.1-flash de Tencent, distribuida por Xylolabs para su uso con el servidor de inferencia oMLX en hardware Apple Silicon. El modelo original es un Mixture of Experts de 220.000 millones de parametros totales (incluidos 64.000 millones de parametros Engram) con 12.000 millones de parametros activos por token, disenado para aceptar entradas de texto e imagen y generar texto en ingles y chino.

La relevancia de esta version concreta reside en que reduce el peso en disco a 131,8 GB frente a los 184,7 GB de la cuantizacion de 6 bits del mismo autor, manteniendo una divergencia KL de 0,0182 frente al modelo en BF16 y una coincidencia top-1 del 97,2 %. El autor publica ademas variantes en GGUF, NVFP4, INT4, EXL3, Sushi, Basalt y Strata, lo que permite desplegar el modelo en distintos backends y presupuestos de memoria.

La model card original de Tencent presenta Hy4.1-flash como su modelo Hy mas coste-eficiente hasta la fecha, con mejoras declaradas en trabajo de conocimiento cotidiano, desarrollo frontend y uso de ordenador (computer use), e incluye soporte de decodificacion especulativa mediante DFly2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, segun tags del modelo; detalles de capas no disponibles |
| Parametros totales | 220.000 millones (incluye 64.000 millones de parametros Engram) |
| Parametros activos | 12.000 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX); el autor ofrece tambien MLX 3-bit y 6-bit, GGUF (IQ3_XXS, IQ3_S), NVFP4, INT4, EXL3 3.0 bpw, Sushi STQ 4 bpw, Basalt y Strata |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors en formato MLX; el repo ocupa 131,8 GB |

## Arquitectura y entrenamiento

Hy4.1-flash es un modelo de lenguaje multimodal basado en una arquitectura Mixture of Experts: de los 220.000 millones de parametros totales, 64.000 millones corresponden a parametros Engram (un componente propio de la familia Hy de Tencent) y solo 12.000 millones se activan por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. El modelo acepta nativamente entradas de texto e imagen y produce texto, con soporte de razonamiento extendido (modo thinking) que puede desactivarse mediante el parametro `reasoning_effort: no_think` en la plantilla de chat.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO, ya que la informacion proporcionada no los incluye. Si se documenta el uso de DFly2.1 como mecanismo de decodificacion especulativa para acelerar la generacion, y se mencionan mejoras declaradas por Tencent en tres areas: trabajo de conocimiento cotidiano, desarrollo frontend y computer use.

Esta variante concreta no es un reentrenamiento, sino una cuantizacion a 4 bits realizada por Xylolabs sobre los pesos originales de tencent/Hy4.1-flash, con verificacion de degradacion mediante divergencia KL frente al modelo en BF16 (0,0182 en respuestas propias, 0,0344 en WikiText-2, 0,0395 en held-out y 0,0177 en modo thinking).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes: el pipeline declarado es image-text-to-text, por lo que acepta texto e imagen como entrada.
- Razonamiento extendido mediante modo thinking, desactivable por peticion con `reasoning_effort: no_think`.
- Capacidades declaradas de desarrollo frontend y tareas de computer use, segun la model card del modelo base.
- Soporte de API compatible con OpenAI a traves de oMLX (`http://localhost:8000/v1`).
- Capacidad de inferencia en hardware Apple Silicon mediante MLX y, con limitaciones documentadas, en GPU NVIDIA mediante MLX CUDA.
- No se dispone de informacion sobre soporte de tool calling, function calling o uso como agente multi-paso en la documentacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes en local: el modelo acepta entradas de imagen y texto, por lo que puede extraer informacion de capturas, diagramas o documentos escaneados en un flujo privado que no sale del equipo Apple Silicon del usuario.
- Asistente conversacional multilingue ingles-chino: con soporte nativo de ambos idiomas, es adecuado para atencion a usuarios en mercados donde se combine ingles y chino sin traduccion intermedia.
- Prototipado de desarrollo frontend: la model card del base declara mejoras especificas en desarrollo frontend, por lo que puede usarse para generar y revisar componentes de interfaz a partir de descripciones o capturas.
- Automatizacion de computer use: el modelo base declara capacidades de computer use, lo que permite integrarlo en pipelines que interpretan el estado de una interfaz a partir de capturas y proponen la siguiente accion.
- Inferencia en estacion de trabajo con memoria unificada grande: al requerir 131,8 GB de pesos mas contexto, encaja en equipos Apple Silicon de gama alta y permite ejecutar un MoE de 220B sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de divergencia KL y coincidencia top-1 para 3, 4 y 6 bits, lo que facilita elegir el compromiso entre calidad y memoria en un mismo modelo.
- Analisis de conocimiento general con razonamiento controlable: el modo thinking permite activar razonamiento extendido para tareas complejas y desactivarlo para respuestas rapidas en el mismo despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente al modelo en BF16:

| Cuantizacion | Tamano | KL propias | KL WikiText-2 | KL held-out | KL thinking | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 113,2 GB | 0,0637 | 0,1027 | 0,0928 | 0,0612 | 94,8 % |
| MLX 4-bit | 131,8 GB | 0,0182 | 0,0344 | 0,0395 | 0,0177 | 97,2 % |
| MLX 6-bit | 184,7 GB | 0,0039 | 0,0083 | 0,0134 | 0,0037 | 98,7 % |

Divergencia KL mas baja indica mayor fidelidad al modelo BF16; top-1 mide la frecuencia con la que ambas versiones eligen el mismo token.

## Requisitos de hardware

- Memoria: 131,8 GB solo para los pesos de esta cuantizacion de 4 bits, mas el espacio necesario para el contexto. Requiere un equipo con memoria unificada de al menos 192 GB (estimacion a partir del peso declarado).
- GPU recomendadas: no se especifican modelos concretos para MLX; el backend esta orientado a Apple Silicon. El autor indica que para GPU NVIDIA se anada `--max-concurrent-requests 1` porque MLX CUDA 0.32.5 y 0.33.0 mezcla peticiones concurrentes, y que en CUDA 0.32.5 se reduzcan los fragmentos de prompt de oMLX de 4.096 a 2.048 tokens.
- Alternativas para GPU de consumo: el autor recomienda IQ3_XXS de sus ficheros GGUF para una tarjeta de 24 GB con 64 GB de RAM, e IQ3_S para una tarjeta de 32 GB (valores calculados, no ejecutados). La version MLX mas pequena, de 3 bits, necesita 113,2 GB para los pesos.
- Opciones de despliegue: oMLX 0.8.9 o superior (servidor compatible con la API de OpenAI), MLX CUDA para NVIDIA. El modelo base dispone de soporte documentado para vLLM, SGLang y Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-MLX-4bit (esta version) | 220B totales / 12B activos | No disponible | MLX safetensors, 131,8 GB | Tencent Hy License 1.0 | KL 0,0182 y top-1 97,2 % frente a BF16 |
| Hy4.1-flash-MLX-3bit | 220B totales / 12B activos | No disponible | MLX safetensors, 113,2 GB | Tencent Hy License 1.0 | Menor memoria, KL 0,0637 y top-1 94,8 % |
| Hy4.1-flash-MLX-6bit | 220B totales / 12B activos | No disponible | MLX safetensors, 184,7 GB | Tencent Hy License 1.0 | Mayor fidelidad (KL 0,0039, top-1 98,7 %) y mas memoria |
| Hy4.1-flash-GGUF (IQ3_XXS / IQ3_S) | 220B totales / 12B activos | No disponible | GGUF | Tencent Hy License 1.0 | Pensado para tarjetas de 24 GB y 32 GB con RAM de sistema |
| tencent/Hy4.1-flash (BF16 original) | 220B totales / 12B activos | No disponible | Safetensors | Tencent Hy License 1.0 | Referencia de calidad frente a la que se miden las cuantizaciones |

No se han proporcionado modelos comparables de otros fabricantes con datos verificables; las unicas alternativas documentadas pertenecen a la misma familia de cuantizaciones de Hy4.1-flash.

## Limitaciones y advertencias

- La licencia Tencent Hy License, Version 1.0, es una licencia "other" que puede imponer condiciones adicionales al uso comercial; es necesario revisar el fichero LICENSE y el NOTICE antes de desplegar en produccion.
- La model card advierte de que el tamaño de los parametros no esta verificado y no debe inferirse de el el tamano de los pesos ni la VRAM; las cifras de memoria deben tomarse del tamano real del repositorio (131,8 GB).
- El modelo solo declara soporte de ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion a 4 bits introduce degradacion medible frente al BF16 (KL 0,0182 en respuestas propias, 0,0344 en WikiText-2), por lo que tareas sensibles a la precision pueden requerir la version de 6 bits.
- No hay datos de benchmarks de tareas, sesgos conocidos, tasas de alucinacion ni longitud de contexto maximo en la informacion disponible.
- En GPU NVIDIA con MLX CUDA 0.32.5 y 0.33.0 el autor documenta mezcla de peticiones concurrentes, lo que obliga a limitar a una peticion simultanea y a reducir el tamano de fragmento de prompt en la version 0.32.5.
- El despliegue de esta variante esta ligado al servidor oMLX y al ecosistema MLX; para otros entornos conviene usar los formatos GGUF, NVFP4 o INT4 del mismo autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Guia de ejecucion del modelo: https://modelzoo.xylolabs.com/m/hy4.1-flash-mlx-4bit/
- Servidor oMLX: https://github.com/jundot/omlx
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Hy4.1-flash-NVFP4
- Variante INT4: https://huggingface.co/Xylolabs/Hy4.1-flash-INT4
- Variante EXL3: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw
- Variante Sushi: https://huggingface.co/Xylolabs/Hy4.1-flash-Sushi-STQ-4bpw
- Variante Basalt: https://huggingface.co/Xylolabs/Hy4.1-flash-Basalt
- Variante Strata: https://huggingface.co/Xylolabs/Hy4.1-flash-Strata
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-6bit
- Detalles de benchmarks de cuantizacion: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit/blob/main/BENCHMARKS.md
- Web oficial del modelo: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
