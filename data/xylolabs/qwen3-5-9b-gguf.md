# Xylolabs/Qwen3.5-9B-GGUF

## Resumen

Xylolabs/Qwen3.5-9B-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo Qwen3.5-9B de Alibaba Qwen, preparada por Xylolabs para su uso con llama.cpp. El modelo base tiene 8.953.803.264 parametros (aproximadamente 9B) y esta pensado para generacion de texto y, mediante un proyector multimodal opcional (mmproj), para entrada multimodal. La ficha cubre unicamente la distribucion cuantizada; los detalles de arquitectura y entrenamiento provienen del modelo base.

La relevancia de esta publicacion radica en que ofrece 18 variantes de cuantizacion (desde Q8_0 de 9,515 GB hasta IQ1_S de 2,743 GB) con metricas de divergencia KL y acuerdo top-1 frente a los pesos de referencia en BF16, lo que permite elegir el compromiso entre tamano y fidelidad con datos medidos. Ademas, los archivos incluyen un modulo de prediccion multi-token (MTP) y compatibilidad con llama.cpp b12343 o superior.

La licencia es Apache 2.0, lo que facilita el uso comercial, y el autor indica que el archivo Q4_K_M (5,6 GB) junto con el proyector Q8_0 (0,62 GB) cabe en GPU de 12 GB o mas y en Apple Silicon con contextos de hasta 256K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B); pesos en formato GGUF para llama.cpp |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens segun el autor (en configuracion Q4_K_M + mmproj Q8_0) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en Q8_0 y BF16 |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer de aproximadamente 9B parametros. Xylolabs no entrena el modelo: convierte los pesos originales (referencia en BF16) a GGUF y los cuantiza. Los archivos GGUF incluyen el modulo de prediccion multi-token (MTP) del modelo base, que permite decodificacion especulativa en llama.cpp.

La model card no detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo RLHF o DPO; esos datos corresponden a la documentacion del modelo base Qwen/Qwen3.5-9B. La innovacion destacable de esta publicacion es el proceso de cuantizacion: el autor indica que el archivo Q4_K_M de 5,58 GB fue reconstruido el 2026-12-06 con "block OBS/GPTQ", y la tabla de precision reporta divergencia KL sobre WikiText-2 y sobre un conjunto held-out, ademas de acuerdo top-1 frente a la referencia BF16. Para Q4_K_M, la KL en WikiText-2 es 0,015133 con top-1 del 94,603 %, y en held-out 0,014435 con top-1 del 95,069 %.

## Capacidades

- Generacion de texto en ingles y coreano.
- Entrada multimodal (imagenes) mediante el proyector mmproj y `llama-mtmd-cli`, segun indica el autor.
- Decodificacion especulativa mediante el modulo MTP incluido en los archivos GGUF.
- Conversacion multi-turno (tag "conversational" en el Hub) con plantilla Jinja (`--jinja`).
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Contexto largo de hasta 256K tokens segun el autor.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo de razonamiento o audio.

## Casos de uso

- Asistente conversacional local en ingles o coreano: con Q4_K_M (5,6 GB) y `--jinja` se puede desplegar en una GPU de 12 GB o en un Mac con Apple Silicon, gestionando conversaciones multi-turno sin depender de la nube.
- Procesamiento de documentos largos: el contexto de hasta 256K tokens permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada.
- Analisis de imagenes con texto asociado: usando `llama-mtmd-cli` con el proyector Q8_0 (0,62 GB) se pueden describir capturas, diagramas o documentos escaneados y generar texto a partir de ellos.
- Despliegue en equipos con poca VRAM: las variantes IQ3_M (4,4 GB) o Q3_K_M (4,6 GB) mantienen un acuerdo top-1 superior al 87 % y permiten ejecutar el modelo en GPU de 6-8 GB.
- Generacion de codigo y texto tecnico en local: el modelo base Qwen3.5-9B es de proposito general; con llama.cpp se integra en editores o scripts de linea de comandos para autocompletado y explicacion de codigo.
- Servicio de inferencia autohospedado: al ser Apache 2.0 y compatible con endpoints, se puede servir en infraestructura propia para aplicaciones internas sin coste de licencia.
- Evaluacion de compromisos de cuantizacion: la tabla de KL y top-1 permite a un equipo de investigacion seleccionar la variante adecuada para un presupuesto de memoria dado antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,515 GB | 0,001223 | 98,441 % | 0,000973 | 98,529 % |
| Q6_K | 7,353 GB | 0,004740 | 97,304 % | 0,002953 | 97,451 % |
| Q5_K_M | 6,461 GB | 0,007396 | 96,363 % | 0,005525 | 96,363 % |
| Q4_K_M | 5,580 GB | 0,015133 | 94,603 % | 0,014435 | 95,069 % |
| IQ4_NL | 5,369 GB | 0,023495 | 93,093 % | 0,022397 | 92,892 % |
| Q4_K_S | 5,352 GB | 0,019286 | 93,534 % | 0,019709 | 93,647 % |
| IQ4_XS | 5,167 GB | 0,024019 | 93,098 % | 0,022466 | 92,843 % |
| Q3_K_M | 4,624 GB | 0,078510 | 87,858 % | 0,081734 | 87,412 % |
| IQ3_M | 4,415 GB | 0,078458 | 88,034 % | 0,074766 | 88,020 % |
| IQ3_S | 4,371 GB | 0,076383 | 87,779 % | 0,076484 | 87,892 % |
| IQ3_XXS | 3,938 GB | 0,115587 | 84,770 % | 0,124171 | 84,941 % |
| Q2_K | 3,827 GB | 0,190871 | 80,201 % | 0,216730 | 79,843 % |
| IQ2_M | 3,607 GB | 0,211201 | 79,525 % | 0,227132 | 79,490 % |
| IQ2_S | 3,428 GB | 0,295163 | 75,922 % | 0,316992 | 75,637 % |
| IQ2_XS | 3,285 GB | 0,331195 | 74,294 % | 0,370119 | 73,392 % |
| IQ2_XXS | 3,102 GB | 0,467896 | 70,152 % | 0,532009 | 68,951 % |
| IQ1_M | 2,877 GB | 0,895060 | 59,260 % | 0,985890 | 58,667 % |
| IQ1_S | 2,743 GB | 1,270193 | 52,907 % | 1,470507 | 49,265 % |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,7 GB (IQ1_S) y 9,5 GB (Q8_0) solo para pesos; hay que sumar cache KV para el contexto elegido.
- GPU recomendadas: el autor indica que el modelo cabe en GPU de 12 GB o mas (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) y en Apple Silicon. Para contextos de 256K con Q4_K_M (5,6 GB) + proyector Q8_0 (0,62 GB) se necesita margen adicional de memoria.
- Cabe en GPU de consumo: si, desde variantes IQ3_M (4,4 GB) o Q3_K_M (4,6 GB) en GPU de 6-8 GB, hasta Q4_K_M (5,6 GB) en GPU de 12 GB.
- Opciones de despliegue: llama.cpp (b12343 o superior) con `llama-cli -m Qwen3.5-9B-Q4_K_M.gguf --jinja`; entrada multimodal con `llama-mtmd-cli` y `--mmproj mmproj-Qwen3.5-9B-Q8_0.gguf`; el tag "endpoints_compatible" sugiere compatibilidad con servidores de endpoints, aunque no se detallan.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada; la comparativa se limita a caracteristicas del propio paquete.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-GGUF | 8,95B | Hasta 256K (segun autor) | GGUF (18 cuantizaciones) | Apache 2.0 | Incluye modulo MTP y proyector multimodal opcional |
| Qwen/Qwen3.5-9B (base) | 8,95B | No disponible en la informacion | Pesos originales (BF16 de referencia) | Apache 2.0 | Modelo base del que derivan estos GGUF |
| Otras cuantizaciones GGUF de modelos de ~9B | No disponible | No disponible | GGUF | Variable | No se dispone de datos concretos en la informacion proporcionada |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q3 muestran perdidas notables de fidelidad: IQ1_S baja al 52,9 % de acuerdo top-1 en WikiText-2, por lo que no son recomendables para tareas sensibles a la precision.
- El modelo base solo declara soporte de ingles y coreano; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad en la informacion disponible.
- No se documentan sesgos conocidos del modelo base en esta ficha.
- La entrada multimodal depende de un proyector separado (mmproj) y de `llama-mtmd-cli`; no funciona con `llama-cli` estandar.
- Se requiere llama.cpp b12343 o superior por la inclusion del modulo MTP.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la licencia y condiciones del modelo base Qwen/Qwen3.5-9B.
- El repositorio ocupa 86,6 GB por incluir todas las variantes; descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12343: https://github.com/ggml-org/llama.cpp/releases/tag/b12343
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
