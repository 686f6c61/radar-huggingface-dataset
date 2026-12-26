# sergei23090/Mistral-5-Nano-Preview-MXFP4-Russian-Fix-Basalt

## Resumen

Mistral-5-Nano-Preview-MXFP4-Russian-Fix-Basalt es un paquete cuantizado en formato `.basalt` v2, distribuido por el usuario sergei23090, que deriva del paquete publico `jesdga/Mistral-5-Nano-Basalt` (a su vez basado en la revision `9cd610c3f4de49ebdaed5ca745acee74757713d6` de `mistralai/NemoChonk-Nano-95B-A7B-Preview`). Se trata de un modelo MoE de 95.000 millones de parametros totales y aproximadamente 7.000 millones de parametros activos por token, disenado para generacion de texto con soporte de vision.

Su particularidad es un ajuste de cabeza de salida: se ha incrustado una LoRA de rango 1 ("Russian-Fix") directamente en el tensor `output.weight` de la seccion `gguf`, con el objetivo de eliminar palabras inglesas aleatorias, fragmentos en alfabeto latino, silabarios CJK, hangul, kana, arabe, persa, hebreo, devanagari y tailandes dentro de respuestas en ruso, sin degradar codigo, terminos tecnicos ni formulas LaTeX.

Es relevante ahora porque permite ejecutar un modelo de la familia Mistral 5 con contexto de hasta 1.048.576 tokens y decodificacion especulativa MTP en el motor Basalt (0.9.0 o superior), con un parche de idioma ya integrado que evita el deterioro tipico de la mezcla de escrituras en salidas rusas, a cambio de un unico archivo de 55,15 GiB. Su difusion es muy temprana (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer, arquitectura `mistral5` (formato `.basalt` v2) |
| Parametros totales | 95 000 millones (95B) |
| Parametros activos | aproximadamente 7 000 millones (7B) por token |
| Longitud de contexto | hasta 1 048 576 tokens |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; MXFP8 en proyecciones densas y `output.weight`; BF16 en embeddings |
| Idiomas soportados | ruso (ru) e ingles (en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | `.basalt` v2 (secciones `experts`, `gguf`, `meta`, `experts.layout`, `tokenizer`) |

Datos adicionales del paquete: tamano total del fichero `Mistral-5-Nano-Preview-MXFP4-ru-fix.basalt` de 55,15 GiB (59 214 119 810 bytes), SHA-256 `802904a47ab79de8008260bf2eab366b1834c0b5b4caf63e8fd83f5817ea800a`; repositorio de 59,2 GB; tokenizador Tekken v15. Requires Basalt 0.9.0 o superior.

## Arquitectura y entrenamiento

El modelo base es un MoE con 95B de parametros totales y aproximadamente 7B activos por token. En el paquete `.basalt`, la seccion `experts` ocupa 46,22 GiB con expertos enrutados cuantizados en MXFP4 tal como se publicaron en el release oficial de Mistral, empaquetados sin modificaciones. La seccion `gguf` ocupa 8,90 GiB y contiene los pesos densos, los embeddings, `output.weight` en MXFP8, el bloque MTP y los componentes de vision; la seccion `meta` aporta unos 9 MiB y la tabla de tensores, `experts.layout` (930 bytes) describe la disposicion de expertos por capa y `tokenizer/*` (10,8 MiB) incluye vocabulario, merges y tipos de token de Tekken v15.

La unica modificacion respecto al paquete `jesdga/Mistral-5-Nano-Basalt` (SHA-256 original `a4112e8130f4ac34979a4e3b41ef93327786e5cb85a8ccc64d8a25a653fcc200`) es la introduccion de una delta LoRA de rango 1 en las filas MXFP8 de `output.weight`, tras lo cual se recalculo el SHA-256 de la seccion `gguf` en la cabecera del archivo `.basalt`. No se tocan pesos de expertos, embeddings, bloque MTP ni vision. El adaptador original se publica por separado en `sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

En cuanto a innovaciones de inferencia, el paquete incluye el bloque MTP activado: en el paquete de origen se usa `--spec 4` por defecto para decodificacion especulativa, y el modo de vision se activa con `--vision dynamic`.

## Capacidades

- Generacion de texto en ruso e ingles con la cabeza de salida corregida para evitar contaminacion de escrituras.
- Reduccion de incoherencias en ruso: elimina palabras inglesas sueltas, fragmentos latinos, CJK, hangul, kana, arabe, persa, hebreo, devanagari, tailandes, cirilico no ruso y tokens mixtos del tipo `словоword`.
- Preserva texto ingles, codigo en bloques, terminos tecnicos frecuentes (`API`, `CPU`, `GPU`, `CUDA`, `Python`, `HTML`, `JSON`, `llama.cpp`, `vLLM`, `NVIDIA`, `Transformers`), numeros, puntuacion y comandos LaTeX.
- Capacidad multimodal: componentes de vision incluidos, con arranque mediante `--vision dynamic`.
- Decodificacion especulativa mediante el bloque MTP, con `--spec 4` por defecto en el paquete original.
- Razonamiento siempre activo: `reasoning_effort` admite `low`, `high` y `max`; el campo `enable_thinking: false` del template degenera a `reasoning_effort: low` y la salida de razonamiento sigue emitiendose (etiquetas think), con un limite de contexto configurable con `--max-context`.
- Ventana de contexto extendida de hasta 1.048.576 tokens orientada a documentos y conversaciones de gran longitud.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni de agentes multi-paso.

## Casos de uso

- Atencion al cliente en ruso: el modelo mantiene conversaciones multi-turno con ventana de hasta 1.048.576 tokens, por lo que puede ingerir historiales completos o documentos de producto grandes sin truncado. El parche de cabeza evita que se cuelen terminos ingleses en el tono de la respuesta.
- Redaccion y correccion de contenido en ruso: para autores que producen articulos o guias en ruso, el modelo reduce la mezcla de alfabetos y glifos ajenos que normalmente obliga a revision manual, conservando siglas tecnicas y nombres de herramientas.
- Asistente tecnico bilingue ru-en: consultas en ruso con ejemplos de codigo en Python o comandos de CUDA, donde el modelo debe explicar en ruso y mantener intacto el bloque de codigo.
- Documentacion tecnica y traduccion asistida ru-en: soporta textos largos (hasta 1M de tokens) en un solo prompt, util para especificaciones, manuales o normativa con secciones cruzadas.
- Analisis de imagenes con salida en ruso: al incluir la parte de vision se puede invocar con `--vision dynamic` para tareas de descripcion de capturas, extraccion de texto o interpretacion de diagramas, respondiendo en ruso con la escritura corregida.
- Resumen de informes extensos: el contexto de 1M de tokens permite procesar libros, expedientes o datasets de mensajes en una unica pasada sobre hardware con suficiente VRAM o memoria del sistema.
- Prototipado local de asistentes tecnicos en entornos rusoparlantes: con el motor Basalt y el formato `.basalt` se hace `serve` de un archivo unico, reduciendo la friccion de despliegue frente a convertir pesos a otros formatos.

## Benchmarks y rendimiento

Datos de la evaluacion propia del adaptador (realizada sobre un paquete `.basalt` NemoChonk IQ3_S, no sobre este MXFP4):

| Prueba | Resultado |
|---|---|
| Relato libre en ruso | 0 palabras latinas y 0 caracteres de alfabetos ajenos en la respuesta final |
| Explicacion en ruso con terminos | `API`, `Python`, `CUDA`, `Transformers`, `llama.cpp`, `vLLM`, `NVIDIA`, `GPU` conservados; 0 alfabetos ajenos |
| Consulta en ingles | texto en ingles normal, sin distorsion |
| Respuesta en ruso con ejemplo en Python | explicacion en ruso, bloque de codigo intacto |

Resultado parcial de `langleak-bench 0.6.0` (`--quick --langs ru`) sobre el paquete IQ3_S, con 6 respuestas rusas y 6 controles:

| Metrica | Resultado |
|---|---|
| script-level o broken | 0 / 6 |
| + foreign words | 0 / 6 |
| thread rule | 0 / 6 |
| controles code / language / names / tools | 1/1, 2/2, 1/1, 2/2 |
| truncado por limite de tokens | 0 |
| thinking | ON (12 respuestas con razonamiento) |

El autor indica que el lote fue parcial (faltan 109 peticiones, por lo que no es comparable con filas completas de ranking) y que este paquete MXFP4 concreto no ha sido sometido a un `langleak-bench` independiente tras el merge. No hay datos publicados de MMLU, HumanEval, GSM8K u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Fichero de 55,15 GiB: para cargarlo completo en memoria hace falta una GPU de clase RTX 5090 o una combinacion de GPU y RAM del sistema equivalente.
- Con RTX 4070 Ti SUPER de 16 GB y 32 GB de RAM del sistema, parte de los expertos se desaloja a SSD y la velocidad cae por debajo de las cifras del paquete original en RTX 5090.
- La cabecera `experts` en MXFP4 (46,22 GiB) es el componente dominante del presupuesto de memoria; la parte densa en MXFP8, embeddings BF16, MTP y vision suman unos 8,90 GiB.
- Para trabajo solo de texto el autor recomienda `--max-context 65536 --vision off`, lo que reduce el espacio en cache KV y libera el subsistema de vision.
- Motor de despliegue: Basalt / Basalt-Ada 0.9.0 o superior. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Decodificacion especulativa: bloque MTP activado; `--spec 4` por defecto en el paquete de origen.
- Latencia y throughput concretos: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este paquete (`Mistral-5-Nano-Preview-MXFP4-Russian-Fix-Basalt`) | 95B totales / ~7B activos | hasta 1.048.576 tokens | MXFP4 + MXFP8 + BF16, formato `.basalt` | ru, en | Mistral 5 Ecosystem Open-Weight License | LoRA de rango 1 fusionada en `output.weight` |
| `jesdga/Mistral-5-Nano-Basalt` | mismos parametros (paquete base) | mismos | MXFP4, formato `.basalt` | ru, en | Mistral 5 Ecosystem Open-Weight License | Sin parche de idioma en la cabeza de salida |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / ~7B activos | no disponible en la informacion proporcionada | pesos originales de Mistral | no disponible | Mistral 5 Ecosystem Open-Weight License | Modelo base oficial; revision `9cd610c3f4de49ebdaed5ca745acee74757713d6` |
| `sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA` | adaptador LoRA rank 1 | no aplica | LoRA separado | ru, en | no disponible | Mismo efecto, aplicado sobre el paquete |

Alternativas de otros fabricantes con 90B-100B en MoE: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La LoRA no anade conocimiento al modelo: unicamente reajusta la distribucion de tokens en la cabeza de salida.
- En texto ruso puede suprimir palabras inglesas raras, nombres propios y terminos especializados fuera del conjunto tecnico frecuente.
- En contexto ruso se inhiben deliberadamente otras lenguas y alfabetos; el adaptador no esta pensado para generar en otros idiomas.
- El modelo siempre razona antes de responder: `enable_thinking: false` solo reduce `reasoning_effort` a `low`, pero el bloque de razonamiento (etiquetas think) sigue apareciendo. El idioma de las deliberaciones internas no se controla; el parche actua solo sobre el texto final.
- El package MXFP4 no se ha validado con `langleak-bench` tras el merge; la validacion del adaptador se hizo sobre un paquete IQ3_S.
- Requiere Basalt 0.9.0 o superior; el formato `.basalt` no es interoperable con los runners habituales sin conversion.
- Licencia `other` (Mistral 5 Ecosystem Open-Weight License): conviene revisar el texto de `LICENSE.md` antes de uso comercial, ya que las condiciones no estan detalladas en la informacion disponible.
- Huella de memoria de 55,15 GiB en disco y necesidad de GPU de clase RTX 5090 o RAM del sistema abundante; en tarjetas de 16 GB hay desalojo a SSD con penalizacion de rendimiento.
- Riesgo de alucinacion y sesgos: inherentes al modelo base; no se aportan evaluaciones de seguridad ni de sesgo en la informacion disponible.
- Paquete publicado por un usuario individual, sin descargas ni validaciones de la comunidad en el momento de la consulta.

## Enlaces

- [Pagina en Hugging Face del modelo](https://huggingface.co/sergei23090/Mistral-5-Nano-Preview-MXFP4-Russian-Fix-Basalt)
- [Paquete base jesdga/Mistral-5-Nano-Basalt](https://huggingface.co/jesdga/Mistral-5-Nano-Basalt)
- [LoRA original del parche en ruso](https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA)
- Modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`: enlace no disponible en la informacion proporcionada.
- Paper, blog, repositorio del motor Basalt y demos: no disponibles en la informacion proporcionada.
