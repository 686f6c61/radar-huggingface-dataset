# sync-strata/Sync-v2-L

## Resumen

Sync-v2-L es un paquete de expertos re-cuantizado del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario sync-strata bajo el codec propietario FITQ v2.0.0. No es un modelo entrenado desde cero ni un GGUF convencional: es un empaquetado de pesos en un formato binario propio (`dense.bin`, `experts.v3.bin`) que solo puede cargar el motor Sync-Strata v0.3.0 o posterior, un fork del proyecto Strata. El paquete ocupa 47,59 GB (44,32 GiB) y esta disenado para inferencia en una unica GPU de consumo con 64 GB de RAM recomendados.

La relevancia de esta publicacion es fundamentalmente tecnica: demuestra una via alternativa de compresion para modelos MoE de gran tamano, con un ratio de 3,00 bits por peso (bpw), `s_row` en FP32 y bloques A8 de 128 elementos, aplicada exclusivamente a los expertos enrutados. El modelo base, Qwen3.8-Flash-Next, es un MoE de la familia Qwen; sin embargo, la model card no detalla parametros totales, parametros activos ni longitud de contexto, por lo que esos datos figuran como no disponibles en esta ficha.

El proyecto tiene un alcance muy acotado: no funciona en llama.cpp ni en Strata original, requiere descargar ademas el repositorio compartido sync-strata/Sync-v2-shared (reutilizable entre las variantes S, M, L y XL) y depende de un runtime concreto. Cualquier evaluacion practica debe hacerse con esa restriccion en mente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) heredada de Qwen3.8-Flash-Next; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ v2.0.0, codec `fitq2-v200`, 3,00 bpw, `s_row` FP32, bloque A8 de 128 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | Pack binario propietario (`dense.bin`, `dense_nq.bin`, `experts.v3.bin`); no es GGUF ni safetensors |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: re-cuantiza los pesos de Qwen3.8-Flash-Next. La arquitectura subyacente es un transformer con mezcla de expertos (MoE), segun las etiquetas del repositorio (`moe`, `qwen3.8-flash-next`). Los pesos densos se almacenan en `dense.bin` (1,54 GB) y `dense_nq.bin` (755 MB), mientras que los expertos enrutados, que constituyen la mayor parte del payload, se guardan en `experts.v3.bin` con 45,30 GB.

La innovacion tecnica del empaquetado es el codec FITQ v2.0.0: cuantizacion a 3,00 bits por peso con escalas de fila en FP32 y bloques de cuantizacion A8 de 128 elementos, acompanada de metadatos de rotacion Hadamard (`hadamard.txt`) y una tabla de anchos de bit y codebooks por experto (`experts_k.txt`). El motor Sync-Strata lee ademas una tabla de compatibilidad BF16 (`compat-bf16.json`) y un indice de tensores (`index.txt`). No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.8-Flash-Next, aunque no se detallan en la model card.
- Codigo y matematicas: no disponible de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio figura como no disponible).
- Capacidades especiales: la model card menciona un `mmproj` BF16 opcional en las partes compartidas (procedente de ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF), lo que sugiere soporte multimodal heredado del modelo base, pero no se confirma ni se detalla.
- Restriccion operativa clave: la inferencia solo es posible con Sync-Strata v0.3.0 o superior; no carga en llama.cpp ni en Strata upstream.

## Casos de uso

- Inferencia local en una unica GPU de consumo: el paquete esta pensado para ejecutar un MoE grande con 64 GB de RAM recomendados y 3,00 bpw, reduciendo el footprint frente a una version BF16 del modelo base.
- Experimentacion con tecnicas de cuantizacion: util para investigadores que quieran evaluar el codec FITQ v2.0.0 (escalas `s_row` FP32, bloques A8 de 128, rotacion Hadamard) frente a GGUF o AWQ en terminos de perplejidad y latencia.
- Desarrollo y validacion del motor Sync-Strata: el pack sirve como caso de prueba real para el fork, incluyendo la carga de `compat-bf16.json`, el indice de tensores y la verificacion de checksums SHA-256.
- Despliegue en entornos con RAM abundante y GPU unica: escenarios de prototipado de asistentes o generacion de texto donde no se dispone de un cluster multi-GPU.
- Comparativas de re-cuantizacion de MoE: permite medir el impacto de 3,00 bpw sobre los expertos enrutados frente a otras variantes del mismo modelo base (S, M, XL del mismo autor).
- Reproducibilidad de artefactos: el repositorio incluye `MANIFEST.json`, `SHA256SUMS.txt` y metadatos de verificacion (`fitq_pack_meta.json`), lo que facilita auditorias de integridad en pipelines internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM recomendada: 64 GB (segun la model card).
- VRAM estimada para inferencia: no disponible de forma explicita; el payload total es de 47,59 GB (44,32 GiB), por lo que se requiere una GPU con al menos esa capacidad de memoria o descarga parcial a RAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del pack, encajan GPUs de 48 GB o superiores (A6000, L40S, A100 80 GB, H100). No cabe en GPUs de consumo de 24 GB (RTX 4090) sin mecanismos de offload no documentados.
- Opciones de despliegue: exclusivamente Sync-Strata v0.3.0 o posterior. No compatible con vLLM, llama.cpp, Ollama, TGI ni Strata upstream.
- Latencia y throughput: no disponibles.
- Dependencia adicional: es obligatorio descargar sync-strata/Sync-v2-shared (partes compartidas entre S, M, L y XL) y renombrar la carpeta local del pack a `sync-v2-l`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor compatible |
|---|---|---|---|---|---|
| Sync-v2-L (este) | no disponible (MoE, pack de 47,59 GB) | no disponible | Pack FITQ v2.0.0 | Qwen Community License 1.0 | Sync-Strata >= 0.3.0 |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors (BF16) | Qwen Community License 1.0 | Transformers, vLLM, TGI |
| Qwen3.8-Flash-Next-GSQ-RCO-GGUF (ISTA-DASLab) | no disponible | no disponible | GGUF | Qwen Community License 1.0 | llama.cpp y derivados |
| Strata (upstream) | no disponible | no disponible | Formato Strata | MIT (motor) | Strata |

La comparativa se limita a variantes del mismo modelo base y al motor del que deriva Sync-Strata; no se dispone de datos de rendimiento ni de parametros para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Formato no estandar: el pack no carga en llama.cpp, Ollama, vLLM, TGI ni Strata upstream; solo funciona con Sync-Strata v0.3.0 o superior.
- Dependencia de un fork pequeno: Sync-Strata es un fork de Strata mantenido por un unico autor (hiruhiru2005); el soporte y la continuidad del proyecto no estan garantizados.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que los fallos esten documentados por la comunidad.
- Requisito de partes compartidas: sin sync-strata/Sync-v2-shared el pack no es funcional; ademas hay que respetar el nombre de carpeta `sync-v2-l`.
- Consumo de memoria elevado: 64 GB de RAM recomendados y un payload de 47,59 GB, lo que excluye GPUs de consumo de 24 GB sin offload no documentado.
- Licencia: Qwen Community License 1.0, con posibles restricciones de uso comercial que deben revisarse en el archivo LICENSE del repositorio antes de desplegar en produccion.
- Ausencia de datos de evaluacion: no hay benchmarks publicados en la informacion disponible, por lo que no puede afirmarse la degradacion de calidad introducida por la cuantizacion a 3,00 bpw.
- Sesgos y alucinaciones: no documentados en la informacion proporcionada; deben asumirse los del modelo base Qwen3.8-Flash-Next.
- Idiomas y contexto: no disponibles en la model card, lo que impide confirmar el soporte multilingue o la ventana efectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sync-strata/Sync-v2-L
- Partes compartidas: https://huggingface.co/sync-strata/Sync-v2-shared
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Motor Strata (upstream): https://github.com/Niko1221/Strata
- GGUF de referencia con mmproj BF16: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Licencia: https://huggingface.co/sync-strata/Sync-v2-L/blob/main/LICENSE
- Checksums: https://huggingface.co/sync-strata/Sync-v2-L/blob/main/SHA256SUMS.txt
