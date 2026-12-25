# zhangyubin/Qwen4-35B-A3B-LowVRAM-imatrix

## Resumen

Qwen4-35B-A3B-LowVRAM-imatrix es un repositorio de cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario zhangyubin. El modelo base es un transformer MoE de 35B parámetros totales con 3B parámetros activos, complementado con una tabla n-gram (engram) de 20B y un módulo MTP de 2B, con una longitud de contexto nativa de 1.048.576 tokens.

El repositorio resuelve el problema de desplegar un MoE de gran contexto en GPU de consumo (16 GB y 24 GB) manteniendo calidad cercana al modelo en BF16. Ofrece tres niveles de cuantización (Q4_K_M, IQ3_S e IQ3_XXS) calibrados con imatrix bilingüe (inglés y chino) y con 19 tensores especiales de la arquitectura qwen4exp forzados a q8_0 mediante typefile, lo que evita la degradación típica de los tensores no alcanzados por el forward de imatrix.

Es relevante ahora porque el modelo base se publicó recientemente (diciembre de 2026) y estas cuantizaciones permiten ejecutar un modelo de 35B con contexto de hasta 256K en una RTX 4090 o 3090, con validación pública de perplejidad, benchmarks funcionales, escalera de contexto y mediciones de VRAM, algo poco habitual en repositorios de cuantización de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura qwen4exp) con tabla n-gram/engram de 20B y modulo MTP de 2B |
| Parametros totales | 35B en el modelo base; 56.376.690.560 parametros en los pesos publicados en el Hub (incluye tabla engram y MTP) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1.048.576 tokens nativa; validada hasta 512K en 4xA100 y hasta 256K en Q4_K_M sobre 24 GB |
| Tipos de cuantizacion | Q4_K_M, IQ3_S, IQ3_XXS (k-quants e i-quants de llama.cpp); 19 tensores especiales fijados a q8_0 |
| Idiomas soportados | No disponible en metadatos; la calibracion imatrix es bilingue ingles-chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de tipo qwen4exp con 35B parametros totales y 3B activos por token, a la que se anade una tabla n-gram/engram de 20B parametros (mapeada en RAM de CPU en tiempo de ejecucion) y un modulo MTP (multi-token prediction) de 2B. La longitud de contexto nativa es de 1.048.576 tokens.

Las cuantizaciones se generaron con llama.cpp en el commit `d26407674`, con calibracion imatrix real sobre un corpus bilingue intercalado ingles-chino (19 libros de Gutenberg, resumenes modernos y 1867 articulos de Wikimedia en chino; 633 entradas y 60 chunks de imatrix al 14,3% CJK). Se midio un control solo en ingles: la perplejidad en held-out fue de 10,3148 con calibracion bilingue frente a 10,4219 solo en ingles (mejora de aproximadamente el 1,0%); en chino la diferencia (12,4216 frente a 12,5302) no fue estadisticamente significativa. Los 19 tensores especiales (`output_hc_*`, `blk.40.*`, `nextn`/MTP) se forzaron a q8_0 con un typefile publicado (`special-tensors-q8.txt`). El tipo Q3_K_M se excluyo por una anomalia de perplejidad (+35%) documentada con analisis forense. La cadena de custodia sha256 se verifico en cuatro saltos.

## Capacidades

- Generacion de texto conversacional y de proposito general en formato GGUF (pipeline text-generation).
- Razonamiento y tareas de conocimiento general en ingles y chino (idiomas de calibracion; soporte exacto no disponible).
- Modo conversacional: el modelo base esta etiquetado como conversational y los tags del repo incluyen la compatibilidad con endpoints.
- Contexto largo de hasta 512K tokens validado con needle-in-haystack en 4xA100, y hasta 256K en Q4_K_M sobre 24 GB.
- Prediccion multi-token (MTP) incluida en el modelo base, orientada a decodificacion especulativa.
- Tabla n-gram/engram de 20B parametros que actua como memoria de patrones del lenguaje; se mapea desde la RAM del sistema en tiempo de ejecucion.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional de contexto largo en equipos con una RTX 4090: con Q4_K_M se pueden sostener conversaciones multi-turno de hasta 256K tokens en una GPU de 24 GB, con perplejidad practicamente identica al BF16 (+0,08%).
- Analisis de documentacion extensa en local (expedientes, libros tecnicos, repositorios completos): el contexto nativo de 1M tokens y los 256K validados permiten pasar corpus enteros sin chunking agresivo.
- Despliegue en estaciones de trabajo con GPU de 16 GB: IQ3_XXS cabe con 128K de contexto (14,67 GiB medidos) y IQ3_S ofrece el punto de calidad con 64K validados, util para entornos de desarrollo individuales.
- Sistemas de generacion bilingue ingles-chino: la calibracion imatrix bilingue y el corpus de evaluacion en chino (perplejidad 12,42 en held-out) hacen el modelo adecuado para aplicaciones que mezclan ambos idiomas.
- Experimentacion con arquitecturas MoE y decodificacion especulativa: el modulo MTP de 2B y la tabla engram permiten estudiar en llama.cpp el comportamiento de MoE con memoria de patrones auxiliar.
- Evaluacion y reproducion de cuantizaciones: el repo publica sha256, perplejidades, suite funcional, benchmark duro de 44 preguntas y mediciones de VRAM, por lo que sirve como referencia metodologica para validar imatrix en arquitecturas nuevas.
- Servidores de inferencia con endpoint compatible: el repo esta marcado como endpoints_compatible y puede cargarse con llama.cpp server para exponer una API de texto en entornos de bajo recurso.

## Benchmarks y rendimiento

| Metrica | Q4_K_M | IQ3_S | IQ3_XXS |
|---|---|---|---|
| Tamano del fichero | 33,60 GiB | 26,00 GiB | 24,47 GiB |
| Perplejidad en held-out (delta vs BF16) | 10,3148 (+0,08%) | 10,6615 (+3,4%) | 11,0034 (+6,8%) |
| Suite funcional | 3/3 | no disponible | no disponible |
| Benchmark duro (44 preguntas) | 44/44 en dos ejecuciones | 43/44 (un fallo documentado) | 44/44 |
| Contexto validado | 256K en 24 GB (23,05 GiB con KV q4) | 64K | 128K en 16 GB (14,67 GiB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (medida por el autor con KV cache q4): Q4_K_M con 256K en 23,05 GiB; IQ3_XXS con 128K en 14,67 GiB; IQ3_S validado hasta 64K en 16 GB; Q4_K_M a 512K extrapolado en alrededor de 25,8 GiB.
- GPU recomendadas: para 24 GB, Q4_K_M (RTX 4090, RTX 3090); para 16 GB, IQ3_XXS o IQ3_S (RTX 4080, RTX 4070 Ti, RTX 5080 de 16 GB); para 32 GB o mas, Q4_K_M con 512K o cualquier nivel con margen. En el modelo base se han ejecutado pruebas en 4xA100 y en Intel Data Center GPU Max 1550 via SYCL.
- Cabe en GPU de consumo: si, en 16 GB y 24 GB, con los niveles indicados y limitando el contexto inicial (64K-128K en 16 GB, 128K-256K en 24 GB).
- RAM del sistema: al menos 16 GB recomendados para los niveles mas bajos, porque la tabla engram de 20B se mapea desde RAM (~10-13 GB).
- Opciones de despliegue: llama.cpp con soporte qwen4exp (commit `d26407674` o posterior), servidor llama.cpp con endpoints compatibles, con KV cache cuantizada (`-ctk q4_0 -ctv q4_0`). vLLM, Ollama y TGI no se mencionan como compatibles en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; existe un dataset complementario con rendimiento de primera ejecucion en Intel Max 1550 frente a A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LowVRAM-imatrix (Q4_K_M) | 35B total, 3B activos (56,4B en pesos publicados) | 1.048.576 nativo; 256K validados en 24 GB | PPL held-out 10,3148 (+0,08% vs BF16) | Apache-2.0 | GGUF en Hugging Face, llama.cpp |
| Qwen/Qwen4-35B-A3B (BF16) | 35B total, 3B activos | 1.048.576 | Referencia BF16 | Apache-2.0 | Pesos originales en Hugging Face |
| Qwen4-35B-A3B-LowVRAM-imatrix (IQ3_XXS) | 35B total, 3B activos | 128K validados en 16 GB | PPL held-out 11,0034 (+6,8% vs BF16) | Apache-2.0 | GGUF en Hugging Face, llama.cpp |

No se dispone de datos para comparar con otros modelos MoE de tamano similar (por ejemplo, familias de terceros) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El tipo Q3_K_M resulta anomalo en esta arquitectura (perplejidad +35%) y queda excluido; no debe generarse ni usarse esa cuantizacion.
- La degradacion de calidad de IQ3_XXS (+6,8% de perplejidad) es apreciable en tareas sensibles; Q4_K_M es la opcion casi sin perdida.
- La calibracion es bilingue ingles-chino; el rendimiento en castellano u otros idiomas no esta documentado ni evaluado.
- La tabla engram de 20B requiere al menos 16 GB de RAM del sistema para mapearse; con menos memoria el modelo no cargara correctamente.
- En Windows, el escritorio y las aplicaciones de fondo reservan tipicamente 1,5-2 GB de VRAM, lo que reduce el contexto maximos util en tarjetas de 16 GB y 24 GB.
- Es necesario llama.cpp en el commit `d26407674` o posterior; versiones anteriores no cargan la arquitectura qwen4exp.
- Se modifico localmente llama-quant.cpp para advertir y omitir imatrix en tensores con forma incompatible en lugar de abortar; es un cambio local documentado.
- Riesgo de alucinacion no medido en la informacion disponible; los benchmarks duros son de 44 preguntas y no sustituyen una evaluacion de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento no detallados pueden tener condiciones adicionales no reflejadas en esta ficha.
- Solo hay 2 likes y 2497 descargas en el repositorio: es un artefacto poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zhangyubin/Qwen4-35B-A3B-LowVRAM-imatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de benchmark en Intel Data Center GPU Max 1550: https://huggingface.co/datasets/zhangyubin/Qwen4-35B-A3B-Intel-Max1550-FirstRun
- Repositorio de herramientas de despliegue de bajo consumo: https://github.com/okzhangyubin/Qwen4-LowVRAM-Quantization
