# SuperLogic/Qwen3.8-27B-Flash-MTP-V2-GGUF

## Resumen

Qwen3.8-27B-Flash-MTP-V2-GGUF es una cuantizacion ternaria del modelo Qwen3.8-27B de Qwen (Alibaba), publicada por el usuario SuperLogic sobre el backbone Bonsai 2.5 de PrismML. El paquete comprime un modelo de 27B parametros desde unos 54 GB en FP16 hasta 5,80 GB, permitiendo su ejecucion completa en una GPU de portatil con 8 GB de VRAM (RTX 4060 Laptop) a velocidades interactivas de 70 t/s en generacion de codigo y mas de 110 t/s en modo edicion.

La innovacion principal es la combinacion de cuantizacion ternaria (PTQ1_0) con kernels CUDA propios, CUDA graphs, decodificacion especulativa MTP (Multi-Token Prediction) con profundidad maxima 4 y una lista corta de vocabulario de borrador de 24.000 tokens que reduce en un 90% los bytes leidos por paso de draft. La cabeza MTP viaja dentro del propio fichero GGUF (`blk.64.nextn`), por lo que no requiere un modelo borrador externo.

El modelo esta orientado a generacion de codigo, edicion de ficheros y sesiones de agente de contexto largo, con una ventana de 128K tokens (la arquitectura soporta 262K). Se distribuye bajo licencia Apache 2.0, soporta ingles y chino, y esta pensado para inferencia local via llama.cpp con un fork especifico del motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B) con cabeza MTP de auto-especulacion |
| Parametros totales | 27B (nominal); 460.730.096 segun safetensors del repo base |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 128K tokens en este paquete (arquitectura soporta 262K) |
| Tipos de cuantizacion | Ternaria PTQ1_0; cache K/V q3_0 (3 bits, 14 KB/token) y q4_0 (18 KB/token) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 6,9 GB (pesos: 5,80 GB) |
| Descargas | 5.244 |
| Fecha de publicacion | 2026-11-25 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B como base y del backbone ternario Bonsai 2.5 de PrismML. La cuantizacion es post-entrenamiento (PTQ1_0) a ternario, complementada con kernels CUDA especificos del fork `llama.cpp-qwen38-flash`. Sobre esa base se anade una cabeza de prediccion multi-token (MTP) empaquetada dentro del GGUF en el bloque `blk.64.nextn`, que actua como borrador auto-especulativo con profundidad de hasta 4 tokens por paso forward.

La optimizacion mas destacable es la lista corta de vocabulario de borrador: la matriz `output.weight` de la cabeza MTP es de `[5120, 248320]` (265 MB) y se lee completa en cada token; restringir el scoring del borrador a las 24.000 filas que el modelo realmente usa reduce esa lectura a unos 26 MB por paso, con una caida de tasa de aceptacion no significativa. El modelo objetivo sigue verificando contra el vocabulario completo, por lo que la distribucion de salida no cambia. Ademas se emplean CUDA graphs (~1,5x de mejora) y un reparto por niveles de la cache KV que mantiene 88K tokens en VRAM con q3_0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de codigo en Python, C, SQL, Go, TypeScript, Rust y JavaScript a ~70 t/s.
- Modo edicion de ficheros y documentos existentes a mas de 110 t/s, con prediccion de spans largos ya presentes en el texto.
- Razonamiento multi-paso y sesiones de agente de contexto largo (128K tokens).
- Tool calling y lectura de resultados de herramientas; media de 77,2 en cinco suites de tool calling (77,7 en FP16).
- Recuperacion de pasos fallidos en tareas largas (mejora declarada respecto a V1).
- Decodificacion especulativa auto-contenida sin modelo borrador externo.
- Capacidades multilingues limitadas a ingles y chino.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion local: el modelo produce codigo en siete lenguajes a ~70 t/s en una GPU de 8 GB, lo que permite integrarlo en un portatil de desarrollo sin depender de APIs en la nube ni de GPUs de datacenter.
- Edicion y refactorizacion de ficheros existentes: el modo edicion alcanza 110+ t/s porque el drafter ngram predice spans ya presentes en el documento, lo que lo hace adecuado para tareas de reescritura y parcheo sobre repositorios completos.
- Agentes de codigo de sesion larga: con 128K de contexto y 88K residentes en VRAM usando cache q3_0, puede mantener sesiones de agente que abarcan un repositorio entero sin degradacion por desalojo de contexto.
- Automatizacion de tool calling: con una media de 77,2 en cinco suites, es viable para pipelines donde el modelo debe invocar funciones, leer resultados y encadenar pasos en un flujo CI/CD o de gestion de incidencias.
- Asistente de terminal y shell: la combinacion de tool calling, recuperacion de pasos fallidos y velocidad de edicion lo hace apto para tareas de tipo Terminal-Bench (60,1 en Terminal-Bench 2.1).
- Desarrollo en entornos con restricciones de hardware o privacidad: al ejecutarse en 5,80 GB sobre una RTX 4060 Laptop, permite inferencia totalmente local sin enviar codigo a servicios externos, relevante para entornos con requisitos de confidencialidad.
- Prototipado rapido en portatiles de gama media: sirve como banco de pruebas para evaluar comportamiento de agentes y calidad de codigo antes de escalar a un modelo mayor en infraestructura dedicada.

## Benchmarks y rendimiento

| Benchmark | V1 (Bonsai 2) | V2 (Bonsai 2.5) |
|---|---|---|
| SWE-bench Verified | 60,8 | 75,6 |
| Terminal-Bench 2.1 | 52,8 | 60,1 |
| DeepSWE | 0,0 | 27,0 |
| Tool calling (media 5 suites) | no disponible | 77,2 (FP16: 77,7) |

| Metrica de inferencia | Valor |
|---|---|
| Generacion de codigo | ~70 t/s |
| Modo edicion | 110+ t/s |
| Prefill (2.951 tokens) | 529,7 t/s |
| Decode (2.638 tokens) | 80,8 t/s |
| Aceleracion por MTP | 1,5-1,8x frente a decode plano |
| Modelo base en 4 bits oficial | ~1-2 t/s (misma clase de maquina) |

Medido en una RTX 4060 Laptop con 8 GB de VRAM ejecutando `llama-server` del fork del proyecto. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,80 GB para los pesos; con cache KV q3_0 (14 KB/token) caben 88K tokens de contexto en 8 GB de VRAM.
- GPU recomendadas: RTX 4060 Laptop (8 GB) como referencia medida; cualquier GPU consumer con al menos 8 GB de VRAM.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas.
- Despliegue: llama.cpp mediante el fork `llama.cpp-qwen38-flash`, con runtime prebuilt para Windows que incluye las DLLs de CUDA (no requiere instalar el CUDA Toolkit). El lanzador `llmserver_v2.bat` (o `.sh`) y el fichero `features.ini` son obligatorios.
- `features.ini` debe pasarse con `--features-file`; sin el se pierden la lista corta de 24K, el reparto por niveles de KV y el muestreo probabilistico del borrador.
- Latencia y throughput: 529,7 t/s de prefill y 80,8 t/s de decode medidos con 2.951 y 2.638 tokens respectivamente; 70 t/s en generacion de codigo y 110+ t/s en edicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Flash-MTP-V2 | 27B (ternario, 5,80 GB) | 128K | Apache 2.0 | GGUF en HF | MTP auto-especulativo, 70-110+ t/s en 8 GB |
| Qwen3.8-27B (base, 4 bits oficial) | 27B | 128K (arquitectura 262K) | Apache 2.0 | HF | ~1-2 t/s en la misma clase de maquina |
| Qwen3.8-27B-Flash-MTP V1 (Bonsai 2) | 27B (ternario, 5,79 GB) | no disponible | Apache 2.0 | GGUF en HF | SWE-bench 60,8; cabeza MTP injertada |

No se dispone de datos de benchmarks de modelos de otros desarrolladores en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- La velocidad de 70-110+ t/s depende de la repetitividad del texto generado; la prosa abierta rinde por debajo de codigo y edicion.
- El rendimiento medido corresponde a una RTX 4060 Laptop con 8 GB; en otro hardware las cifras pueden variar.
- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- El contexto efectivo es de 128K aunque la arquitectura soporte 262K; con q3_0 solo 88K quedan residentes en VRAM.
- Requiere un fork especifico de llama.cpp y el fichero `features.ini`; un binario compilado desde fuente sin ese fichero se comporta como upstream y pierde las optimizaciones.
- La cuantizacion ternaria puede degradar la calidad respecto al modelo base en FP16; la model card solo aporta el dato de tool calling en FP16 (77,7 frente a 77,2), no una comparacion completa.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; deben evaluarse en el dominio de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del backbone Bonsai 2.5 de PrismML por separado.
- El modelo tiene solo 3 likes y 5.244 descargas; es un artefacto de la comunidad sin validacion independiente amplia.

## Enlaces

- Hugging Face: https://huggingface.co/SuperLogic/Qwen3.8-27B-Flash-MTP-V2-GGUF
- Repositorio del lanzador y configuracion: https://github.com/zgsndzq/qwen38-27b-flash-mtp
- Releases con runtime prebuilt: https://github.com/zgsndzq/llama.cpp-qwen38-flash/releases
- Codigo fuente del motor: https://github.com/zgsndzq/llama.cpp-qwen38-flash
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Backbone ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
