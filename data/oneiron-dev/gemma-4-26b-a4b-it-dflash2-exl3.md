# oneiron-dev/gemma-4-26B-A4B-it-DFlash2-EXL3

## Resumen

`oneiron-dev/gemma-4-26B-A4B-it-DFlash2-EXL3` es un modelo borrador (*drafter*) para decodificacion especulativa en ExLlamaV3, creado por oneiron-dev sobre `google/gemma-4-26B-A4B-it`. No es un modelo generativo autonomo: se carga junto al modelo objetivo cuantizado en EXL3 y propone hasta 15 tokens por paso que el objetivo verifica en una sola pasada, acelerando la decodificacion en entornos de un solo usuario.

El repo ocupa 0.2 GB y los metadatos del Hub declaran 80.849.152 parametros en los pesos. Esta distribuido en safetensors con cuantizacion EXL3 de 3 bits por peso (3.0 bpw) y se apoya en DFlash2, el formato de borrador nativo de ExLlamaV3 1.7.6. Segun el autor, frente al objetivo EXL3 sin borrador mejora la tasa de decodificacion en un factor de 1.381 sobre 80 prompts de IFEval en una RTX 5090 (120,07 frente a 86,94 tok/s), y un 1.140x frente al borrador BF16 del que se convirtio.

Su interes practico es acotado pero claro: reduce el coste de memoria del borrador respecto a BF16 y aporta una ganancia medible de throughput en inferencia local mono-usuario con tarjetas consumer de gama alta, sin cambiar el modelo objetivo ni su licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (*drafter*) DFlash2 para decodificacion especulativa; no disponible el detalle de capas del borrador |
| Parametros totales | 80.849.152 (metadatos del Hub para los pesos del borrador) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en el borrador; depende del objetivo `gemma-4-26B-A4B-it` (no disponible) |
| Tipos de cuantizacion | EXL3, 3.0 bits por peso (3.0 bpw) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |

## Arquitectura y entrenamiento

El artefacto es un borrador DFlash2 convertible a EXL3 y pensado para el modo especulativo nativo de ExLlamaV3. El flujo de inferencia es el habitual de *speculative decoding*: el borrador propone una secuencia de hasta 15 tokens (`-ndt 15`) y el modelo objetivo (`turboderp/gemma-4-26B-A4B-it-exl3`, rama `4.10bpw`) la valida en una pasada, conservando los tokens aceptados. El autor indica que este borrador se convirtio desde una version BF16 y que la cuantizacion a 3.0 bpw reduce el pico de memoria GPU manteniendo la tasa de aceptacion: la longitud media aceptada (tau) es de 2,090 tokens por paso de verificacion frente a 2,112 del borrador BF16.

No se documentan en la informacion disponible los datos de entrenamiento del borrador (numero de tokens, composicion del dataset, si hubo RLHF o DPO). Tampoco se detalla la arquitectura interna del drafter, salvo que hereda del objetivo `google/gemma-4-26B-A4B-it` y que emplea el mecanismo DFlash2 de dos etapas. Tampoco se indica metodo de alineacion adicional para esta conversion EXL3.

## Capacidades

- Decodificacion especulativa: propone hasta 15 tokens por paso que el objetivo verifica en paralelo.
- Aceleracion mono-usuario: disenado para una sola peticion a la vez en ExLlamaV3; el autor desaconseja su uso en servicio con batching.
- Memoria reducida: al ocupar el borrador 3.0 bpw se reduce el pico de GPU frente al borrador BF16 (pico registrado de 14.790,6 MiB para objetivo, borrador y caches).
- Integracion con ExLlamaV3 1.7.6 o superior con soporte nativo de DFlash.
- Generacion de texto en ingles; el borrador hereda el idioma del objetivo (ingles).
- Sin capacidades documentadas de tool calling, agentes, vision, audio ni modo de razonamiento adicional.

## Casos de uso

- Inferencia local interactiva: en una estacion con RTX 5090, cargando el objetivo EXL3 y este borrador se obtiene un 1.38x de velocidad frente a la decodificacion normal, util para chat de un solo usuario (el modo para el que el autor lo diseno).
- Prototipado de aplicaciones de texto en 3 bits: sirve para equipos que ya usan `turboderp/gemma-4-26B-A4B-it-exl3` en `4.10bpw` y quieren bajar latencia sin adquirir otra tarjeta. Se integra con el script `examples/chat.py` del checkout de ExLlamaV3 v1.7.6 con `-dm ./gemma-4-26B-A4B-it-DFlash2-EXL3 -ndt 15`.
- Evaluacion comparativa de borradores: permite medir tasa de aceptacion y memoria pico frente al borrador BF16 en un benchmark propio usando 80 prompts de IFEval o el conjunto que se elija.
- Ajuste de *throughput* en estaciones de trabajo: con un pico declarado de 14.790,6 MiB, queda margen en tarjetas de 32 GB para contexto adicional; util para generar respuestas largas (hasta 128 tokens nuevos en las pruebas del autor).
- Integracion en pipelines offline de generacion de texto corto: sin batching, el borrador reduce el tiempo de pared por consulta, lo que ayuda en tareas por lotes secuenciales (resumenes, extraccion de texto) donde la latencia por peticion es critica.
- Evaluacion de cuantizacion y fidelidad: permite comparar la salida del pipeline especulativo frente a decodificacion plana (91/160 filas identicas con 3.0 bpw frente a 93/160 con BF16) para decidir si la ganancia de velocidad компенса la deriva en tokens.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados).

| Tarea / metrica | Dataset / entorno | Valor |
|---|---|---|
| Tasa de decodificacion greedy | IFEval-80 prompts, RTX 5090, EXL3 3.0 bpw, un usuario | 120,07 tok/s |
| Speedup frente a EXL3 plano (Gemma 4 26B A4B) | IFEval-80 prompts, RTX 5090 | 1,381x |
| Speedup frente a borrador BF16 | IFEval-80 prompts, RTX 5090 | 1,140x |

Datos de calidad del borrador recogidos en la model card:

| Metrica | 3.0 bpw EXL3 | BF16 |
|---|---|---|
| Filas greedy con tokens identicos a EXL3 plano | 91/160 | 93/160 |
| Filas greedy identicas frente al brazo BF16 | 136/160 | - |
| Longitud aceptada (tau) por paso de verificacion | 2,090 | 2,112 |
| Pico de memoria GPU (objetivo + borrador + caches) | 14.790,6 MiB | mayor que EXL3 (no detallado) |

No hay mas benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- Pico de memoria declarado: 14.790,6 MiB de GPU asignada para objetivo (turboderp `4.10bpw`) + este borrador + caches; hay que sumar aparte el contexto propio de la peticion.
- GPU probada en las mediciones: una NVIDIA GeForce RTX 5090, un unico usuario.
- En tarjetas consumer de 24 GB no hay datos publicados; el pico documentado supera esos 14,79 GB, de modo que no esta garantizado el encaje con contexto largo.
- Compatibilidad: ExLlamaV3 1.7.6 o posterior, con soporte nativo de DFlash; el checkout de `exllamav3` v1.7.6 para `examples/chat.py` y `requirements_examples.txt`.
- Despliegue: uso principal con la API Python de ExLlamaV3 y el script de chat; no es apto para batching. Se necesita ademas descargar por separado el objetivo EXL3 (`turboderp/gemma-4-26B-A4B-it-exl3`, rama `4.10bpw`).
- Latencia/throughput: 120,07 tok/s en RTX 5090 en decodificacion greedy sobre IFEval-80; el autor toma como referencia 86,94 tok/s sin borrador. El pico de memoria no se desglosa por componente.
- Opciones de despliegue alternativas (llama.cpp, Ollama, TGI, vLLM) no son compatibles con EXL3 segun la informacion disponible; la unica via documentada es ExLlamaV3.

## Comparativa con modelos similares

| Modelo | Tipo | Bits | Tamano repo | Licencia | Uso |
|---|---|---|---|---|---|
| `oneiron-dev/gemma-4-26B-A4B-it-DFlash2-EXL3` | Borrador DFlash2 EXL3 | 3.0 bpw | 0.2 GB | Apache-2.0 | Acompanar a `gemma-4-26B-A4B-it` en EXL3 |
| Borrador BF16 de partida (no publicado con nombre en esta ficha) | Borrador DFlash2 BF16 | BF16 | no disponible | no disponible | Referencia de calidad del autor |
| `turboderp/gemma-4-26B-A4B-it-exl3` (rama `4.10bpw`) | Objetivo cuantizado | 4.10 bpw | no disponible | no disponible | Modelo principal que se acelera con este borrador |
| `google/gemma-4-26B-A4B-it` | Objetivo original | BF16 (no disponible en la ficha) | no disponible | Apache-2.0 (heredada) | Modelo base de referencia |

No hay datos publicados en la informacion disponible que permitan comparar este borrador con otros borradores de la misma familia (por ejemplo, variantes DFlash2 de otros tamanos o cuantizaciones).

## Limitaciones y advertencias

- Solo funciona con un usuario a la vez; el autor indica que en batching la decodificacion plana puede ser mas rapida.
- El borrador produce salidas distintas de la decodificacion plana: 69 de 160 filas greedy difieren del EXL3 plano (la version BF16 difiere en 67/160). La aceptacion se hizo bajo una regla relativa, no de exactitud. Afecta a aplicaciones que exijan reproducibilidad determinista exacta.
- Depende de ExLlamaV3 1.7.6 o superior con DFlash nativo y de la rama `4.10bpw` concreta; otras cuantizaciones del objetivo no estan probadas.
- Pico de memoria alto para tarjetas de 24 GB; ademas pasa de 14,79 GB, sin resultado publicado en RTX 4090/24 GB.
- Solo documenta el idioma ingles; no hay evaluacion de otros idiomas.
- Sin benchmarks de calidad propios (MMLU, HumanEval, GSM8K). El model-index solo contiene tasa y speedup.
- Es un modelo de borrador, no un asistente completo: no sirve por si solo y no hereda automaticamente capacidades de tool calling, agentes o vision del objetivo.
- Licencia Apache-2.0 en el repo del borrador; las condiciones del objetivo y de su cuantizacion deben verificarse en sus repositorios respectivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-DFlash2-EXL3
- Metadatos de la release: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-DFlash2-EXL3/resolve/main/oneiron-release.json
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Objetivo EXL3 emparejado: https://huggingface.co/turboderp/gemma-4-26B-A4B-it-exl3/tree/4.10bpw
- Repositorio ExLlamaV3 (referencia en la model card): checkout de `exllamav3` v1.7.6 (ruta `examples/chat.py`)
