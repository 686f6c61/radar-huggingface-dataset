# RedHatAI/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B.dspark

## Resumen

RedHatAI/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B.dspark es un modelo borrador (drafter) para decodificacion especulativa del checkpoint NVIDIA-Nemotron-3.5-Super-VL-120B-A12B de NVIDIA. No es un modelo generativo autonomo: su funcion es proponer hasta 8 tokens por paso de decodificacion que luego valida el modelo objetivo, reduciendo la latencia de inferencia sin alterar la distribucion de salida del verificador. Lo publica RedHatAI dentro del proyecto Speculators (vLLM) y se distribuye bajo licencia OpenMDW-1.1.

Tecnicamente implementa el algoritmo DSpark, una extension de DFlash que anade una cabeza de Markov (rango 256) para modelar dependencias entre tokens dentro del bloque propuesto y una cabeza de confianza que predice la aceptacion por posicion. El borrador es un backbone de 5 capas estilo Qwen3 que consume estados ocultos auxiliares de las capas 17, 37, 59, 79 y 87 del modelo objetivo. Su relevancia actual radica en que permite acelerar un modelo multimodal de 120B parametros (12B activos, presumiblemente MoE) en contextos de hasta 1.048.576 tokens, un regimen donde la decodificacion especulativa clasica pierde eficacia.

El repo ocupa 4,8 GB y declara 1.210.111.489 parametros en los metadatos del Hub, un dato que no cuadra con un borrador de 5 capas y que probablemente refleje el total del modelo base o un conteo agregado; conviene tratarlo con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSparkDraftModel (backbone de 5 capas estilo Qwen3 + cabeza de Markov + cabeza de confianza) |
| Parametros totales | 1.210.111.489 segun metadatos del Hub (discrepante con un borrador de 5 capas; no disponible un desglose fiable) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configurada) |
| Tipos de cuantizacion | no disponible (el repo se distribuye en safetensors; el modelo base tiene variantes BF16 y NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (libreria `speculators`, con `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa, no un transformer generativo completo. El backbone tiene 5 capas con arquitectura estilo Qwen3 y recibe como entrada texto e imagen (heredado del modelo objetivo multimodal). En cada paso de decodificacion consume los estados ocultos de las capas 17, 37, 59, 79 y 87 del verificador Nemotron-3.5-Super-VL-120B-A12B y propone hasta 8 tokens. Dos componentes adicionales lo distinguen de DFlash: una cabeza de Markov vanilla de rango 256 que modela las dependencias intra-bloque entre tokens propuestos, y una cabeza de confianza que estima la probabilidad de aceptacion de cada posicion, habilitando verificacion adaptativa.

El entrenamiento se realizo con la libreria Speculators en version `0.9.0a69`, del proyecto vllm-project/speculators. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO; esos datos no estan disponibles. La fecha de publicacion indicada es el 15 de octubre de 2026 (version 1.0), y el modelo base declarado es `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16`, con relacion `drafter` respecto a el.

## Capacidades

- Decodificacion especulativa sobre el verificador Nemotron-3.5-Super-VL-120B-A12B: propone hasta 8 tokens por paso, con tasas de aceptacion por posicion publicadas.
- Cabeza de confianza para verificacion adaptativa: permite decidir dinamicamente cuantos tokens propuestos verificar.
- Modelado de dependencias intra-bloque mediante cabeza de Markov de rango 256.
- Entrada multimodal texto/imagen (heredada del modelo objetivo; el drafter consume estados ocultos del mismo).
- Soporte de contexto largo: evaluado hasta 1.034.643 tokens efectivos en MRCR 8-Needle.
- Integracion con vLLM (evaluado con vLLM 0.31.0) mediante la libreria Speculators.
- No es un modelo de chat ni de generacion autonoma: no tiene capacidades propias de razonamiento, codigo o tool calling; esas capacidades residen en el verificador.

## Casos de uso

- Servicio de inferencia de baja latencia con Nemotron-3.5-Super-VL-120B-A12B: desplegar el drafter junto al verificador en vLLM para reducir el tiempo entre tokens en streaming. En HumanEval a temperatura 0 la longitud media de aceptacion es 5,73 tokens, lo que se traduce en menos pasos de verificacion por token generado.
- Razonamiento matematico interactivo: en `math_reasoning` la aceptacion media alcanza 6,68 tokens a temperatura 0, el mejor resultado de la evaluacion, por lo que es el escenario donde el drafter aporta mas aceleracion.
- Generacion de codigo en produccion: con aceptacion de 91,1% en la primera posicion sobre HumanEval, el drafter es adecuado para pipelines que sirven completado de codigo donde la latencia percibida es critica.
- RAG sobre documentos extensos: evaluado en el dataset `rag` de Spec-Bench (aceptacion media 4,72 a temperatura 0) y en MRCR 8-Needle hasta 1M de tokens (aceptacion media 5,719 global), util para asistentes que consultan corpus muy largos.
- Agentes con tool calling: el dataset `tool_call` muestra 4,71 tokens de aceptacion media a temperatura 0, suficiente para acelerar bucles de agente con multiples llamadas a herramientas donde cada turno es corto.
- Traduccion y resumen de documentos: aceptacion media de 4,58 y 4,38 respectivamente a temperatura 0, adecuado para servicios de procesamiento por lotes con requisitos de throughput.
- Despliegue combinado con verificador cuantizado: la model card documenta la combinacion con un verificador cuantizado (NVFP4) para mayor aceleracion, util en entornos con VRAM limitada.

## Benchmarks y rendimiento

Tasas de aceptacion por posicion en Spec-Bench con verificador BF16, vLLM 0.31.0, temperatura 0:

| Dataset | Longitud de aceptacion | Pos 0 | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Pos 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HumanEval | 5,73 | 91,1% | 80,9% | 70,4% | 61,0% | 52,4% | 45,2% | 39,0% | 33,5% |
| math_reasoning | 6,68 | 94,9% | 88,6% | 81,0% | 74,2% | 67,5% | 60,3% | 54,3% | 47,4% |
| qa | 3,63 | 79,4% | 59,1% | 42,5% | 30,4% | 20,8% | 14,2% | 9,9% | 6,7% |
| question | 3,96 | 80,7% | 61,7% | 45,7% | 34,3% | 26,3% | 19,9% | 15,2% | 12,0% |
| rag | 4,72 | 86,3% | 72,6% | 59,4% | 47,1% | 37,0% | 29,5% | 22,9% | 17,6% |
| summarization | 4,38 | 84,4% | 68,7% | 54,6% | 42,6% | 32,2% | 24,3% | 18,4% | 13,2% |
| tool_call | 4,71 | 85,1% | 69,8% | 56,3% | 45,3% | 36,8% | 30,3% | 25,7% | 21,8% |
| translation | 4,58 | 84,9% | 70,9% | 57,1% | 45,5% | 35,5% | 27,7% | 21,0% | 15,7% |
| writing | 3,92 | 80,0% | 61,0% | 44,8% | 33,8% | 25,9% | 19,6% | 15,1% | 11,9% |

Aceptacion en contexto largo (MRCR 8-Needle, 8 tokens especulativos):

| Longitud de prompt | Peticiones unicas | Longitud media de aceptacion |
|---|---:|---:|
| 4K-8K | 97 | 6,276 |
| 8K-16K | 93 | 5,754 |
| 16K-32K | 99 | 5,922 |
| 32K-65K | 94 | 5,817 |
| 65K-131K | 108 | 5,794 |
| 131K-262K | 96 | 6,018 |
| 262K-524K | 102 | 6,303 |
| 524K-1M | 81 | 4,082 |
| 1M+ | 9 | 3,561 |
| Overall | 779 | 5,719 |

Longitud maxima de prompt exitosa dentro de la ventana retenida: 1.034.643 tokens. La model card incluye graficas comparativas frente a MTP (3 tokens de borrador) en 4x H100 con verificador BF16, temperatura 0 y max_tokens 1024, pero los valores numericos de esas graficas no estan disponibles en texto.

## Requisitos de hardware

- VRAM del drafter: el repo ocupa 4,8 GB en safetensors; la VRAM real de inferencia no esta especificada y depende de la implementacion en vLLM.
- VRAM del sistema completo: viene determinada por el verificador Nemotron-3.5-Super-VL-120B-A12B (120B parametros totales, 12B activos). La evaluacion publicada usa 4x H100 con verificador BF16; no se indica la VRAM exacta consumida.
- GPU recomendadas: H100 (configuracion de referencia documentada). No hay datos publicados para A100, RTX 4090 u otras.
- GPU de consumo: no disponible; el verificador de 120B hace inviable el despliegue en GPU de consumo.
- Opciones de despliegue: vLLM (evaluado con 0.31.0) a traves de la libreria Speculators; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card presenta graficas de interactividad (1000 / latencia media inter-token) frente a throughput agregado por nivel de concurrencia, comparando DSpark (8 tokens) con MTP (3 tokens), sin cifras numericas extraidas en texto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B.dspark | Drafter especulativo (DSpark) | 1.210.111.489 segun metadatos (desglose no disponible) | 1.048.576 | openmdw-1.1 | Hugging Face, 287 descargas, 4 likes |
| MTP del modelo objetivo (referencia en la model card) | Drafter especulativo multi-token (3 tokens) | no disponible | no disponible | no disponible | integrado en el verificador |
| DFlash | Drafter especulativo (predecesor de DSpark) | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa frente a MTP solo aparece en forma de graficas sin valores numericos en la informacion disponible. No se conocen otros drafters publicados para este verificador concreto.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el verificador Nemotron-3.5-Super-VL-120B-A12B no genera texto util. No debe evaluarse como modelo de chat.
- La aceleracion depende de la tasa de aceptacion: en tareas abiertas como `qa` (3,63 tokens de aceptacion media) o `writing` (3,92) el beneficio es mucho menor que en `math_reasoning` (6,68).
- En contextos por encima de 524K tokens la aceptacion cae (4,082 en 524K-1M y 3,561 en 1M+), con muy pocas peticiones evaluadas en el tramo de 1M+ (9), por lo que esas cifras tienen alta incertidumbre.
- El conteo de parametros declarado en el Hub (1.210.111.489) es inconsistente con un borrador de 5 capas; no hay desglose publicado que permita estimar el coste real de memoria.
- Requiere `custom_code` y la libreria Speculators, lo que limita la portabilidad a otros runtimes distintos de vLLM.
- La licencia OpenMDW-1.1 impone condiciones que deben revisarse antes de uso comercial; no se detallan en la informacion disponible.
- No hay datos publicados sobre sesgos, idiomas soportados ni tasas de alucinacion del drafter (aunque, al validarse contra el verificador, no deberia alterar la distribucion de salida de este).
- Las fechas de creacion (2026-10-12) y actualizacion (2026-12-18) y la fecha de publicacion declarada (2026-10-15) son posteriores a la fecha actual conocida; conviene verificar la procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B.dspark
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Modelo base NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Libreria Speculators: https://github.com/vllm-project/speculators
- Graficas de evaluacion (HumanEval, math_reasoning, RAG): enlaces CDN incluidos en la model card del repositorio de Hugging Face
