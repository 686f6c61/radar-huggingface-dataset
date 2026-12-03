# Shockem/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt

## Resumen

Shockem/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt es un empaquetado en formato `.basalt` del modelo Qwen3.8-Flash-Next, una variante MoE de la familia Qwen con modificaciones de cuantizacion y "abliteration" (eliminacion de mecanismos de rechazo). El autor, Shockem, no entrena el modelo desde cero: combina expertos cuantizados a IQ3_S procedentes de la ablacion de SC117 sobre los pesos GSQ-RCO de ISTA-DASLab, con secciones auxiliares (MTP, vision, tokenizer y tabla n-gram) extraidas de un pack oficial propio.

El resultado es un unico fichero de 105,7 GiB que integra expertos enrutados a 3 bits (46,84 GiB), una tabla de embeddings n-gram cuantizada a Q8_0 (54,4 GB) y secciones de decodificacion especulativa (MTP) y proyeccion visual. Esta pensado para ejecutarse con el motor Basalt, un fork de Strata, y su interes practico es que permite desplegar un modelo MoE grande con vision y MTP en hardware de consumo agregado (el autor reporta pruebas en 3x RTX 5060 Ti de 16 GB).

El modelo base Qwen3.8-Flash-Next no esta documentado en la informacion proporcionada; los datos de arquitectura, contexto y entrenamiento del modelo original no estan disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer; incluye seccion MTP y proyector de vision |
| Parametros totales | no disponible (el repo ocupa 226,3 GB; el fichero `.basalt` pesa 113.491.281.169 bytes / 105,7 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados IQ3_S (46,84 GiB); tabla n-gram Q8_0; seccion `hc8` en int8; formato `.basalt` version 2 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (el motor Basalt es MIT; los pesos no) |
| Formato de pesos | `.basalt` version 2 (requiere Basalt 0.2.0; rechaza version 1) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen3.8-Flash-Next. La cadena de modificaciones es la siguiente: ISTA-DASLab publica pesos GSQ-RCO (cuantizacion GSQ, arXiv:2604.18556, y RCO, arXiv:2605.00649) en IQ3_S; SC117 transpanta 144 tensores de escritura residual desde un GGUF sin censura sobre esos pesos ya cuantizados, conservando las escalas GSQ. Shockem convierte ese pack con `tools/convert/convert.py --compat-bf16 --sections-from`, copiando del pack oficial las secciones de MTP (drafter auto-destilado), proyector de vision, perfil de expertos y tokenizer. Posteriormente sustituye la tabla n-gram IQ4_NL (26,8 GiB) por la tabla Q8_0 del mismo pack oficial, copiada byte a byte (`per_layer_token_embd.weight`, forma `[160, 320001536]`, 54.400.261.120 bytes, sha256 `e02bf3d7...65e42`).

La migracion a version 2 elimina la seccion `profile` (el motor la aporta en `data/profiles`) y anade la seccion `hc8`, tabla int8 de hiperconexiones que antes se reconstruia en cada arranque. Cada seccion se copio byte a byte con verificacion SHA-256. No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni proceso de RLHF/DPO del modelo base. La innovacion tecnica destacable es la integracion de decodificacion especulativa MTP (aceptacion medida de 0,62 en prosa y 0,65 en codigo) y una tabla n-gram de gran tamano en el mismo fichero.

## Capacidades

- Generacion de texto y codigo: el autor reporta velocidades de decodificacion diferenciadas para prosa (82,5 tok/s) y codigo (94,8 tok/s).
- Razonamiento multi-paso: el harness de prueba supera 14/14 tareas duras en 47 s sobre 3x RTX 5060 Ti.
- Vision: el pack incluye el proyector de vision oficial, por lo que conserva capacidad multimodal de imagen.
- Decodificacion especulativa: seccion MTP integrada con tasa de aceptacion ~0,62-0,65.
- Prefill largo: 1851 tok/s medidos en prefill de 4k tokens.
- "Abliterated": los pesos incorporan la eliminacion de mecanismos de rechazo del transplante SC117 (no evaluado como eval de rechazo segun el autor).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE grande en hardware de consumo agregado: el autor demuestra ejecucion en 3x RTX 5060 Ti de 16 GB con un presupuesto de 37 GiB de expertos en RAM, lo que permite servir el modelo sin GPUs de datacenter.
- Generacion de codigo asistida: la velocidad de decodificacion en codigo (94,8 tok/s) y la aceptacion MTP de 0,65 lo hacen adecuado para autocompletado e integracion en editores o pipelines de CI/CD.
- Procesamiento de documentos con imagenes: la seccion de vision permite extraer informacion de capturas, diagramas o PDF escaneados en flujos de digitalizacion.
- Investigacion sobre alineacion y rechazo: al ser una variante "abliterated", sirve para estudiar el comportamiento del modelo sin mecanismos de rechazo en entornos controlados de evaluacion.
- Inferencia con decodificacion especulativa: el MTP integrado reduce la latencia en generacion larga, util para asistentes conversacionales de baja latencia.
- Experimentacion con cuantizacion extrema: el empaquetado IQ3_S + Q8 n-gram es una referencia para estudiar el impacto de cuantizar expertos a 3 bits manteniendo embeddings de alta precision.
- Servicio local de proposito general con contexto de 4k: el prefill medido (1851 tok/s) permite conversaciones multi-turno con prompts de hasta 4k tokens en estaciones de trabajo.

## Benchmarks y rendimiento

Datos medidos por el autor en una maquina con 3x RTX 5060 Ti 16 GB, Basalt `--spec 8` y presupuesto de 37 GiB de expertos en RAM:

| Metrica | Este pack | IQ3_S oficial (misma maquina) |
|---|---:|---:|
| Expertos solo en fichero | 1,5 GiB (3%) | 1,3 GiB (3%) |
| Harness duro | 14/14 en 47 s | 14/14 |
| Prefill 4k | 1851 tok/s | no disponible |
| Decodificacion prosa | 82,5 tok/s | 83,7 tok/s |
| Decodificacion codigo | 94,8 tok/s | 90,2 tok/s |
| Aceptacion MTP prosa | 0,62 | ~0,61 |
| Aceptacion MTP codigo | 0,65 | ~0,61 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el fichero pesa 105,7 GiB; los expertos enrutados ocupan 46,84 GiB y la tabla n-gram Q8_0 54,4 GB. El autor uso un presupuesto de 37 GiB de expertos en RAM del sistema.
- Configuracion validada: 3x RTX 5060 Ti de 16 GB (48 GB de VRAM agregada) mas RAM del sistema para expertos.
- GPUs recomendadas: no hay datos para A100, H100 o RTX 4090 en la informacion proporcionada; la unica configuracion documentada es la de 3x RTX 5060 Ti.
- Cabe en GPU de consumo: si, en configuracion multi-GPU de consumo con offload de expertos a RAM.
- Motor de despliegue: Basalt 0.2.0 (fork de Strata); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill 4k de 1851 tok/s; decodificacion 82,5 tok/s en prosa y 94,8 tok/s en codigo; harness de 14 tareas en 47 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Shockem) | no disponible | no disponible | IQ3_S + Q8 n-gram | Qwen Community 1.0 | Abliterated, vision, MTP, formato `.basalt` |
| Shockem/Qwen3.8-FN-GSQ-RCO-IQ3_S-Q8PLE-basalt | no disponible | no disponible | IQ3_S + Q8 | Qwen Community 1.0 | Pack oficial previo del mismo autor; base de las secciones copiadas |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible | no disponible | IQ3_S | no disponible | Pesos GSQ-RCO sin ablacion |
| SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF | no disponible | no disponible | IQ3_S | el autor declara Apache-2.0 (discrepancia senalada) | Abliterated sin empaquetar en `.basalt` |

## Limitaciones y advertencias

- La "abliteracion" elimina mecanismos de rechazo; el autor indica explicitamente que no se evaluo como eval de rechazo, por lo que el comportamiento en dominios sensibles es incierto.
- Licencia Qwen Community 1.0: restricciones para uso comercial segun los terminos de dicha licencia; el motor Basalt es MIT pero los pesos no.
- Discrepancia de licencia: la model card de SC117 declara Apache-2.0, lo que el autor considera incompatible con pesos derivados de Qwen.
- Requiere Basalt 0.2.0; rechaza ficheros version 1. No es compatible con llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible.
- El Hub solo muestra GGUF en el selector de descarga; el fichero `.basalt` esta en Files and versions.
- Dependencia de la tabla n-gram Q8_0 de 54,4 GB, que domina el tamano del fichero y la huella de memoria.
- No hay datos publicados de benchmarks estandar, sesgos, alucinacion ni cobertura idiomatica.
- El rendimiento medido corresponde a una unica configuracion de hardware (3x RTX 5060 Ti); no se garantiza en otras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shockem/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-IQ3_S-Q8PLE-Basalt
- Pack oficial previo: https://huggingface.co/Shockem/Qwen3.8-FN-GSQ-RCO-IQ3_S-Q8PLE-basalt
- Expertos abliterated (SC117): https://huggingface.co/SC117/Qwen3.8-Flash-Next-GSQ-RCO-abliterated-GGUF
- Pesos GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Basalt: https://github.com/jesdga95/basalt
- Motor Strata (origen del fork): https://github.com/Niko1221/Strata
- Paper GSQ: arXiv:2604.18556
- Paper RCO: arXiv:2605.00649
