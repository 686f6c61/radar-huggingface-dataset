# Xylolabs/TML-d24-varloop-research-GGUF

## Resumen

TML-d24-varloop-research-GGUF es la version cuantizada en formato GGUF del modelo TML-d24-varloop-research de Thinking Machines, publicada por Xylolabs para su uso con llama.cpp. El modelo es un transformer de arquitectura MoE (mixture of experts) con un total de 26.070.390.272 parametros (26,1 mil millones) y soporte multimodal de entrada imagen-texto, con un proyector de vision separado que se carga como sidecar.

La relevancia de esta publicacion reside en que permite ejecutar el modelo en GPU de consumo y estaciones de trabajo: la cuantizacion NVFP4-Lite reduce el peso a 17,63 GB, lo que habilita su carga en GPU de 24 GB con 32K de contexto, mientras que la variante NVFP4 (22,92 GB) permite 64K en GPU de 32 GB. Xylolabs documenta degradacion muy baja respecto a BF16 (KL de 0,0026 en WikiText-2 y 97,8 % de top-1 para NVFP4).

La ficha se limita a los datos publicados por el autor de la cuantizacion. No hay informacion sobre parametros activos del MoE, longitudes de contexto maximas de entrenamiento ni resultados de benchmarks de capacidad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con proyector de vision separado; decodificacion con bucle configurable ("varloop", parametro `inkling2_loop.loop.count`) |
| Parametros totales | 26.070.390.272 (26,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K en NVFP4-Lite (17,6 GB); 64K en NVFP4 (22,9 GB), segun la tabla de hardware del autor |
| Tipos de cuantizacion | NVFP4 y NVFP4-Lite (GGUF); proyector de vision en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, con sujecion a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | GGUF (llama.cpp), con archivo sidecar `mmproj-TML-d24-varloop-research-Q8_0.gguf` de 345,91 MB para vision |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE, segun las etiquetas del repositorio (`moe`, `inkling`), con 26,1 mil millones de parametros totales. La model card menciona un mecanismo de bucle denominado "varloop" con un numero de iteraciones configurable en tiempo de carga (valor por defecto 3), ajustable mediante `--override-kv inkling2_loop.loop.count=int:N`. Los archivos incluyen escalas NVFP4 por experto, lo que implica que el mecanismo de expertos se cuantiza de forma granular.

La arquitectura incorpora un proyector de vision independiente que habilita la entrada de imagenes junto con texto (pipeline `image-text-to-text`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo fases de RLHF/DPO ni sobre la arquitectura del encoder de vision. La cuantizacion fue realizada por Xylolabs sobre los pesos BF16 de `thinkingmachines/TML-d24-varloop-research`; el autor documenta la fidelidad de la conversion mediante divergencia KL y acuerdo top-1 frente a BF16.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`) con soporte de plantilla de chat via `--jinja`.
- Entrada multimodal imagen-texto: procesa imagenes mediante el proyector `mmproj` en Q8_0; para uso solo texto se omite el proyector.
- Arquitectura MoE con escalas per-expert en NVFP4 para inferencia eficiente en memoria.
- Modo de bucle configurable (por defecto 3 iteraciones) que permite ajustar el esfuerzo de computo en tiempo de carga.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling y comportamiento de agentes: no disponible de forma explicita en la informacion; la model card solo sugiere uso con agentes de programacion para el arranque rapido.
- Capacidades multilingues: no disponible.
- Modos de razonamiento extendido o etiquetas think: no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: con la variante NVFP4-Lite (17,6 GB) el modelo cabe en GPU de 24 GB como la RTX 4090, permitiendo despliegues privados sin dependencia de la nube.
- Asistencia con imagenes en escritorio: usando `llama-server` con `--mmproj` se puede construir una interfaz local de preguntas y respuestas sobre capturas, diagramas o documentos escaneados.
- Despliegue en estaciones de trabajo con 32 GB de VRAM: la variante NVFP4 (22,9 GB) con 64K de contexto resulta adecuada para tareas con ventanas largas, como analisis de repositorios o transcripciones extensas.
- Chat de codigo asistido por agente: la model card proponer lanzar el modelo desde un agente de programacion mediante llama.cpp, encajando en flujos de generacion y revision de codigo con contexto largo.
- Servicio de inferencia compatible con API de endpoints: la etiqueta `endpoints_compatible` permite integrarlo como backend detras de capas de orquestacion que consumen un servidor de chat.
- Experimentacion en investigacion: al ser un modelo marcado como `research` y con bucle configurable, sirve para estudiar el efecto del numero de iteraciones del mecanismo varloop sobre calidad y latencia.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten usar el modelo como banco de pruebas para medir el impacto de NVFP4 frente a BF16 en tareas de texto y chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 22,92 GB | 0,0026 | 97,8 % | 0,0142 | 96,9 % | 0,0025 | 97,8 % |
| Xylolabs NVFP4-Lite | 17,63 GB | 0,0034 | 97,6 % | 0,0194 | 96,4 % | 0,0030 | 97,4 % |

## Requisitos de hardware

- VRAM para inferencia: 17,63 GB para NVFP4-Lite (contexto 32K) y 22,92 GB para NVFP4 (contexto 64K), segun la tabla del autor; hay que anadir el proyector de vision (345,91 MB) y el overhead de KV cache.
- GPU recomendadas: GPU de 24 GB (por ejemplo RTX 4090) con NVFP4-Lite; GPU de 32 GB o superior con NVFP4.
- Cabe en GPU de consumo: si, en GPUs de 24 GB como la RTX 4090 con la variante Lite.
- Software de despliegue: llama.cpp release `b12611` o posterior (versiones anteriores ignoran las escalas NVFP4 por experto y producen salida incorrecta); `llama-server` con `--jinja` y `--mmproj` para vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-varloop-research-GGUF (Xylolabs) | 26,1 mil millones (MoE) | 32K/64K segun cuantizacion | Sin benchmarks de capacidad publicados; 97,8 % top-1 frente a BF16 (NVFP4) | Apache 2.0 | GGUF en Hugging Face |
| TML-d24-varloop-research (Thinking Machines, BF16) | 26,1 mil millones | no disponible | Referencia BF16 del modelo | Apache 2.0 | Pesos originales en Hugging Face |
| Modelos MoE abiertos de ~25-30 mil millones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada; la comparativa se restringe al modelo base y al modelo cuantizado.

## Limitaciones y advertencias

- Requiere llama.cpp `b12611` o superior: las compilaciones anteriores omiten las escalas NVFP4 por experto y devuelven resultados erroneos sin aviso.
- El modelo base esta marcado como "research"; no hay evidencia en la informacion disponible de evaluacion de capacidad, seguridad o sesgos en tareas abiertas.
- La cuantizacion NVFP4 introduce divergencia respecto a BF16, superior en la variante Lite (Chat KL 0,0194 frente a 0,0142) y especialmente en tareas conversacionales.
- El uso esta sujeto a la Model Acceptable Use Policy de Thinking Machines ademas de la licencia Apache 2.0; conviene revisar sus restricciones antes de un despliegue comercial.
- El contexto maximo depende del archivo: 32K en NVFP4-Lite y 64K en NVFP4; no hay informacion sobre la longitud de entrenamiento del modelo base.
- Idiomas soportados, sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada.
- Los parametros activos del MoE no estan documentados, lo que impide estimar con precision el coste por token a partir del numero de parametros totales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Guia Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/tml-d24-varloop-research-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Model Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Benchmarks de cuantizacion: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF/blob/main/BENCHMARKS.md
