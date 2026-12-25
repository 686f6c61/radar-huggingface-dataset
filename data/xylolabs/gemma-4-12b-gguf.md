# Xylolabs/gemma-4-12B-GGUF

## Resumen
`Xylolabs/gemma-4-12B-GGUF` es un conjunto de cuantizaciones GGUF del modelo base `google/gemma-4-12B`, publicadas por Xylolabs Inc. para su uso con `llama.cpp`. El paquete cubre un rango amplio de precisiones, desde `IQ1_S` (3,117 GB) hasta `Q8_0` (12,670 GB), calibradas con un fichero imatrix (`gemma-4-12B.imatrix`, 15 MB) para minimizar la perdida de calidad en cuantizaciones agresivas. Incluye ademas proyectores de vision en `Q8_0` y BF16, lo que habilita entrada multimodal mediante `llama-mtmd-cli`.

El modelo base tiene 11.907.350.576 parametros (aproximadamente 11,9 mil millones) y se distribuye bajo licencia Apache 2.0. La relevancia practica de esta ficha es que permite ejecutar un modelo de ~12B en GPU de consumo (12 GB o mas) o en Apple Silicon de 16 GB usando `Q4_K_M` (7,381 GB), con datos de divergencia KL y top-1 medidos frente a la referencia BF16 sobre WikiText-2.

La ficha se centra en el paquete cuantizado y en las metricas de fidelidad publicadas por el autor; los datos de arquitectura interna, entrenamiento y benchmarks de tareas del modelo base no aparecen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-12B`; el paquete es una cuantizacion GGUF) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | `IQ1_S`, `IQ1_M`, `IQ2_XXS`, `IQ2_XS`, `IQ2_S`, `IQ2_M`, `Q2_K`, `IQ3_XXS`, `IQ3_S`, `IQ3_M`, `Q3_K_M`, `IQ4_XS`, `IQ4_NL`, `Q4_K_S`, `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0` |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores de vision `mmproj` en `Q8_0` y BF16 |
| Tamano del repo | 109,4 GB |
| Calibracion | imatrix (`gemma-4-12B.imatrix`, 15,00 MB) |
| Herramienta recomendada | llama.cpp `b8730` o superior |
| Descargas / likes | 46.159 descargas, 3 likes |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura interna del modelo base `google/gemma-4-12B` en los datos proporcionados (tipo de transformer, atencion, capas, cabezas, datos de entrenamiento, tokens vistos, uso de RLHF/DPO o innovaciones como decodificacion especulativa). Lo unico verificable es el recuento de parametros (11.907.350.576) y la existencia de un proyector multimodal, lo que implica soporte de entrada de imagen en el modelo base.

El trabajo tecnico atribuible a esta publicacion es el proceso de cuantizacion: cuantizaciones GGUF calibradas con imatrix, con ficheros sidecar `gemma-4-12B.imatrix` y una bateria de mediciones de fidelidad frente a BF16. Las metricas publicadas son divergencia KL y acuerdo top-1, evaluadas con `-ngl 99 -c 512` sobre WikiText-2 (40 chunks de calibracion, 20 chunks held-out). No se documenta el metodo exacto de calibracion ni el dataset imatrix mas alla de esas referencias.

## Capacidades
- Generacion de texto autoregresiva en ingles y coreano (idiomas declarados en la model card).
- Entrada multimodal (imagen) mediante los proyectores `mmproj-gemma-4-12B-Q8_0.gguf` o `mmproj-gemma-4-12B-BF16.gguf` con `llama-mtmd-cli`.
- Ejecucion local en CPU/GPU con `llama.cpp` (backend `gguf`, `llama-cpp`).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- No se documenta soporte de tool calling, function calling, modo agente, modo thinking ni capacidades de audio en la informacion disponible.
- No se documentan capacidades especificas de razonamiento, codigo o matematicas mas alla de lo implicito en un modelo de texto generativo.

## Casos de uso
- Despliegue local en estacion de trabajo con GPU de 12 GB: usar `Q4_K_M` (7,381 GB) permite cargar el modelo completo en VRAM con `-ngl 99`, dejando margen para el contexto y el proyector de vision.
- Prototipado de asistentes multilingues en/ko: el modelo declara soporte de ingles y coreano, adecuado para pruebas de generacion y traduccion en esos dos idiomas.
- Analisis de imagenes en local: combinando `Q4_K_M` con `mmproj-gemma-4-12B-Q8_0.gguf` y `llama-mtmd-cli` se puede describir o interrogar imagenes sin salida a la nube.
- Evaluacion de fidelidad de cuantizaciones: el paquete incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles para elegir el compromiso tamano/calidad antes de fijar una cuantizacion en produccion.
- Integracion en pipelines de generacion de texto offline: al ser GGUF y Apache 2.0, se puede embeber en herramientas CLI o servicios internos con `llama.cpp` sin dependencias de servidores propietarios.
- Experimentacion en Apple Silicon: en Mac de 16 GB se puede ejecutar `Q4_K_M`; en Mac de 16 GB o mas con `Q8_0` (12,670 GB) se obtiene la cuantizacion de mayor fidelidad publicada.
- Uso como referencia de calibracion: el fichero imatrix y las curvas KL/top-1 sirven para comparar tecnicas de cuantizacion en modelos de ~12B.

## Benchmarks y rendimiento
El autor publica metricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2, con `-ngl 99 -c 512`, 40 chunks de calibracion y 20 chunks held-out:

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| `Q8_0` | 12,670 GB | 0,0026 | 98,20% | 0,0042 | 98,08% |
| `Q6_K` | 9,786 GB | 0,0061 | 97,07% | 0,0085 | 96,57% |
| `Q5_K_M` | 8,547 GB | 0,0125 | 95,82% | 0,0172 | 95,41% |
| `Q4_K_M` | 7,381 GB | 0,0367 | 93,36% | 0,0487 | 92,45% |
| `Q4_K_S` | 7,024 GB | 0,0430 | 92,79% | 0,0578 | 91,49% |
| `IQ4_NL` | 6,976 GB | 0,0483 | 92,22% | 0,0713 | 89,67% |
| `IQ4_XS` | 6,635 GB | 0,0513 | 92,08% | 0,0690 | 89,00% |
| `Q3_K_M` | 6,087 GB | 0,1272 | 86,87% | 0,1742 | 83,84% |
| `IQ3_M` | 5,734 GB | 0,1206 | 87,32% | 0,1662 | 84,94% |
| `IQ3_S` | 5,528 GB | 0,1418 | 86,37% | 0,1872 | 82,77% |
| `IQ3_XXS` | 4,983 GB | 0,2254 | 82,61% | 0,3172 | 77,02% |
| `Q2_K` | 4,830 GB | 0,4365 | 76,70% | 0,6072 | 69,80% |
| `IQ2_M` | 4,505 GB | 0,4348 | 75,75% | 0,6564 | 69,06% |
| `IQ2_S` | 4,213 GB | 0,6354 | 68,14% | 0,8484 | 61,45% |
| `IQ2_XS` | 4,022 GB | 0,8236 | 64,21% | 1,1039 | 57,16% |
| `IQ2_XXS` | 3,702 GB | 1,4068 | 52,72% | 2,7878 | 32,73% |
| `IQ1_M` | 3,337 GB | 2,5240 | 38,64% | 3,2616 | 27,90% |
| `IQ1_S` | 3,117 GB | 3,8299 | 26,18% | 4,9726 | 13,96% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden fidelidad de cuantizacion, no capacidad del modelo.

## Requisitos de hardware
- VRAM estimada: aproximadamente el tamano del fichero GGUF mas el contexto y el proyector. Para `Q4_K_M` (7,381 GB) se necesitan 12 GB de VRAM o mas; para `Q8_0` (12,670 GB) se recomienda 16 GB o mas.
- GPU recomendadas: el autor indica compatibilidad con GPU de 12 GB o mas; no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Apple Silicon: 16 GB de memoria unificada para `Q4_K_M`; 16 GB o mas para `Q8_0`.
- Cuantizaciones de menor tamano (`Q3_K_M` 6,087 GB, `IQ3_M` 5,734 GB) permiten bajar de 8 GB de VRAM, a costa de una caida notable de fidelidad (top-1 held-out de 83,84% y 84,94% respectivamente).
- Despliegue: `llama.cpp` (build `b8730` o superior). Ejemplo del autor: `llama-completion -m gemma-4-12B-Q4_K_M.gguf -ngl 99 -c 8192 -no-cnv -n 64 --temp 0`. Para multimodal, `llama-mtmd-cli` con `--mmproj mmproj-gemma-4-12B-Q8_0.gguf`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada (no hay cifras de otros paquetes GGUF del mismo modelo base ni de modelos de ~12B alternativos). El propio autor enlaza `BENCHMARKS.md` con comparativas frente a rivales, pero esos datos no estan incluidos en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-12B-GGUF` | 11,9B | no disponible | Apache 2.0 | GGUF (18 cuantizaciones) | Incluye proyectores de vision Q8_0 y BF16 |
| Alternativas de ~12B en GGUF | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion disponible |

## Limitaciones y advertencias
- Las cuantizaciones por debajo de `Q3_K_M` degradan gravemente la fidelidad: `IQ2_XXS` cae a 32,73% de top-1 held-out e `IQ1_S` a 13,96%. No son aptas para uso en produccion.
- `Q4_K_M` pierde aproximadamente 1,8 puntos de top-1 en WikiText-2 y 5,5 puntos en held-out frente a `Q8_0`; para tareas sensibles a precision conviene `Q6_K` o `Q8_0`.
- Solo se declaran ingles y coreano; el rendimiento en castellano no esta documentado y no debe asumirse.
- No hay datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base `google/gemma-4-12B` por si imponen condiciones adicionales.
- El contexto maximo no esta documentado; el ejemplo de la model card usa 8192 tokens, pero no debe tomarse como limite oficial.
- El paquete depende de `llama.cpp` build `b8730` o superior; versiones anteriores pueden no soportar los proyectores multimodales o las cuantizaciones IQ.
- El repositorio ocupa 109,4 GB por incluir todas las cuantizaciones; conviene descargar solo el fichero GGUF y el `mmproj` necesarios.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-12b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de la organizacion (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md`: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF/blob/main/BENCHMARKS.md
- `accuracy-by-size.csv`: https://huggingface.co/Xylolabs/gemma-4-12B-GGUF/blob/main/accuracy-by-size.csv
