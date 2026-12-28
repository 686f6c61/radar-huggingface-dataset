# Xylolabs/gemma-4-12B-GGUF

## Resumen
Xylolabs/gemma-4-12B-GGUF es una coleccion de cuantizaciones GGUF del modelo base google/gemma-4-12B, preparadas por Xylolabs para su uso con llama.cpp. Resuelve el problema de ejecutar un modelo de 11.907.350.576 parametros en hardware con VRAM limitada, ofreciendo desde `IQ1_S` (3,117 GB) hasta `Q8_0` (12,670 GB), calibradas con ficheros imatrix.

El paquete incluye proyectores multimodales en `Q8_0` y BF16, lo que permite entrada multimodal mediante `llama-mtmd-cli`. La licencia es Apache 2.0, los idiomas declarados son ingles y coreano (`en`, `ko`) y el formato de pesos es GGUF, compatible con llama.cpp `b8730` o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-12B; cuantizacion GGUF) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona una prueba con 32K de contexto para `Q8_0`) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores multimodales en Q8_0 y BF16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La ficha corresponde a una cuantizacion, no a un entrenamiento desde cero: los pesos derivan de `google/gemma-4-12B`. Los detalle de arquitectura del modelo base (tipo de transformer, composicion de datos, numero de tokens, fases de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica del paquete es la calibracion imatrix con el fichero `gemma-4-12B.imatrix` (15,00 MB), que reduce la divergencia KL frente a la referencia BF16 especialmente en cuantizaciones bajas. Se incluyen proyectores multimodales en `Q8_0` y BF16 para el subconjunto de uso con `llama-mtmd-cli`.

## Capacidades
- Generacion de texto en ingles y coreano.
- Entrada multimodal mediante `llama-mtmd-cli` y los proyectores incluidos.
- Inferencia local con llama.cpp (`llama-completion`, `llama-mtmd-cli`) a partir de `-hf`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion en rango amplio de VRAM: desde 3,117 GB (`IQ1_S`) hasta 12,670 GB (`Q8_0`).
- No hay datos sobre tool calling, agentes o modo de razonamiento en la informacion proporcionada.

## Casos de uso
- Despliegue local en GPU de 16 GB: ejecutar `Q8_0` con 32K de contexto segun la model card.
- Servicio de generacion de texto en castellano/ingles/coreano sobre llama.cpp `b8730` o superior con `llama-completion -hf`.
- Pruebas de precision de cuantizacion: comparar divergencia KL y top-1 frente a BF16 con los ficheros `accuracy-by-size.csv` y `BENCHMARKS.md`.
- Pipeline multimodal: analisis de imagenes junto a texto mediante `llama-mtmd-cli` y los proyectores Q8_0/BF16.
- Evaluacion de modelos en entornos con 8-12 GB de VRAM usando `Q4_K_M` (7,381 GB) o `Q5_K_M` (8,547 GB).
- Integracion en entornos con restricciones de memoria extrema con `IQ2_M`/`Q3_K_M`, aceptando perdida de precision (top-1 de 75,75% y 86,87% en WikiText-2 respectivamente).

## Benchmarks y rendimiento
Datos de precision frente a la referencia BF16 publicados en la model card (WikiText-2, 40 chunks de calibracion y 20 de validacion, `-ngl 99 -c 512`):

| Quant | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 12,670 GB | 0,0026 | 98,20% | 0,0042 | 98,08% |
| Q6_K | 9,786 GB | 0,0061 | 97,07% | 0,0085 | 96,57% |
| Q5_K_M | 8,547 GB | 0,0125 | 95,82% | 0,0172 | 95,41% |
| Q4_K_M | 7,381 GB | 0,0367 | 93,36% | 0,0487 | 92,45% |
| Q4_K_S | 7,024 GB | 0,0430 | 92,79% | 0,0578 | 91,49% |
| IQ4_NL | 6,976 GB | 0,0483 | 92,22% | 0,0713 | 89,67% |
| IQ4_XS | 6,635 GB | 0,0513 | 92,08% | 0,0690 | 89,00% |
| Q3_K_M | 6,087 GB | 0,1272 | 86,87% | 0,1742 | 83,84% |
| IQ3_M | 5,734 GB | 0,1206 | 87,32% | 0,1662 | 84,94% |
| IQ3_S | 5,528 GB | 0,1418 | 86,37% | 0,1872 | 82,77% |
| IQ3_XXS | 4,983 GB | 0,2254 | 82,61% | 0,3172 | 77,02% |
| Q2_K | 4,830 GB | 0,4365 | 76,70% | 0,6072 | 69,80% |
| IQ2_M | 4,505 GB | 0,4348 | 75,75% | 0,6564 | 69,06% |
| IQ2_S | 4,213 GB | 0,6354 | 68,14% | 0,8484 | 61,45% |
| IQ2_XS | 4,022 GB | 0,8236 | 64,21% | 1,1039 | 57,16% |
| IQ2_XXS | 3,702 GB | 1,4068 | 52,72% | 2,7878 | 32,73% |
| IQ1_M | 3,337 GB | 2,5240 | 38,64% | 3,2616 | 27,90% |
| IQ1_S | 3,117 GB | 3,8299 | 26,18% | 4,9726 | 13,96% |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: entre 3,117 GB (`IQ1_S`) y 12,670 GB (`Q8_0`) solo para pesos; sumar memoria para KV cache y contexto.
- Segun la model card, `Q8_0` cabe en una GPU de 16 GB con 32K de contexto.
- `Q4_K_M` (7,381 GB) y `Q5_K_M` (8,547 GB) encajan en GPUs consumer de 8-12 GB con contexto moderado.
- `Q6_K` (9,786 GB) requiere al menos 12 GB de VRAM para pesos.
- Opciones de despliegue: llama.cpp (`b8730` o superior), con `llama-completion` y `llama-mtmd-cli`; no se indican otras herramientas en la informacion proporcionada.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos con otros paquetes GGUF de modelos de tamano equivalente en la informacion proporcionada (la model card referencia `BENCHMARKS.md` con "rival comparisons", pero no incluye los numeros).

## Limitaciones y advertencias
- La model card advierte de que el 2026-12-21 se reemplazaron 10 ficheros danados (desde `IQ4_NL` hasta `IQ1`); hay que volver a descargar si la copia es anterior.
- Las cuantizaciones por debajo de `Q4_K_S` muestran perdida sustancial de precision (top-1 de 86,87% en `Q3_K_M`, 76,70% en `Q2_K`, 26,18% en `IQ1_S`).
- Idiomas limitados a `en` y `ko`; no hay declaracion de soporte en castellano.
- Se desconoce la longitud de contexto soportada del modelo base fuera de la mencion a 32K para `Q8_0`.
- Licencia Apache 2.0 en el paquete de cuantizacion; verificar los terminos del modelo base google/gemma-4-12B antes de uso en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ficheros de precision: [BENCHMARKS.md](https://huggingface.co/Xylolabs/gemma-4-12B-GGUF/blob/main/BENCHMARKS.md), [accuracy-by-size.csv](https://huggingface.co/Xylolabs/gemma-4-12B-GGUF/blob/main/accuracy-by-size.csv)
