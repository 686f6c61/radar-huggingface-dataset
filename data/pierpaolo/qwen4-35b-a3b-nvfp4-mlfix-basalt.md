# pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt

## Resumen

Qwen4-35B-A3B-NVFP4-mlfix-Basalt es un empaquetado en formato `.basalt` del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por Alibaba Qwen, que combina 35.000 millones de parametros totales con 3.000 millones activos por token. Este paquete concreto, publicado por el usuario pierpaolo, parte del pack NVFP4 de jesdga y le incorpora el LoRA Multilingual-Fix de LPFchan, fusionado directamente en el `lm_head` en BF16 antes de cuantizarlo una sola vez a int8. El objetivo es corregir las fugas de caracteres chinos simplificados, la mezcla de alfabetos y las apariciones espurias de palabras en ingles que el modelo base produce en mas de 60 idiomas no ingleses.

La relevancia de este artefacto es doble. Por un lado, demuestra un flujo de trabajo reproducible para aplicar LoRAs de correccion sobre packs cuantizados sin incurrir en doble cuantizacion: las 18 de las 20 secciones del pack permanecen identicas byte a byte al original, y solo cambia la seccion `head_i8` junto con los metadatos. Por otro, ofrece una version del modelo lista para servir en el motor Basalt con decodificacion especulativa integrada (DFlash 2), vision y tabla de n-gramas, manteniendo la licencia Apache 2.0.

El modelo cubre 15 idiomas declarados (entre ellos espanol no aparece en la lista, aunque si frances, italiano, aleman, ruso, arabe, hebreo, japones, coreano, chino, tailandes, hindi y vietnamita) y esta pensado para despliegues multilingues donde la pureza de escritura por idioma es critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con decodificador especulativo DFlash 2 integrado y vision |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), int8 (`dense_i8`, `head_i8`), fp8 (`hc_fp8`); pesos del `lm_head` en int8 con escalas FP32 por fila |
| Idiomas soportados | en, de, fr, it, pl, ru, el, ar, he, ja, ko, zh, th, hi, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack de un solo fichero para el motor Basalt); el modelo base se distribuye tambien en safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la convencion de nombres de Qwen. El pack Basalt organiza los pesos en 20 secciones: expertos en NVFP4, capas densas en int8 (`dense_i8`), una seccion `hc_fp8`, una tabla de n-gramas, el modulo MTP (multi-token prediction), un drafter DFlash 2 embebido para decodificacion especulativa, vision y tokenizer. El `lm_head` original en BF16 tiene forma `[248320, 2048]` y se cuantiza a int8 con escalas FP32 por fila calculadas como `amax/127`, redondeo nearest ties-to-even y bloques de 2.048 filas.

Sobre el entrenamiento original de Qwen4-35B-A3B no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de parcheado: se cargo el `lm_head` BF16 original, se fusiono el LoRA Multilingual-Fix (rango 37, `lora_alpha` 37, escala 1.0) en float32 como `W' = W + B·A`, se redondeo a BF16 y se cuantizo una unica vez a int8. La innovacion tecnica destacable es precisamente evitar la doble cuantizacion del head y mantener la integridad byte a byte del resto del pack, lo que permite verificar la reproducibilidad mediante SHA-256. El LoRA de correccion es de tipo factored rank-37 sobre `output.weight`, con 17,67 MiB, y segun su autora no introduce latencia adicional ni perdida de capacidad en MMLU, GSM8K o MMLU-Pro.

## Capacidades

- Generacion de texto multilingue en 15 idiomas declarados, con supresion de fugas de caracteres Hanzi, mezcla de alfabetos y apariciones espurias de palabras inglesas en idiomas no ingleses.
- Razonamiento y respuesta a preguntas, con soporte declarado de MMLU, MMLU-Pro y GSM8K en las evaluaciones de la LoRA de correccion.
- Generacion de codigo, preservando el rendimiento en ingles y en chino simplificado segun la documentacion del LoRA.
- Vision: el pack incluye una seccion de vision, por lo que el modelo puede procesar imagenes ademas de texto.
- Decodificacion especulativa mediante el drafter DFlash 2 embebido, que acelera la generacion leyendo el mismo `head_i8` que el modelo principal.
- Prediccion multi-token (MTP) integrada en el pack.
- Tabla de n-gramas embebida para optimizaciones de decodificacion.
- Capacidad multilingue con deteccion y correccion de caracteres arcaicos (se eliminaron caracteres del eslavo eclesiastico del detector cirilico en v3.1) y bloqueo de los 9 tokens de glifo roto `U+FFFD`.
- No se documenta soporte explicito de tool calling ni de flujos de agentes multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede mantener conversaciones en aleman, frances, italiano, ruso, arabe, japones o coreano sin que aparezcan caracteres chinos o palabras inglesas espurias, lo que reduce la necesidad de postprocesado y mejora la confianza del usuario final.
- Generacion de contenido localizado: redaccion de textos de marketing o documentacion en los 15 idiomas soportados con pureza de escritura garantizada por el LoRA de correccion, adecuado para equipos que publican en multiples mercados sin revisores nativos por idioma.
- Traduccion asistida y postedicion: uso del modelo como motor de traduccion con contexto largo, donde la supresion de mezcla de alfabetos evita errores tipicos de los modelos multilingues en idiomas de escritura no latina.
- Procesamiento de documentos con vision: al incluir seccion de vision, puede extraer y resumir texto de imagenes o PDFs escaneados en entornos multilingues, combinando OCR implicito con generacion en el idioma de destino.
- Asistentes de codigo en equipos internacionales: preserva el rendimiento en ingles y chino simplificado segun la documentacion, por lo que sirve para autocompletado y explicacion de codigo en equipos con miembros de distintos paises.
- Despliegue en infraestructura con GPUs de consumo: el formato NVFP4 y la cuantizacion int8 permiten servir el modelo en una RTX 5090 de 32 GB, segun las pruebas paired documentadas, lo que lo hace viable para prototipos y entornos de desarrollo sin clústeres dedicados.
- Investigacion sobre cuantizacion y LoRAs: el pack sirve como caso de estudio reproducible de fusion de LoRA en BF16 con cuantizacion unica, con hashes SHA-256 verificables para cada seccion.

## Benchmarks y rendimiento

La documentacion proporcionada incluye resultados de verificacion paired entre el pack base y el pack parcheado, ejecutados en una RTX 5090 de 32 GB con el build Basalt `a942f448` y las opciones `--kv int8 --ple-io ram`. Estos numeros comparan el pack NVFP4 base con el parcheado y no son directamente comparables a los resultados del LoRA card en `UD-IQ3_S` con `llama.cpp`. La informacion disponible se corta en la seccion de integridad del motor y drafting, por lo que no se pueden presentar cifras completas de MMLU, GSM8K o MMLU-Pro para este pack concreto.

| Benchmark | Pack base NVFP4 | mlfix-v3.1 | Notas |
|---|---|---|---|
| Integridad del motor (T1, T5) | no disponible | no disponible | La documentacion se interrumpe antes de mostrar resultados |
| MMLU | no disponible | no disponible | La LoRA reporta ausencia de perdida, sin cifras en esta ficha |
| GSM8K | no disponible | no disponible | La LoRA reporta ausencia de perdida, sin cifras en esta ficha |
| MMLU-Pro | no disponible | no disponible | La LoRA reporta ausencia de perdida, sin cifras en esta ficha |

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack completo ocupa 34.396.850.335 bytes (aproximadamente 32 GB) en disco, y las pruebas documentadas se ejecutaron en una RTX 5090 de 32 GB, por lo que se necesita una GPU con al menos 32 GB de VRAM para cargar el pack completo.
- GPU recomendadas: RTX 5090 (32 GB) es la unica configuracion verificada en la documentacion; para mayor margen se recomendarian A100 80 GB, H100 80 GB o GPUs profesionales con 48 GB o mas, aunque no se documentan pruebas en ellas.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB segun las pruebas paired documentadas, con `--kv int8 --ple-io ram` para reducir el uso de memoria de la cache KV.
- Opciones de despliegue: el pack esta disenado para el motor Basalt, que sirve ficheros `.basalt` de un solo archivo y no aplica LoRAs en tiempo de ejecucion. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato concreto; el modelo base Qwen4-35B-A3B si podria desplegarse con esas herramientas en sus formatos originales.
- Latencia y throughput estimados: no disponible. La documentacion menciona que el LoRA no anade latencia extra, y que el drafter DFlash 2 acelera la decodificacion, pero no se ofrecen cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-mlfix-Basalt (este) | 35B / 3B | no disponible | Apache 2.0 | `.basalt` NVFP4 + int8 | Incluye LoRA multilingue fusionado, vision y DFlash 2 |
| jesdga/Qwen4-35B-A3B-Basalt (pack base) | 35B / 3B | no disponible | Apache 2.0 | `.basalt` NVFP4 | Sin correccion multilingue; mismas 18/20 secciones byte a byte |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | no disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar ni parchear; requiere mas VRAM |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | 35B / 3B (adaptador) | no disponible | Apache 2.0 | safetensors (PEFT) | Solo el adaptador LoRA rank-37; requiere fusionarlo al modelo base |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El pack esta disenado exclusivamente para el motor Basalt, que no aplica LoRAs en tiempo de ejecucion; no es directamente usable en vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- Las evaluaciones documentadas se ejecutaron en una unica configuracion (RTX 5090 32 GB, build `a942f448`, `--kv int8 --ple-io ram`), por lo que el rendimiento en otros hardware o configuraciones no esta verificado.
- La documentacion de verificacion paired esta incompleta en la informacion disponible (se corta en la seccion de integridad del motor), lo que impide confirmar los resultados de MMLU, GSM8K y MMLU-Pro para este pack concreto.
- El LoRA de correccion actua sobre el `lm_head` y suaviza apariciones de palabras inglesas en idiomas no ingleses; podria atenuar prestamos linguisticos o terminos tecnicos que el usuario quisiera conservar en algunos contextos, aunque la autora afirma que los preserva.
- El espanol no aparece en la lista de idiomas declarados, por lo que el comportamiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 35B, no cuantificado en la documentacion.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los artefactos intermedios (pack de jesdga y LoRA de LPFchan) antes de desplegar en produccion.
- El pack ocupa aproximadamente 32 GB en disco y requiere al menos 32 GB de VRAM, lo que limita su uso a GPUs de gama alta o profesionales.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt
- Pack base Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Writeup y demo interactiva del LoRA: https://lost.plus/qwen4-lora?lang=en
