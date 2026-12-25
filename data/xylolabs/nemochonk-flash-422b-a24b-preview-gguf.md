# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GGUF es la version cuantizada en formato GGUF del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de arquitectura mixture-of-experts (MoE) con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token, desarrollado por Mistral AI en preentrenamiento conjunto con NVIDIA a traves de la Nemotron Coalition. Su ventana de contexto alcanza 1 millon de tokens y acepta entrada multimodal de texto e imagen con salida de texto.

El repositorio de Xylolabs ofrece cuantizaciones calibradas con imatrix que van desde MXFP4_MOE (233,34 GB, 4,42 bits por peso) hasta IQ1_S (91,70 GB, 1,74 bits por peso), manteniendo las proyecciones de atencion, SSM, latentes y embeddings en Q8_0 a Q5_K. Esta orientado a desarrolladores que quieren ejecutar un modelo frontier de 422B en hardware propio con llama.cpp, priorizando el equilibrio entre tamano en disco, divergencia KL y tasa de acierto top-1.

Su relevancia actual radica en que permite desplegar un modelo de capacidades frontier (razonamiento, codigo, agentes, contexto de 1M) en entornos con memoria limitada mediante cuantizacion agresiva, aunque las versiones por debajo de 4 bits introducen degradacion medible en calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer con componentes SSM y proyecciones latentes |
| Parametros totales | 422,1B (422.234.747.987 segun metadatos del Hub) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4_MOE, Q3_K_XL, IQ3_XXS, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | GGUF (multishard, 3 a 6 shards segun cuantizacion) |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | low / high (por defecto) / max |
| Tamano del repo | 1061,4 GB |
| Libreria | gguf (llama.cpp b13439 o superior) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura mixture-of-experts con 422,1B parametros totales y 24,1B activos, combinando capas de atencion, componentes SSM (state space models) y proyecciones latentes. Los expertos enrutados del modelo upstream estan en formato nativo MXFP4 de 4,25 bits, y la cuantizacion MXFP4_MOE los preserva sin modificacion mientras mantiene las proyecciones no enrutadas en Q8_0. El resto de cuantizaciones aplica calibracion imatrix sobre los expertos enrutados, degradando progresivamente desde Q3_K_XL hasta IQ1_S mientras las capas de atencion, SSM, latentes y embeddings se mantienen entre Q8_0 y Q5_K.

El preentrenamiento se realizo de forma conjunta con NVIDIA a traves de la Nemotron Coalition. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo soporta multiples niveles de esfuerzo de razonamiento (low, high, max) que permiten intercambiar tiempo de respuesta por precision por peticion.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Codigo y tareas de programacion, con especial enfasis en copilotos de codigo.
- Flujos agenticos: multi-step tool use y tareas de horizonte largo.
- Entrada multimodal: acepta imagenes junto a texto y produce salida de texto.
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Soporte de tool calling / function calling en el modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento controlable por peticion mediante el parametro reasoning_effort.

## Casos de uso

- Copiloto de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y editores mediante tool calling y su ventana de 1M tokens, permitiendo analizar repositorios completos y mantener contexto de multiples archivos en una misma sesion.
- Agentes autonomos de horizonte largo: con 24,1B parametros activos y soporte de multi-step tool use, es adecuado para tareas que requieren decenas de llamadas a herramientas encadenadas con estado persistente.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros tecnicos, contratos o bases de codigo completas sin fragmentacion, con esfuerzo de razonamiento alto para extraccion precisa.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo, donde el modelo mantiene el historial completo de la interaccion y puede invocar herramientas de consulta a sistemas internos.
- Procesamiento de imagenes con salida textual: descripcion de capturas, extraccion de informacion de diagramas o transcripcion de contenido visual en flujos documentales.
- Despliegue on-premise con cuantizacion agresiva: las variantes IQ2 e IQ1 permiten ejecutar el modelo en configuraciones de 91-138 GB, viables en servidores con 2-4 GPU de gama alta, para organizaciones que no pueden usar APIs externas.
- Investigacion en evaluacion de cuantizacion: el repositorio incluye datos de divergencia KL y acierto top-1 por corpus, util para estudiar el impacto de la cuantizacion en modelos MoE de gran escala.

## Benchmarks y rendimiento

Datos de calidad de cuantizacion medidos con llama-perplexity (160x512 tokens sobre WikiText-2, Mistral v15 chat y texto held-out), comparados contra la referencia nativa MXFP4 + BF16:

| Cuantizacion | Tamano | bpw | Mean KL | Top-1 | Answer check | Shards |
|---|---:|---:|---:|---:|---:|---:|
| MXFP4_MOE | 233,34 GB | 4,42 | 0,00255 | 98,20% | 7/7 | 6 |
| Q3_K_XL | 196,70 GB | 3,73 | 0,07063 | 91,50% | 7/7 | 5 |
| IQ3_XXS | 175,21 GB | 3,32 | 0,12602 | 88,16% | 7/7 | 4 |
| IQ2_XS | 138,22 GB | 2,62 | 0,47461 | 75,97% | 7/7 | 4 |
| IQ2_XXS | 120,30 GB | 2,28 | 0,69238 | 70,43% | 7/7 | 3 |
| IQ1_M | 104,62 GB | 1,98 | 0,84132 | 67,83% | 7/7 | 3 |
| IQ1_S | 91,70 GB | 1,74 | 1,13488 | 62,11% | 7/7 | 3 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 91,70 GB (IQ1_S) y 233,34 GB (MXFP4_MOE) solo para pesos, mas overhead de contexto KV y buffers de llama.cpp.
- Hardware recomendado por el modelo base: 8xH100, 4xH200, 2xB200 o 2xB300.
- En consumer GPU: las cuantizaciones IQ1 e IQ2 (91-138 GB) no caben en una unica RTX 4090 (24 GB); requeririan configuraciones multi-GPU o offload a RAM/CPU, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: llama.cpp (llama-server, b13439 o superior) con flags -ngl 99 -fa on -fit off -c 32768; tambien compatible con endpoints_compatible segun tags del Hub.
- El repositorio no incluye chat template en los GGUF; es necesario descargar chat_template.jinja y usar --jinja --chat-template-file, o las respuestas no terminan.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-GGUF (este) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight | GGUF cuantizado (91,7-233,3 GB) | Cuantizaciones calibradas con imatrix, multimodal texto+imagen |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight | Pesos originales (no disponible) | Modelo de referencia sin cuantizar |
| Otros modelos frontier open-weight comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4 bits introducen degradacion medible: IQ2_XS baja el top-1 al 75,97% y IQ1_S al 62,11%, con Mean KL de 0,47 y 1,13 respectivamente. Para tareas sensibles a precision, usar MXFP4_MOE o Q3_K_XL.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se dispone de datos especificos en la informacion proporcionada, pero es un riesgo inherente a modelos de lenguaje de gran escala.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue mas alla de lo que indique el modelo base.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License; es necesario revisar LICENSE.md y NOTICE para condiciones de uso comercial.
- Los GGUF no incluyen chat template; sin chat_template.jinja y los flags correspondientes, las respuestas no terminan correctamente.
- El tamano del repo (1061,4 GB) implica descargas muy grandes; usar --include para bajar solo la cuantizacion deseada.
- Requiere llama.cpp b13439 o superior para las cuantizaciones mas recientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/MANIFEST
- LICENSE.md: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/LICENSE.md
- NOTICE: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/NOTICE
- chat_template.jinja: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/chat_template.jinja
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
