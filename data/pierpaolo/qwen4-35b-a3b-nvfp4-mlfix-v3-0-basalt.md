# pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-v3.0-Basalt

## Resumen
Qwen4-35B-A3B-NVFP4-mlfix-v3.0-Basalt es un pack de pesos cuantizados en NVFP4 del modelo Qwen4-35B-A3B, publicado por el usuario pierpaolo. Se trata de un artefacto de inferencia empaquetado en formato `.basalt` (34,4 GB) que incorpora el LoRA Multilingual-Fix Global v3.0 de LPFchan, pre-fusionado en el `lm_head` en BF16 y cuantizado una sola vez a int8, evitando la doble cuantización de la cabeza de salida.

El objetivo del pack es corregir las fugas de chino simplificado (Hanzi), la mezcla de escrituras y las apariciones indebidas de palabras en ingles que Qwen4-35B-A3B presenta en mas de 60 idiomas no ingleses. El LoRA original es de rango 37 factorizado sobre `output.weight` y, segun el autor, no introduce latencia adicional ni degrada MMLU, GSM8K o MMLU-Pro.

Es relevante porque demuestra un flujo de trabajo reproducible de fusion de adaptadores en un artefacto cuantizado propietario, con verificacion criptografica de procedencia y comparaciones emparejadas base vs. parcheado. El modelo subyacente es un MoE de 35B parametros totales con 3B activos y contexto nativo de Qwen4, aunque los detalles exactos de contexto y composicion del dataset no se documentan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B); pack de inferencia Basalt con secciones NVFP4, int8 y fp8 |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), int8 (`dense_i8`, `head_i8`), fp8 (`hc_fp8`) |
| Idiomas soportados | en, de, fr, it, pl, ru, el, ar, he, ja, ko, zh, th, hi, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack de un solo archivo para el motor Basalt) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. El pack `.basalt` organiza los pesos en 20 secciones: expertos en NVFP4, capas densas y cabeza de salida en int8, proyecciones `hc_fp8`, tabla de n-gramas, MTP (multi-token prediction), drafter DFlash 2 embebido, vision y tokenizer. Esta estructura permite servir el modelo con decodificacion especulativa integrada sin cabezas de draft secundarias.

El proceso de construccion parte del pack base `jesdga/Qwen4-35B-A3B-Basalt` (SHA-256 `82d6bdee…9371`) y del LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.0 (rango 37, `lora_alpha=37`, escala 1.0). El adaptador se fusiona en el `lm_head.weight` BF16 original (`[248320, 2048]`) en float32, se redondea a BF16 y se cuantiza una unica vez a int8 con regla `amax/127`, redondeo bancario y bloques de 2048 filas. El resultado se inserta en la seccion `head_i8` con la misma geometria (509.552.640 B) y se actualiza la seccion `meta` con la procedencia. Las otras 18 secciones quedan byte a byte identicas al pack base. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y razonamiento en 15 idiomas declarados, con correccion de fugas de Hanzi y mezcla de escrituras en lenguas no inglesas.
- Generacion de codigo (el control de Python de 512 tokens se mantiene identico al pack base).
- Capacidades multimodales: el pack incluye la seccion de vision del modelo base.
- Decodificacion especulativa integrada mediante DFlash 2, con aceleracion de 1,23x sobre `--spec 0` (439,14 tok/s frente a 358,42 tok/s).
- Multi-token prediction (MTP) incluido en el pack.
- Preservacion de prestamos linguisticos y terminos tecnicos en ingles de forma intencionada.
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible.

## Casos de uso
- Atencion al cliente multilingue: el pack corrige las fugas de Hanzi en idiomas como aleman, frances, arabe o japones, lo que lo hace adecuado para respuestas en el idioma del usuario sin contaminacion de escrituras. La ventana de contexto exacta no esta documentada.
- Traduccion y localizacion: al preservar terminos tecnicos en ingles y suprimir mezclas de escritura, sirve para generar contenido localizado en los 15 idiomas declarados con menor tasa de errores tipograficos.
- Asistentes de codigo en produccion: el control de Python identico al pack base y la decodificacion especulativa de 439 tok/s en RTX 5090 permiten integrarlo en pipelines de autocompletado o revision con latencia baja.
- Despliegue en hardware de consumo: el pack cabe en 34,4 GB y se ha validado en una RTX 5090 de 32 GB con `--kv int8 --ple-io ram`, lo que habilita prototipos y demos locales de un MoE de 35B.
- Procesamiento de documentos con vision: la seccion de vision incluida permite tareas de extraccion o descripcion de imagenes junto con texto multilingue.
- Investigacion en cuantizacion y fusion de adaptadores: el repositorio documenta SHA-256 por seccion y verificaciones emparejadas, lo que lo convierte en una referencia reproducible para estudiar el impacto de fusionar LoRA antes o despues de cuantizar.

## Benchmarks y rendimiento
Los datos disponibles son comparaciones emparejadas entre el pack base y el parcheado en el mismo build de Basalt (RTX 5090 32 GB, `--kv int8 --ple-io ram`), no comparables con los numeros de la model card del LoRA en `UD-IQ3_S` / `llama.cpp`.

| Metrica | Base NVFP4 | mlfix-v3.0 | Notas |
|---|---|---|---|
| Tok/s ponderado (DFlash 2) | 435,61 | 439,14 | 48 respuestas por pack, 3 pasadas |
| Rango de tok/s | [399,22..456,41] | [405,00..458,52] | — |
| Precision del drafter | 47,31% | 48,50% | — |
| Longitud media de draft | 1,83 | 1,84 | — |
| Aceleracion vs. `--spec 0` | no disponible | 1,23x (358,42 tok/s) | Pasada en frio: 1,13x |
| Identidad bit a bit greedy | — | 16/16 prompts | `--effort off`, T=0, max_new=512, 4.132 tokens/pasada |
| Control ingles (119 tok) | identico | identico | — |
| Control codigo Python (512 tok) | identico | identico | — |

No se han publicado resultados de MMLU, GSM8K, HumanEval ni MMLU-Pro en la informacion disponible para este pack; el autor del LoRA afirma que no hay perdida de capacidad en esas pruebas, pero no se aportan cifras en esta ficha.

## Requisitos de hardware
- VRAM estimada: el pack ocupa 34,4 GB en disco; para inferencia completa se necesita al menos una GPU de 32 GB con cuantizacion KV int8 y `ple-io ram`, como se valido en RTX 5090.
- GPU recomendadas: RTX 5090 (32 GB) es la unica configuracion documentada; para mayor margen, A100 80 GB o H100 80 GB permitirian contexto mas largo y lote mayor, aunque no hay datos publicados.
- GPU de consumo: cabe en RTX 5090 de 32 GB; en RTX 4090 (24 GB) no cabe el pack completo sin offload adicional, no documentado.
- Opciones de despliegue: exclusivamente el motor Basalt, que sirve packs `.basalt` de un solo archivo. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es propietario y el LoRA va pre-fusionado.
- Latencia y throughput: 439,14 tok/s ponderados con DFlash 2 en RTX 5090; 358,42 tok/s con `--spec 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-mlfix-v3.0-Basalt | 35B totales / 3B activos | no disponible | `.basalt` NVFP4 | Apache 2.0 | Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt (pack base) | 35B / 3B | no disponible | `.basalt` NVFP4 | Apache 2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | adaptador r=37 sobre Qwen4-35B-A3B | no disponible | safetensors PEFT | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo original) | 35B / 3B | no disponible | safetensors BF16 | no disponible | Hugging Face |

La comparativa se limita a la familia Qwen4-35B-A3B porque no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- El pack solo funciona con el motor Basalt; no se puede cargar en runtimes estandar como vLLM, llama.cpp u Ollama, lo que limita su portabilidad.
- El LoRA esta pre-fusionado: no se puede desactivar en tiempo de ejecucion para comparar con el comportamiento original sin usar el pack base.
- La correccion multilingue se evalua solo de forma cualitativa en la model card; no se aportan cifras de reduccion de fugas por idioma ni evaluaciones independientes.
- Riesgo de alucinacion inherente al modelo base, no mitigado por el LoRA, que solo actua sobre la cabeza de salida.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo base Qwen4-35B-A3B no especifica licencia en la informacion disponible; conviene verificar los terminos del modelo original antes de uso comercial.
- La validacion se realizo en una unica configuracion de hardware (RTX 5090 32 GB); el rendimiento en otras GPU no esta documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- No se documentan sesgos conocidos, limitaciones de contexto ni comportamiento en idiomas fuera de los 15 declarados.

## Enlaces
- Repositorio del pack: https://huggingface.co/pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-v3.0-Basalt
- Pack base Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Writeup y demo del LoRA: https://lost.plus/qwen4-lora?lang=en
