# Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF es una cuantizacion mixta de precision no uniforme (GSQ-RCO) en formato GGUF del modelo Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por Xylolabs. El modelo base es un transformador causal denso de unos 29,6B de parametros con un codificador de percepcion dedicado para entrada de imagen, disenado para flujos agénticos y programacion con enfasis en despliegue local eficiente.

La relevancia de esta publicacion concreta reside en que permite ejecutar un modelo multimodal de ~30B en tarjetas graficas de consumo mediante cuantizaciones por debajo de 4,5 bits por peso (bpw), acompanadas de un proyector de imagen en Q8_0 (2,055 GB) y un borrador de decodificacion especulativa DFlash-2. El repositorio incluye metricas de degradacion (KL medio y acuerdo top-1 frente a BF16) por cada fichero y una matriz de importancia para guiar la asignacion de bits por tensor.

La licencia heredada es Apache-2.0, con la politica de uso del modelo original de Meta; el modelo base soporta contextos de mas de 1M de tokens y el autor de la cuantizacion recomienda ventanas de 64K en configuraciones de 16 GB de VRAM y de 256K en configuraciones de 24 GB o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador causal denso con codificador de percepcion (LLM denso + projector multimodal) |
| Parametros totales | 27.854.794.240 (~27,9B segun metadatos del Hub; ~29,6B segun la model card del modelo base, incluyendo el codificador de vision) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens en el modelo base; 64K recomendado con IQ2_XS (16 GB) y 256K con Q3_K_XL (24 GB+) |
| Tipos de cuantizacion | GGUF con cuantizacion mixta de precision no uniforme GSQ-RCO: Q3_K_XL (14,102 GB), IQ3_XXS (12,422 GB), IQ2_XS (11,482 GB), IQ2_XXS (10,672 GB); proyector de imagen Q8_0 (2,055 GB); borrador especulativo Q4_K_M (1,697 GB) |
| Idiomas soportados | no disponible (la model card no lista idiomas; se mencionan mediciones en ingles y coreano) |
| Licencia | Apache-2.0, heredando la politica de uso del modelo base meta-models/Muse-Glimmer-1.5-30B |
| Formato de pesos | GGUF (con matriz de importancia `.imatrix.gguf` y asignaciones por tensor en `tensor-allocation/`) |

## Arquitectura y entrenamiento

El modelo base es un transformador causal denso de ~29,6B de parametros (incluyendo el codificador de vision) perteneciente a la familia Muse Glimmer 1.0 de Meta Superintelligence Labs, lanzado en diciembre de 2026. Incorpora un codificador de percepcion dedicado para soportar entradas de imagen y video de forma nativa, ademas de una ventana de contexto superior a 1M de tokens reforzada mediante entrenamiento en contexto extendido. La ficha del modelo base menciona destilacion con conciencia de cuantizacion y decodificacion especulativa como palancas de aceleracion de inferencia local, pero no detalla el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

Esta publicacion concreta no reentrena el modelo: aplica una cuantizacion GGUF mixta denominada GSQ-RCO (asignacion de precision no uniforme por tensor guiada por una matriz de importancia, `Muse-Glimmer-1.5-30B-GSQ-RCO.imatrix.gguf`) optimizada para `llama.cpp`. Se acompana de tres artefactos adicionales: el proyector multimodal `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (2,055 GB), el borrador especulativo `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf` (1,697 GB, cuantizacion estandar Q4_K_M, no GSQ-RCO) y un directorio `tensor-allocation/` con los repartos de bits por tensor. El autor reporta entre 1,55x y 1,30x de aceleracion con decodificacion especulativa DFlash-2 (longitud de borrador 7) segun el dominio: ingles 1,49x, coreano 1,43x, codigo 1,30x y chat 1,55x.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo (hasta 1M+ tokens en el modelo base, con ventanas recomendadas de 64K a 256K segun presupuesto de VRAM).
- Razonamiento multi-paso orientado a agentes, con trazas de razonamiento y secuencias de llamadas a herramientas mas concisas segun la model card del modelo base.
- Programacion y tareas de ingenieria de software, con capacidades agénticas reforzadas en la version 1.5.
- Entrada multimodal de imagen y video de forma nativa a traves del codificador de percepcion, empaquetado en el proyector `mmproj` en Q8_0.
- Uso de herramientas a traves de plantillas de chat estilo Jinja (`--jinja` en `llama-server`), lo que habilita integracion con `llama.cpp` y entornos compatibles con endpoints.
- Decodificacion especulativa con el borrador DFlash-2 de Meta (`--spec-type draft-dflash2`), aunque el modo es opcional.
- Capacidad multilingue: la model card no lista idiomas oficiales; el autor reporta mediciones especificas en ingles y coreano.

## Casos de uso

- Asistente de programacion en local: con un fichero Q3_K_XL de 14,1 GB y un borrador DFlash-2 Q4_K_M de 1,7 GB, se puede levantar `llama-server` en una GPU de 24 GB y obtener aceleraciones de 1,30x en generacion de codigo, lo que reduce latencia en sesiones interactivas de edicion de codigo.
- Agentes autonomos con uso de herramientas: el modelo base esta disenado para flujos agénticos multi-paso y `llama-server` expone la API compatible con endpoints, lo que permite conectarlo a frameworks de agentes mediante llamadas a funciones.
- Analisis de documentos e imagenes en escritorio: el proyector `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` habilita entrada de imagen, de modo que el modelo puede responder preguntas sobre capturas de pantalla, diagramas o fotogramas de video sin servicios externos.
- Trabajo con repositorios de codigo extensos: con 256K de contexto recomendado en configuraciones de 24 GB o mas, el modelo puede mantener en una sola ventana archivos, diffs y trazas de ejecucion de un proyecto mediano, lo que facilita tareas de refactorizacion y depuracion.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente con `llama.cpp` y licencia Apache-2.0, es adecuado para organizaciones que no pueden enviar codigo o datos sensibles a APIs externas.
- Prototipado de bajo coste en GPU de consumo: la variante IQ2_XS (11,5 GB) con contexto de 64K cabe en 16 GB de VRAM, lo que permite evaluar el modelo en tarjetas como RTX 4080 o 4090 antes de invertir en hardware mayor.
- Procesamiento por lotes con throughput mejorado: combinar la decodificacion especulativa DFlash-2 (aceleraciones de 1,30x-1,55x segun dominio) con el borrador Q4_K_M permite reducir el coste computacional en tareas de generacion masiva de texto o codigo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16 (KL medio y acuerdo top-1) medidas con `llama-perplexity` sobre WikiText-2, chat y texto reservado en una NVIDIA H200. No se publican resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Fichero (GB) | En la tarjeta (GB) | KL medio | Top-1 |
|---|---:|---:|---:|---:|
| Q3_K_XL | 14,102 | 13,33 | 0,078608 | 92,94% |
| IQ3_XXS | 12,422 | 11,65 | 0,122259 | 90,49% |
| IQ2_XS | 11,482 | 10,71 | 0,153542 | 88,84% |
| IQ2_XXS | 10,672 | 9,90 | 0,184836 | 87,25% |

El autor indica ademas que `IQ2_M` e `IQ3_XXS` del repositorio `Xylolabs/Muse-Glimmer-1.5-30B-GGUF` son mas precisos para su memoria de GPU que `IQ2_XXS` e `IQ2_XS` de esta publicacion.

## Requisitos de hardware

- VRAM estimada: 16 GB para `IQ2_XS` (11,5 GB de fichero) con contexto de 64K; 24 GB o mas para `Q3_K_XL` (14,1 GB) con contexto de 256K. Estos calculos incluyen la cache KV, el proyector de imagen (2,055 GB) y 1 GB de buffers.
- GPU recomendadas: el autor reporta mediciones en NVIDIA H200 para las metricas de precision y en una GPU compartida con CUDA para las pruebas de decodificacion especulativa; no se especifica un listado cerrado de tarjetas. Para 16 GB encajan tarjetas de esa capacidad (por ejemplo RTX 4080, RTX 4080 Super); para 24 GB o mas, RTX 4090, RTX 5090 o GPUs de datacenter como A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con las variantes IQ2/IQ3 y en tarjetas de 24 GB o mas con Q3_K_XL.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-perplexity`) y el hub `gguf`; el autor menciona la libreria `gguf` y el proyecto `ggml-org/llama.cpp`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el autor reporta factores de aceleracion con decodificacion especulativa DFlash-2 a longitud de borrador 7: 1,49x en ingles, 1,43x en coreano, 1,30x en codigo y 1,55x en chat. No se publican valores absolutos de tokens por segundo ni latencia.
- Nota de produccion: el autor advierte de que la salida en modo greedy puede diferir de la decodificacion simple, porque los logits del modelo objetivo cambian con el tamano del lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | ~27,9B (metadatos) / ~29,6B (model card, incluye vision) | 1M+ en el base; 64K-256K recomendado en cuantizaciones | KL medio 0,0786 / top-1 92,94% en Q3_K_XL; aceleracion 1,30x-1,55x con DFlash-2 | Apache-2.0 | HF: `Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF` |
| Muse-Glimmer-1.5-30B (modelo base BF16) | ~29,6B | 1M+ | Referencia BF16 de la que se calcula la fidelidad de las cuantizaciones | Apache-2.0 con politica de uso | HF: `meta-models/Muse-Glimmer-1.5-30B` |
| Xylolabs/Muse-Glimmer-1.5-30B-GGUF | ~29,6B (cuantizado) | no disponible | El autor indica que `IQ2_M` e `IQ3_XXS` de este repo son mas precisos para su memoria de GPU que los equivalentes de esta publicacion | Apache-2.0 | HF: `Xylolabs/Muse-Glimmer-1.5-30B-GGUF` |
| Otros modelos de ~30B cuantizados en GGUF para `llama.cpp` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks frente a modelos de terceros en la informacion proporcionada; la unica comparativa numerica disponible es la fidelidad frente a BF16 y la referencia cruzada a la serie `-GGUF` del mismo autor.

## Limitaciones y advertencias

- La model card del autor de la cuantizacion no lista idiomas soportados; solo se reportan mediciones en ingles y coreano, por lo que el rendimiento en castellano no esta verificado en esta informacion.
- El modelo base es de diciembre de 2026 y la model card indica que el soporte nativo de Muse Glimmer 1.5 aun no esta disponible en los motores upstream, con una guia de inicio temporal (`GETTING_STARTED.md`); conviene verificar compatibilidad con la version de `llama.cpp` antes de desplegar.
- Las cuantizaciones por debajo de 4,5 bpw degradan la salida: incluso en Q3_K_XL el acuerdo top-1 frente a BF16 es del 92,94% y el KL medio es de 0,078608; en IQ2_XXS el acuerdo baja al 87,25%.
- La decodificacion especulativa DFlash-2 puede cambiar la salida greedy respecto a la decodificacion simple, porque los logits del modelo objetivo se desplazan con el tamano del lote; no es adecuado si se requiere determinismo exacto.
- La licencia heredada Apache-2.0 va acompanada de una politica de uso adicional del modelo base (`USAGE_POLICY.md`); es necesario revisarla antes de uso comercial o despliegue en produccion.
- El codificador de vision anade 2,055 GB de proyector Q8_0 y el borrador especulativo 1,697 GB; los calculos de memoria del autor asumen 1 GB de buffers, por lo que entornos con poca RAM o sin GPU integra pueden quedar por debajo de los requisitos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las tareas agénticas y de codigo multi-paso deberian validarse con tests y revisacion humana.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio GGUF alternativo: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GGUF
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Modelo asistente (borrador DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-gsq-rco-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Referencias arXiv indicadas en metadatos: arxiv:2504.13181 y arxiv:2609.19969
- Documentos locales del repositorio (no verificados desde este entorno): `BENCHMARKS.md`, `accuracy-by-size.csv`, `accuracy-mean-kl-dark.png`, `tensor-allocation/`, `Muse-Glimmer-1.5-30B-GSQ-RCO.imatrix.gguf`, `LICENSE`, `USAGE_POLICY.md`
