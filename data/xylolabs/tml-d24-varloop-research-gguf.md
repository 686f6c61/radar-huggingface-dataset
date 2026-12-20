# Xylolabs/TML-d24-varloop-research-GGUF

## Resumen

TML-d24-varloop-research-GGUF es la version cuantizada en formato GGUF del modelo TML-d24-varloop-research de Thinking Machines, publicada por Xylolabs. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text), disenado para su uso con llama.cpp y orientado a despliegues en GPU de consumo.

El modelo base cuenta con aproximadamente 26.070 millones de parametros totales y emplea un mecanismo denominado "inkling" con un bucle configurable (varloop) cuyo numero de iteraciones por defecto es tres. La version GGUF incluye un proyector de vision independiente (mmproj) que habilita la entrada multimodal, y se distribuye bajo licencia Apache 2.0 con la politica de uso aceptable de Thinking Machines.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de ~26B parametros en GPUs de 24-32 GB mediante cuantizacion NVFP4, con perdidas de precision muy bajas respecto a BF16 (KL de 0.0026-0.0034 en WikiText-2), lo que lo hace adecuado para entornos de investigacion y prototipado sin infraestructura de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con mecanismo "inkling" de bucle configurable (varloop) |
| Parametros totales | 26.070.390.272 (~26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 64K (segun tabla de hardware del autor; 32K en configuracion de 24 GB) |
| Tipos de cuantizacion | NVFP4 (22,92 GB) y NVFP4-Lite (17,63 GB); proyector de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | GGUF (llama.cpp), con sidecar mmproj en GGUF para vision |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con un mecanismo propietario denominado "inkling", que introduce un bucle de iteraciones configurable por capa o por bloque (varloop). El numero de iteraciones del bucle es un hiperparametro ajustable en tiempo de carga mediante `--override-kv inkling2_loop.loop.count=int:N`, con valor por defecto de tres. Esta estructura de bucle repetido sobre expertos es la innovacion tecnica principal del modelo y explica la nomenclatura "varloop".

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La version distribuida por Xylolabs es una conversion y cuantizacion de los pesos originales a GGUF, con cuantizacion NVFP4 que preserva escalas por experto. Segun el autor, las versiones de llama.cpp anteriores a `b12611` omiten dichas escalas por experto y producen salidas incorrectas, por lo que se requiere esa version o posterior.

## Capacidades

- Generacion de texto conversacional y razonamiento general.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision mmproj en Q8_0.
- Ejecucion en llama.cpp con soporte de plantilla de chat via `--jinja`.
- Bucle de inferencia configurable (varloop) con numero de iteraciones ajustable en carga (por defecto 3).
- Uso solo de texto posible omitiendo el proyector mmproj.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de cuantizacion NVFP4 con escalas por experto.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de arquitecturas MoE con bucles recurrentes: el modelo permite experimentar con el parametro `inkling2_loop.loop.count` para estudiar el efecto del numero de iteraciones en calidad y latencia, algo util en entornos academicos y de prototipado.
- Analisis de imagenes en estacion de trabajo local: con 24 GB de VRAM se puede cargar la variante NVFP4-Lite junto con el proyector mmproj y procesar imagenes y texto en un contexto de 32K, sin necesidad de GPU de datacenter.
- Asistentes conversacionales multimodales en produccion ligera: el modelo acepta entradas de imagen y texto y puede desplegarse con llama-server, integrándose en aplicaciones de chat que requieran describir o razonar sobre imagenes.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 frente a BF16 permiten usar el modelo como banco de pruebas para medir el impacto de NVFP4 frente a otras cuantizaciones en tareas de generacion y chat.
- Prototipado de pipelines de vision-lenguaje: el proyector independiente (mmproj Q8_0, 345,91 MB) facilita sustituir o aislar el componente de vision en experimentos de investigacion.
- Despliegue con contexto extendido en GPU de 32 GB: la variante NVFP4 (22,9 GB) permite trabajar con ventanas de hasta 64K, adecuada para tareas de resumen de documentos largos combinados con imagenes.
- Inferencia solo texto en entornos con VRAM limitada: omitiendo el proyector se reduce el consumo y se puede ejecutar en configuraciones mas ajustadas para tareas de generacion de texto.

## Benchmarks y rendimiento

Datos de precision frente a BF16 publicados por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 22,92 GB | 0,0026 | 97,8% | 0,0142 | 96,9% | 0,0025 | 97,8% |
| Xylolabs NVFP4-Lite | 17,63 GB | 0,0034 | 97,6% | 0,0194 | 96,4% | 0,0030 | 97,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor remite a un archivo BENCHMARKS.md del repositorio para comparativas con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada: 17,63 GB para NVFP4-Lite (contexto 32K) y 22,92 GB para NVFP4 (contexto 64K), segun la tabla de hardware del autor.
- GPU recomendadas: GPUs con 24 GB o mas de VRAM para NVFP4-Lite (p. ej. RTX 4090, RTX 3090) y 32 GB o mas para NVFP4 (p. ej. RTX 5090 o GPUs de datacenter como A100/H100 si se busca mayor contexto o concurrencia).
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con NVFP4-Lite y en GPUs de 32 GB con NVFP4.
- Opciones de despliegue: llama.cpp (llama-server) version `b12611` o posterior, con `--mmproj` para vision y `--jinja` para plantilla de chat; descarga via `hf download`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota critica: versiones de llama.cpp anteriores a `b12611` omiten las escalas NVFP4 por experto y producen salidas incorrectas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros activos, ni benchmarks estandar, ni resultados de terceros). La unica comparativa disponible es interna, entre las dos cuantizaciones del propio modelo:

| Modelo | Parametros | Contexto | Licencia | Formato | Precision vs BF16 (WikiText-2 KL) |
|---|---|---|---|---:|---:|
| TML-d24-varloop-research NVFP4 | ~26,07 B | 64K | Apache 2.0 | GGUF | 0,0026 |
| TML-d24-varloop-research NVFP4-Lite | ~26,07 B | 32K | Apache 2.0 | GGUF | 0,0034 |

Comparativa con alternativas de la misma categoria: no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de ~26B, cabe esperar alucinaciones en tareas abiertas, pero no hay datos especificos.
- Limitaciones de contexto: el contexto maximo documentado es 64K con NVFP4 y 32K con NVFP4-Lite; superar esos limites no esta soportado segun la tabla del autor.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0, pero el uso esta sujeto a la Model Acceptable Use Policy de Thinking Machines, que puede imponer condiciones adicionales al uso comercial.
- Caveat critico de produccion: es obligatorio usar llama.cpp `b12611` o posterior; versiones anteriores ignoran las escalas NVFP4 por experto y generan salidas incorrectas.
- El numero de iteraciones del bucle (varloop) afecta a calidad y coste computacional; el valor por defecto es 3 y debe ajustarse con `--override-kv inkling2_loop.loop.count=int:N` si se requiere otro comportamiento.
- Parametros activos del MoE no disponibles, lo que impide estimar con precision el coste computacional por token.
- No hay informacion sobre tool calling, modo de razonamiento explicito ni capacidades de agentes; no deben asumirse en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/tml-d24-varloop-research-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF/blob/main/BENCHMARKS.md
