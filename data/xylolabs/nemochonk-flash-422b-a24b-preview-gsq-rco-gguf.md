# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF es una cuantizacion en precision mixta de los pesos del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Xylolabs en formato GGUF para su uso con llama.cpp. El modelo base es un modelo de mezcla de expertos (MoE) de 422,1B parametros totales y 24,1B parametros activos, desarrollado por Mistral AI junto con NVIDIA (Nemotron Coalition), que segun la model card compite con los modelos frontera de peso abierto en tareas agenticas y de programacion.

El valor especifico de esta publicacion reside en su metodo de cuantizacion: asignacion de precision guiada por Fisher-KL (GSQ) con refinamiento discreto de pesos sobre los 72 tensores de expertos MoE enrutados, mas una matriz de importancia (imatrix). Se ofrecen cuatro niveles de cuantizacion que van de 124,7 GB a 192,1 GB, pensados para encajar en una unica GPU de centro de datos (H200, B200, B300) o en Mac Studio de memoria unificada, habilitando el despliegue local de un modelo de 422B parametros con hasta 256K de contexto.

Es relevante ahora porque permite ejecutar un modelo de escala frontera en hardware de una sola maquina junto a agentes de programacion, mediante un flujo de descarga y arranque simple con `llama-server`. La model card indica 21.204 descargas y 5 "likes" en el Hub, con ultima actualizacion el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); 72 tensores de expertos MoE enrutados |
| Parametros totales | 422,1B (422.234.747.987) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens en el modelo base; en estos GGUF varia segun cuantizacion: 64K (IQ2_XS), 128K (IQ3_XXS), 256K (Q3_K_XL) |
| Tipos de cuantizacion | GSQ-RCO en precision mixta: IQ2_XXS (124,7 GB), IQ2_XS (138,2 GB), IQ3_XXS (175,2 GB), Q3_K_XL (192,1 GB), con imatrix |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda la del modelo base) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Mistral 5 Flash Preview es un transformer con arquitectura de mezcla de expertos: 422,1B parametros totales y 24,1B activos por token, tokenizador n4-v6 con un vocabulario de ~262K, ventana de contexto de 1M tokens de entrada y multiples niveles de esfuerzo de razonamiento (low, high y max, con high por defecto). Segun la model card fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition y soporta entrada multimodal de texto e imagen y salida de texto. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La contribucion de esta publicacion es exclusivamente de cuantizacion. Xylolabs aplica GSQ-RCO: asignacion de precision por tensor guiada por divergencia Fisher-KL, refinamiento discreto de pesos y una matriz de importancia (imatrix) generada sobre el modelo, sobre todos los tensores de expertos MoE. La precision se evalua contra log-probabilidades de referencia calculadas en PyTorch a partir de los pesos nativos BF16 + OCP MXFP4, sobre WikiText-2 (80x512), chat de Mistral v15 (40x512) y texto reservado (40x512), medido en una H200. Se incluyen tambien cuantizaciones estandar IQ3_XXS y Q3_K_XL de la misma familia, con menor KL medio que las GSQ-RCO (0,126 frente a 0,155 y 0,071 frente a 0,104, respectivamente).

## Capacidades

- Generacion de texto conversacional y razonamiento en varios niveles: `reasoning_effort` admite low, high (por defecto) y max; no se puede desactivar el razonamiento con `none`, que equivale a low.
- Programacion y tareas agenticas de multiple paso, incluido uso de herramientas multietapa y tareas de horizonte largo (segun la model card del modelo base).
- Entrada multimodal texto e imagen, salida de texto (propiedad del modelo base; la cuantizacion GGUF publicada no detalla soporte de vision en llama.cpp).
- Ventana de contexto larga: hasta 1M tokens en el modelo base, limitada a 64K/128K/256K en estas cuantizaciones segun la memoria de la GPU.
- Plantilla de chat incluida en todos los archivos GGUF (desde el 29 de diciembre de 2026), con soporte de etiquetas think propias del modo de razonamiento.
- Uso con agentes de programacion mediante un prompt de arranque ("Slowstart") y con el ecosistema llama.cpp (`llama-server`, `llama.cpp b13445` o posterior).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de programacion autonomos: el modelo soporta uso de herramientas multietapa y tareas de horizonte largo segun la model card; con los GGUF IQ2_XS (138,2 GB) se puede servir en una H200 con 64K de contexto para entornos de generacion de codigo con acceso a herramientas.
- Copilotos de codigo en produccion con llama.cpp: el despliegue via `llama-server -ngl 99 -fa on` y la plantilla de chat embebida facilitan integrar el modelo detras de una API compatible con OpenAI sin salir del stack GGUF.
- Documentos extensos en una sola maquina: el modelo base tiene 1M de contexto y las cuantizaciones permiten 64K-256K; con Q3_K_XL en B300 se pueden procesar documentos tecnicos largos o repositorios completos sin particionar.
- Investigacion en cuantizacion de modelos grandes: la publicacion incluye BENCHMARKS.md, accuracy-by-size.csv, tensor-allocation/ y un archivo imatrix, utiles para reproducir la asignacion de precision y comparar tecnicas.
- Evaluacion de compromiso calidad-memoria: los cuatro niveles estan ordenados por KL medio y cumplimiento de memoria, lo que permite elegir cuantizacion segun la GPU disponible (H200, B200, B300 o Mac Studio de 256 GB).
- Despliegues on-premise o aislados: al ejecutarse con llama.cpp en una unica maquina con 141-288 GB de memoria, encaja en entornos gubernamentales o empresariales que no pueden usar APIs externas, aunque la licencia debe revisarse.
- Demos e inferencia local en estaciones de trabajo de gran memoria: Mac Studio de 256 GB puede usar IQ3_XXS con 128K de contexto segun la tabla de hardware de la model card.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Los unicos datos disponibles son metricas de fidelidad de cuantizacion frente a los pesos nativos BF16 + OCP MXFP4, medidas en H200 con llama.cpp:

| Cuantizacion | Tamano | En tarjeta | Mean KL | Mean top-1 | Contexto sugerido |
|---|---:|---:|---:|---:|---:|
| GSQ-RCO Q3_K_XL | 192,104 GB | 190,52 GB | 0,103771 | 91,11% | 256K (B300+) |
| GSQ-RCO IQ3_XXS | 175,192 GB | 173,60 GB | 0,154896 | 89,13% | 128K (B200 / 256 GB Mac Studio) |
| GSQ-RCO IQ2_XS | 138,198 GB | 136,97 GB | 0,268870 | 85,08% | 64K (H200) |
| GSQ-RCO IQ2_XXS | 124,707 GB | 123,67 GB | 0,292692 | 84,39% | no indicado |

Referencia comparativa de la propia model card: las cuantizaciones estandar IQ3_XXS y Q3_K_XL de la misma familia tienen menor KL medio (0,126 frente a 0,155 y 0,071 frente a 0,104, respectivamente); las GSQ-RCO se alejan menos del original en WikiText-2 y mas en texto reservado. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- Memoria necesaria en tarjeta (con `-ngl 99`, sin contexto): 123,67 GB (IQ2_XXS), 136,97 GB (IQ2_XS), 173,60 GB (IQ3_XXS) y 190,52 GB (Q3_K_XL).
- Hardware de referencia en la model card: H200 (141 GB) con IQ2_XS y 64K de contexto; B200 (180 GB) o Mac Studio de 256 GB con IQ3_XXS y 128K; B300 (288 GB) o superior con Q3_K_XL y 256K.
- Hardware del modelo base sin cuantizar: 8xH100, 4xH200, 2xB200 o 2xB300.
- No cabe en GPU de consumo (RTX 4090 de 24 GB u similares); el minimo publicado es una H200 de 141 GB.
- Despliegue: llama.cpp b13445 o posterior (`llama-server`), descarga por partes con `hf download` (por ejemplo `--include 'IQ2_XS/*'`), flags `-ngl 99 -fa on -c 8192` en el ejemplo de la model card, plantilla de chat embebida y soporte `--jinja`.
- Latencia y throughput: no disponibles. Los archivos se reparten en cuatro fragmentos por cuantizacion (por ejemplo `-00001-of-00004.gguf`).
- Tamano total del repositorio en el Hub: 631,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF (esta publicacion) | 422,1B totales / 24,1B activos | Hasta 256K en GGUF; 1M en el base | KL medio 0,104-0,293 segun cuantizacion | Mistral 5 Ecosystem Open-Weight License | GGUF en Hugging Face |
| NemoChonk-Flash-422B-A24B-Preview (base, Mistral AI) | 422,1B totales / 24,1B activos | 1M | No disponible | Mistral 5 Ecosystem Open-Weight License | Pesos originales en Hugging Face |
| NemoChonk-Flash IQ3_XXS y Q3_K_XL (cuantizaciones estandar, Xylolabs) | 422,1B totales / 24,1B activos | 128K / 256K segun memoria | KL medio 0,126 (IQ3_XXS) y 0,071 (Q3_K_XL) | Misma licencia | GGUF en Hugging Face |
| Otros modelos frontera de peso abierto del mismo orden | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de tareas para comparar con modelos de otros autores.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: con IQ2_XXS la concordancia top-1 baja al 84,39% y la KL media sube a 0,293; la model card muestra que las variantes GSQ-RCO pierden mas fidelidad en texto reservado que la cuantizacion estandar.
- La licencia Mistral 5 Ecosystem Open-Weight License es de tipo "other": hay que leer LICENSE.md antes de cualquier uso comercial o redistribucion.
- El modelo base no esta disenado para diagnostico medico, asesoria legal ni otras decisiones de alto riesgo sin revision humana, segun la model card.
- El razonamiento no se puede desactivar: `none` se comporta como low, lo que anade latencia y tokens en aplicaciones que no lo necesitan.
- Con los pesos GGUF publicados el contexto maximo practico es 64K-256K segun memoria, muy inferior al 1M del modelo base; no se detalla si la entrada de imagen del modelo base funciona en llama.cpp con estos archivos.
- La model card advierte de una correccion del 29 de diciembre de 2026: los archivos previos no incluian plantilla de chat y las respuestas no terminaban salvo que se pasara una; hay que descargar de nuevo al menos la primera parte o usar `--jinja --chat-template-file chat_template.jinja`.
- Requisitos de memoria muy altos (mas de 120 GB) sin opciones de consumer GPU; el tamano del repositorio (631,5 GB) obliga a descargar solo los fragmentos necesarios.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible una cuantificacion especifica; en modelos MoE de este tamano la generacion en tareas abiertas puede producir afirmaciones incorrectas, especialmente a cuantizaciones bajas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Cuantizaciones GGUF estandar de la misma familia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-gsq-rco-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de Xylolabs (referenciado en imagenes de la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE.md (dentro del repositorio)
- Datos de evaluacion: BENCHMARKS.md, accuracy-by-size.csv, tensor-allocation/ y NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO.imatrix.gguf (dentro del repositorio)
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
