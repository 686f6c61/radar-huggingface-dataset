# Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Abliterated-NVFP4-Basalt es un empaquetado en formato `.basalt` (version 2) del checkpoint abliterado de Qwen4-35B-A3B en cuantizacion NVFP4, publicado por el usuario Shockem. El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce de la nomenclatura del checkpoint. Sobre el se aplica una ablacion de seis matrices al estilo Heretic realizada por satellitedown, que elimina parte del comportamiento de rechazo del modelo original.

El pack no es un checkpoint de pesos al uso: es un fichero unico que integra los expertos enrutados en NVFP4 calibrado, las proyecciones densas en Q6_K/Q8_0, una tabla de n-gramas en Q8_0, un drafter de bloques DFlash 2 de RadixArk, el drafter MTP del propio checkpoint y la torre de vision. Esta pensado para servirse con Basalt, el runtime del mismo autor, sobre GPUs NVIDIA Blackwell.

Su relevancia es doble: por un lado demuestra un flujo de cuantizacion mixta (NVFP4 para expertos, Q6_K/Q8_0 para densas, Q8_0 para n-gramas) orientado a inferencia con decodificacion especulativa; por otro, el caracter abliterado lo hace interesante para investigacion sobre alineamiento y rechazo, aunque con caveats importantes de seguridad y soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atencion GDN y torre de vision; drafter MTP y drafter de bloques DFlash 2 |
| Parametros totales | 35.000 millones (segun nomenclatura del checkpoint base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (segun nomenclatura del checkpoint base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escalas UE4M3 y escalas de matriz FP32) para expertos enrutados; Q6_K y Q8_0 para proyecciones densas; Q8_0 para embeddings, cabeza de salida y tabla de n-gramas; Q2_0 para blobs de expertos del drafter MTP; BF16 para el drafter DFlash 2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | `.basalt` (version 2), fichero unico de 43,005 GiB (46.176.596.687 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos, que incluye proyecciones de salida GDN (probablemente relacionadas con mecanismos de atencion lineal o híbrida) en las capas 24-26 y 36-38. Dispone de torre de vision (`model.visual.*`) y de un drafter MTP (multi-token prediction) propio, lo que indica que el entrenamiento original contemplaba prediccion multi-token y capacidades multimodales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La parte especifica de este pack es el postprocesado. satellitedown aplico una ablacion de seis matrices al estilo Heretic sobre el checkpoint NVFP4 calibrado por Integral-Inference, editando unicamente las seis proyecciones de salida GDN de las capas 24-26 y 36-38 y dejando el resto de tensores intactos. Shockem convirtio despues ese checkpoint a `.basalt` conservando los codigos NVFP4 y las escalas de los expertos, cuantizando las densas a Q6_K (bloques completos de 256 valores) o Q8_0, y convirtiendo la tabla de n-gramas FP8 (128 shards, 160.003.584 filas de 128) a Q8_0. Ademas se anadio el drafter de bloques DFlash 2 de RadixArk (cinco capas, tamano de bloque 8, leyendo las capas objetivo 19, 23, 27, 31 y 35) almacenado en BF16 (754 MiB).

La innovacion principal del pack es la decodificacion especulativa doble: en una sola GPU se usa por defecto el drafter DFlash 2; con varias GPUs se mantiene el MTP como opcion por defecto, y se puede forzar uno u otro con `--drafter dflash2` o `--drafter mtp`. El flag `--spec 0` desactiva la decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Capacidades multimodales de vision a traves de la torre de vision incluida en el pack (`vision/mmproj` y `vision/text_vocab`).
- Prediccion multi-token mediante el drafter MTP del checkpoint, util para decodificacion especulativa.
- Decodificacion especulativa por bloques con DFlash 2, con tamano de bloque 8.
- Comportamiento abliterado: se han eliminado parcialmente las respuestas de rechazo mediante ablacion de seis matrices, lo que cambia el perfil de alineamiento del modelo.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el pack permite comparar el comportamiento del modelo original frente a la version abliterada en las mismas condiciones de cuantizacion, aislando el efecto de la ablacion de seis matrices sobre las respuestas de rechazo.
- Inferencia multimodal en produccion sobre Blackwell: la torre de vision incluida permite procesar imagenes y texto en un unico fichero, simplificando el despliegue en entornos con GPUs NVIDIA Blackwell.
- Servicio de generacion de texto de alto throughput: la combinacion de expertos NVFP4 (16,875 GiB) y decodificacion especulativa con DFlash 2 reduce el coste por token en una sola GPU, adecuado para APIs de generacion a gran escala.
- Despliegue con offloading de expertos: Basalt mantiene en RAM del sistema los expertos que no caben en VRAM, lo que permite servir el modelo en GPUs con menos memoria que los 43 GiB del pack completo.
- Evaluacion de decodificacion especulativa: el pack incluye dos drafters (DFlash 2 y MTP) y permite alternarlos por linea de comandos, lo que lo convierte en un banco de pruebas para medir el impacto de cada estrategia en latencia y aceptacion de tokens.
- Experimentacion con cuantizacion mixta: investigadores pueden estudiar el efecto de NVFP4 en expertos frente a Q6_K/Q8_0 en densas sobre calidad de salida, usando la tabla de n-gramas Q8_0 como referencia.
- Fine-tuning o adaptacion posterior: al estar bajo Apache 2.0 y conservar la estructura del checkpoint base, sirve como punto de partida para ajustes sobre el modelo abliterado, aunque el formato `.basalt` requiere conversion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 43,005 GiB en disco; en inferencia, los expertos NVFP4 suman 16,875 GiB y la seccion `gguf` (mayoritariamente la tabla de n-gramas Q8_0) 23,100 GiB, mas el drafter DFlash 2 (754 MiB), el drafter MTP y la torre de vision. No se dispone de una cifra oficial de VRAM pico.
- GPU recomendadas: NVIDIA Blackwell, unica familia soportada explicitamente por Basalt para este modelo. No se confirma soporte en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el tamano del pack y la dependencia de Blackwell hacen improbable el despliegue en GPUs de consumo sin offloading.
- Opciones de despliegue: Basalt (`basalt serve`), con soporte de offloading de expertos a RAM del sistema. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.basalt`.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash 2 (bloque 8) y MTP esta pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt | 35B totales / 3B activos | no disponible | NVFP4 + Q6_K/Q8_0/Q2_0 | Apache 2.0 | Hugging Face, formato `.basalt` |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | 35B totales / 3B activos | no disponible | NVFP4 | Apache 2.0 (heredada) | Hugging Face, safetensors |
| Integral-Inference/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 calibrado | Apache 2.0 (heredada) | Hugging Face, safetensors |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 (original) | Apache 2.0 | Hugging Face, safetensors |

## Limitaciones y advertencias

- Modelo abliterado: la ablacion de seis matrices elimina parcialmente el comportamiento de rechazo, lo que puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- La ablacion se aplico solo a seis proyecciones de salida GDN en las capas 24-26 y 36-38; el resto de tensores proviene del checkpoint original, por lo que el efecto sobre el comportamiento global puede ser irregular y no esta caracterizado en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; el modelo base y la cuantizacion NVFP4 pueden introducir degradacion adicional no documentada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter abliterado puede entrar en conflicto con politicas de proveedores de nube o plataformas de despliegue.
- Dependencia de un runtime especifico: el formato `.basalt` solo se sirve con Basalt, y el modelo solo esta validado en GPUs NVIDIA Blackwell. La portabilidad a otros stacks es limitada.
- El pack no incluye informacion sobre el template de chat mas alla de heredarlo del checkpoint de satellitedown; conviene verificar su compatibilidad con el runtime antes de desplegar.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la validacion comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Checkpoint fuente abliterado: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Checkpoint NVFP4 calibrado: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt: https://github.com/jesdga95/basalt
