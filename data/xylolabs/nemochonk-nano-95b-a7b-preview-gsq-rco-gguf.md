# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Mistral AI en colaboracion con NVIDIA dentro de la Nemotron Coalition. Cuenta con 95.200 millones de parametros totales y 6.700 millones de parametros activos por token, lo que permite servir el modelo en una unica GPU H100 o H200 manteniendo un coste de inferencia bajo en cargas de alto volumen. Soporta una ventana de contexto de 1 millon de tokens y entrada multimodal de texto e imagen.

Esta ficha corresponde a la cuantizacion GGUF de Xylolabs, denominada GSQ-RCO, que aplica precision mixta no uniforme con asignacion de precision por tensor y refinamiento discreto de pesos sobre los 56 tensores de expertos MoE enrutados. El repositorio incluye cuatro variantes entre 28,2 GB y 40,6 GB, pensadas para ejecucion con llama.cpp en entornos con memoria limitada.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 95.200 millones de parametros con contexto de 1M tokens en hardware de consumo o en una sola GPU profesional, algo inviable con los pesos BF16 o MXFP4 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) |
| Parametros totales | 95.192.439.439 (~95,2B) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ3_XXS (3,41 bpw), IQ2_M (3,11 bpw), IQ2_XS (2,73 bpw), IQ2_XXS (2,37 bpw); precision mixta GSQ-RCO |
| Idiomas soportados | Aproximadamente 50 (segun model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open Weight License |
| Formato de pesos | GGUF (llama.cpp) |
| Tokenizer | n4-v6 (~262.000 tokens de vocabulario) |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Precision de referencia | MXFP4 (modelo base) |
| Tamano del repositorio | 138,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95,2B parametros totales y 6,7B activos, entrenado conjuntamente por Mistral AI y NVIDIA mediante la Nemotron Coalition. La model card del modelo base indica que fue preentrenado en precision MXFP4 y que soporta razonamiento configurable en tres niveles (low, high y max), con high como valor por defecto. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion GSQ-RCO de Xylolabs aplica asignacion de precision por tensor y refinamiento discreto de pesos sobre los 56 tensores de expertos MoE enrutados, con el objetivo de igualar niveles de tamano exactos. Las mediciones de precision se realizaron en una NVIDIA H200 con llama.cpp (arquitectura `MODEL_ARCH.NEMOCHONK`, flags `-ngl 99 -fa on -fit off`) frente a la referencia nativa BF16 + OCP MXFP4, evaluando WikiText-2 (80x512), Mistral v15 chat (40x512) y texto reservado (40x512).

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (low, high, max).
- Entrada multimodal: texto e imagen, con salida de texto.
- Ventana de contexto de 1 millon de tokens, adecuada para documentos extensos y sesiones agenticas largas.
- Soporte multilingue en aproximadamente 50 idiomas.
- Capacidad de generacion de codigo y resumen, segun el uso previsto declarado por el autor.
- Razonamiento multi-paso y flujos agenticos, con recomendacion de descomponer tareas y definir herramientas explicitas.
- No se menciona en la informacion disponible soporte explicito de tool calling ni function calling.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de producto adjuntos sin truncar informacion.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre contratos, informes o expedientes completos que superan ampliamente los contextos habituales de 128k tokens.
- Copilotos de codigo en produccion: los 6,7B parametros activos reducen el coste por token en cargas de alto volumen, adecuado para autocompletado y generacion de codigo en pipelines de integracion continua.
- Analisis de imagenes combinado con texto: entrada multimodal permite clasificar o describir capturas, diagramas o documentos escaneados dentro de un mismo flujo de texto.
- Flujos agenticos de larga duracion: la ventana de 1M tokens y el razonamiento configurable permiten mantener estado de tareas multi-paso y llamadas encadenadas con control de latencia por peticion.
- Despliegue en una sola GPU: al caber en una H100 o H200 con pesos cuantizados de 28-40 GB, es viable para equipos con un unico acelerador profesional.
- Investigacion y ajuste fino local: las variantes GGUF permiten ejecutar el modelo en estaciones de trabajo con llama.cpp para experimentacion sin infraestructura de cluster.
- Traduccion multilingue: cobertura de aproximadamente 50 idiomas con contexto largo para traducir documentos completos manteniendo coherencia terminologica.

## Benchmarks y rendimiento

Resultados de la cuantizacion GSQ-RCO medidos en NVIDIA H200 con llama.cpp frente a la referencia BF16 + OCP MXFP4:

| Cuantizacion | Tamano | bpw | Mean KL | Mean top-1 | Answers | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_XXS | 40,567 GB | 3,41 | 0,054200 | 92,06% | 7/7 | 5/5 |
| GSQ-RCO IQ2_M | 37,031 GB | 3,11 | 0,078835 | 90,31% | 7/7 | 5/5 |
| GSQ-RCO IQ2_XS | 32,437 GB | 2,73 | 0,117522 | 88,34% | 7/7 | 5/5 |
| GSQ-RCO IQ2_XXS | 28,207 GB | 2,37 | 0,165314 | 85,60% | 7/7 | 5/5 |

Resultados del modelo base (Mistral 5 Nano Preview, modo Max) en Artificial Analysis Intelligence Index v5.0.2:

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B total / 6,7B activos | Inkling 2 Small 594B total / 17B activos | Qwen4 35B A3B (xhigh) 35B total / 3B activos | Qwen3.8-Flash-Next 125B total / 6B activos |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 28,2 GB (IQ2_XXS) y 40,6 GB (IQ3_XXS) solo para pesos; hay que anadir la memoria de la cache KV para el contexto de 1M tokens, que no se cuantifica en los datos disponibles.
- GPU recomendadas: 1x H100 o 1x H200 para el modelo base en FP8; las cuantizaciones GGUF permiten bajar a GPUs con 32-48 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 32 GB o mas (por ejemplo RTX 5090 de 32 GB) usando IQ2_XS o IQ2_XXS, con contexto reducido por la cache KV.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), con flags recomendados `-ngl 99 -fa on -fit off`; el modelo base tambien es compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Intelligence Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview (base) | 95,2B / 6,7B | 1M tokens | 35,7 | Mistral 5 Ecosystem Open Weight | Hugging Face |
| Inkling 2 Small | 594B / 17B | no disponible | 30,7 | no disponible | no disponible |
| Qwen4 35B A3B | 35B / 3B | no disponible | 24,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28,2 | no disponible | no disponible |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw estan destinadas a entornos con memoria limitada y degradan la precision: IQ2_XXS pierde aproximadamente 6,5 puntos de top-1 frente a IQ3_XXS.
- No se han publicado datos sobre sesgos del modelo en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el autor advierte que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana.
- La licencia Mistral 5 Ecosystem Open Weight puede imponer restricciones al uso comercial; es necesario revisar LICENSE.md antes de desplegar en produccion.
- La cache KV para 1M tokens de contexto puede consumir una cantidad considerable de VRAM adicional, no incluida en los tamanos de los ficheros GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- La model card no detalla el soporte de tool calling ni function calling, relevante para flujos agenticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
