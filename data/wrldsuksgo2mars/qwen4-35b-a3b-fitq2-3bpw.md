# wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-3bpw

## Resumen

Qwen4-35B-A3B-FITQ2-3bpw es una cuantizacion del modelo MoE Qwen/Qwen4-35B-A3B realizada por el usuario wrldsuksgo2mars mediante el codificador FITQ 2.0 de la libreria cuteafd. El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros nominales (25.369.947.361 parametros reales en pesos segun los metadatos del Hub), 40 capas de expertos enrutados con 256 expertos por capa y una torre de vision, con pipeline image-text-to-text.

La cuantizacion reduce los expertos enrutados a exactamente 3.000000 bits por peso (bpw) mediante una mezcla al 50% de codigos fq2p5 y fq3p5, mientras que el nucleo denso y el lm_head se mantienen en un unico nucleo fq6. El resultado ocupa 37,25 GB en 10 ficheros safetensors, aproximadamente la mitad que el modelo base en BF16.

Su relevancia es limitada fuera de un nicho muy concreto: solo puede cargarse con el loader FITQ 2.0 de cuteafd, y el propio autor declara que la fidelidad del motor no se ha medido todavia, por lo que no emite ninguna afirmacion de calidad. Es un artefacto experimental de investigacion en cuantizacion extrema de MoE, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y capa MTP; 40 capas de expertos enrutados, 256 expertos por capa |
| Parametros totales | 25.369.947.361 (metadatos del Hub); el nombre indica 35B nominales y 3B activos |
| Parametros activos | Aproximadamente 3B segun el nombre del modelo (dato no desglosado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0: fq2p5 y fq3p5 en expertos enrutados (mitad y mitad, media 3.000000 bpw); fq6 en nucleo denso y lm_head; vision tower, embeddings, routers, normas y PLE sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (licencia del modelo base Qwen4-35B-A3B) |
| Formato de pesos | Safetensors empaquetado con codigos FITQ 2.0, descrito por fitq_manifest.json y cuteafd.json; 10 ficheros, 37,25 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de expertos enrutados (256 expertos por capa, matrices gate/up/down), una capa MTP adicional, un nucleo denso de 260 matrices lineales, lm_head, torre de vision, embeddings, routers, normas y tablas de embedding n-grama por capa (PLE). En esta cuantizacion, las 31.488 matrices de expertos enrutados se codifican con FITQ 2.0: 15.744 en fq2p5 y 15.744 en fq3p5, con media exacta de 3,000000 bpw. Cada matriz cuantizada lleva signos de entrada (±1), escalas de fila en FP32 y una rotacion de ancho 128. El nucleo denso y el lm_head usan un unico nucleo fq6; la torre de vision, embeddings, routers, normas, tensores pequenos (996) y tablas PLE (128) se conservan tal cual en el origen.

El proceso de cuantizacion se hizo con la herramienta MCQ de cuteafd (commit 5e86ad74) y el codificador FITQ 2.0 de tpurtell/GPTQModel (commit 7ea496ae), partiendo de Qwen/Qwen4-35B-A3B en BF16 (commit c93e56b88723044caa5fb44d752795e41f7a0cc8). La calibracion uso el dataset wrldsuksgo2mars/agentic-quant-panel-v3 (commit e3ac6ee6): 1.426 registros agenticos (1.135.459 tokens), 250 registros de paquete estandar (512.000 tokens) y 12 documentos largos completos (251.341 tokens), en total 1.898.800 tokens, con cada capa calibrada sobre las activaciones del modelo original. El contrato de covarianza es fp32-products-k128-fp64-sum-fp32-storage-v1. No se indica si el modelo base se entreno con RLHF o DPO; ese dato no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B (sin medicion de calidad tras la cuantizacion).
- Capacidad multimodal image-text-to-text: el pipeline declarado es image-text-to-text y la torre de vision se conserva sin cuantizar.
- Soporte de mezcla de expertos con 256 expertos por capa en 40 capas, mas una capa MTP (multi-token prediction) que se conserva en el repositorio.
- Las capacidades de tool calling, function calling, agentes y razonamiento multi-paso dependerian del modelo base, pero no se documentan en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking y etiquetas think: no documentado en la informacion proporcionada.
- No hay garantia de que estas capacidades se preserven tras la cuantizacion a 3 bpw; el autor no emite ninguna afirmacion de calidad.

## Casos de uso

- Investigacion en cuantizacion extrema de MoE: el modelo sirve como punto de comparacion frente a los hermanos Qwen4-35B-A3B-FITQ2-4bpw y Qwen4-35B-A3B-FITQ2-K3.5, todos generados en una sola codificacion, para medir el impacto de 3 bpw frente a 4 bpw en tareas agenticas.
- Evaluacion de fidelidad del motor cuteafd: el repositorio incluye per-module-errors.csv y reply-ref-00001-of-00001.safetensors (medias de entrada de expertos por capa en F32), utiles para validar el loader FITQ 2.0 frente al modelo original.
- Prototipado multimodal en entornos de investigacion: la torre de vision intacta permite mantener el pipeline image-text-to-text en pruebas de concepto con el loader de cuteafd.
- Estudio de calibracion agentica: el dataset agentic-quant-panel-v3 (1.898.800 tokens, con 1.426 registros agenticos y 12 documentos largos) permite reproducir el efecto de la calibracion en tareas de agente y contexto largo.
- Analisis de errores por modulo: per-module-errors.csv permite identificar que capas o expertos concentran el error de cuantizacion y ajustar la asignacion fq2p5/fq3p5 en futuras codificaciones.
- Benchmarking de decodificacion especulativa con MTP: la capa MTP se conserva cuantizada en su propio fichero (model-00005-of-00010.safetensors), lo que facilita experimentos de prediccion multi-token a 3 bpw.
- No es adecuado para despliegues en produccion con Transformers, vLLM, TGI, llama.cpp u Ollama, porque el autor indica explicitamente que estos runtimes no pueden cargar el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que la fidelidad del motor no se ha medido todavia y que la model card no emite ninguna afirmacion de calidad. El unico dato cuantitativo de error es per-module-errors.csv, que no se reproduce en la informacion proporcionada.

## Requisitos de hardware

- Tamano en disco: 37,25 GB en 10 ficheros safetensors (el repositorio completo ocupa 37,3 GB).
- VRAM estimada para inferencia: no disponible. Como referencia, los pesos ocupan 37,25 GB, por lo que se necesita al menos esa cantidad de memoria mas la sobrecarga de activaciones, KV cache y tensores no cuantizados (torre de vision, embeddings, PLE).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen de pesos, encajan GPU de centro de datos con 80 GB (A100, H100) o configuraciones multi-GPU; no cabe en GPU de consumo de 24 GB sin offload.
- Opciones de despliegue: exclusivamente el loader FITQ 2.0 de cuteafd (libreria cuteafd, repositorio github.com/tpurtell/cuteafd). Transformers, vLLM y otros runtimes no pueden cargar este repositorio segun el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-3bpw (este) | 25.369.947.361 reales (35B nominales, ~3B activos) | No disponible | FITQ 2.0, 3.000000 bpw en expertos, fq6 en nucleo | Apache 2.0 | Solo loader cuteafd; 0 descargas, 0 likes |
| Qwen4-35B-A3B-FITQ2-4bpw | Mismo modelo base | No disponible | FITQ 2.0 a 4 bpw | Apache 2.0 | Solo loader cuteafd (hermano de la misma codificacion) |
| Qwen4-35B-A3B-FITQ2-K3.5 | Mismo modelo base | No disponible | FITQ 2.0, variante K3.5 | Apache 2.0 | Solo loader cuteafd (hermano de la misma codificacion) |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | No disponible | BF16 | Apache 2.0 | Ecosistema estandar (Transformers, vLLM, etc.) |

Los dos hermanos y el modelo base comparten arquitectura y licencia; la diferencia es el regimen de cuantizacion y, en el caso del base, la compatibilidad con runtimes estandar. No hay datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Fidelidad no medida: el autor declara que la fidelidad del motor no se ha medido y que no emite ninguna afirmacion de calidad; no hay garantia de que el comportamiento del modelo base se preserve a 3 bpw.
- Compatibilidad restringida: requiere el loader FITQ 2.0 de cuteafd; Transformers, vLLM y otros runtimes no pueden cargarlo, lo que impide su integracion en pipelines estandar.
- Cuantizacion agresiva: 3,000000 bpw en las 31.488 matrices de expertos es un regimen extremo que previsiblemente degrada el rendimiento, aunque no se cuantifica en la informacion disponible.
- Riesgo de alucinacion: no evaluado tras la cuantizacion; el riesgo del modelo base no se documenta en la informacion proporcionada.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible.
- Licencia: Apache 2.0, la del modelo base; el repositorio solo cambia la codificacion de pesos, por lo que las restricciones comerciales son las de Qwen4-35B-A3B.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el 20 de diciembre de 2026, sin senales de uso o mantenimiento comunitario.
- Dependencia de ficheros auxiliares: la carga depende de fitq_manifest.json y cuteafd.json, y la referencia de respuesta de reply-ref-00001-of-00001.safetensors; su ausencia o desactualizacion impediria la carga o la validacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- Libreria cuteafd: https://github.com/tpurtell/cuteafd
- Codificador FITQ 2.0 (fork de GPTQModel): https://github.com/tpurtell/GPTQModel
- Hermano 4 bpw: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-4bpw
- Hermano K3.5: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K3.5
