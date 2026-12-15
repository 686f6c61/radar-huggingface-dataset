# ThinkOff/Qwen4-35B-A3B-NVFP4-MTP-Dec8

## Resumen

ThinkOff/Qwen4-35B-A3B-NVFP4-MTP-Dec8 es un paquete de tres archivos que actualiza la cabeza de prediccion multi-token (MTP) de la cuantizacion NVFP4 de Qwen4-35B-A3B publicada por RadixArk, incorporando la revision del checkpoint base de Qwen del 8 de diciembre de 2026. No es un modelo completo: el resto de pesos debe descargarse de RadixArk/Qwen4-35B-A3B-NVFP4 (revision `7d83fac3c8f038eebf69d6373e332853fb5001a7`), y estos tres ficheros sustituyen a dos shards y anaden un fichero extra con los expertos de la capa MTP cuantizados a NVFP4.

El modelo subyacente, Qwen4-35B-A3B, es un transformer MoE de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce de la nomenclatura A3B. La relevancia de este paquete es practica: mejora la decodificacion especulativa basada en MTP, pasando de aceptar aproximadamente 2,9 tokens por ciclo de verificacion a unos 5,0 en un prompt de codigo de 59 tokens con profundidad 5, con los mismos tokens de salida.

La cuantizacion NVFP4 reduce el peso en disco del repo a 6,9 GB, lo que permite ejecutar el modelo y su cabeza de draft en un telefono (el autor reporta unos 35 tokens/s en un iPhone con la app LocalFrontier y el motor TensorFold). La licencia es Apache 2.0, igual que los originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza de prediccion multi-token (MTP) para decodificacion especulativa |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos del cuerpo y expertos de la capa MTP); tensores `mtp.*` en BF16 en los shards |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards en el modelo base; este repo aporta 2 shards modificados y 1 fichero adicional) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Qwen con 35B parametros totales y 3B activos. Sobre el se anade una cabeza MTP (multi-token prediction) que actua como modelo draft en decodificacion especulativa: propone varios tokens por paso y el modelo principal los verifica en paralelo. La cuantizacion NVFP4 de RadixArk se realizo con NVIDIA Model Optimizer y comprime los pesos a 4 bits en formato de punto flotante NVFP4.

Este repositorio no entrena nada nuevo: sustituye los 31 tensores `mtp.*` en BF16 de los shards 10 y 11 de RadixArk por los mismos tensores (mismos nombres, formas, dtypes y offsets) procedentes del checkpoint actualizado de Qwen del 8 de diciembre de 2026, de modo que `model.safetensors.index.json` sigue siendo valido. Ademas, extrae los pesos de los expertos enrutados de la capa MTP y los cuantiza a NVFP4 en `mtp_experts_nvfp4.safetensors` (453.266.984 bytes) para que la cabeza de draft quepa en memoria de un telefono. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto autoregresiva con el modelo base Qwen4-35B-A3B (capacidades concretas de razonamiento, codigo o matematicas no detalladas en la informacion disponible).
- Decodificacion especulativa acelerada mediante la cabeza MTP actualizada: aceptacion de aproximadamente 5,0 tokens por ciclo de verificacion frente a 2,9 con la cabeza anterior, en un prompt de codigo de 59 tokens y profundidad 5.
- Ejecucion en dispositivo (telefono) con el motor TensorFold y las apps LocalFrontier para iPhone y Android, con unos 35 tokens/s redactando 3 tokens por paso.
- Compatibilidad drop-in con la cuantizacion NVFP4 de RadixArk: los ficheros sustituyen a los shards existentes sin cambiar el indexado.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en movil: las apps LocalFrontier para iPhone y Android descargan estos tres ficheros junto al resto del modelo NVFP4 de RadixArk y ejecutan Qwen4-35B-A3B integramente en el telefono con TensorFold, logrando unos 35 tokens/s gracias a la cabeza MTP cuantizada a NVFP4.
- Aceleracion de generacion de codigo en dispositivo: con un prompt de codigo de 59 tokens y profundidad 5, la nueva cabeza MTP acepta unos 5,0 tokens por ciclo de verificacion, lo que reduce el numero de pasos del modelo principal para producir la misma salida.
- Despliegue en servidores con GPU Blackwell o compatible con NVFP4: sustituyendo los dos shards de RadixArk por los de este repo se obtiene la misma cuantizacion NVFP4 con la cabeza MTP actualizada, sin tocar el resto de la configuracion.
- Prototipado de decodificacion especulativa: util para investigadores que quieran medir tasas de aceptacion de MTP con distintos prompts y profundidades de draft, comparando la cabeza antigua (2,9 tokens/ciclo) con la nueva (5,0 tokens/ciclo).
- Integracion en pipelines existentes de RadixArk: al conservarse nombres, formas y offsets de los tensores `mtp.*` y el `model.safetensors.index.json`, el reemplazo de ficheros no requiere cambios en el codigo de carga.
- Evaluacion de cuantizacion de cabezas de draft: el fichero `mtp_experts_nvfp4.safetensors` sirve como referencia de como cuantizar a NVFP4 los expertos enrutados de una capa MTP para entornos con memoria muy limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la tasa de aceptacion de la decodificacion especulativa:

| Metrica | Cabeza MTP anterior | Cabeza MTP actualizada |
|---|---|---|
| Tokens aceptados por ciclo de verificacion (prompt de codigo de 59 tokens, profundidad 5) | ~2,9 | ~5,0 |
| Throughput en iPhone (draft de 3 tokens por paso, LocalFrontier) | no disponible | ~35 tokens/s |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 6,9 GB en disco (dos shards de 4,78 GB y 1,62 GB mas el fichero de expertos MTP de 0,45 GB); el modelo completo NVFP4 de RadixArk debe sumarse a estos ficheros, pero el tamano total no se detalla en la informacion disponible.
- GPU recomendadas: no disponible; NVFP4 es un formato de NVIDIA orientado a GPUs Blackwell, aunque la informacion proporcionada no confirma requisitos concretos.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Cabe en telefono: si, segun el autor, en iPhone con la app LocalFrontier y el motor TensorFold, a unos 35 tokens/s.
- Opciones de despliegue: apps LocalFrontier (iPhone y Android) con TensorFold; para otros entornos, cargar la revision de RadixArk y sustituir los dos shards por los de este repo. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: ~35 tokens/s en el dispositivo de prueba iPhone del autor con draft de 3 tokens por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ThinkOff/Qwen4-35B-A3B-NVFP4-MTP-Dec8 | 35B totales / 3B activos | no disponible | NVFP4 + MTP en BF16/NVFP4 | Apache 2.0 | Solo 3 ficheros; requiere RadixArk como base |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 | Modelo completo cuantizado; cabeza MTP anterior (acepta ~2,9 tokens/ciclo) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 (checkpoint original) | Apache 2.0 | Checkpoint oficial con la actualizacion MTP del 8 de diciembre de 2026 |

## Limitaciones y advertencias

- No es un modelo autonomo: sin descargar la revision `7d83fac3c8f038eebf69d6373e332853fb5001a7` de RadixArk/Qwen4-35B-A3B-NVFP4 y colocar los tres ficheros en la misma carpeta, el modelo no carga.
- Solo se han modificado los tensores `mtp.*`; cualquier mejora o regresion del modelo base o de la cuantizacion NVFP4 de RadixArk no esta incluida.
- Los datos de rendimiento (~5,0 tokens aceptados por ciclo, ~35 tokens/s en iPhone) provienen del autor y de un unico prompt de codigo de 59 tokens con profundidad 5; no hay evaluacion exhaustiva publicada.
- La cuantizacion NVFP4 puede degradar la calidad respecto al checkpoint BF16 original; no se aportan mediciones de perplexity ni benchmarks en la informacion disponible.
- Sesgos conocidos, riesgo de alucinacion, idiomas soportados y longitud de contexto: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero RadixArk declara que no es propietario ni desarrollador del modelo original; conviene revisar tambien los terminos de Qwen para el modelo base.
- ThinkOff solo ha combinado y recuantizado la actualizacion MTP de Qwen; no ha realizado entrenamiento adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThinkOff/Qwen4-35B-A3B-NVFP4-MTP-Dec8
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Apps LocalFrontier: https://localfrontier.app
