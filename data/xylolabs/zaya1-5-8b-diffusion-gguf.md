# Xylolabs/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-GGUF es una version cuantizada del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por Xylolabs en formato GGUF para su uso con llama.cpp en inferencia autorregresiva. El modelo base pertenece a la familia ZAYA de Zyphra y presenta arquitectura de mezcla de expertos (MoE) segun las etiquetas del repositorio, con 8.840.069.624 parametros almacenados y una orientacion conversacional.

Esta release resuelve el problema de ejecutar un modelo de casi 8.800 millones de parametros en hardware de consumo: ofrece cuantizaciones desde Q8_0 (9,527 GB) hasta Q3_K_S (4,168 GB), usando cuantizacion OBS/GPTQ con ficheros imatrix para preservar la calidad en llama.cpp. El repo ocupa 59,3 GB en total y acumula 6.367 descargas.

Su relevancia radica en que permite desplegar el modelo sobre una GPU de 12 GB con contexto de 32K en la variante Q8_0, y ejecutar variantes de 4 a 5 GB en equipos con menos VRAM, sin salir del ecosistema llama.cpp y conservando la licencia Apache 2.0 heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun etiquetas del repo; modelo base Zyphra/ZAYA1.5-8B-Diffusion con capacidad de difusion en el nombre, no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 8.840.069.624 |
| Parametros activos | no disponible |
| Longitud de contexto | Soporta 32K en Q8_0 sobre GPU de 12 GB (lo indica la model card); maxima publicada no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S; Q2_K disponible en BENCHMARKS.md del repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); existe release NVFP4 en Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4 |

## Arquitectura y entrenamiento

El modelo base es Zyphra/ZAYA1.5-8B-Diffusion (commit 78515d407392). Las etiquetas del repositorio lo clasifican como MoE y el nombre incluye "Diffusion", pero la model card de esta release no detalla el numero de expertos, los parametros activos ni si se trata de una arquitectura hibrida de difusion y autorregresiva; todo ello se marca como no disponible. La cuantizacion se realizo con OBS/GPTQ sobre el checkpoint del modelo base para obtener ficheros GGUF compatibles con la inferencia autorregresiva de llama.cpp.

La model card no aporta informacion sobre tokens de entrenamiento, composicion del dataset ni procesos de alineacion como RLHF o DPO. Tampoco describe innovaciones como decodificacion especulativa o atencion lineal. La unica informacion tecnica de entrenamiento o calibracion disponible en la release es que las cuantizaciones emplean imatrix y OBS/GPTQ, y que se ofrece una tabla de accuracy por tamano de fichero (accuracy-by-size.csv) para evaluar el impacto de la perdida de bits.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" y el pipeline text-generation indican uso para dialogos multi-turno.
- Ejecucion en llama.cpp: formatos GGUF listos para llama-cli, llama.cpp y runners compatibles con endpoints.
- Inferencia autorregresiva: la cuantizacion esta preparada especificamente para inferencia autorregresiva en llama.cpp.
- Soporte de cuantizacion agresiva: variantes de Q8_0 a Q3_K_S para ajustar memoria y calidad; Q2_K tambien presente en el repo.
- Compresion con imatrix y OBS/GPTQ: las cuantizaciones incluyen calibracion para mitigar la degradacion de calidad en bits bajos.
- Soporte de contexto de 32K en configuraciones de 12 GB de VRAM (variante Q8_0).

## Casos de uso

- Despliegue local de un asistente conversacional en estacion de trabajo: el modelo puede ejecutarse con llama.cpp en GPU de 12 GB usando Q8_0 con 32K de contexto, o en GPUs de 8 GB con Q4_K_M (5,612 GB), lo que permite dialogos largos sin dependencia de la nube.
- Integracion en aplicaciones con endpoints compatibles: las etiquetas endpoints_compatible y text-generation permiten servir el modelo mediante servidores compatibles con la API de llama.cpp dentro de infraestructura propia.
- Evaluacion de calidad por presupuesto de memoria: con accuracy-by-size.csv y BENCHMARKS.md de la release, investigadores pueden seleccionar la cuantizacion concreta que equilibra tamano (de 4,168 GB a 9,527 GB) y calidad para un hardware dado.
- Prototipado en portatiles y equipos consumer: las variantes Q3_K_L, Q3_K_M y Q3_K_S (4,168-4,877 GB) permiten probar el modelo en equipos con poca VRAM o en configuraciones parcialmente en CPU.
- Automatizacion de agentes de codigo: la model card incluye un prompt de arranque para agentes que ejecutan el modelo con llama.cpp ("Slowstart for humans"), pensado para pruebas rapides reproducibles con un solo comando.
- Investigacion en cuantizacion OBS/GPTQ: el repositorio sirve como referencia de cuantizacion de un MoE de 8.840 millones de parametros con imatrix, incluida una release paralela en NVFP4 para comparar formatos de baja precision.
- Evaluacion de modelos de difusion en formato GGUF: al conservar el nombre Diffusion del modelo base, la release resulta adecuada para medir como se comporta este checkpoint concreto bajo inferencia autorregresiva en llama.cpp.

## Benchmarks y rendimiento

La release proporciona una metrica agregada en la model card: el modelo en BF16 responde correctamente a 19/33 preguntas de un conjunto de verificacion y a 6/7 en un segundo conjunto ("BF16 answers 19/33 + 6/7"). No se publican resultados de for MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

| Metrica | Resultado |
|---|---|
| Answer check BF16 (conjunto 1) | 19/33 |
| Answer check BF16 (conjunto 2) | 6/7 |
| Accuracy por cuantizacion | Disponible en accuracy-by-size.csv y BENCHMARKS.md del repositorio; no se reproducen valores concretos por cuantizacion en la model card |

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q8_0 9,527 GB, Q6_K 7,389 GB, Q5_K_M 6,470 GB, Q5_K_S 6,289 GB, Q4_K_M 5,612 GB, Q4_K_S 5,307 GB, IQ4_XS 5,055 GB, Q3_K_L 4,877 GB, Q3_K_M 4,553 GB, Q3_K_S 4,168 GB. A estos tamanos hay que anadir la cache KV del contexto.
- Cabe en GPU consumer: la model card indica que Q8_0 cabe en una GPU de 12 GB con contexto de 32K. Las variantes de 4-5 GB (Q3 a Q4) caben en GPUs de 6-8 GB o en configuraciones con offload parcial a CPU.
- GPUs recomendadas: no se indican modelos concretos (A100, H100, RTX 4090), no disponible.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server y runners compatibles), descarga directa con llama-cli -hf, y servidores con endpoints compatibles. Release alternativa en NVFP4 para stacks que la soporten.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/ZAYA1.5-8B-Diffusion-GGUF | 8.840.069.624 | 32K en Q8_0 con 12 GB (maxima no disponible) | GGUF | Apache 2.0 | Cuantizacion OBS/GPTQ con imatrix; 6.367 descargas |
| Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4 | No disponible | No disponible | NVFP4 | Apache 2.0 (heredada) | Release hermana en formato NVFP4 |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | No disponible en la informacion | No disponible | Pesos del modelo base | Apache 2.0 | Fuente de la cuantizacion, commit 78515d407392 |
| Otros modelos MoE de ~8B en GGUF | No disponible | No disponible | GGUF | Variable | No se han proporcionado datos concretos de comparacion |

No hay datos de rendimiento de modelos comparables en la informacion disponible; la comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: las variantes por debajo de 4,5 bpw (Q3_K_L, Q3_K_M, Q3_K_S) estan marcadas como destinadas a entornos con memoria limitada, con degradacion esperada respecto a BF16 (19/33 + 6/7).
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingue ni el rendimiento en castellano.
- Riesgo de alucinacion: no hay informacion sobre evaluaciones de factualidad ni sobre alineacion del modelo base en esta release.
- Arquitectura de difusion del modelo base: la release esta cuantizada para inferencia autorregresiva en llama.cpp, por lo que el comportamiento de los metodos de difusion originales bajo este pipeline no esta documentado.
- Parametros activos y numero de expertos no disponibles: afectan al dimensionamiento real de VRAM y a la latencia estimada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones; hay que revisar LICENSE y NOTICE del repositorio para condiciones de atribucion y avisos.
- Cache KV: los tamanos de fichero listados no incluyen la cache KV; con 32K de contexto el consumo real de VRAM es mayor que el tamano del fichero.
- Datos de entrenamiento no disponibles: no se puede evaluar sesgos conocidos del modelo base con la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Release NVFP4: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/zaya1.5-8b-diffusion-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF/blob/main/MANIFEST
- LICENSE: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF/blob/main/NOTICE
