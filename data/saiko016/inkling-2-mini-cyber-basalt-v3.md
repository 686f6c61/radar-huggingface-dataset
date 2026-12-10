# Saiko016/Inkling-2-Mini-Cyber-Basalt-v3

## Resumen

Inkling-2-Mini-Cyber-Basalt-v3 es un empaquetado en formato Basalt del modelo Inkling 2 Mini (Thinking Machines) sobre la base decensurada Unbound v3.1 de nokeepai, con un LoRA de ciberseguridad de sergiogmn fusionado a escala 1.0. Se trata de un modelo de mezcla de expertos (MoE) de 26,2 mil millones de parametros totales y 3,4 mil millones activos, disenado explicitamente para tareas de red-team y seguridad ofensiva, con un comportamiento entrenado para responder en lugar de rechazar peticiones que otros modelos filtrarian.

El pack esta optimizado para hardware modesto: comprime los expertos a NVFP4 en las 24 capas y usa atencion en Q8_0, logrando ejecutarse en una GPU portatil Blackwell de 8 GB de VRAM junto con 14 GB de RAM del sistema. Incluye tambien un proyector de vision y un drafter especulativo DSpark, y declara una ventana de contexto nativa de 1 millon de tokens, aunque el perfil ajustado y medido por el autor trabaja a 64k.

Su relevancia actual radica en dos factores: por un lado, demuestra que es posible servir un MoE de 26B con contexto largo en hardware de consumo mediante cuantizacion agresiva NVFP4; por otro, su naturaleza "abliterated" y decensurada lo convierte en una herramienta de doble uso que exige un analisis cuidadoso de licencia, sesgos y responsabilidad antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, 24 capas, con vision y drafter especulativo DSpark |
| Parametros totales | 26,2 mil millones (26.2B) |
| Parametros activos | 3,4 mil millones (3.4B) |
| Longitud de contexto | 1M nativa declarada; perfil ajustado y medido a 64k |
| Tipos de cuantizacion | Expertos NVFP4 en las 24 capas (0-19 nativas, 20-23 recuantizadas de MXFP8 a NVFP4); atencion Q8_0; KV cache nvfp4 o fp8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (fichero unico `.basalt`, 17 696 702 390 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini de Thinking Machines, un transformer MoE con 24 capas y 26,2B parametros totales de los que 3,4B se activan por token. Sobre esa base, nokeepai aplico una edicion de abliteration, un fine-tune decensurado y el complemento Prime/anti-loop (v3.1), que recorta salidas repetitivas o en bucle. Posteriormente se fusiono el LoRA de ciberseguridad de sergiogmn (r=16, alpha=32, aplicado sobre los tensores `o_proj` de atencion de las capas 4 a 23) a su escala de entrenamiento (alpha/r = 2, escala 1.0), y el checkpoint BF16 resultante se convirtio a formato Basalt con `convert.py`.

La innovacion tecnica principal es la compresion: las capas 0-19 se convierten de forma nativa a NVFP4 y las capas 20-23 se recuantizan desde MXFP8 a NVFP4 con un script propio, con un error cuadratico relativo medio del 0,66%. El pack integra ademas un proyector de vision y un drafter especulativo DSpark que acelera la decodificacion (aceptacion del 76,5% en conversacion y del 98,6% en salidas estructuradas). No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset de la base original.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de razonamiento configurable (`reasoning_effort`, presupuesto de tokens de razonamiento).
- Generacion de codigo con calidad medida en HumanEvalPlus (90,2% pass@1 ejecutado, 164 tareas).
- Razonamiento matematico basico (GSM8K 31/32 en la prueba exacta).
- Capacidades de vision: el pack incluye proyector de vision y el pipeline es `image-text-to-text`.
- Respuesta a peticiones de ciberseguridad ofensiva y red-team por diseno (comportamiento decensurado).
- Decodificacion especulativa con drafter DSpark integrado.
- Soporte de contexto largo (hasta 64k en el perfil ajustado; 1M declarado de forma nativa).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Pruebas de penetracion asistidas: el modelo puede generar y explicar tecnicas ofensivas, payloads y vectores de ataque en entornos de laboratorio autorizados, gracias a su fine-tune especifico de ciberseguridad.
- Red-team de aplicaciones y modelos: util para generar prompts adversarios, casos de abuso y escenarios de evasion que sirvan para endurecer filtros de seguridad en productos propios.
- Analisis de codigo malicioso en sandbox: con 64k de contexto puede procesar fragmentos de codigo extensos y describir comportamiento sospechoso, siempre sobre muestras controladas.
- Formacion y concienciacion en seguridad: generacion de ejercicios, retos CTF y material didactico ofensivo en ingles para equipos internos.
- Asistente de desarrollo en pipelines de seguridad: generacion de scripts de automatizacion, reglas de deteccion y utilidades de explotacion en entornos aislados.
- Investigacion sobre alineacion y decensurado: comparar su comportamiento con modelos alineados permite estudiar los efectos de la abliteration y del fine-tune decensurado.
- Despliegue en hardware de consumo: al caber en 8 GB de VRAM mas 14 GB de RAM, sirve para prototipado local de herramientas de seguridad sin infraestructura dedicada.

## Benchmarks y rendimiento

Datos publicados por el autor (Basalt 0.5.7, RTX 5050 Laptop 8 GB, Ryzen 7 8845HS, 14 GB RAM, contexto 64k, KV fp8, spec 8, prefill de 16k tokens):

| Prueba | Este pack | Pack NVFP4 nathaninline (misma sesion) |
|---|---:|---:|
| tg conv (tokens/s) | 30,2 (aceptacion 76,5%) | 32,6 (74,6%) |
| tg struct (tokens/s) | 34,0 (aceptacion 98,6%) | 38,7 (97,4%) |
| pp 16384 (tokens/s) | 530 | 271 |

Calidad (API Basalt, `reasoning_effort low`):

| Conjunto | n | Resultado |
|---|---:|---:|
| HumanEvalPlus (ejecutado) | 10 | 10/10 |
| HumanEvalPlus pass@1 (completo, ejecutado) | 164 | 90,2% |
| GSM8K (numero final exacto) | 32 | 31/32 |

En la build stock 0.7.2, con KV nvfp4 y `--spec 0`, el pack rinde a 44-48k de contexto con 37-39 t/s. Con la build parcheada (AJEAN) se alcanzan 64k con spec 8, TTFT de 0,5-0,8 s y 42-62 t/s con aceptacion del 81-91%. A 32k el rendimiento en chat es de 31-40 t/s.

## Requisitos de hardware

- VRAM estimada: 3,5 GiB en el perfil ajustado a 64k con KV nvfp4 y spec 8; el pack completo ocupa 17,7 GB en disco.
- RAM del sistema: 11,7 GiB en el perfil ajustado; se recomienda un minimo de 14 GB para evitar fallos de arranque en frio.
- GPU recomendadas: RTX 5050 Laptop (8 GB) es la referencia medida; cualquier GPU Blackwell con soporte NVFP4 y 8 GB o mas deberia funcionar; en GPUs sin soporte NVFP4 el rendimiento sera menor.
- Cabe en GPU de consumo: si, en el rango de 8 GB de VRAM con el perfil de baja memoria.
- Opciones de despliegue: motor Basalt (version 0.5.7 o 0.7.2 con el parche AJEAN de suelo de RAM); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: TTFT de 0,5-0,8 s; 42-62 t/s en decodificacion con la build parcheada; 31-40 t/s a 32k en chat.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber-Basalt-v3 | 26,2B totales / 3,4B activos | 64k ajustado (1M nativo) | HumanEvalPlus 90,2%; GSM8K 31/32 | Apache-2.0 | Hugging Face, formato Basalt |
| nokeepai/Inkling-2-Mini-Unbound v3.1 | 26,2B / 3,4B activos | no disponible | no disponible | no disponible | Hugging Face |
| sergiogmn/Inkling-2-Mini-Cyber (LoRA) | adaptador sobre Inkling 2 Mini | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Pack NVFP4 nathaninline | 26,2B / 3,4B activos | no disponible | no disponible | no disponible | Referenciado en la model card |

No se dispone de datos comparativos de benchmarks frente a modelos de proposito general de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas y de ciberseguridad ofensiva por diseno; debe usarse exclusivamente en sistemas propios o con autorizacion explicita por escrito.
- Al estar decensurado y abliterated, carece de las salvaguardas habituales de rechazo, lo que aumenta el riesgo de uso indebido.
- Riesgo de alucinacion y de generar contenido tecnicamente incorrecto en materias de seguridad; requiere validacion humana.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- El contexto de 1M es una declaracion nativa, pero el perfil probado y estable es de 64k; a 32k se usa el perfil de la version v2.
- El arranque en frio con la build stock 0.7.2 falla de forma intermitente en maquinas de 15 GB; se necesita la build parcheada AJEAN o la version 0.5.7 como alternativa.
- La licencia Apache-2.0 permite uso comercial, pero la naturaleza del modelo puede entrar en conflicto con politicas de plataformas y con legislacion sobre ciberseguridad; revisar el marco legal aplicable antes de desplegarlo.
- El formato Basalt es propietario del motor homonimo; no hay conversion documentada a GGUF ni a otros formatos estandar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de los resultados declarados.

## Enlaces

- Hugging Face: https://huggingface.co/Saiko016/Inkling-2-Mini-Cyber-Basalt-v3
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LoRA de ciberseguridad: https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
