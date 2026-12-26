# Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES

## Resumen

Llama-3.2-3B-Instruct-Mobilint-ARIES es una versión cuantizada y empaquetada del modelo instructivo meta-llama/Llama-3.2-3B-Instruct de Meta, publicada por Xylolabs en diciembre de 2026. A diferencia de las distribuciones habituales en formato safetensors o GGUF, los pesos se entregan en ficheros `.mxqpack`, un formato propietario diseñado para ejecutarse sobre la NPU Mobilint ARIES (MLA100) mediante el runtime `aries-rt` y el driver `aries-open-driver` del proyecto `aries-open-runtime`.

El paquete incluye dos variantes cuantizadas en precisión W8A16: una compilada para los 8 núcleos de la MLA100 (`global8`) y otra para 4 núcleos (`4core`). El objetivo no es entrenar un modelo nuevo, sino ofrecer una ruta de despliegue determinista y de bajo consumo en hardware NPU: la variante `global8` mide 4,05 GB, ocupa 3.099 MiB de DRAM de la NPU y alcanza 17,55 tok/s en decodificación con 24,79 W de consumo y 1,411 J/tok en la configuración de referencia del autor.

Su relevancia es acotada y de nicho: es útil para quien quiera correr Llama 3.2 3B Instruct sobre una MLA100 con pérdida de calidad mínima (KL 0,0009 frente a BF16 sobre 2.048 tokens de WikiText-2, top-1 del 98,24%), pero no sirve para despliegues convencionales en GPU ni en frameworks estándar, porque los ficheros no son consumibles por llama.cpp, vLLM o Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct); pesos compilados para NPU MLA100 en formato `.mxqpack` |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | W8A16 (global8 y 4core); formato propietario `.mxqpack` |
| Idiomas soportados | Ingles, coreano y multilingue (segun etiquetas del repo) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | `.mxqpack` para `aries-rt` (NO safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es meta-llama/Llama-3.2-3B-Instruct, fijado al commit `0cb88a4f764b7a12671c53f0838cd831a0843b95`. Xylolabs aplica cuantizacion W8A16 y compila los pesos con `aries-open-compiler` (v0.1.1 para el fichero Global8 y v0.1.0 para el de 4 núcleos) para el runtime `aries-open-runtime` sobre `aries-open-driver`. El resultado son dos bundles: `llama32_3b_w8a16o16_global8.mxqpack` (4,05 GB, 3.099 MiB de DRAM en NPU) y `llama32_3b_w8a16_4core.mxqpack` (4,03 GB, 3.094 MiB).

Las diferencias entre ambos son de paralelizacion: el fichero Global8 usa los 8 núcleos con prefill por lotes de 64 filas, mientras el de 4 núcleos hace prefill de un token cada vez. No se describen innovaciones de arquitectura propias ni datos de entrenamiento adicionales; la model card solo documenta la cuantizacion y los resultados de calidad frente a BF16.

## Capacidades

- Generacion de texto con el comportamiento instructivo heredado de Llama 3.2 3B Instruct.
- Conversacion por chat mediante la opcion `--chat` de `aries-rt pack-llm`.
- Multilenguaje declarado: en, ko y multilingue (la model card advierte de que versiones de `aries-rt` anteriores a la v0.1.5 tokenizan mal scripts como tailandes o hindi).
- Inferencia sobre NPU MLA100 con prefill y decodificacion gestionados por `aries-rt`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Inferencia local determinista sobre NPU MLA100: ejecutar Llama 3.2 3B Instruct con consumo medido de 24,79 W y 1,411 J/tok (variante global8) en un escritorio B850 con Ryzen 5 9600X y 64 GB DDR5, util cuando el objetivo es eficiencia energetica mas que GPUs dedicadas.
- Prompting conversacional de baja latencia: la variante global8 entrega prefill de 128 tokens en 349 ms y 17,55 tok/s en `tg128`, suficiente para asistentes de texto y clasificacion interactiva en un terminal.
- Ilustracion de pipelines de cuantizacion NPU: usar `accuracy-by-size.csv`, `BENCHMARKS.md` y MANIFEST para comparar KL y top-1 frente a BF16 al planificar otras compilaciones con `aries-open-compiler`.
- Cumplimiento de preguntas y respuestas simples: la variante 4core pasa 7/8 preguntas de QA en las pruebas del autor; apta para respuestas cortas con `--max-tokens` reducido.
- Integracion mediante agentes de codigo: la model card publica un prompt de arranque para que un agente de programacion ejecute el modelo en `aries-rt` siguiendo "Slowstart for humans", lo que facilita pruebas reproducibles en CI.
- Evaluacion de la plataforma ARIES/MLA100: los ficheros y el repositorio `aries-open-suite` sirven para validar compilador, driver y runtime antes de portar modelos mayores a la misma NPU.

## Benchmarks y rendimiento

| Metrica | global8 (W8A16) | 4core (W8A16) |
|---|---|---|
| Tamano | 4,05 GB | 4,03 GB |
| NPU DRAM | 3.099 MiB | 3.094 MiB |
| KL vs BF16 | 0,0009 (0,0009 en vivo) | 0,0009 (0,0010 en vivo) |
| Top-1 agreement | 98,24% | 98,44% |
| MMLU | 62,2% | no disponible |
| QA | no disponible | 7/8 |
| Prefill (pp128 / pp74) | 349 ms | 4.292 ms |
| Decodificacion (tg128) | 17,55 tok/s | 14,55 tok/s |
| Uso de NPU | 93,6% | 90,8% |
| Consumo | 24,79 W, 1,411 J/tok | no disponible |

Mediciones realizadas sobre 2.048 tokens de WikiText-2, MLA100 con PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS y decodificacion greedy (`tg128`).

## Requisitos de hardware

- NPU Mobilint ARIES (MLA100) obligatoria: los ficheros `.mxqpack` no son interpretables por GPUs ni por cargadores estandar de safetensors/GGUF.
- Memoria en NPU: 3.099 MiB (global8) o 3.094 MiB (4core) de DRAM del acelerador.
- Plataforma de referencia del autor: Ryzen 5 9600X 6C/12T, placa B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS y enlace PCIe 4.0 x8.
- Software: `aries-open-driver` y `aries-rt` >= v0.1.5 sobre `/dev/aries0`; el fichero de 4 nucleos requiere runtime >= v0.1.4 (versiones anteriores fallan al cargar con un error de 56 MiB de DDR por banco).
- No cabe en GPU de consumo (RTX 4090, etc.) ni hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Rendimiento de referencia: 17,55 tok/s en global8 y 14,55 tok/s en 4core; prefill de 128 tokens en 349 ms en global8 frente a 4.292 ms en 4core.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| meta-llama/Llama-3.2-3B-Instruct | 3B | safetensors (BF16/FP16) | no disponible en la info | Llama 3.2 Community | GPU/CPU genericos |
| Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES | 3B | `.mxqpack` (W8A16) | no disponible en la info | Llama 3.2 Community | NPU MLA100 |
| Otras cuantizaciones GGUF de Llama 3.2 3B | 3B | GGUF | no disponible en la info | Llama 3.2 Community | CPU/GPU via llama.cpp |

Frente al modelo base, la version ARIES reduce el peso a ~4,05 GB con KL 0,0009 y top-1 98,24%, pero pierde portabilidad y depende exclusivamente del stack de Xylolabs para MLA100.

## Limitaciones y advertencias

- Portabilidad nula fuera de la NPU MLA100: no hay conversores publicados a safetensors ni GGUF en la informacion disponible.
- Requiere versiones concretas de `aries-rt` (>= v0.1.5; >= v0.1.4 para el fichero 4core): versiones anteriores introducen errores de tokenizacion y de carga.
- La variante 4core es notablemente mas lenta en prefill (4.292 ms frente a 349 ms para 128 tokens) por no usar prefill por lotes.
- Los datos de calidad se limitan a 2.048 tokens de WikiText-2 y MMLU 62,2% en global8; no hay mediciones publicadas de razonamiento, codigo ni tareas de contexto largo.
- Riesgo de alucinacion propio de un modelo de 3B: no se documentan mitigaciones adicionales.
- Proyecto comunitario independiente, no afiliado ni respaldado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de Mobilint.
- Licencia Llama 3.2 Community License Agreement con su Acceptable Use Policy: es necesario respetar sus condiciones de uso y atribucion ("Built with Llama"); la cuantizacion y empaquetado son obra de Jiyong Youn (hletrd) en Xylolabs Inc. (NOTICE).

## Enlaces

- https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES
- https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/tree/0cb88a4f764b7a12671c53f0838cd831a0843b95
- https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-mobilint-aries/
- https://github.com/XylolabsInc/aries-open-suite
- https://github.com/XylolabsInc/aries-open-runtime
- https://github.com/XylolabsInc/npu-benchmarks
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES/blob/main/BENCHMARKS.md
- https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES/blob/main/accuracy-by-size.csv
- https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES/blob/main/MANIFEST
- https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES/blob/main/LICENSE.txt
- https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES/blob/main/USE_POLICY.md
- https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Mobilint-ARIES/blob/main/NOTICE
