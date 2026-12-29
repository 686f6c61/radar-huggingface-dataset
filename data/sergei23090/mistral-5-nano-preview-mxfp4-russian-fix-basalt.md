# sergei23090/Mistral-5-Nano-Preview-MXFP4-Russian-Fix-Basalt

## Resumen
Mistral 5 Nano Preview MXFP4 Russian Fix para Basalt es un paquete cuantizado en formato `.basalt` (versión 2, arquitectura `mistral5`) derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo MoE de 95.000 millones de parámetros totales y unos 7.000 millones activos por token. Lo publica el usuario `sergei23090` y su rasgo diferencial es una corrección lingüística del ruso: sobre el paquete `Mistral-5-Nano-Preview-MXFP4.basalt` de `jesdga/Mistral-5-Nano-Basalt` se ha incrustado en la matriz `output.weight` una LoRA rank-1 que elimina fugas de palabras en inglés, mezclas cirílico-latinas y caracteres de alfabetos ajenos (CJK, hangul, kana, árabe, persa, hebreo, devanagari, tailandés) en las respuestas en ruso.

El paquete completo ocupa 55,15 GiB (59.214.119.810 bytes) y mantiene el contexto anunciado de hasta 1.048.576 tokens, el bloque MTP para decodificación especulativa y los componentes de visión del paquete original. La cuantización se reparte así: expertos enrutados MXFP4 (46,22 GiB), proyecciones densas, embeddings y cabeza de salida en MXFP8/BF16 (8,90 GiB), tokenizador Tekken v15 y metadatos.

Es relevante para desarrolladores e investigadores que trabajen en ruso con modelos MoE de escala grande y quieran un artefacto listo para el motor Basalt (0.9.0 o superior) sin tener que ensamblar y fusionar un adaptador por separado, aunque con una dependencia fuerte: el formato `.basalt` es propietario de ese motor y no equivalente a GGUF o safetensors estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE `mistral5`, con bloque MTP y componentes de vision (segun la model card del paquete) |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | ~7B (~7.000 millones) por token (MoE A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (en el ejemplo de arranque se sugiere `--max-context 65536` para uso textual) |
| Tipos de cuantizacion | Expertos enrutados MXFP4; proyecciones densas y cabeza de salida MXFP8; embeddings BF16 |
| Idiomas soportados | ruso y ingles declarados; la correccion se ha probado solo en ruso |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `license: other`) |
| Formato de pesos | `.basalt` version 2 (arquitectura `mistral5`), nombre de fichero `Mistral-5-Nano-Preview-MXFP4-ru-fix.basalt` |

## Arquitectura y entrenamiento
Se trata de una variante MoE de la familia Mistral con 95B de parametros totales y aproximadamente 7B activos por token, empaquetada para el motor Basalt. El paquete conserva intactos los expertos enrutados (46,22 GiB en MXFP4), las proyecciones densas en MXFP8, los embeddings en BF16, el bloque MTP de prediccion mult token y los compontentes de vision. Las unicas modificaciones realizadas por el autor han sido en la cabeza de salida `output.weight` de la seccion `gguf`: se ha anadido una delta LoRA de rango 1 directamente en las filas MXFP8 y, posteriormente, se ha recalculado el SHA-256 de esa seccion en la cabecera del fichero `.basalt`. No hay un fichero LoRA externo que cargar en inferencia.

El adaptador de correccion del ruso fue entrenado por separado y esta disponible como `sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA`; existe tambien un checkpoint BF16 con el mismo adaptador (`sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix`) del que proceden las comparativas publicadas. El paquete parte de la revision oficial `9cd610c3f4de49ebdaed5ca745acee74757713d6` del release de Mistral 5 Nano Preview. No hay datos publicados sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto en ruso con reduccion de fugas de alfabetos ajenos y mezclas cirilico-latinas en el texto final (0 de 36 respuestas con problemas en `langleak-bench`, segun la model card).
- Generacion de texto en ingles y preservacion de terminos tecnicos (`API`, `CPU`, `GPU`, `CUDA`, `Python`, `HTML`, `JSON`), bloques de codigo y formulas LaTeX cuando se responde en ruso.
- Razonamiento con modo thinking activado: la tarjeta informa de 72 respuestas con reasoning en el run de `langleak-bench`.
- Bloques de codigo y formulas matematicas intactos en respuestas rusas (verificado manualmente segun la tabla de comprobaciones).
- Decodificacion especulativa via bloque MTP integrado (`--spec 4` por defecto en el paquete original).
- Componentes de vision heredados del paquete original, con arranque mediante `--vision dynamic` (segun la model card).
- Compatibilidad con el motor Basalt 0.11.0+ (requerido: 0.9.0 o superior).
- No se documentan en la ficha funcionalidades explicitas de tool calling, function calling ni uso como agente; no hay confirmacion en la informacion disponible.

## Casos de uso
- Atencion al cliente en ruso: la ventana anunciada de hasta 1.048.576 tokens permite mantener conversaciones multi-turno con historial prolongado y documentacion de referencia extensa, y la correccion de la cabeza de salida evita mezclar alfabetos en las respuestas.
- Generacion de documentacion tecnica en ruso: la tarjeta verifica que los terminos ingleses habituales (`API`, `GPU`, `CUDA`, `vLLM`, `llama.cpp`) se conservan, lo que resulta adecuado para guias de integracion que mantienen nombres de librerias y APIs en ingles.
- Asistentes de programacion en entornos rusohablantes: las respuestas identifican la explicacion en ruso sin alterar el bloque de codigo Python, segun las pruebas de la tarjeta; util en pipeline de revision o generacion asistida de codigo con comentarios explicativos.
- Investigacion en lingüistica computacional o evaluacion de modelos: el paquete sirve para reproducir el efecto de una LoRA rank-1 sobre la cabeza de salida y medir fugas de alfabetos con `langleak-bench 0.6.0`.
- Prototipado local con Basalt: despliegue via `bin/basalt.exe serve Mistral-5-Nano-Preview-MXFP4-ru-fix.basalt --max-context 65536 --vision off` para entornos con hasta 16 GB de VRAM (con offload a SSD que penaliza velocidad).
- Evaluacion comparativa de cuantizaciones MXFP4 frente a BF16: la disponibilidad del checkpoint BF16 del mismo adaptador permite medir el impacto de la cuantizacion en la calidad de salida en ruso.
- Tareas con imagenes: activable con `--vision dynamic`, util para describir capturas de pantalla o documentos escaneados en ruso, siempre que el motor Basalt cargue los componentes de vision del paquete.

## Benchmarks y rendimiento

El autor publica un run de `langleak-bench 0.6.0` (`--tier full --langs ru`) sobre este paquete MXFP4:

| Metrica | Resultado |
|---|---|
| script-level o broken | 0 / 36 (IC 95%: 0,0–9,7%) |
| + foreign words | 0 / 36 (IC 95%: 0,0–9,7%) |
| thread rule | 0 / 36 (IC 95%: 0,0–9,7%) |
| Controles code / language / names / tools | 6/6, 12/12, 6/6, 12/12 |
| Truncados por limite de tokens | 0 |
| Thinking | ON (72 respuestas con reasoning) |

Parametros del run: servidor `basalt 0.11.0` en modo `llama`, con `temperature 0.7, top_p 0.8, top_k 20, min_p 0`.

La model card tambien reporta comparativas de texto libre ruso entre el modelo base original y el checkpoint BF16 con adaptador v1 (96 prompts en tres grupos de 32, 16 muestras por modelo por prompt, con `temperature 1.0, top_p 1.0, min_p 0.005`), pero la tabla de resultados aparece cortada en la informacion disponible y no se ha podido extraer.

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware
- VRAM para el paquete completo: el fichero ocupa 55,15 GiB; segun la model card, el paquete con expertos MXFP4 requiere una tarjeta de la clase de las RTX 5090 o mas RAM de sistema disponible.
- Funcionamiento parcial: en RTX 4070 Ti SUPER (16 GB) y con 32 GB de RAM parte de los expertos se envia a SSD, lo que provoca un descenso de velocidad no cuantificado en la tarjeta.
- Fichas recomendadas por el autor: RTX 5090 o superior para ejecucion completa; en el rango de 16 GB la ejecucion es posible pero con offload penalizado.
- Opciones de despliegue: motor Basalt (version 0.9.0 o superior, comprobado en 0.11.0), con invocaciones `basalt.exe serve <archivo> --vision dynamic` para multimodal y `--max-context 65536 --vision off` para uso textual.
- Latencia y throughput: no se publican cifras concretas; la tarjeta solo indica degradacion por offload a SSD en RTX 4070 Ti SUPER con 32 GB de RAM.
- Otros motores: no hay evidencia en la informacion disponible de compatibilidad con vLLM, llama.cpp, Ollama o TGI dado que el formato `.basalt` es especifico del motor Basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview MXFP4 Russian Fix (este) | 95B totales / ~7B activos | Hasta 1.048.576 tokens | `.basalt` v2 | Mistral 5 Ecosystem Open-Weight License | Cabeza de salida ajustada para ruso |
| `jesdga/Mistral-5-Nano-Basalt` (base del paquete) | 95B / ~7B activos | Segun la model card, mismo rango | `.basalt` | Identica licencia de ecosistema | Paquete original sin correccion del ruso |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (modelo base) | 95B / ~7B activos | No disponible en la informacion | Segun el release Mistral | Mistral 5 Ecosystem Open-Weight License | Sin adaptador; sirve como referencia BF16 |
| `sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix` | 95B / ~7B activos | No disponible en la informacion | BF16 | Derivada de la licencia del modelo base | Mismo adaptador v1 en BF16, sin cuantizar |

No hay datos suficientes en la informacion disponible para comparar rendimiento cuantitativo de este paquete frente a alternativas fuera de la familia Mistral.

## Limitaciones y advertencias
- La correccion lingüistica se ha validado unicamente en ruso; la model card indica explicitamente que los otros 14 idiomas no se han probado.
- El formato `.basalt` es propietario del motor Basalt; no es directamente convertible ni cargable por vLLM, llama.cpp, Ollama o TGI sin un proceso adicional no documentado.
- Riesgo de efectos colaterales en la distribucion de tokens rusos: al modificar la cabeza de salida se altera la probabilidad de ciertos tokens y no se publican evaluaciones de degradacion en tareas no rusas.
- Riesgo de alucinacion no cuantificado: no se publican resultados de benchmarks generalistas en la informacion disponible.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` con etiqueta `other` puede imponer condiciones adicionales al uso comercial; el texto completo esta en `LICENSE.md` del repositorio y debe revisarse antes de desplegar en produccion.
- Despliegue con offload en tarjetas de 16 GB implica latencia alta por acceso a SSD; no hay cifras publicadas para dimensionar el impacto.
- El modelo depende de la version del motor Basalt (requiere 0.9.0 o superior) y del tokenizador Tekken v15 del paquete.
- El bloque MTP viene configurado con `--spec 4` por defecto en el paquete original; cualquier cambio deberia revisarse contra el rendimiento.
- El paquete esta identificado como cuantizacion de una preview, por lo que la licencia y la compatibilidad con futuros releases pueden cambiar.

## Enlaces
- Paquete principal: https://huggingface.co/sergei23090/Mistral-5-Nano-Preview-MXFP4-Russian-Fix-Basalt
- Adaptador LoRA fuente: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA
- Checkpoint BF16 con adaptador v1: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix
- Paquete Basalt de origen (sin correccion): https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: `LICENSE.md` dentro del repositorio del paquete
- SHA-256 del fichero: `802904a47ab79de8008260bf2eab366b1834c0b5b4caf63e8fd83f5817ea800a`
- SHA-256 del paquete de origen: `a4112e8130f4ac34979a4e3b41ef93327786e5cb85a8ccc64d8a25a653fcc200`
