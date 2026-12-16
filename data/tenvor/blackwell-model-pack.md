# Tenvor/Blackwell-Model-Pack

## Resumen

Blackwell-Model-Pack es un repositorio de Tenvor que contiene un paquete de modelo en formato Basalt (`.basalt`), un formato de fichero unico orientado al motor Tenvor Blackwell Engine, un fork de Basalt v0.7.3 optimizado para tarjetas NVIDIA de la serie 50. El paquete concreto disponible es `Qwen4-35B-A3B-UD-Q3_K_XL.basalt`, es decir, la cuantizacion `UD-Q3_K_XL` de Unsloth del modelo Qwen4-35B-A3B de Qwen, convertida al formato Basalt.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura `35B-A3B`. La innovacion principal del paquete es el formato: incluye secciones que el GGUF original no transporta (entre ellas un drafter de decodificacion especulativa, DFlash 2) copiadas de un pack NVFP4 publico del autor jesdga. El repositorio tiene 33,1 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia es acotada: se trata de un empaquetado de terceros para un motor concreto (Blackwell Engine) y no de un modelo nuevo. Resulta util para quien quiera ejecutar Qwen4-35B-A3B en GPUs NVIDIA serie 50 con decodificacion especulativa integrada, pero no anade capacidades propias mas alla del formato y del drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun nomenclatura del modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (deducido de la nomenclatura del modelo base) |
| Parametros activos | 3B (deducido de la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q3_K_XL (GGUF de Unsloth convertido a Basalt); el pack donante usa NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (base y cuantizacion); motor Basalt MIT; drafter Apache-2.0 |
| Formato de pesos | Basalt pack (`.basalt`, fichero unico de 33.063.524.008 bytes) |
| SHA-256 del fichero | `c43f2fb03037c8ecbc418df57f9b103b95d8f7422dd2c39955c04ebaf7ea7c95` |
| Libreria | basalt |
| Tamano del repositorio | 33,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Revision Unsloth de origen | `9bf175881f7277a5721b020e78d42b0983b07cb1` |
| Revision del pack donante | `fde27ca96fb02865c677d689a453ae23e826ddfb` |
| Revision del conversor | `562ba2a8098bbc88e5d4857d9dfc4b8d6cebd2bf` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del modelo base Qwen4-35B-A3B en la documentacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de empaquetado: se parte de la cuantizacion `UD-Q3_K_XL` de Unsloth en GGUF, se convierte al layout Basalt mediante el conversor upstream con la opcion `--compat-bf16`, y se completan con `--sections-from` las secciones que el GGUF no transporta, incluido el drafter, tomadas del pack NVFP4 publico `jesdga/Qwen4-35B-A3B-Basalt`.

La innovacion tecnica destacable es la inclusion del drafter DFlash 2 (atribuido a RadixArk, Apache-2.0), que habilita decodificacion especulativa dentro del motor Blackwell Engine. El paquete esta pensado para el fork de Basalt v0.7.3 que Tenvor mantiene para GPUs NVIDIA serie 50. El motor verifica la integridad del fichero por secciones tras la descarga anonima por revision fijada.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, sin detalle documentado en la informacion disponible.
- Codigo y matematicas: no disponible de forma explicita en la documentacion del pack.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio figura como no disponible).
- Decodificacion especulativa: si, mediante el drafter DFlash 2 incluido en el pack.
- Vision, audio u otras modalidades: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Inferencia local en GPUs NVIDIA serie 50: el pack esta disenado para el Tenvor Blackwell Engine, un fork de Basalt v0.7.3 para estas tarjetas, por lo que permite cargar Qwen4-35B-A3B en un unico fichero `.basalt` sin gestionar shards GGUF por separado.
- Aceleracion por decodificacion especulativa: al incluir el drafter DFlash 2, el pack es adecuado para escenarios de generacion interactiva donde la latencia por token es critica, siempre que el motor soporte el drafter.
- Despliegue con verificacion de integridad: el SHA-256 publicado y la comprobacion por secciones permiten pipelines de descarga anonima por revision fijada con verificacion criptografica, util en entornos de produccion con requisitos de cadena de suministro.
- Evaluacion comparativa de formatos: sirve para comparar el rendimiento de Basalt frente a GGUF o NVFP4 con el mismo modelo base, al existir un pack NVFP4 publico del mismo autor donante.
- Prototipado de agentes sobre MoE de 35B: con 3B de parametros activos, el modelo base es candidato para cargas de agentes con requisitos de throughput moderados, aunque las capacidades concretas de tool calling no estan documentadas en este pack.
- Integracion en flujos de investigacion sobre cuantizacion: el repositorio documenta las revisiones exactas del modelo Unsloth, del conversor y del pack donante, lo que facilita reproducir el proceso de conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 33,06 GB, por lo que la inferencia requiere al menos esa cantidad de memoria de GPU mas el overhead del runtime; no se proporciona una cifra oficial.
- GPU recomendadas: NVIDIA serie 50 (el motor esta modificado especificamente para estas tarjetas); no se detallan modelos concretos.
- Cabe en GPU consumer: si, en tarjetas NVIDIA serie 50 con 32 GB o mas de VRAM, dado el tamano del fichero; no hay confirmacion oficial.
- Opciones de despliegue: Tenvor Blackwell Engine (fork de Basalt v0.7.3); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el pack incluye un drafter de decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo / pack | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Tenvor Blackwell-Model-Pack (Qwen4-35B-A3B UD-Q3_K_XL) | 35B totales / 3B activos | no disponible | Basalt (`.basalt`) | Apache-2.0 | Incluye drafter DFlash 2; motor Blackwell Engine |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | Basalt con NVFP4 | no disponible en la informacion | Pack donante publico de secciones y drafter |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | pesos originales | Apache-2.0 | Modelo base oficial |
| Unsloth Qwen4-35B-A3B UD-Q3_K_XL | 35B totales / 3B activos | no disponible | GGUF | Apache-2.0 | Cuantizacion de origen del pack |

## Limitaciones y advertencias

- Es un empaquetado de terceros, no un modelo nuevo: las capacidades reales dependen integramente de Qwen4-35B-A3B.
- El motor esta modificado por Tenvor Compute LLC y no cuenta con el respaldo del autor de Basalt; el propio repositorio lo indica explicitamente.
- El repositorio figura como privado hasta el lanzamiento en la model card, y no tiene descargas ni likes en el momento de la consulta.
- Compatibilidad limitada: el formato `.basalt` y el motor Blackwell Engine restringen el uso a ese ecosistema; no se documenta soporte en vLLM, llama.cpp u otros runtimes.
- La cuantizacion Q3 puede degradar la calidad frente a pesos originales o cuantizaciones de mayor precision; no se publican evaluaciones que lo cuantifiquen.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto del modelo base en la documentacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; el motor Basalt es MIT y exige conservar el aviso de copyright; el drafter es Apache-2.0 segun la tarjeta del donante.
- El fichero debe verificarse con `sha256sum` antes de su uso; la integridad por secciones depende de que el worker respete la revision fijada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tenvor/Blackwell-Model-Pack
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack donante NVFP4: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Cuantizacion Unsloth de origen: no disponible (revision `9bf175881f7277a5721b020e78d42b0983b07cb1`)
- Proyecto Basalt: no disponible
- Paper, blog o demo: no disponible
