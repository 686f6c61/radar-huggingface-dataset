# terigele/local-pii-redactor-0.5b

## Resumen
`local-pii-redactor-0.5b` es un modelo especializado en redaccion reversible de datos personales (PII) en local, desarrollado por el usuario terigele. Se obtiene mediante un ajuste fino completo en `bf16` de `Qwen/Qwen2.5-0.5B-Instruct` sobre 30 000 ejemplos sinteticos en chino e ingles que cubren conversaciones, logs de errores de desarrollo, secretos en la nube, JSON/SQL anidado y casos negativos dificiles.

El modelo resuelve un problema concreto: anonimizar texto sensible antes de enviarlo a servicios externos o almacenarlo, manteniendo intactos todos los caracteres no sensibles y permitiendo revertir la redaccion de forma exacta a nivel de byte. A diferencia de los enfoques basados en NER clasico, envuelve los fragmentos sensibles con etiquetas XML inline (`<PII type="...">`) y deja el resto del texto sin modificar.

Su relevancia actual radica en su tamano reducido (494 millones de parametros), su licencia Apache 2.0 y la disponibilidad de artefactos listos para ejecucion local en CPU y GPU de consumo: GGUF `Q4_K_M` (379,38 MiB), ONNX `INT4` (313,77 MiB) y una plantilla de Ollama. El autor publica ademas un gateway proxy compatible con la API de OpenAI escrito en Go, junto con un benchmark adversarial de 20 casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494 032 768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--ctx-size 2048` |
| Tipos de cuantizacion | GGUF `Q4_K_M` (379,38 MiB), ONNX `INT4` (313,77 MiB), pesos base en `bf16` |
| Idiomas soportados | chino (`zh`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, ONNX (`onnx_int4`), safetensors (formato del modelo base) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5B parametros, y se somete a un ajuste fino completo en `bf16` (no se indica LoRA ni QLoRA). El conjunto de entrenamiento consta de 30 000 ejemplos sinteticos que abarcan conversaciones en chino e ingles, logs de errores de desarrollo, secretos de nube, estructuras JSON y SQL anidadas y casos negativos dificiles. No se detalla el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales.

La innovacion principal no es arquitectonica sino de formato de salida: el modelo aprende a insertar etiquetas XML inline del tipo `<PII type="TIPO">...</PII>` sobre los fragmentos sensibles, preservando literalmente espacios en blanco, saltos de linea y sintaxis JSON. La model card define un system prompt con reglas estrictas que excluyen de la redaccion IPs de loopback (`127.0.0.1`, `0.0.0.0`), versiones de software (`v2.14.3`), UUIDs, hashes de commit y figuras publicas o historicas. Los tipos de entidad permitidos son `PERSON`, `PHONE`, `EMAIL`, `WECHAT`, `ID_CARD`, `BANK_CARD`, `ADDRESS`, `IP_ADDRESS`, `API_KEY`, `PASSWORD`, `DB_URI` y `USERNAME`.

## Capacidades
- Redaccion de PII en texto libre con salida etiquetada en XML inline y preservacion verbatim del resto del contenido.
- Reversibilidad exacta a nivel de byte: el texto original se recupera eliminando las etiquetas, sin perdida de caracteres.
- Cobertura de 12 tipos de entidad, incluyendo identificadores chinos (`WECHAT`, `ID_CARD`) y secretos de desarrollo (`API_KEY`, `PASSWORD`, `DB_URI`).
- Manejo de estructuras anidadas: JSON y SQL con PII en el interior, manteniendo la validez sintactica.
- Capacidad multilingue limitada a chino e ingles, incluidos textos mezclados `CN/EN`.
- Discriminacion de falsos positivos en casos negativos dificiles (IPs de loopback, versiones, UUIDs, hashes).
- Generacion de texto conversacional heredada del modelo base, aunque el ajuste la orienta a la tarea de redaccion.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Redaccion previa a APIs de terceros: el modelo se coloca como paso intermedio antes de enviar prompts a un LLM externo; su ventana de contexto corta y su tamano permiten ejecutarlo en la misma maquina del cliente y revertir la respuesta con las etiquetas.
- Gateway proxy compatible con OpenAI: el autor distribuye un gateway en Go que envuelve la API, aplica la redaccion con el modelo 0.5B, reenvia la peticion anonimizada y restaura los datos en la respuesta; es adecuado porque el modelo cabe en CPU y no requiere GPU dedicada.
- Saneado de logs de desarrollo antes de compartirlos: los logs suelen contener `API_KEY`, `PASSWORD`, `DB_URI` e IPs; el modelo logra un 100 % de recall en la categoria de logs y secretos segun el benchmark del autor, y la preservacion verbatim evita romper el formato del log.
- Anonimizacion de JSON y SQL para analitica o soporte: el modelo mantiene la validez del JSON (5/5 en el benchmark) y permite redactar campos sensibles en registros estructurados antes de enviarlos a un equipo externo o a un almacen de datos.
- Cumplimiento de privacidad en entornos sin salida a internet: al ejecutarse con `llama.cpp`, Ollama u `onnxruntime-genai` en local, encaja en despliegues con requisitos de soberania de datos o en equipos de desarrollo con GPU de consumo.
- Procesamiento en el borde (edge): la variante ONNX `INT4` de 313,77 MiB puede ejecutarse en CPU, lo que permite redactar PII en portatiles, contenedores ligeros o dispositivos con recursos limitados.
- Preprocesado en pipelines de atencion al cliente: para conversaciones en chino e ingles con nombres, telefonos y direcciones, el modelo etiqueta los fragmentos sensibles y deja el resto del dialogo intacto para su posterior analisis.

## Benchmarks y rendimiento
El autor publica un benchmark adversarial de 20 casos comparando el modelo con el baseline `gliner_multi_pii-v1` y con el gateway completo (modelo 0.5B + `json.Indent` + regex):

| Metrica | GLiNER baseline (`gliner_multi_pii-v1`) | 0.5B `Q4_K_M` puro | Gateway Go E2E (0.5B + `json.Indent` + regex) |
|---|---:|---:|---:|
| Recall estricto | 62,7 % (32/51) | 49,0 % (25/51) | 96,1 % (49/51) |
| Precision estricta / F1 | 76,2 % / 68,8 % | 92,6 % / 64,1 % | 100,0 % / 98,0 % |
| Falsos positivos totales | 9 | 1 | 0 |
| Casos negativos dificiles sin FP | 2/5 (6 FP) | 5/5 (0 FP) | 5/5 (0 FP) |
| Recall en JSON anidado / JSON valido | 72,7 % / 4/5 | 0,0 % / 5/5 | 100,0 % (22/22) / 5/5 |
| Recall en logs y secretos | 50,0 % (6/12) | 83,3 % (10/12) | 100,0 % (12/12) |
| Recall en texto mixto CN/EN | 58,8 % (10/17) | 88,2 % (15/17) | 88,2 % (15/17) |
| Reversibilidad exacta a nivel de byte | no aplica | 18/20 | 20/20 (100,0 %) |
| Latencia media (`RX 7900 XT`) | 151,8 ms | 233,2 ms | 275,1 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el checkpoint `bf16` de 0,5B ocupa aproximadamente 1 GB; la variante GGUF `Q4_K_M` pesa 379,38 MiB y la ONNX `INT4` 313,77 MiB, por lo que caben en cualquier GPU de consumo con 2 GB o mas de VRAM.
- GPU recomendadas: el autor reporta latencias medias de 233,2 ms (modelo puro) y 275,1 ms (gateway E2E) sobre una `RX 7900 XT`. No se proporcionan medidas para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 2 GB o mas de VRAM; la variante ONNX `INT4` esta pensada para ejecucion en CPU y entornos edge.
- Opciones de despliegue: `llama.cpp` (`llama-server`), Ollama (mediante el `Modelfile` incluido), `onnxruntime-genai` y el gateway proxy en Go del autor, compatible con la API de OpenAI.
- Latencia y throughput: latencia media de 233,2 ms con el modelo puro y 275,1 ms con el gateway en `RX 7900 XT`; no se publica throughput (tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `local-pii-redactor-0.5b` | 494 M | no disponible (ejemplo con 2048) | LLM ajustado para redaccion XML reversible | Apache 2.0 | GGUF, ONNX, Ollama |
| `gliner_multi_pii-v1` | no disponible en la informacion | no disponible | NER zero-shot para PII | no disponible | baseline del benchmark del autor |
| `Qwen/Qwen2.5-0.5B-Instruct` (base) | 0,5B | no disponible | LLM generalista conversacional | Apache 2.0 | safetensors, GGUF, ONNX |

El modelo supera al baseline GLiNER en recall estricto (96,1 % frente a 62,7 % con el gateway) y en falsos positivos (0 frente a 9), a costa de una latencia media mayor (275,1 ms frente a 151,8 ms). Frente a su modelo base, la diferencia es de especializacion: el ajuste fino anade el formato XML de redaccion y las reglas de negativos, que el modelo base no garantiza.

## Limitaciones y advertencias
- El benchmark es propio del autor, con 20 casos adversariales y datos sinteticos; no hay evaluacion independiente ni resultados en suites estandar.
- El modelo puro tiene un recall estricto bajo (49,0 %) y un 0 % de recall en JSON anidado; el rendimiento alto del benchmark depende del gateway con `json.Indent` y regex, no solo del modelo.
- Solo cubre chino e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la model card; el ejemplo de despliegue usa 2048 tokens, insuficiente para documentos largos.
- Riesgo de alucinacion y de modificacion de texto no sensible: aunque el benchmark reporta reversibilidad byte-exacta en 20/20 casos con el gateway, no hay garantia formal fuera de ese conjunto.
- El ajuste se realizo sobre datos sinteticos; el rendimiento en dominios reales (por ejemplo, historiales clinicos o documentos legales) no esta validado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y las condiciones del modelo base `Qwen/Qwen2.5-0.5B-Instruct`.
- La model card no documenta sesgos conocidos, aunque al heredar de un modelo base chino-ingles pueden persistir sesgos linguisticos y culturales de dicho base.
- El proyecto tiene muy poca traccion (227 descargas, 1 like) y la fecha de creacion indicada en el Hub es 2026-12-19; conviene verificar la vigencia y el mantenimiento del repositorio antes de usarlo en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/terigele/local-pii-redactor-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio GitHub (codigo, gateway Go, benchmark y demo web): https://github.com/yuterigele/local-pii-redactor
- Binarios del gateway Go (v0.1.0): https://github.com/yuterigele/local-pii-redactor/releases/tag/v0.1.0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
