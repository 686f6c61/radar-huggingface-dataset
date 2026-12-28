# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo abliterado hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored, derivado a su vez de mistralai/NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview), un modelo de mezcla de expertos desarrollado por Mistral AI en preentrenamiento conjunto con NVIDIA a traves de la Nemotron Coalition. Xylolabs publica siete cuantizaciones calibradas para llama.cpp con el objetivo de hacer viable en hardware de gama alta el despliegue local de un modelo de 422.234 millones de parametros totales con 24.100 millones activos.

El modelo conserva las capacidades del original (razonamiento por niveles de esfuerzo, uso de herramientas, tareas agenticas y codigo) pero ha sido modificado para eliminar el comportamiento de rechazo: solo 106 escritores del residual stream en BF16 de los bloques 8 a 49 se ortogonalizan contra el subespacio de rechazo, mientras que los expertos enrutados MXFP4 quedan intactos. Esto lo convierte en una opcion relevante para quienes necesitan un modelo de frontera abierto sin filtros conversacionales y con cuantizaciones publicadas que abarcan desde 91,7 GB (IQ1_S) hasta 233,3 GB (MXFP4_MOE).

El repositorio acumula 55.364 descargas en diez dias, aunque solo tiene 1 like. Su utilidad practica depende de disponer de entre 128 GB y 288 GB de memoria: cabe en una DGX Spark con IQ1_M, en una H200 con IQ2_XS, en una B200 o Mac Studio de 256 GB con IQ3_XXS, y en una B300 con MXFP4_MOE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer; derivado de Mistral 5 Flash Preview |
| Parametros totales | 422.234.747.987 (422,1B) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens segun la model card del modelo base; en GGUF el contexto practico depende de la cuantizacion y la memoria (hasta 256K en IB1_M y MXFP4_MOE, 128K en IQ3_XXS, 64K en IQ2_XS) |
| Tipos de cuantizacion | MXFP4_MOE (233,34 GB), Q3_K_XL (196,70 GB), IQ3_XXS (175,21 GB), IQ2_XS (138,22 GB), IQ2_XXS (120,30 GB), IQ1_M (104,62 GB), IQ1_S (91,70 GB) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other" en el Hub) |
| Formato de pesos | GGUF (multi-parte, hasta 4 ficheros por cuantizacion) |

Datos adicionales del Hub: pipeline text-generation, libreria gguf, tamano del repositorio 1061,4 GB, creado el 2026-12-18 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 422,1B de parametros totales y 24,1B activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. El tokenizador es n4-v6 con un vocabulario de aproximadamente 262.000 tokens, y el modelo base admite entrada multimodal (texto e imagen) y salida de texto. Se preentreno de forma conjunta entre Mistral AI y NVIDIA en el marco de la Nemotron Coalition.

La modificacion "abliterated" aplicada sobre el modelo base ortogonaliza 106 escritores de residual stream en BF16 ubicados en los bloques 8 a 49 contra el subespacio de rechazo. Los expertos enrutados en MXFP4 no se modifican, lo que minimiza el dano en capacidades y explica que la cuantizacion MXFP4_MOE conserve practicamente el rendimiento del modelo original (KL media de 0,00263 y 98,14 % de acuerdo top-1 frente a la referencia). Las cuantizaciones se calibraron con `llama-perplexity` sobre 160x512 tokens en WikiText-2, chat de Mistral v15 y texto de validacion cruzada, e incluyen matrices de importancia (imatrix) en las variantes IQ.

Sobre el entrenamiento posterior no hay mas detalle en la informacion disponible: no se indica el numero de tokens de preentrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Si se documenta un mecanismo de razonamiento configurable (`reasoning_effort` en niveles low, high y max, con high por defecto); el modelo no tiene un modo sin razonamiento y solicitar `none` equivale a `low`. La model card utiliza etiquetas think para separar el razonamiento del texto final.

## Capacidades

- Generacion de texto conversacional y de alta calidad segun la model card del base.
- Razonamiento configurable en tres niveles de esfuerzo (low, high, max) para ajustar latencia frente a precision por peticion.
- Codigo y tareas agenticas con uso de herramientas en varios pasos y objetivos de largo horizonte, que el autor senala como principal fortaleza.
- Uso de herramientas y function calling en flujos de agentes, segun la model card del base.
- Entrada multimodal de texto e imagen (heredada del base, aunque las cuantizaciones GGUF de este repositorio no documentan soporte de vision).
- Ventanas de contexto muy largas: hasta 1M tokens en el modelo base; el repositorio recomienda 32K en el ejemplo de arranque y hasta 256K segun la cuantizacion y la memoria disponible.
- Multilenguaje: no disponible; la model card no detalla idiomas y el Hub no declara lista de idiomas.
- Comportamiento sin rechazo (uncensored/abliterated), con expertos enrutados MXFP4 intactos respecto al base.

## Casos de uso

- Despliegue local de un modelo de frontera en un nodo unico: con IQ1_M (104,6 GB) cabe en una DGX Spark de 128 GB con contexto de 256K, lo que permite inferencia privada sin salida a servicios externos.
- Copiloto de codigo en produccion: el modelo hereda el enfoque del base en cargas de codigo y agentes, y puede integrarse en pipelines donde se necesite autocompletado y generacion de parches con contexto de repositorio largo.
- Flujos agenticos de varios pasos: el soporte de tool calling y la ventana extendida permiten encadenar llamadas a APIs, lectura de ficheros y ejecucion de herramientas dentro de una misma sesion.
- Analisis de documentos extensos: con 1M de tokens de contexto en el base (hasta 256K en GGUF segun cuantizacion), se pueden procesar contratos, informes tecnicos o bases de codigo completas en una sola peticion.
- Investigacion sobre alineacion y seguridad: al estar documentada la intervencion sobre solo 106 escritores en bloques 8-49 y dejar los expertos MXFP4 sin tocar, sirve como objeto de estudio controlado del efecto de la abliteracion en modelos MoE.
- Evaluacion de cuantizaciones: el repositorio publica KL media y acuerdo top-1 por tamanos de cuantizacion, por lo que se puede comparar el compromiso precision/memoria en siete variantes antes de decidir el despliegue.
- Ajuste de razonamiento por carga: con `reasoning_effort` en low, high o max se puede configurar un bot de atencion al cliente con respuestas rapidas (low) y un agente de resolucion de incidencias complejas (max) sobre el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de cuantizacion frente a la referencia MXFP4 + BF16 (perplejidad con `llama-perplexity`, 160x512 tokens en WikiText-2, chat de Mistral v15 y texto de validacion):

| Cuantizacion | Tamano | Pesos | KL media | Acuerdo top-1 |
|---|---:|---:|---:|---:|
| MXFP4_MOE | 233,34 GB | 231,8 GB | 0,00263 | 98,14 % |
| Q3_K_XL | 196,70 GB | 195,1 GB | 0,07213 | 91,33 % |
| IQ3_XXS | 175,21 GB | 173,6 GB | 0,12733 | 87,91 % |
| IQ2_XS | 138,22 GB | 136,6 GB | 0,48408 | 75,47 % |
| IQ2_XXS | 120,30 GB | 118,7 GB | 0,69838 | 70,07 % |
| IQ1_M | 104,62 GB | 103,0 GB | 0,85075 | 67,60 % |
| IQ1_S | 91,70 GB | 90,5 GB | 1,15191 | 61,78 % |

## Requisitos de hardware

- VRAM/memoria estimada: de 91,70 GB (IQ1_S) a 233,34 GB (MXFP4_MOE). El autor indica que cada entrada de la tabla de hardware es el fichero con menor KL media que cabe junto a su cache KV y 1 GB de buffers.
- Memoria y fichero recomendado segun el autor: 128 GB tipo DGX Spark con IQ1_M y contexto de 256K; 141 GB tipo H200 con IQ2_XS y 64K; 180 GB tipo B200 o Mac Studio de 256 GB con IQ3_XXS y 128K; 288 GB tipo B300 o superior con MXFP4_MOE y 256K.
- Hardware del modelo base: 8xH100, 4xH200, 2xB200 o 2xB300 segun la model card de Mistral 5 Flash Preview.
- GPU de consumo: no disponible; ninguna de las cuantizaciones de este repositorio cabe en GPUs convencionales de 24 GB o 48 GB.
- Despliegue: llama.cpp (probado con b13445 o posterior, y ejemplo de `llama-server` con `-ngl 99 -fa on -fit off`); compatible con endpoints segun los tags del Hub.
- Plantilla de chat y razonamiento: seis de las siete cuantizaciones la incluyen desde el 2026-12-28; IQ1_S requiere `--jinja --chat-template-file chat_template.jinja` o descargar de nuevo la primera parte del fichero.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Los unicos modelos identificados en la informacion disponible son los dos eslabones de la cadena de derivacion: el base original y el abliterado sin cuantizar.

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF | 422,1B / 24,1B | Hasta 256K en GGUF (1M en el base) | GGUF (7 cuantizaciones) | Mistral 5 Ecosystem Open-Weight License | Abierto, 55.364 descargas, 1 like |
| hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B / 24,1B | 1M (segun base) | Sin cuantizar; GGUF MXFP4/BF16 de referencia | Mistral 5 Ecosystem Open-Weight License | Abierto en el Hub |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B / 24,1B | 1M | Pesos completos | Mistral 5 Ecosystem Open-Weight License | Abierto en el Hub |

Otros modelos comparables de la misma categoria (MoE abiertos de tamano similar) no estan documentados en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- La abliteracion suprime el comportamiento de rechazo ortogonalizando 106 escritores en BF16 de los bloques 8 a 49; no hay evaluacion disponible en esta informacion sobre el impacto en seguridad, utilidad o coherencia tras esa intervencion.
- Al ser un modelo "uncensored", puede generar contenido que otras versiones rechazarian y no es adecuado para desplegar sin moderacion en productos expuestos al usuario final.
- No ha sido disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana, segun la model card del base.
- Riesgo de alucinacion: no disponible, no se aportan metricas de factibilidad; los niveles bajos de razonamiento (`low`) reducen la calidad en tareas complejas segun la propia documentacion de esfuerzo.
- El modelo no dispone de modo sin razonamiento: `none` equivale a `low`, lo que anade latencia y tokens de salida (etiquetas think) en todas las peticiones.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento dado en castellano u otros idiomas distintos del ingles.
- Licencia Mistral 5 Ecosystem Open-Weight License: las condiciones de uso comercial no estan detalladas en esta informacion; hay que revisar LICENSE.md y NOTICE antes de produccion.
- Incidencia corregida el 2026-12-28: los ficheros no incluian plantilla de chat y las respuestas no terminaban salvo que se pasara una; IQ1_S sigue necesitando `chat_template.jinja` externa.
- Las cuantizaciones por debajo de IQ3_XXS degradan notablemente la fidelidad: IQ2_XS cae a 75,47 % de acuerdo top-1 y IQ1_S a 61,78 %, con KL media de 1,15191.
- La entrada multimodal texto+imagen del base no aparece documentada para estas cuantizaciones GGUF, por lo que no debe asumirse soporte de vision en este repositorio.
- El modelo es una version Preview y solo tiene 1 like en el Hub; conviene validar su comportamiento antes de asumir estabilidad.

## Enlaces

- Repository GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Modelo base abliterado: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base abliterado GGUF referenciado: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Modelo original de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: LICENSE.md (en el repositorio)
- Avisos: NOTICE (en el repositorio)
- Benchmarks de cuantizacion: BENCHMARKS.md, accuracy-by-size.csv, MANIFEST (en el repositorio)
