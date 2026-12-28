# sergei23090/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-Russian-Fix-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-Russian-Fix-Basalt es una cuantización empaquetada en formato `.basalt` de la arquitectura mistral5 derivada del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de mezcla de expertos (MoE) con 95.000 millones de parámetros totales y aproximadamente 7.000 millones activos por token. Lo publica el usuario sergei23090 y su propósito principal es servir inferencia de alto rendimiento del modelo Mistral 5 Nano en los motores Basalt y Basalt-Ada en un único archivo de 43,7 GiB (46.908.034.797 bytes).

La peculiaridad del paquete es que incorpora un adaptador LoRA de rango 1, denominado Russian-Fix, fusionado directamente en la cabeza de salida (`output.weight`). Este adaptador corrige fugas de texto no ruso en las respuestas en ruso: palabras sueltas en inglés, caracteres de escrituras ajenas (CJK, hangul, kana, árabe, hebreo, devanagari, tailandés), cirílico no ruso y tokens que mezclan cirílico y latín. El resto de pesos, capas, expertos, embeddings y secciones de servicio del paquete original no han sido modificados.

Es relevante en el momento actual (diciembre de 2026) porque demuestra un flujo de trabajo de cuantización agresiva (IQ3_S) combinada con un parche de idioma en la salida, permitiendo ejecutar un MoE de 95B en una GPU de consumo (RTX 4070 Ti SUPER de 16 GB con 32 GB de RAM) a 8-10 tokens por segundo, con contexto configurable hasta 1.048.576 tokens. El modelo base es de Mistral AI y el paquete redistribuye pesos bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | mistral5 (transformer MoE con bloques de ruteo y MTP) |
| Parámetros totales | 95.000 millones (95B) |
| Parámetros activos | ~7.000 millones (~7B) por token |
| Longitud de contexto | hasta 1.048.576 tokens (probado a 65.536) |
| Tipos de cuantización | GSQ-RCO IQ3_S (expertos ruteados), dense en MXFP8/BF16, cabeza de salida MXFP8 (262.144 × 3072) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | `.basalt` versión 2, arquitectura mistral5; 43,7 GiB |
| Tamaño del repositorio | 46,9 GB |
| Secciones del paquete | experts 34,76 GiB; gguf 8,90 GiB; meta 9,0 MiB; experts.layout 927 bytes; tokenizer 10,8 MiB |
| Tokenizer | Tekken v15 (vocabulario, merges y tipos de token) |
| SHA-256 | a1e727751eb027fb28006fc22d30b9c823b3b26a15f837b72bec3a39cc03e416 |
| MTP | incluido en el paquete |
| Visión | no incluida en esta compilación (pruebas con `--vision off`) |
| Biblioteca | basalt |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) de la familia mistral5, con 95B de parámetros totales y unos 7B activos por token. Los parámetros ruteados (los expertos) se almacenan en formato GSQ-RCO IQ3_S procedente de un GGUF (`NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S.gguf`, 39.965.122.144 bytes), mientras que las proyecciones densas, embeddings, la cabeza de salida y los tensores MTP residen en MXFP8 y BF16 dentro de la sección `gguf` del paquete. La compilación combina ese GGUF con el `mtp.safetensors` oficial de la release Mistral 5 Nano Preview.

La innovación técnica del paquete es un adaptador LoRA de rango 1 fusionado en la cabeza `output.weight`, sin necesidad de cargar un LoRA externo. La cabeza tiene forma 262.144 × 3072 y se almacena en MXFP8. Este adaptador está ajustado específicamente para eliminar fugas no rusas en la salida sin degradar el texto técnico en inglés, las abreviaturas habituales (`API`, `CPU`, `GPU`, `CUDA`, `Python`, `HTML`, `JSON`), los bloques de código ni las fórmulas LaTeX. El adaptador original está disponible por separado en el repositorio `sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA`.

No se dispone, en la información proporcionada, de datos sobre tokens de entrenamiento del modelo base, composición del dataset, ni si se aplicó RLHF o DPO durante el entrenamiento pre-training o post-training. Tampoco hay información sobre innovaciones de atención lineal o decodificación especulativa específicas; el paquete sí incluye bloques MTP (multi-token prediction).

## Capacidades

- Generación de texto en ruso e inglés, con corrección de fugas no rusas en las respuestas en ruso.
- Razónamiento con modo de pensamiento (`thinking` activado en las pruebas, con 72 respuestas de reasoning en el benchmark).
- Generación de código con integridad de bloques de código (verificado en prueba con ejemplo Python).
- Preservación de términos técnicos y abreviaturas en inglés dentro de texto en ruso: `API`, `Python`, `CUDA`, `Transformers`, `llama.cpp`, `vLLM`, `NVIDIA`, `GPU`.
- Preservación de fórmulas matemáticas y comandos LaTeX.
- Contexto largo de hasta 1.048.576 tokens (aunque las pruebas se hicieron a 65.536).
- Soporte de MTP (multi-token prediction), lo que puede acelerar la generación.
- Capacidad de ejecución en GPU de consumo con offload de expertos a SSD/RAM.

No se documentan en la información disponible capacidades explícitas de tool calling, function calling, agentes o visión; la visión no está incluida en esta compilación y las pruebas se hicieron con `--vision off`.

## Casos de uso

- Generación de contenido en ruso para documentación técnica: el paquete mantiene los términos técnicos en inglés y evita fugas de escrituras ajenas en frases en ruso, por lo que es adecuado para redactar manuales y guías de usuario en ruso que necesitan precisión terminológica.
- Atención al cliente en ruso: con ventana de contexto configurable (hasta 1.048.576 tokens, probado a 65.536) puede gestionar conversaciones multi-turno con historial largo, manteniendo consistencia lingüística.
- Generación de código explicada en ruso: los bloques de código se conservan íntegros y no se contaminan con caracteres no rusos, lo que permite generar tutoriales de programación en ruso con ejemplos de Python.
- Evaluación de calidad lingüística en ruso: útil como referencia para probar pipelines de detoxificación de texto o detección de contaminación de escrituras (comparar con el modelo original).
- Despliegue en entornos con VRAM limitada: el paquete está pensado para ejecutarse en una RTX 4070 Ti SUPER de 16 GB con 32 GB de RAM, con offload de parte de los expertos a SSD, por lo que sirve para poner un MoE de 95B a disposición de desarrolladores con hardware de consumo.
- Traducción y adaptación de textos del inglés al ruso manteniendo código, fórmulas y terminología técnica, gracias al adaptador fusionado en la cabeza.
- Prototipado de investigación sobre MoE cuantizados: el paquete permite estudiar el efecto de un parche rank-1 en la cabeza de salida sobre la generación multilingüe de un MoE de 95B.
- Evaluaciones lingüísticas automatizadas: se pueden reproducir pruebas tipo `langleak-bench` con 36 respuestas rusas y controles para medir fugas de escrituras.

## Benchmarks y rendimiento

Se han publicado datos del benchmark `langleak-bench 0.6.0` (`--tier full --langs ru`) ejecutado sobre un paquete `.basalt` MXFP4 con el mismo adaptador fusionado, no sobre esta compilación IQ3_S concreta.

| Métrica | Resultado |
|---|---:|
| script-level o broken | 0 / 36 (IC 95% 0,0–9,7%) |
| + foreign words | 0 / 36 (IC 95% 0,0–9,7%) |
| thread rule | 0 / 36 (IC 95% 0,0–9,7%) |
| controles code / language / names / tools | 6/6, 12/12, 6/6, 12/12 |
| respuestas truncadas por límite de tokens | 0 |
| thinking | ON (72 respuestas con reasoning) |

El servidor se identificó como `basalt 0.11.0` en modo `llama`, con muestreo `temperature 0.7, top_p 0.8, top_k 20, min_p 0`. Solo se probó el ruso; los otros 14 idiomas no se evaluaron. En esta compilación IQ3_S no se realizó una pasada independiente de `langleak-bench`.

Comparativa de fugas en texto libre ruso, datos de la tarjeta del checkpoint BF16 (mismo adaptador v1), 96 prompts en tres grupos de 32, cada prompt ejecutado 16 veces con `temperature 1.0, top_p 1.0, min_p 0.005`:

| Grupo | Respuestas | Original | Russian-Fix | Prompts con fuga: original | Russian-Fix |
|---|---:|---:|---:|---:|---:|
| Textos de trabajo | 512 | 29 (5,7%) | 4 (0,8%) | 16 / 32 | 3 / 32 |
| Cotidianos y creativos | 512 | 36 (7,0%) | 3 (0,6%) | 17 / 32 | 3 / 32 |
| Explicaciones con términos | 512 | 70 (13,7%) | 2 (0,4%) | 26 / 32 | 2 / 32 |
| Total | 1.536 | 135 (8,8%) | 9 (0,6%) | 59 (parcial) | (parcial) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del paquete: 43,7 GiB en disco; el repositorio completo ocupa 46,9 GB. Es necesario almacenamiento SSD para el offload de expertos.
- VRAM estimada: aproximadamente 16 GB de VRAM más 32 GB de RAM del sistema es la configuración reportada como funcional; parte de los expertos se descargan a SSD.
- GPU recomendadas: RTX 4070 Ti SUPER de 16 GB (configuración probada). Con mayor VRAM (A100 80 GB, H100 80 GB) o mayor RAM del sistema se reduce el offload y aumenta el rendimiento.
- Cabe en GPU de consumo: sí, en RTX 4070 Ti SUPER de 16 GB con 32 GB de RAM, con penalización por offload a SSD.
- Rendimiento medido: 8-10 tokens por segundo en RTX 4070 Ti SUPER de 16 GB, 32 GB de RAM, contexto 65.536 y visión desactivada (`--vision off`).
- Opciones de despliegue: servidor Basalt / Basalt-Ada (`bin/basalt.exe serve <archivo>.basalt --host 0.0.0.0 --port 8080 --max-context 65536 --vision off`). No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este formato `.basalt`.
- Contexto máximo configurable: hasta 1.048.576 tokens en el paquete; en la prueba se usó 65.536.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Rendimiento ruso |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B GSQ-RCO IQ3_S Russian-Fix Basalt (este) | 95B totales, ~7B activos (MoE) | hasta 1.048.576 (probado 65.536) | `.basalt` v2, IQ3_S + MXFP8/BF16, 43,7 GiB | Mistral 5 Ecosystem Open-Weight License | 0/36 fugas en `langleak-bench` (MXFP4); 0,6% en texto libre (BF16) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, ~7B activos | no disponible | safetensors GGUF (según release) | Mistral 5 Ecosystem Open-Weight License | 8,8% de fugas en texto libre (135/1.536) |
| sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix (BF16) | 95B totales, ~7B activos | no disponible | BF16 checkpoint | Mistral 5 Ecosystem Open-Weight License | 0,6% de fugas en texto libre (9/1.536) |
| sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA | adaptador LoRA rank 1 | depende del modelo base | LoRA separado | Mistral 5 Ecosystem Open-Weight License | requiere carga externa del adaptador |

Las cifras de "rendimiento ruso" se refieren al porcentaje de respuestas con al menos un carácter no ruso o token mixto cirílico-latino, extraídas de la información proporcionada. No hay benchmarks estándar (MMLU, HumanEval) disponibles para comparar.

## Limitaciones y advertencias

- Solo se ha evaluado en ruso; los otros 14 idiomas que supuestamente soporta el modelo base no se han verificado en esta compilación.
- El benchmark `langleak-bench` se ejecutó sobre un paquete MXFP4, no sobre esta compilación IQ3_S; el rendimiento en IQ3_S puede diferir.
- La cuantización IQ3_S introduce pérdida de precisión frente al BF16; la cabeza de salida se almacena en MXFP8, no en BF16.
- La visión no está incluida en este paquete; las pruebas se hicieron con `--vision off`. Si se necesita visión, hay que usar otra compilación o el modelo base.
- Requiere el motor Basalt / Basalt-Ada (`basalt.exe serve`); no hay soporte documentado para llama.cpp, vLLM, Ollama o TGI directamente sobre este formato.
- Al requerir offload de expertos a SSD en configuraciones con 16 GB de VRAM, la latencia puede ser alta (8-10 tok/s medidos) y depende de la velocidad del SSD y de la RAM del sistema.
- Riesgo de alucinación estándar en modelos de lenguaje; el adaptador Russian-Fix no mitiga errores factuales, solo fugas de idioma/escritura.
- Licencia Mistral 5 Ecosystem Open-Weight License: requiere revisar los términos de uso comercial antes de desplegar en producción, ya que no es una licencia permisiva estándar tipo Apache o MIT.
- El paquete está pensado para uso con temperatura 0.7, top_p 0.8, top_k 20, min_p 0 en las pruebas documentadas; otros parámetros de muestreo no están validados.
- El adaptador Russian-Fix se ha entrenado únicamente para el ruso; su efecto sobre otros idiomas no se ha medido.
- La fusión del LoRA está limitada a la cabeza de salida (`output.weight`); si se modifica esa capa en el futuro, el parche del idioma se perdería.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-IQ3_S-Russian-Fix-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Adaptador LoRA Russian-Fix (repositorio separado): https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA
- Checkpoint BF16 con Russian-Fix: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix
- Repositorio de Basalt / Basalt-Ada (motor de inferencia): no disponible
- Paper o blog técnico de Mistral 5 Nano: no disponible
- Informe de `langleak-bench`: no disponible
