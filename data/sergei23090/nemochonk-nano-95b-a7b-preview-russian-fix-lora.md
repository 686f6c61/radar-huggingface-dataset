# sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA es un adaptador LoRA de rango 1 publicado por el usuario sergei23090 sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Su unico proposito es corregir la deriva linguistica de la salida en ruso: elimina inserciones de palabras inglesas sueltas, mezclas de cirilico y latin y caracteres de otras escrituras (CJK, hangul, kana, arabe, persa, hebreo, devanagari, tailandes) en respuestas en ruso, sin degradar el texto en ingles, el codigo ni las formulas LaTeX.

El adaptador actua exclusivamente sobre la cabeza de salida (`lm_head`, tensor `output.weight`): los demas pesos del modelo base (capas, expertos, embeddings) no se modifican. Se distribuye en dos formatos, PEFT (safetensors en F16) y GGUF para llama.cpp, con un tamano de 530 848 bytes en el GGUF. El modelo base es un MoE de 95B de parametros totales con 7B activos, segun la nomenclatura del identificador, y el adaptador hereda su licencia mistral-5-ecosystem-open-weight-license.

Es relevante porque aborda un fallo concreto y medible de los modelos multilingues en produccion (contaminacion de escritura en respuestas rusas) con un coste de almacenamiento de apenas 518 KiB y sin necesidad de reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre la cabeza de salida (`lm_head`, tensor `output.weight`) de un modelo base MoE tipo mistral5/nemochonk |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 95B en el identificador (recuento de parametros sin verificar) |
| Parametros activos | 7B segun el identificador del modelo base (A7B); sin verificar |
| Longitud de contexto | 65 536 tokens en las pruebas manuales realizadas sobre el paquete `.basalt` |
| Tipos de cuantizacion | Adaptador en F16; el modelo base se probo en GSQ-RCO IQ3_S y MXFP4 |
| Idiomas soportados | Ruso (ru) y ingles (en); solo se valido el ruso |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" heredada del modelo base) |
| Formato de pesos | PEFT safetensors (`peft/adapter_model.safetensors`) y GGUF (`nemochonk-nano-95b-a7b-ru-fix.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 con `target_modules = ["lm_head"]`, `r = 1` y `lora_alpha = 0.8` (escala efectiva 0.8). Los tensores son `output.weight.lora_a` de forma `[3072, 1]` y `output.weight.lora_b` de forma `[1, 262144]`, lo que indica una proyeccion de salida con dimension de entrada 3072 y vocabulario de 262 144 tokens. El archivo GGUF ocupa 530 848 bytes (518 KiB segun la model card).

No se proporciona informacion sobre el dataset de entrenamiento del adaptador, el numero de pasos, la tasa de aprendizaje ni el procedimiento de optimizacion. La model card solo describe el efecto buscado: suprimir palabras inglesas aleatorias, fragmentos latinos, escrituras ajenas al ruso, cirilico no ruso y tokens mixtos cirilico-latin (del tipo `словоword`), preservando terminos tecnicos frecuentes (`API`, `CPU`, `GPU`, `CUDA`, `Python`, `HTML`, `JSON`, comandos LaTeX), codigo y formulas.

El modelo base emplea la arquitectura `nemochonk` en llama.cpp y `mistral5` en Basalt, con soporte de MTP (multi-token prediction) en llama.cpp a partir del PR #35052. No se dispone de mas detalles sobre la arquitectura del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto en ruso con supresion de contaminacion por otras escrituras.
- Preservacion de terminos tecnicos y abreviaturas en latin dentro de respuestas en ruso.
- Generacion de bloques de codigo intactos dentro de explicaciones en ruso.
- Respuestas en ingles sin distorsion.
- Soporte de modo de razonamiento (etiquetas think): las pruebas con `langleak-bench` se ejecutaron con thinking activado, produciendo 72 respuestas con razonamiento.
- Capacidad multimodal del modelo base (vision) mencionada en las pruebas, aunque desactivada durante las mismas.
- Soporte de tool calling y controles de nombres, segun los controles del banco de pruebas (6/6 y 12/12).
- Compatibilidad con llama.cpp mediante `--lora` y con PEFT mediante `merge_and_unload()`.

## Casos de uso

- Atencion al cliente en ruso: el adaptador evita que el modelo introduzca palabras en ingles o caracteres de otras escrituras en respuestas al usuario, un fallo visible que degrada la percepcion de calidad en soporte automatizado.
- Generacion de documentacion tecnica en ruso: mantiene los terminos en latin (`API`, `CUDA`, `vLLM`, `NVIDIA`) mientras el texto circundante permanece en cirilico, lo que resulta adecuado para manuales y guias para desarrolladores.
- Asistentes de programacion en ruso: conserva integros los bloques de codigo y las formulas LaTeX dentro de explicaciones en ruso, segun las comprobaciones de la model card.
- Traduccion y localizacion automatica: reduce la necesidad de postprocesado para eliminar caracteres ajenos en textos traducidos al ruso.
- Sistemas de chat multi-turno con contexto largo: el modelo base soporta 65 536 tokens de contexto en las pruebas realizadas, lo que permite conversaciones extensas sin perder la correccion de escritura.
- Despliegue en entornos con recursos limitados de almacenamiento: el adaptador ocupa 518 KiB y se aplica sobre el modelo base existente sin redistribuir pesos completos.
- Evaluacion de calidad linguistica: el banco `langleak-bench` y las pruebas de fuga de escritura sirven como referencia para medir regresiones de idioma en modelos multilingues.

## Benchmarks y rendimiento

Pruebas de fuga de escritura en texto ruso libre (96 prompts en tres grupos de 32, 16 muestras por prompt y modelo, `temperature 1.0, top_p 1.0, min_p 0.005`; solo texto final, excluidos codigo y formulas):

| Grupo | Respuestas | Original (fugas) | Russian-Fix (fugas) | Prompts con fuga: original | Prompts con fuga: Russian-Fix |
|---|---:|---:|---:|---:|---:|
| Textos de trabajo | 512 | 29 (5,7 %) | 4 (0,8 %) | 16 de 32 | 3 de 32 |
| Cotidianos y creativos | 512 | 36 (7,0 %) | 3 (0,6 %) | 17 de 32 | 3 de 32 |
| Explicaciones con terminos | 512 | 70 (13,7 %) | 2 (0,4 %) | 26 de 32 | 2 de 32 |
| Total | 1 536 | 135 (8,8 %) | 9 (0,6 %) | 59 de 96 | 8 de 96 |

Prueba exacta de McNemar: fuga solo en el original en 133 pares, solo en Russian-Fix en 7 pares, p = 2,7e-31. Intervalo de confianza al 95 %: original 7,4-10,2 %, Russian-Fix 0,2-1,0 %. De las nueve fugas de Russian-Fix a temperatura 1.0, dos no eran fugas reales (un placeholder y un termino tecnico) y siete eran letras latinas homografas al inicio de palabra.

Resultados de `langleak-bench 0.6.0` (`--tier full --langs ru`) sobre el paquete `.basalt` MXFP4 con el adaptador integrado (36 respuestas rusas y 36 controles):

| Metrica | Resultado |
|---|---:|
| script-level o broken | 0 / 36 (IC 95 %: 0,0-9,7 %) |
| + foreign words | 0 / 36 (IC 95 %: 0,0-9,7 %) |
| thread rule | 0 / 36 (IC 95 %: 0,0-9,7 %) |
| Controles code / language / names / tools | 6/6, 12/12, 6/6, 12/12 |
| Truncados por limite de tokens | 0 |
| Thinking | ON (72 respuestas con razonamiento) |

Muestreo empleado: `temperature 0.7, top_p 0.8, top_k 20, min_p 0`. En el preset equivalente a temperatura 0.7 (8 muestras por prompt, 768 respuestas por modelo) la model card informa de 3 fugas (0,4 %) para el original; el dato de Russian-Fix aparece truncado en la informacion disponible. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion proporcionada.

## Requisitos de hardware

- El adaptador en si ocupa 518 KiB (GGUF) y no impone requisitos propios de VRAM; el coste lo determina el modelo base de 95B.
- Segun la model card, se necesita una maquina capaz de alojar el modelo de 95B; no se especifica el minimo de VRAM.
- En las pruebas se emplearon cuantizaciones IQ3_S (GSQ-RCO) y MXFP4 del modelo base, lo que reduce el requisito de memoria frente a BF16, pero no se publican cifras de VRAM.
- No se indican GPU recomendadas ni si el modelo cabe en GPU de consumo; el tamano del modelo base hace improbable su ejecucion en GPU de consumo con cuantizaciones estandar.
- Despliegue: llama.cpp (version b13445 o posterior, con soporte de arquitectura `nemochonk`; MTP disponible desde el PR #35052) mediante `llama-server -m <modelo> --lora nemochonk-nano-95b-a7b-ru-fix.gguf --jinja`. En Basalt v0.11.0-ada.2 el runtime `--lora` no soporta `mistral5`, por lo que el adaptador debe integrarse en `output.weight` sin conexion. Con PEFT puede aplicarse a un modelo con modulo `lm_head` o fusionarse con `merge_and_unload()`.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA (este) | LoRA r=1 sobre lm_head de un base 95B/A7B | 65 536 en pruebas | Correccion de escritura en ruso | mistral-5-ecosystem-open-weight-license | Hugging Face, PEFT y GGUF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos (segun identificador) | No disponible | Modelo base multilingue | mistral-5-ecosystem-open-weight-license | Hugging Face |
| sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix | Checkpoint BF16 del base con adaptador v1 integrado | No disponible | Version fusionada de la correccion | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores o modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha validado el ruso; los otros 14 idiomas mencionados en el banco de pruebas no se comprobaron.
- El adaptador modifica unicamente la cabeza de salida; no corrige errores de razonamiento, factualidad ni alucinaciones del modelo base.
- En temperatura 1.0 persisten fugas residuales (0,6 % de las respuestas en las pruebas), principalmente letras latinas homografas al inicio de palabra.
- El recuento de parametros del modelo base no esta verificado y no debe inferirse de el el tamano de los pesos ni la VRAM.
- La licencia es la del modelo base (mistral-5-ecosystem-open-weight-license); las condiciones de uso comercial deben consultarse en `LICENSE.md` del repositorio.
- En Basalt v0.11.0-ada.2 no se puede cargar el adaptador con `--lora` para la arquitectura `mistral5`; requiere fusion previa.
- Requiere llama.cpp b13445 o posterior con soporte de `nemochonk`; versiones anteriores no cargaran el adaptador.
- El tamano del repositorio aparece como 0.0 GB en los metadatos de Hugging Face, lo que no refleja necesariamente el contenido real.
- El modelo base presenta vision, pero las pruebas del adaptador se realizaron con vision desactivada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-Russian-Fix-LoRA
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint fusionado BF16: https://huggingface.co/sergei23090/NemoChonk-Nano-95B-A7B-Preview-russian-fix
- Licencia del modelo base: LICENSE.md en el repositorio del adaptador
- llama.cpp (soporte de `nemochonk` y MTP, PR #35052): https://github.com/ggml-org/llama.cpp/pull/35052
