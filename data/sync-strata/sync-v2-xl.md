# sync-strata/Sync-v2-XL

## Resumen

Sync-v2-XL es una repack cuantizada del modelo Qwen3.8-Flash-Next, publicada por el usuario sync-strata en Hugging Face. No es un modelo nuevo ni un fine-tune: es una recuantizacion de los pesos del modelo base de Qwen mediante el codec FITQ v2.0.0 a 4,00 bits por peso (bpw), con el objetivo de permitir la inferencia en una sola GPU de consumo. El paquete ocupa 62,69 GB en el repositorio y esta disenado para cargarse con el motor Sync-Strata v0.3.0 o posterior, un fork de Strata.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion experimental con cero descargas y cero likes en el momento de la consulta, orientado a un motor concreto y no compatible con llama.cpp ni con Strata upstream. Su interes tecnico radica en el esquema de cuantizacion (bloques A8 de tamano 128, fila de escala en FP32, rotacion Hadamard) y en la gestion de un fichero de expertos de 60,40 GB partido en dos mitades por el limite de 50 GB por fichero de Hugging Face.

El modelo base es de arquitectura MoE (mezcla de expertos), segun las etiquetas del repositorio. No se dispone de datos sobre numero de parametros, contexto, idiomas ni benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun etiquetas del repositorio; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ v2.0.0 (codec `fitq2-v200`), 4,00 bpw, `srow_dtype=fp32`, `a8_block_size=128`; pesos densos en BF16 y tabla densa suplementaria no cuantizada |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | Pack propietario de Sync-Strata (`dense.bin`, `dense_nq.bin`, `experts.v3.bin` partido en `part00` y `part01`); no es GGUF y no carga en llama.cpp |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una recuantizacion del modelo base Qwen/Qwen3.8-Flash-Next, marcado en metadatos como `base_model_relation: quantized`. La arquitectura subyacente es MoE, aunque la model card no detalla el numero de expertos, la dimension del modelo ni el regimen de enrutamiento.

La innovacion tecnica del pack es el codec FITQ v2.0.0: cuantizacion a 4,00 bpw con escala por fila en FP32 (`srow_dtype=fp32`), bloques A8 de 128 elementos (`a8_block_size=128`), rotacion Hadamard (metadatos en `hadamard.txt`) y una tabla por experto de anchos de bit y libros de codigo (`experts_k.txt`). Los pesos densos se almacenan aparte en `dense.bin` (1,43 GiB) y `dense_nq.bin` (720,55 MiB), con indices en `index.txt` y una tabla de compatibilidad BF16 en `compat-bf16.json`. El fichero de expertos enrutados `experts.v3.bin` mide 60.397.891.584 bytes (56,25 GiB) y se parte en dos mitades de 30.000.000.000 y 30.397.891.584 bytes con offsets y SHA-256 documentados en `experts.v3.bin.parts.json`.

## Capacidades

Las capacidades heredadas del modelo base no estan documentadas en la informacion disponible. Lo unico verificable es lo siguiente:

- Inferencia de un modelo MoE cuantizado a 4,00 bpw mediante el motor Sync-Strata v0.3.0 o posterior.
- Carga de pesos densos y de expertos enrutados desde un pack local con nombre de carpeta `sync-v2-xl`.
- Reutilizacion de las partes compartidas `sync-strata/Sync-v2-shared` entre las variantes S, M, L y XL.
- Posible soporte multimodal si se anade el mmproj BF16 opcional de `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF`, citado en la model card como parte compartida opcional.
- Tool calling, razonamiento multi-paso, capacidades multilingues, modo thinking, vision o audio: no disponible.

## Casos de uso

- Inferencia local en una sola GPU de consumo: el pack esta disenado explicitamente para ejecutar el modelo base en un unico acelerador consumer, con 64-96 GB de RAM recomendados y un payload de 62,69 GB. Es el escenario principal del artefacto.
- Despliegue en estaciones de trabajo con memoria unificada: equipos con 64-96 GB de RAM compartida entre CPU y GPU pueden cargar el pack completo y servir peticiones mediante Sync-Strata, sin depender de llama.cpp.
- Evaluacion de esquemas de cuantizacion de bajo ancho de bit: investigadores que comparan FITQ v2.0.0 a 4,00 bpw frente a GGUF Q4 o GSQ pueden usar este pack como referencia reproducible, con SHA-256 completos en `SHA256SUMS.txt`.
- Reensamblado y verificacion de integridad en pipelines de datos: el repositorio documenta comandos de concatenacion y comprobacion de checksums en Linux, Windows y Python, utiles como caso de prueba de descarga y verificacion de artefactos grandes.
- Pruebas de compatibilidad de motores: sirve para validar que una version concreta de Sync-Strata (>= 0.3.0) carga correctamente `MANIFEST.json`, `compat-bf16.json` y el indice de tensores, y para comprobar que llama.cpp y Strata upstream rechazan el pack.
- Experimentacion con rotacion Hadamard y escalas por fila: el pack expone metadatos de rotacion (`hadamard.txt`) y de codec (`fitq_pack_meta.json`), lo que permite estudiar el efecto de estas tecnicas sobre la calidad de la cuantizacion.
- Uso multimodal opcional: si se incorpora el mmproj BF16 de las partes compartidas, el pack puede alimentar tareas de vision, aunque no hay documentacion que confirme el soporte efectivo en este artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas de perplejidad, y tampoco se han encontrado datos de latencia o throughput.

## Requisitos de hardware

- RAM recomendada por el autor: 64-96 GB.
- Tamano del repositorio: 62,69 GB (58,39 GiB) de payload total; el fichero de expertos reensamblado ocupa 56,25 GiB.
- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que el pack esta pensado para una sola GPU de consumo, pero no especifica el modelo ni la VRAM necesaria.
- GPU recomendadas: no disponibles. El autor solo menciona "single consumer GPU".
- Cabe en GPU de consumo: si, segun la model card, aunque sin modelo concreto indicado.
- Opciones de despliegue: Sync-Strata v0.3.0 o posterior, con las partes compartidas `sync-strata/Sync-v2-shared`. No es compatible con llama.cpp ni con Strata upstream.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Sync-v2-XL | no disponible (MoE) | no disponible | Pack FITQ v2.0.0 | Qwen Community License 1.0 | Solo Sync-Strata >= 0.3.0 |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | Pesos originales del modelo base | Qwen Community License 1.0 | Ecosistema Qwen |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible | no disponible | GGUF (GSQ-RCO) | no disponible | llama.cpp y derivados |
| Strata upstream (Niko1221/Strata) | no aplica (motor) | no aplica | Motor de inferencia | MIT | No carga este pack |

La comparativa se limita a lo que aparece citado en la model card; no hay datos de rendimiento ni de parametros para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un GGUF: no carga en llama.cpp ni en Strata upstream, solo en Sync-Strata v0.3.0 o posterior.
- Requiere descargar las partes compartidas `sync-strata/Sync-v2-shared`; sin ellas el pack no es utilizable.
- El fichero `experts.v3.bin` esta partido en dos mitades y debe reensamblarse y verificarse con SHA-256 antes de usarlo; un reensamblado incorrecto invalida la carga.
- Consumo de RAM elevado: 64-96 GB recomendados, por encima de muchas configuraciones de escritorio.
- Licencia Qwen Community License 1.0: no es una licencia permisiva tipo MIT o Apache; conviene revisar sus terminos antes de uso comercial.
- Artefacto experimental con cero descargas y cero likes en el momento de la consulta; no hay evidencia publica de validacion por terceros.
- No hay datos de sesgos, alucinacion, idiomas soportados ni calidad tras la cuantizacion a 4,00 bpw.
- El soporte multimodal depende de un mmproj BF16 externo y opcional, no incluido en este repositorio.
- El proyecto depende de un fork comunitario (Sync-Strata) cuyo mantenimiento y soporte no estan garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sync-strata/Sync-v2-XL
- Partes compartidas: https://huggingface.co/sync-strata/Sync-v2-shared
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- mmproj BF16 opcional (GGUF GSQ-RCO): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Motor Strata upstream: https://github.com/Niko1221/Strata
- Licencia: https://huggingface.co/sync-strata/Sync-v2-XL/blob/main/LICENSE
- Checksums: https://huggingface.co/sync-strata/Sync-v2-XL/blob/main/SHA256SUMS.txt
- Manifiesto de particion: https://huggingface.co/sync-strata/Sync-v2-XL/blob/main/experts.v3.bin.parts.json
