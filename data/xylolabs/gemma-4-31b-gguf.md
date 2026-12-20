# Xylolabs/gemma-4-31B-GGUF

## Resumen

`Xylolabs/gemma-4-31B-GGUF` es una version cuantizada en formato GGUF del modelo `google/gemma-4-31B`, publicada por el usuario Xylolabs para su uso con llama.cpp y entornos compatibles (Ollama, llama-cpp-python, etc.). El paquete incluye cuantizaciones de pesos en varios niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS y Q3_K_M) junto con proyectores de vision en Q8_0 y BF16, lo que permite ejecutar el modelo multimodal en hardware de consumo.

El modelo base cuenta con 30.697.345.596 parametros (aproximadamente 30,7 mil millones) y esta etiquetado como `text-generation` con soporte para ingles y coreano. La relevancia de esta publicacion radica en que facilita el despliegue local de un modelo de 31B con capacidad de vision en GPUs de 24 a 48 GB de VRAM, algo inviable con los pesos en BF16 originales. El repositorio ocupa 274,2 GB en total y acumula 21.564 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-31B`, no se detalla en la informacion proporcionada) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M; proyectores de vision en Q8_0 y BF16 |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar `gemma-4-31B.imatrix` (27,56 MB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `google/gemma-4-31B` en la informacion proporcionada. La model card de esta publicacion se centra exclusivamente en el proceso de cuantizacion: los pesos se han convertido a GGUF para su uso con llama.cpp (version `b8730` o superior), empleando un fichero `imatrix` de 27,56 MB como sidecar, lo que indica que las cuantizaciones de tipo K-quant e IQ se han calibrado con una matriz de importancia.

El proceso de cuantizacion conserva tambien los proyectores de vision, disponibles en dos variantes (`mmproj-gemma-4-31B-Q8_0.gguf` y `mmproj-gemma-4-31B-BF16.gguf`), lo que confirma que el modelo base es multimodal. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles y coreano.
- Capacidad multimodal de vision: la model card indica el uso de proyectores de vision con `llama-mtmd-cli` y el flag `--mmproj`.
- Ejecucion local mediante llama.cpp, con soporte de cuantizacion para reducir requisitos de memoria.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se mencionan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, modo thinking ni audio.

## Casos de uso

- Despliegue local de un modelo de 31B en estaciones de trabajo con GPU de 24 GB: usando `Q3_K_M` (15,3 GB) y contexto de 32K, es posible ejecutar el modelo en una RTX 4090 o similar, con una perdida de fidelidad medida de KL 0,0657 y top-1 del 90,0% frente a BF16.
- Asistente multimodal en entornos con GPU de 48 GB: con `Q8_0` (32,6 GB) y los proyectores de vision, se obtiene una fidelidad muy cercana al BF16 (KL 0,0015, top-1 98,6%) para tareas de descripcion de imagenes o preguntas visuales.
- Generacion de texto en coreano e ingles en pipelines de traduccion o redaccion: el modelo esta etiquetado para ambos idiomas y puede integrarse en servicios backend via llama.cpp.
- Prototipado de aplicaciones de vision por computador con LLM: el uso de `llama-mtmd-cli` con `--mmproj` permite construir demos de analisis de imagenes sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye graficas de KL y top-1 frente a BF16, utiles para decidir el nivel de cuantizacion segun el presupuesto de VRAM en produccion.
- Inferencia en servidores con 32 GB de VRAM: `Q5_K_M` (21,8 GB) ofrece un equilibrio entre calidad (top-1 97,1%) y huella de memoria, adecuado para servicios de generacion de texto con contexto largo.
- Integracion en herramientas compatibles con GGUF (Ollama, llama-cpp-python, LM Studio): el formato permite distribuir el modelo a desarrolladores sin necesidad de infraestructura GPU de datacenter.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de la cuantizacion frente a los pesos BF16 en GGUF, promediando WikiText-2 y texto reservado (held-out):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 32,636 GB | 0,001502 | 98,647% | 0,001466 | 98,843% | 5/7 |
| Xylolabs Q6_K | 25,201 GB | 0,003033 | 97,765% | 0,003066 | 98,078% | 5/7 |
| Xylolabs Q5_K_M | 21,846 GB | 0,005631 | 97,078% | 0,006455 | 96,941% | 5/7 |
| Xylolabs Q4_K_M | 18,687 GB | 0,017493 | 94,775% | 0,017948 | 95,098% | 5/7 |
| Xylolabs Q4_K_S | 17,763 GB | 0,020118 | 94,647% | 0,021706 | 94,529% | 5/7 |
| Xylolabs IQ4_XS | 16,736 GB | 0,023972 | 93,588% | 0,030353 | 93,333% | 5/7 |
| Xylolabs Q3_K_M | 15,287 GB | 0,065676 | 90,039% | 0,075044 | 90,020% | 5/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia segun la tabla de la model card:
  - 24 GB: `gemma-4-31B-Q3_K_M.gguf` (15,3 GB) con contexto de 32K.
  - 32 GB: `gemma-4-31B-Q5_K_M.gguf` (21,8 GB) con contexto de 32K.
  - 48 GB: `gemma-4-31B-Q8_0.gguf` (32,6 GB) con contexto de 32K.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano de memoria encajan A100 40/80 GB, H100, RTX 6000 Ada (48 GB) y, en el extremo inferior, RTX 4090 (24 GB) con Q3_K_M.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o superiores con cuantizaciones Q3_K_M o inferiores.
- Opciones de despliegue: llama.cpp (version `b8730` o superior), `llama-completion` para texto, `llama-mtmd-cli` para multimodal con `--mmproj`; el formato GGUF es compatible con Ollama, LM Studio y llama-cpp-python (no se detallan en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables (mismo tamano, misma tarea o misma familia) que permitan construir una comparativa fiable. No disponible.

## Limitaciones y advertencias

- El modelo base esta etiquetado unicamente para ingles y coreano; el rendimiento en castellano no esta verificado.
- Las cuantizaciones agresivas (Q3_K_M, IQ4_XS) degradan notablemente la fidelidad: Q3_K_M pierde un 10% de top-1 frente a BF16 y multiplica por mas de 40 la divergencia KL respecto a Q8_0.
- El `answer check` es 5/7 en todas las cuantizaciones, lo que sugiere que incluso Q8_0 puede fallar en una parte de las tareas de evaluacion del autor.
- No se documentan sesgos conocidos, riesgos de alucinacion ni restricciones adicionales en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los ficheros `LICENSE` y `NOTICE` del repositorio por si el modelo base impone condiciones adicionales.
- El repositorio ocupa 274,2 GB, por lo que la descarga completa requiere espacio en disco considerable; se recomienda descargar solo el fichero de cuantizacion necesario.
- La model card advierte de que se requiere llama.cpp `b8730` o superior; versiones anteriores pueden no cargar correctamente los ficheros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face.
