# prometheusAIR/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GGUF es una coleccion de cuantizaciones GGUF del modelo DeepSeek-V4.1-Flash-1214, un modelo de lenguaje de tipo mixture-of-experts (MoE) con capacidad de vision, desarrollado originalmente por DeepSeek-AI y cuantizado por el usuario prometheusAIR. El modelo base combina un trunk transformer con tablas "engram" (memoria asociativa de gran tamano) y un proyector visual, lo que permite entrada image-text-to-text. Esta version GGUF esta pensada para ejecutarse en llama.cpp stock (build b13176 o superior) sin necesidad de forks.

El modelo es relevante porque permite ejecutar un MoE de gran escala en hardware de consumo o servidores modestos mediante cuantizacion agresiva (IQ2_XXS, IQ2_XS, IQ3_XXS) guiada por imatrix, reduciendo el peso de 388,6 GiB (IQ3_XXS) hasta 346,6 GiB (IQ2_XXS) con perdidas de perplejidad medidas de entre +4,3 % y +11,5 %. Incluye soporte de tool calling, razonamiento, vision y un contexto de 65.536 tokens en la configuracion de ejemplo. La licencia MIT del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con trunk transformer, tablas engram y proyector visual (image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion de ejemplo en la model card) |
| Tipos de cuantizacion | IQ3_XXS, IQ2_XS, IQ2_XXS (guiadas por imatrix); proyector visual en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (10 shards por cuantizacion) + mmproj BF16 + imatrix |
| Tamano del repo | 336,5 GB |
| Libreria | gguf / llama.cpp |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un MoE con trunk transformer y una innovacion destacable: tablas engram de 2 x 384M filas x 256 dimensiones, que actuan como memoria asociativa externa mapeada en disco y leida bajo demanda. Los expertos enrutados (routed experts) representan el 93-95 % de los bytes no-engram, por lo que su anchura de bits determina la calidad de la cuantizacion. La cuantizacion emplea un esquema mixto: expertos gate/up en IQ3_XXS/IQ2_XS segun capa, expertos down en IQ3_XXS o Q2_K, atencion y shared expert en Q8_0, compresor e indexer en BF16, y router, mHC, engram gate, attention sinks y normas en F32.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La cuantizacion se valido con divergencia KL frente a un GGUF de referencia (expertos MXFP4 bit-exactos, trunk FP8 ampliado a BF16 sin perdida, tablas engram en Q8_0) sobre wikitext-2 test, 40 chunks de 4.096 tokens.

## Capacidades

- Generacion de texto y razonamiento (tag `reasoning` en el modelo base).
- Procesamiento de imagenes mediante el proyector visual (`mmproj` BF16), con pipeline image-text-to-text.
- Tool calling / function calling (tag `tool-use`).
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Memoria asociativa via tablas engram mapeadas en disco.
- Contexto largo de hasta 65.536 tokens en la configuracion de ejemplo.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens, manteniendo el historial completo de la interaccion sin truncar.
- Generacion de codigo en produccion: el soporte de tool calling permite integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests o resolucion de issues con acceso a herramientas externas.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, puede extraer informacion de capturas, diagramas o documentos escaneados junto con texto.
- Agentes autonomos multi-paso: la combinacion de razonamiento y tool use lo hace adecuado para tareas que requieren planificacion y ejecucion de acciones encadenadas.
- Asistentes de investigacion con memoria externa: las tablas engram permiten recuperar conocimiento asociativo sin cargar todo en RAM, util en entornos con restricciones de memoria.
- Despliegue en servidores con GPU de 96 GB: la model card menciona configuraciones de referencia para una GPU de 96 GB, lo que permite servir el modelo en un unico nodo con offload a RAM del resto.
- Procesamiento por lotes de textos largos: el contexto de 65.536 tokens y la cuantizacion IQ2_XXS (346,6 GiB) facilitan tareas de resumen o clasificacion sobre documentos extensos en entornos con disco abundante.

## Benchmarks y rendimiento

Datos de calidad de cuantizacion medidos por el autor (divergencia KL frente al GGUF de referencia, wikitext-2 test, 40 chunks de 4.096 tokens):

| Metrica | IQ3_XXS | IQ2_XS | IQ2_XXS |
|---|---|---|---|
| Divergencia KL media | 0,110 | 0,147 | 0,184 |
| Divergencia KL mediana | 0,023 | 0,033 | 0,047 |
| Mismo token top-1 | 89,2 % | 87,5 % | 86,0 % |
| Perplejidad vs referencia | +4,3 % | +8,5 % | +11,5 % |
| Tamano total | 388,6 GiB | 366,4 GiB | 346,6 GiB |
| Pesos en VRAM + RAM | 194,0 GiB | 171,9 GiB | 152,1 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 194,0 GiB (IQ3_XXS), 171,9 GiB (IQ2_XS) y 152,1 GiB (IQ2_XXS) de pesos a mantener en VRAM + RAM.
- Las tablas engram (shard 9, 194,6 GiB) se mapean en disco y se leen bajo demanda; cargarlas en RAM requeriria ~195 GiB adicionales.
- GPU recomendadas: la model card menciona configuraciones de referencia para GPU de 96 GB; no se detallan modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- No cabe en GPU de consumo convencional (24 GB o menos) sin offload masivo a RAM/disco.
- Opciones de despliegue: llama.cpp stock build b13176 o superior, con `llama-server` y `--mmproj` para entrada de imagen; `--fit` por defecto coloca lo que no cabe en GPU en RAM; validado con un slot (`-np 1`).
- Latencia y throughput: no disponibles; la model card indica que se anadiran con la validacion.
- Descarga: requiere Xet (`hf_xet`, por defecto en `hf download` / `huggingface_hub`) para archivos de gran tamano.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GGUF (este) | MoE + vision, cuantizado GGUF | 65.536 tokens (ejemplo) | MIT | Hugging Face, llama.cpp stock | IQ3_XXS / IQ2_XS / IQ2_XXS con imatrix |
| DeepSeek-V4.1-Flash-1017-GGUF | MoE + vision, cuantizado GGUF (release anterior) | no disponible | MIT | Hugging Face | Requiere fork de llama.cpp (layout antiguo) |
| DeepSeek-V4.1-Flash-1214 (base) | MoE + vision, pesos originales | no disponible | MIT | Hugging Face | Referencia sin cuantizar; expertos MXFP4, trunk FP8 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor marca la ficha como "work in progress": IQ3_XXS se sube primero y IQ2_XS/IQ2_XXS le siguen; faltan ajustes de referencia y resultados de contexto largo.
- Requiere llama.cpp build b13176 o superior; versiones anteriores no cargan el layout `deepseek41`.
- El campo `general.file_type` reporta Q8_0 (tipo base del cuantizador), por lo que la insignia del Hub no refleja la cuantizacion real; hay que fiarse de la tabla de recetas.
- La cuantizacion IQ2_XXS incrementa la perplejidad un +11,5 % respecto a la referencia, con un 86,0 % de mismo token top-1; puede degradar tareas sensibles a precision.
- Las tablas engram deben mantenerse mapeadas en disco; cargarlas en RAM anade ~195 GiB.
- No hay datos de sesgos, alucinacion ni idiomas soportados en la informacion proporcionada.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar los terminos del modelo base original.
- No se han publicado benchmarks estandar ni datos de latencia/throughput.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/prometheusAIR/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release anterior (1017): https://huggingface.co/prometheusAIR/DeepSeek-V4.1-Flash-1017-GGUF
- PR de soporte `deepseek41` en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/31086
