# shalevo/Reversing-Qwen4-35B-4bit-Quantized

## Resumen
Reversing-Qwen4-35B-4bit-Quantized es un fine-tune de Qwen4-35B-A3B, desarrollado por el usuario shalevo, cuyo objetivo es asistir en ingenieria inversa de binarios: recuperacion de simbolos en ejecutables sin simbolos, ref șinamiento de pseudocodigo de Ghidra e IDA, y descompilacion directa de ensamblador x86-64 a C/C++ mediante llamadas a herramientas MCP de Ghidra.

El modelo parte del checkpoint cuantizado en 4 bits de Unsloth del Qwen4-35B-A3B (arquitectura MoE), y ha sido ajustado sobre 8.000 ejemplos curados de ingenieria inversa y flujos de Ghidra MCP, con foco en atencion y expertos MoE. Se distribuye como pesos safetensors fusionados en 4 bits bajo licencia Apache 2.0, lo que facilita su integracion en entornos de analisis de binarios y seguridad ofensiva/defensiva.

Su relevancia actual radica en que combina un modelo MoE de ultima generacion (Qwen4) con un dominio muy especializado donde el modelo base fallaba sistematicamente: el base obtiene un 0,0 % de invocacion correcta de `decompile_function` y un 0,0 % de ejecucion de `rename_function` en funciones sin simbolos, mientras que este fine-tune alcanza el 100 % en ambos casos en el conjunto de evaluacion held-out (n=12).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformers, qwen4_moe) |
| Parametros totales | no disponible (el conteo del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el quickstart usa `max_seq_length=4096`) |
| Tipos de cuantizacion | 4 bits (bitsandbytes, pesos fusionados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un fine-tune del checkpoint `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`, un Qwen4 de arquitectura MoE con 35B de parametros totales y 3B activos (A3B), ya cuantizado en 4 bits. El ajuste se realizo sobre 8.000 ejemplos curados de ingenieria inversa y de uso de Ghidra MCP, afectando tanto a la atencion como a los expertos MoE. Los conjuntos de datos citados en la model card son `Divij/RLforDecomp` (segun el nombre, orientado a ref inf gemt con RL sobre descompilacion) y `LLM4Binary/decompile-bench`. Los pesos resultantes se fusionaron en un checkpoint 4-bit completo (safetensors) listo para inferencia con `transformers` y `unsloth`.

Las evaluaciones se realizaron de forma codiciosa (`do_sample=False`) y con el modo thinking desactivado (`enable_thinking=False`). El modelo esta entrenado para emitir bloques estrictos de tipo tool_call con JSON (`{"name": ..., "arguments": {...}}`) para las acciones de Ghidra MCP: `decompile_function`, `get_xrefs`, `get_strings`, `rename_function`, `rename_variable` y `set_comment`.

## Capacidades
- Llamada a herramientas (tool calling) en formato estricto para Ghidra MCP.
- Flujos agente multi-paso para analisis de funciones sin simbolos (`FUN_0040xxxx`): invoca `decompile_function` y `get_xrefs` antes de renombrar.
- Emision de llamadas estructuradas `rename_function`, `rename_variable` y `set_comment` tras inspeccionar el pseudocodigo.
- Ref șinamiento de pseudocodigo de Ghidra e IDA a C legible, eliminando artefactos como `__readfsqword`, `goto LABEL_...`, `undefined4` o canarios de pila.
- Descompilacion de ensamblador x86-64 crudo a C/C++ con control de flujo legible.
- Recuperacion de nombres de funciones y variables (recuperacion de identificadores) en binarios sin simbolos.
- Razonamiento de ciberseguridad y analisis de binarios como dominio principal.
- Capacidades multimodales: los tags incluyen `image-text-to-text`, pero no se detalla su uso ni se aportan ejemplos.
- Idiomas: no disponible.

## Casos de uso
- Analisis de malware con binarios tambien sin simbolos: dado un ejecutable strippeado, el modelo recorre el arbol de llamadas de abajo arriba (funciones hoja, luego llamadores y finalmente `main`) llamando a `get_xrefs` y `decompile_function` para recuperar nombres y anotar la funcionalidad de cada funcion en Ghidra.
- Pipeline automatizado de recuperacion de simbolos en Ghidra: integrado como agente MCP, emite las llamadas `rename_function`, `rename_variable` y `set_comment` directamente sobre la base de datos del proyecto, reduciendo trabajo manual en auditorias.
- Ref șinamiento masivo de pseudocodigo de decompiladores: convierte salida cruda de Ghidra o IDA (artefactos, `goto` y tipos genericos) en C limpio con nombres significativos, util para re-ingesta en buscadores de codigo o comparadores de binarios.
- Descompilacion de fragmentos de ensamblador x86-64 a C/C++: util en laboratorios de ciberseguridad y en tareas de documentacion de rutinas criticas de librerias sin documentar.
- Generacion de documentacion tecnica de drivers y firmware antiguo: a partir del pseudocodigo refinado se pueden producir especificaciones de funciones C y anotaciones de variables.
- Formacion y evaluacion de analistas: sirve como asistente guiado en ejercicios de ingenieria inversa, ya que insiste en consultar el decompilado y las referencias cruzadas antes de elucubrar.
- Comparacion de binarios y deteccion de reutilizacion de codigo: los nombres recuperados y los comentarios estructurados permiten indexar funciones y correlacionarlas entre versiones.

## Benchmarks y rendimiento
Evaluacion codiciosa (`do_sample=False`, `enable_thinking=False`) sobre conjuntos held-out no vistos en entrenamiento. Los datos provienen de la model card del autor.

| Benchmark | Metrica | Base Qwen4-35B-A3B | Reversing-Qwen4-35B (4 bits) | Mejora |
|---|---|---:|---:|---:|
| Ghidra MCP agent tool-calling (`FUN_0040xxxx`, n=12) | Paso 1 (`decompile_function`) | 0,0 % | 100,0 % | +100,0 pts |
| Ghidra MCP agent tool-calling | Paso 2 (JSON multi-tool valido) | 8,3 % | 100,0 % | +91,7 pts |
| Ghidra MCP agent tool-calling | `rename_function` ejecutado | 0,0 % | 100,0 % | +100,0 pts |
| Ghidra/IDA refinement (`Divij/RLforDecomp` test, n=15) | Token F1 | 58,1 % | 87,7 % | +29,6 pts |
| Ghidra/IDA refinement | Identifier Recovery F1 | 42,7 % | 81,4 % | +38,7 pts |
| Ghidra/IDA refinement | Sequence Similarity | 25,8 % | 64,3 % | x2,5 |
| Ghidra/IDA refinement | Artifact-Free Output | 86,7 % | 100,0 % | +13,3 pts |
| Raw x86-64 asm a C/C++ (`decompile-bench` held-out, n=8) | Token F1 | 22,7 % | 41,0 % | +18,3 pts |
| Raw x86-64 asm a C/C++ | Identifier Recovery F1 | 3,1 % | 11,4 % | x3,7 |
| Raw x86-64 asm a C/C++ | Sequence Similarity | 5,0 % | 11,5 % | x2,3 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada: no disponible. El autor indica que el conteo de parametros del repo no esta verificado y no hay estimacion de VRAM publicada.
- El repo ocupa 66,0 GB, dato que no debe interpretarse como tamano de pesos en memoria ni como VRAM necesaria.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` y `unsloth` (`FastLanguageModel.from_pretrained`, segun el quickstart). No consta soporte verificado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento en dominios IR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reversing-Qwen4-35B-4bit-Quantized | 35B totales / 3B activos segun el nombte (no verificado) | no disponible | Token F1 87,7 % en refinement; 41,0 % en asm-a-C | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base, 4 bits Unsloth) | 35B totales / 3B activos segun el nombte | no disponible | Token F1 58,1 % en refinement; 22,7 % en asm-a-C | Apache 2.0 (heredada del base) | Hugging Face |
| Otros modelos de descompilacion / IR | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico punto de comparacion documentado en la informacion disponible es el modelo base del propio fine-tune; no se han facilitado datos de modelos comparables de terceros.

## Limitaciones y advertencias
- Riesgo de alucinacion al interpretar simbolos: aunque el entrenamiento pide consultar el decompilado y las referencias cruzadas antes de asumir, no hay garantia de que siempre lo haga fuera de distribucion de entrenamiento.
- Nombres recuperados heuristicos: los identificadores propuestos por el modelo (por ejemplo `fatal` o `getcwd_safe`) son conjeturas plausibles y deben validarse manualmente antes de reutilizarse en produccion.
- Tamano de evaluacion reducido: n=12, n=15 y n=8 en los conjuntos held-out; las cifras son indicativas y no generalizan necesariamente a otros binarios o compiladores.
- El deconplilado de ensamblador crudo sigue siendo debil en terminos absolutos: Token F1 de 41,0 % e Identifier Recovery F1 de 11,4 %, aunque parta de una base muy baja (22,7 % y 3,1 %).
- Idiomas soportados no documentados; no hay garantias multilingues.
- Contexto maximo no documentado; el quickstart propone 4096 tokens, lo que limita analisis de funciones muy extensas en una sola pasada.
- Cuantizacion 4-bit: el modelo ya parte de pesos 4-bit de Unsloth y se fusiona de nuevo; puede haber degradacion asociada a la cuantizacion numerica respecto a una version BF16 del fine-tune.
- Dependencia de MCP/Ghidra: el formato de tool calling esta entrenado para los nombres y esquemas concretos de Ghidra MCP; otros entornos de herramientas pueden requerir reformateo o degradar la precision.
- Licencia Apache 2.0: uso comercial permitido; revisar obligaciones de atribucion y las condiciones heredadas del modelo base.
- Uso dual: el modelo esta orientado a ingenieria inversa y analisis de binarios; evaluar implicaciones legales y de cumplimiento en cada jurisdiccion antes de usarlo en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shalevo/Reversing-Qwen4-35B-4bit-Quantized
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit
- Dataset de refinement: https://huggingface.co/datasets/Divij/RLforDecomp
- Dataset de descompilacion: https://huggingface.co/datasets/LLM4Binary/decompile-bench
- DOI asociado: https://doi.org/10.57967/hf/12852
- Repositorio Ghidra MCP: no disponible en la informacion proporcionada
- Paper tecnico: no disponible en la informacion proporcionada
