# Xylolabs/Ling-3.3-flash-Basalt

## Resumen

Ling-3.3-flash-Basalt es un paquete de pesos cuantizados de inclusionAI/Ling-3.3-flash, publicado por Xylolabs para ejecutarse en un unico DGX Spark con 128 GB de memoria compartida. La cuantizacion emplea el formato IQ1_M del GGUF propio de Xylolabs: los expertos enrutados se sitúan en torno a 1 bit y algunos en IQ2_XXS, dando un total de 139,1 GB.

El modelo resuelve el problema de servir un modelo de tipo MoE de gran tamano en hardware de escritorio o borde con memoria unificada, recurriendo a un motor de inferencia nuevo llamado Basalt (codigo MIT de Jesus Gulfo) que incrementa notablemente la velocidad de prellenado frente a llama.cpp en la misma maquina. La model card reporta 62,98 tok/s en pp512 con contexto de 65.536 frente a 18,62 tok/s del GGUF en llama.cpp con 4.096, aunque con una calidad claramente degradada por la cuantizacion extrema (KL de chat 0,4246 y un 78,8% de acierto top-1 frente al modelo FP8 original).

No se dispone de informacion sobre arquitectura, numero de parametros, datos de entrenamiento ni idiomas en la documentacion proporcionada; toda ella se centra en el empaquetado, el motor Basalt y las metricas de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base inclusionAI/Ling-3.3-flash, tipo MoE segun los expertos enrutados citados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens por defecto; configurable (ej. 32.768) |
| Tipos de cuantizacion | IQ1_M (paquete Basalt, 139,1 GB); tambien publicados GGUF Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, IQ2_M, IQ2_S e IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Basalt (proprietario de Xylolabs, sobre revision parcheada); GGUF disponible en otro repo |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura ni el proceso de entrenamiento del modelo base inclusionAI/Ling-3.3-flash. Si se indica que el empaquetado Basalt cuantiza los expertos enrutados a aproximadamente 1 bit con algunos en IQ2_XXS y que, en la medicion de KL frente a los pesos FP8 originales en llama.cpp, el IQ1_M obtiene un KL de chat de 0,4246 y un 0,6822 en WikiText-2, valores mucho mas altos que los de sus variantes Q5_K_M (0,0406 y 0,0144) o Q4_K_M (0,0564 y 0,0278), lo que cuantifica la perdida de fidelidad de la cuantizacion extrema.

Incluye un parche de Xylolabs (revision fijada d24e770cdad69e2e37f6e474e463832addbf0168 en el repo basalt) que incorpora codigo Strata bajo licencia MIT y datos de normalizacion bajo Unicode License V3. El parche no puede hacer decodificacion especulativa, por lo que el drafter DSpark de inclusionAI no se incluye.

## Capacidades

- Generacion de texto en un unico turno, con sesion de 65.536 tokens de contexto.
- Servicio via API compatible con OpenAI en `http://127.0.0.1:8080/v1` mediante `serve.sh`.
- Razonamiento y codigo: el autor ejemplifica casos de uso con agentes de programacion.
- Capacidad de sostener prompts largos: se reporta una respuesta correcta ante un prompt de 19.953 tokens, con primer token tras 391 s.
- Soporte de cuantizacion IQ1_M e IQ2_XXS sobre expertos enrutados.
- Tool calling / agentes: no se documenta explicitamente.
- Multilingue: no disponible.
- Modo thinking o visión: no disponible.

## Casos de uso

- Servicio local de asistencia a la programacion en un unico DGX Spark: usando Basalt se puede servir un modelo de gran tamano con 65.536 tokens de contexto en un nodo con 128 GB unificados, integrable con agentes de codigo que consuman la API en `127.0.0.1:8080/v1`.
- Evaluacion de motores de inferencia: comparar throughput de prellenado entre Basalt (62,98 tok/s en pp512) y llama.cpp (18,62 tok/s en pp512) sobre el mismo modelo y le permitira elegir motor para despliegues de texto.
- Prototipado con memoria muy ajustada: el paquete de 139,1 GB es la variante mas ligera del modelo y permite experimentar con Ling-3.3-flash en entornos donde un Q4_K_M (336,9 GB) no cabe.
- Investigacion sobre cuantizacion extrema: los datos de KL y top-1 permiten medir el impacto real de bajar de Q4_K_M a IQ1_M en tareas de chat y en WikiText-2.
- Dialogo de contexto largo con documentos: la ventana de 65.536 tokens permite pasar documentos extensos al modelo, con la precaucion de que el primer token tarda varios cientos de segundos en prompts de ~20.000 tokens.
- Demostraciones confidenciales en local: al ejecutarse integramente en disco y memoria locales con un servidor HTTP en loopback, los prompts no salen de la maquina, lo que encaja en entornos con datos sensibles.

## Benchmarks y rendimiento

Rendimiento de prellenado y generacion en un DGX Spark (mismos 512 tokens de prompt):

| Formato y motor | Contexto | pp512 (tok/s) |
|---|---:|---:|
|Basalt IQ1_M|65.536|62,98|
|GGUF IQ1_M en llama.cpp (`mmap`)|4.096|18,62|

Generacion: Basalt 4,48 tok/s mientras cuenta; llama-bench 4,25 tok/s sobre tokens sinteticos (texto distinto). Prompt de 19.953 tokens respondido correctamente con primer token tras 391 s.

Calidad frente a los pesos FP8 de inclusionAI (evaluado sobre el GGUF equivalente de cada tamano en llama.cpp):

|GGUF|Tamano (GB)|Chat KL|WikiText-2 KL|Held-out KL|32K KL|Chat top-1|
|---|---:|---:|---:|---:|---:|---:|
|Q5_K_M|406,0|0,0406|0,0144|0,0156|0,0123|94,2%|
|Q4_K_M|336,9|0,0564|0,0278|0,0248|0,0238|93,1%|
|Q3_K_M|277,7|0,0950|0,0670|0,0460|0,0608|90,8%|
|IQ3_M|255,2|0,1247|0,0903|0,0639|0,0991|89,5%|
|IQ2_M|194,4|0,2112|0,2223|0,1361|0,1899|85,7%|
|IQ2_S|171,0|0,2637|0,3267|0,1743|0,2592|84,1%|
|IQ1_M (Basalt)|139,1|0,4246|0,6822|0,3596|0,5224|78,8%|

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria: 116 GiB de memoria compartida disponibles en el momento de la carga; 150 GB de SSD local para el paquete y el proceso de descarga.
- Plataforma obligatoria para la receta publicada: Linux Arm64 con CUDA 13 en `/usr/local/cuda`, Git, curl, `sha256sum`, CMake, Ninja y Python 3.12-3.14.
- GPU recomendada: DGX Spark (128 GB de memoria compartida). No se documentan otros aceleradores.
- En consumer GPU: no disponible; el paquete no esta pensado para GPUs de consumo y el launcher fijado exige Arm64.
- Despliegue: motor Basalt via `serve.sh` (descarga con reanudacion, compila una revision fijada y sirve en `http://127.0.0.1:8080/v1`). Alternativa documentada: llama.cpp con el GGUF IQ1_M.
- Latencia y throughput: 62,98 tok/s en pp512 y 4,48 tok/s generando con Basalt; 18,62 tok/s en pp512 y 4,25 tok/s con llama.cpp; primer token tras 391 s para un prompt de 19.953 tokens.

## Comparativa con modelos similares

|Variante|Tamano (GB)|Contexto|Chat KL|WikiText-2 KL|Chat top-1|Formato/Motor|Licencia|
|---|---:|---:|---:|---:|---:|---|---|
|Ling-3.3-flash IQ1_M Basalt|139,1|65.536|0,4246|0,6822|78,8%|Basalt (parche Xylolabs)|MIT|
|Ling-3.3-flash IQ1_M GGUF|139,1|4.096 (prueba)|0,4246|0,6822|78,8%|GGUF / llama.cpp|MIT|
|Ling-3.3-flash IQ2_M GGUF|194,4|no disponible|0,2112|0,2223|85,7%|GGUF / llama.cpp|MIT|
|Ling-3.3-flash Q4_K_M GGUF|336,9|no disponible|0,0564|0,0278|93,1%|GGUF / llama.cpp|MIT|

Otras alternativas fuera de la familia Ling no estan documentadas en la informacion disponible.

## Limitaciones y advertencias

- Calidad severamente degradada en IQ1_M: KL de chat 0,4246 y acierto top-1 del 78,8% frente a los pesos FP8; no es aconsejable para tareas donde la precision importe.
- Requiere el parche de Basalt para cargar el modelo; sin el, el paquete no funciona en llama.cpp ni en motores compatibles con GGUF.
- No hay decodificacion especulativa bajo Basalt, por lo que no se puede usar el drafter DSpark de inclusionAI.
- Generacion lenta: aprox. 4,5 tok/s y primer token tras cientos de segundos en prompts de ~20.000 tokens.
- Plataforma restringida a Linux Arm64 con CUDA 13 fijado en `/usr/local/cuda` y Python 3.12-3.14; sin soporte documentado para x86, ROCm o Apple Silicon.
- Consumo de espacio y memoria elevado para una cuantizacion de 1 bit: 139,1 GB en disco y 116 GiB de memoria compartida libres.
- Idiomas, sesgos y riesgos de alucinacion no documentados.
- Licencia MIT en pesos y en Basalt; el codigo Strata incluido en el parche es MIT y los datos de normalizacion usan Unicode License V3, por lo que hay que respetar ambas.

## Enlaces

- [Hugging Face del modelo](https://huggingface.co/Xylolabs/Ling-3.3-flash-Basalt)
- [Guia de ejecucion en Model Zoo](https://modelzoo.xylolabs.com/m/ling-3.3-flash-basalt/)
- [Modelo base inclusionAI/Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash)
- [Paquete GGUF de Xylolabs](https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF)
- [Paquete Strata](https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata)
- [Revision de Basalt usada por el launcher](https://github.com/jesdga95/basalt/tree/d24e770cdad69e2e37f6e474e463832addbf0168)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
