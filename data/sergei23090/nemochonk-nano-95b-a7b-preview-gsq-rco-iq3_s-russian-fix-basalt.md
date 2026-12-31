# sergei23090/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-Russian-Fix-Basalt

## Resumen

NemoChonk Nano 95B A7B Preview GSQ-RCO IQ3_S Russian Fix es un paquete cuantizado en formato `.basalt` (version 2, arquitectura `mistral5`) derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo Mixture-of-Experts de 95 000 millones de parametros totales y aproximadamente 7 000 millones activos por token. Lo publica el usuario `sergei23090` y esta pensado para ejecutarse unicamente con el motor de inferencia Basalt-Ada, un fork de Basalt que admite expertos en cuantizacion mixta IQ.

El paquete aplica cuantizacion GSQ-RCO IQ3_S sobre los expertos enrutados e incorpora un adaptador LoRA de rango 1 («Russian-Fix») fusionado directamente en la matriz de salida `output.weight`. El objetivo del adaptador es eliminar artefactos tipicos de la generacion en ruso (palabras en ingles intercaladas, mezclas de cirilico y latino, caracteres de escrituras ajenas como CJK, hangul, arabe o devanagari) sin alterar terminos tecnicos, bloques de codigo ni formulas LaTeX.

Su relevancia es practica: permite desplegar en hardware de consumo un modelo MoE de 95B con ventana de contexto declarada de hasta 1 048 576 tokens, en un paquete de 46,9 GB, con correcciones especificas para el idioma ruso. El uso esta restringido por la licencia Mistral 5 Ecosystem Open-Weight License y por la incompatibilidad con el Basalt original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (arquitectura `mistral5`, formato `.basalt` v2) |
| Parametros totales | 95B (denominacion del modelo) |
| Parametros activos | ~7B por token (denominacion A7B) |
| Longitud de contexto | Hasta 1 048 576 tokens (validado con 65 536) |
| Tipos de cuantizacion | GSQ-RCO IQ3_S en expertos enrutados (mezcla de IQ3_S, IQ3_XXS, IQ2_XXS, IQ2_S y otros); proyecciones densas y `output.weight` en MXFP8/BF16 |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta `other`) |
| Formato de pesos | `.basalt` version 2 (46 908 034 797 bytes, 43,7 GiB); existe tambien una compilacion GGUF para llama.cpp |

Datos adicionales del paquete: SHA-256 `a1e727751eb027fb28006fc22d30b9c823b3b26a15f837b72bec3a39cc03e416`; tokenizador Tekken v15; bloque MTP incluido; vision no incluida en esta compilacion. Composicion interna: 34,76 GiB de expertos enrutados, 8,90 GiB de secciones densas y `gguf`, 9,0 MiB de metadatos, 927 bytes de `experts.layout` y 10,8 MiB de tokenizador.

## Arquitectura y entrenamiento

El modelo subyacente es un Mixture-of-Experts de tipo transformer con 95B de parametros totales y unos 7B activos por token. El paquete combina dos origenes: los expertos enrutados provienen del fichero `NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S.gguf` (39 965 122 144 bytes) y las secciones densas, los embeddings, la cabeza de salida y los tensores MTP provienen del lanzamiento oficial `mtp.safetensors` de Mistral 5 Nano Preview. La cabeza de salida se almacena en MXFP8 con 262 144 filas de 3072 valores.

Unica modificacion respecto al paquete base: la matriz `output.weight`, donde se ha fusionado un LoRA de rango 1 entrenado especificamente para reducir contaminacion de escrituras y palabras extranjeras en respuestas rusas. El resto de pesos, capas, expertos, embeddings y secciones auxiliares no se han tocado. Incluye bloque MTP (multi-token prediction) para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto en ruso e ingles con correccion tipografica y de escritura mejorada en ruso.
- Razonamiento multi-paso con modo thinking activado (el autor reporta 72 respuestas con razonamiento en su bateria de pruebas).
- Generacion de codigo, preservando bloques de codigo completos y sin corromperlos al generar en ruso.
- Preservacion de terminos tecnicos y abreviaturas (API, CPU, GPU, CUDA, Python, HTML, JSON, Transformers, llama.cpp, vLLM, NVIDIA).
- Preservacion de formulas y comandos LaTeX.
- Decodificacion especulativa mediante bloque MTP incluido en el paquete.
- Contexto largo declarado de hasta 1 048 576 tokens (probado con 65 536).
- Vision: no incluida en esta compilacion (la validacion se realizo con `--vision off`).
- Tool calling y function calling: no se detallan en la informacion disponible.

## Casos de uso

- Asistencia tecnica en ruso: atencion de conversaciones multi-turno con documentacion extensa gracias a la ventana de contexto declarada de hasta 1 048 576 tokens, sin la deriva tipica de mezcla de alfabetos.
- Documentacion tecnica bilingue ruso-ingles: redaccion de guias que deban mantener terminos tecnicos en ingles y bloques de codigo intactos mientras el texto explicativo permanece en ruso.
- Revision de codigo con explicaciones en ruso: generacion de explicaciones y comentarios en ruso junto a fragmentos de codigo preservados integros.
- Traduccion tecnica EN-to-RU: aprovechando la retencion verificada de terminologia tecnica en ingles y la supresion de escrituras ajenas.
- Procesamiento de normativa y manuales extensos: carga de documentos largos dentro del contexto y consultas con respuestas consistentes en escritura.
- Investigacion comparativa de cuantizaciones: uso del paquete como referencia para evaluar cuantizacion mixed-IQ (IQ3_S, IQ3_XXS, IQ2_XXS, IQ2_S) frente a esquemas MXFP4 equivalentes.
- Entornos locales con GPU de consumo: despliegue en equipos con 16 GB de VRAM y 32 GB de RAM mediante el fork Basalt-Ada, con offload parcial de expertos a SSD y unos 8-10 tokens por segundo.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Script-level o broken | 0 / 36 (IC 95%: 0,0-9,7%) | `langleak-bench 0.6.0`, `--tier full --langs ru` |
| Palabras extranjeras | 0 / 36 (IC 95%: 0,0-9,7%) | Mismo banco |
| Regla de hilo (thread rule) | 0 / 36 (IC 95%: 0,0-9,7%) | Mismo banco |
| Controles code | 6 / 6 | Mismo banco |
| Controles language | 12 / 12 | Mismo banco |
| Controles names | 6 / 6 | Mismo banco |
| Controles tools | 12 / 12 | Mismo banco |
| Respuestas truncadas | 0 | Mismo banco |
| Modo thinking | Activado | 72 respuestas con razonamiento |
| Tasa de generacion medida | ~8-10 tokens/s | RTX 4070 Ti SUPER 16 GB, 32 GB RAM, contexto 65 536, expertos parcialmente en SSD |

Nota importante: los resultados de langleak-bench se obtuvieron sobre el paquete MXFP4 con el mismo adaptador fusionado, no sobre este paquete IQ3_S concreto. Solo se evaluo el idioma ruso; los otros 14 idiomas del banco no se probaron. El servidor se identifico como `basalt 0.11.0` en modo `llama`, con muestreo `temperature 0.7` y `top_p` (valor truncado en la model card).

## Requisitos de hardware

- VRAM: el paquete completo ocupa 43,7 GiB, por lo que no cabe integro en GPU de consumo.
- Configuracion minima validada por el autor: RTX 4070 Ti SUPER de 16 GB, 32 GB de RAM del sistema, con parte de los expertos en SSD, manteniendo un contexto de 65 536.
- Recomendable: GPU profesional o de generacion anterior con memoria agregada (por estado del arte de la arquitectura, GPUs con 48-80 GB de VRAM permitirian cargar muchos mas expertos, aunque no hay mediciones publicadas en la informacion disponible).
- Encaje en GPU de consumo: si, con offload de expertos a RAM y SSD; valida en RTX 4070 Ti SUPER 16 GB con el rendimiento anteriormente indicado.
- Motor de inferencia: exclusivamente el fork Basalt-Ada (https://github.com/KurrynDev13/Basalt-Ada); el Basalt original v0.12.0 y posteriores rechazan este paquete en `mistral5` porque solo aceptan expertos MXFP4.
- Alternativas segun el autor: paquete MXFP4 (`Mistral-5-Nano-Preview-MXFP4-Russian-Fix-Basalt`) para Basalt original, o compilacion GGUF para llama.cpp.
- Comando de arranque: `bin/basalt.exe serve NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-ru-fix.basalt --host 0.0.0.0 --port 8080 --max-context 65536 --vision off`.
- Latencia y throughput: ~8-10 tokens/s en la configuracion descrita; el autor indica mayor velocidad con mas VRAM o mas RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / libreria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview GSQ-RCO IQ3_S Russian Fix | 95B totales, ~7B activos | Hasta 1 048 576 (validado 65 536) | `.basalt` v2, motor Basalt-Ada | Mistral 5 Ecosystem Open-Weight License | Hugging Face, requiere fork |
| Mistral-5-Nano-Preview-MXFP4-Russian-Fix-Basalt | 95B / ~7B activos | No disponible | `.basalt`, expertos MXFP4 | Mistral 5 Ecosystem Open-Weight License | Hugging Face, compatible con Basalt original v0.12.0+ |
| NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S (GGUF) | 95B / ~7B activos | No disponible | GGUF (39,97 GB) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, compatible con llama.cpp |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B / ~7B activos | No disponible | Safetensors | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

No se han publicado resultados comparativos de benchmarks frente a estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: el paquete solo carga en el fork Basalt-Ada. El Basalt original v0.12.0 y versiones superiores lo rechazan en `mistral5` al solo aceptar expertos MXFP4.
- Compilacion sin vision: las capacidades multimodales del modelo base no estan disponibles en este paquete.
- Correccion limitada al ruso: el adaptador Russian-Fix solo actua sobre respuestas en ruso; el comportamiento en los otros 14 idiomas del banco no ha sido evaluado.
- Riesgo de alucinacion: no se han publicado metricas de fidelidad factual ni de tasa de alucinacion en la informacion disponible. El modelo conserva el riesgo propio de un MoE de 95B en cuantizacion de 3 bits, que puede degradar razonamiento complejo.
- Evaluacion parcial: los resultados de langleak-bench proceden del paquete MXFP4 con el mismo adaptador, no de este IQ3_S; extrapolar resultados requiere cautela.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License (`other`) puede imponer condiciones al uso comercial; se recomienda leer `LICENSE.md` antes de produccion. El paquete es redistribuido por un tercero no oficial.
- Rendimiento dependiente del hardware: el rendimiento de 8-10 tokens/s se obtuvo con expertos parcialmente en SSD; sin SSD NVMe o sin suficiente RAM el rendimiento puede degradarse drasticamente.
- Repositorio de terceros: 10 122 descargas y 1 like en el momento de la consulta; se recomienda verificar la integridad del fichero mediante el SHA-256 publicado antes de desplegar.
- Etiquetas think: la model card no detalla el formato de las etiquetas think del modelo base; conviene consultarla antes de integrar en pipelines que parseen respuestas razonadas.

## Enlaces

- Hugging Face: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-Russian-Fix-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- LoRA original Russian-Fix: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA
- Paquete MXFP4 para Basalt original: https://huggingface.co/sergei23090/Mistral-5-Nano-Preview-MXFP4-Russian-Fix-Basalt
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
