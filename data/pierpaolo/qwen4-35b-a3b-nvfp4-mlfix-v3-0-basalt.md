# pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-v3.0-Basalt

## Resumen

Qwen4-35B-A3B-NVFP4-mlfix-v3.0-Basalt es un paquete de pesos cuantizados en formato NVFP4 para el motor de inferencia Basalt, construido a partir del modelo Qwen4-35B-A3B de Alibaba Qwen y de la correccion multilingue Multilingual-Fix LoRA de LPFchan. No se trata de un modelo entrenado desde cero, sino de una distribucion empaquetada por el usuario pierpaolo que fusiona (merge) esa LoRA directamente en el tensor `lm_head.weight` en BF16 y lo cuantiza una sola vez a `head_i8`, evitando la doble cuantizacion de la cabeza de salida. El resto de secciones del paquete (expertos NVFP4, `dense_i8`, `hc_fp8`, tabla de n-gramas, MTP, drafter DFlash 2 embebido, vision y tokenizer) se mantienen identicas byte a byte al paquete base.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, y una ventana de contexto que la model card no detalla. La correccion LoRA resuelve un problema concreto y documentado: Qwen4-35B-A3B filtra caracteres chinos simplificados, mezcla sistemas de escritura y produce deslices de palabras en ingles en mas de 60 idiomas no ingleses. La LoRA suprime esas fugas sin latencia adicional y, segun su autora, sin perdida de capacidad en MMLU, GSM8K ni MMLU-Pro.

La relevancia de esta ficha radica en que ejemplifica un flujo de publicacion tipico del ecosistema: modelo base de gran laboratorio, correccion comunitaria via LoRA, y empaquetado cuantizado para un motor de inferencia especifico. La version documentada aqui es la v3.0; la model card describe tambien las versiones posteriores v3.1, v3.1a y v3.2, con correcciones incrementales sobre detectores de escritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP y drafter DFlash 2 embebido |
| Parametros totales | 35B (aproximado, segun denominacion del modelo) |
| Parametros activos | 3B (aproximado, segun denominacion del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), int8 (`head_i8`, `dense_i8`), fp8 (`hc_fp8`); pesos base BF16 para el merge |
| Idiomas soportados | en, de, fr, it, pl, ru, el, ar, he, ja, ko, zh, th, hi, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete unico para el motor Basalt) |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen4-35B-A3B, es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, e incorpora un modulo MTP (multi-token prediction) y un drafter de decodificacion especulativa DFlash 2 embebido en el paquete. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original de Qwen y no se reproduce en esta ficha.

La innovacion tecnica de este paquete es el proceso de merge y cuantizacion. La LoRA Multilingual-Fix (Global v3.2, 17,67 MiB, rango factorizado 37) actua exclusivamente sobre `output.weight` / `lm_head.weight` y se fusiona en el tensor BF16 original antes de cuantizar a `head_i8`. El resultado es un paquete en el que 18 de las 20 secciones son identicas al base y solo cambia la cabeza de salida, lo que preserva la coherencia del resto de pesos cuantizados. El paquete base incorpora los pesos MTP actualizados de Qwen (revision del 7 de diciembre de 2026).

## Capacidades

- Generacion de texto y razonamiento general, heredados de Qwen4-35B-A3B.
- Generacion de codigo y matematicas (la LoRA reporta ausencia de perdida en GSM8K y MMLU-Pro).
- Capacidades de vision: el paquete incluye la seccion de vision del modelo base.
- Decodificacion especulativa mediante el drafter DFlash 2 embebido y el modulo MTP.
- Soporte multilingue en 15 idiomas declarados, con supresion de fugas de chino simplificado y de mezcla de sistemas de escritura.
- Correccion especifica de escrituras: detectores para cirilico, griego, arabe, hebreo, tailandes, hangul, kana y chino tradicional.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multilingue: el modelo cubre 15 idiomas con correccion de fugas entre escrituras, lo que reduce respuestas con caracteres chinos o ingleses espurios en conversaciones en aleman, ruso o arabe.
- Traduccion y localizacion: la LoRA esta disenada especificamente para evitar que terminos en chino simplificado se cuelen en salidas en japones, coreano o chino tradicional, un fallo frecuente en pipelines de localizacion automatizada.
- Procesamiento de documentos con vision: la seccion de vision del paquete permite extraer texto de imagenes y PDFs escaneados, con salida en el idioma de destino sin contaminacion de escrituras.
- Generacion de codigo en produccion: al conservar el rendimiento en tareas de codigo y matematicas, puede integrarse en asistentes de programacion que operen en entornos con GPU de datacenter.
- Despliegue de bajo coste con decodificacion especulativa: el drafter DFlash 2 y el modulo MTP embebidos permiten acelerar la generacion en el motor Basalt sin infraestructura adicional.
- Investigacion sobre correccion de sesgos de escritura: el paquete sirve como referencia reproducible para estudiar como una LoRA de rango 37 sobre la cabeza de salida altera el comportamiento multilingue sin reentrenar el modelo.
- Servicio de chat en idiomas de escritura no latina: ruso, griego, hebreo, arabe, hindi, tailandes y vietnamita se benefician directamente de los detectores de escritura incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente afirma, citando a la autora de la LoRA, que no hay perdida de capacidad en MMLU, GSM8K ni MMLU-Pro, pero no proporciona cifras concretas.

## Requisitos de hardware

- VRAM estimada: el paquete `.basalt` ocupa 34.396.851.560 bytes (aproximadamente 34,4 GB), por lo que la inferencia requiere al menos esa cantidad de memoria, mas el espacio de trabajo del motor.
- GPU recomendadas: H100, A100 80 GB o GPUs de datacenter con al menos 40 GB de VRAM; el formato NVFP4 esta orientado a hardware con soporte de punto flotante de 4 bits.
- GPU de consumo: no es probable que quepa en tarjetas de consumo de 24 GB (RTX 4090) sin tecnicas de offload adicionales; no disponible confirmacion en la informacion proporcionada.
- Opciones de despliegue: el paquete esta disenado para el motor Basalt, que sirve archivos `.basalt` unicos y no aplica LoRAs en tiempo de ejecucion. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa mediante DFlash 2 y MTP deberia reducir la latencia frente a decodificacion autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-mlfix-v3.0-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | `.basalt` | Incluye LoRA multilingue fusionada y cuantizacion NVFP4 |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | `.basalt` | Paquete base sin la correccion multilingue |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original en BF16, sin cuantizar |

La comparacion con modelos de otros laboratorios (por ejemplo, alternativas MoE de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta atado al motor Basalt: no se puede cargar en vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad.
- La correccion multilingue se aplica solo sobre la cabeza de salida; los sesgos internos del modelo base persisten.
- La model card documenta que las versiones v3.1 y v3.2 corrigen fallos adicionales de la v3.0 (caracteres cirilicos arcaicos, tokens de glifo roto `U+FFFD`, variantes Kangxi del chino tradicional), por lo que la v3.0 aqui descrita es una version superada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es inherente al modelo base.
- La ventana de contexto no se documenta, lo que impide planificar cargas de trabajo con documentos largos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del paquete Basalt original antes de un uso comercial.
- El tamano del repositorio (137,6 GB) incluye todas las revisiones historicas; la descarga de una sola version ronda los 34,4 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-v3.0-Basalt
- Paquete base Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Writeup y demo interactiva de la LoRA: https://lost.plus/qwen4-lora?lang=en
