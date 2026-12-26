# shalevo/Reversing-Qwen4-35B-4bit-Quantized

## Resumen
Reversing-Qwen4-35B-4bit-Quantized es un adaptador LoRA de rango 16 publicado por el usuario shalevo sobre el modelo MoE cuantizado a 4 bits `Qwen4-35B-A3B` (variante de Unsloth en bnb-4bit). El adaptador esta especializado en ingenieria inversa: llamadas a herramientas de Ghidra mediante MCP (Model Context Protocol), recuperacion de simbolos en binarios sin simbolos (stripped) y descompilacion de pseudocodigo de Ghidra/IDA y de ensamblador x86-64 crudo a C/C++.

El problema que resuelve es concreto: el modelo base tiende a responder con prosa conversacional en lugar de emitir llamadas estructuradas a herramientas de Ghidra, y no limpia el pseudocodigo del descompilador. El adaptador se entrena para emitir bloques `tool_call` estrictos con acciones como `decompile_function`, `get_xrefs`, `rename_function`, `rename_variable` y `set_comment`, y para producir C legible con identificadores recuperados.

Es relevante ahora porque los flujos de reversing asistidos por LLM sobre binarios reales dependen de la fiabilidad en el uso de herramientas y de la calidad del codigo generado; este adaptador reporta mejoras muy grandes frente al modelo base en tareas held-out, aunque con conjuntos de evaluacion pequenos (n entre 8 y 15) y en un repositorio recien publicado (26 de diciembre de 2026) con 0 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (adaptador LoRA de rango 16 sobre el modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B (modelo base; el adaptador LoRA es de rango 16 y no incrementa el computo de forma significativa) |
| Parametros activos | 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa `max_seq_length=4096`) |
| Tipos de cuantizacion | 4 bits (bnb-4bit del modelo base, segun `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`) |
| Idiomas soportados | no disponible (la model card no enumera idiomas; el entrenamiento es sobre codigo, pseudocodigo y ensamblador) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio PEFT/LoRA; tamano del repo 1.9 GB) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 16 entrenado con Unsloth sobre `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`, un transformer de mezcla de expertos con 35B parametros totales y 3B activos, cuantizado a 4 bits. El adaptador afecta a las capas de atencion y a los expertos MoE, segun indica la model card.

El entrenamiento se realizo sobre 8.000 ejemplos curados de ingenieria inversa y de flujos Ghidra MCP, con datos derivados de los datasets `Divij/RLforDecomp` y `LLM4Binary/decompile-bench`. La model card no detalla el numero total de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF/DPO. Las tres capacidades objetivo son: (1) llamada a herramientas Ghidra MCP con esquema JSON estricto, (2) refinamiento de pseudocodigo de Ghidra/IDA eliminando artefactos como `__readfsqword`, etiquetas `goto LABEL_`, `undefined4` y canarios de pila, y (3) descompilacion directa de ensamblador x86-64 a C/C++. Las evaluaciones se hicieron con decodificacion voraz (`do_sample=False`) y sin modo de razonamiento (`enable_thinking=False`), segun la model card.

## Capacidades
- Generacion de texto y conversacion en el contexto de analisis de binarios.
- Llamada a herramientas estructurada (tool calling) con el esquema de Ghidra MCP: `decompile_function`, `get_xrefs`, `get_strings`, `rename_function`, `rename_variable`, `set_comment`.
- Flujos de agente multi-paso: inspeccionar primero (pseudocodigo, referencias cruzadas, cadenas) y solo despues renombrar y anotar.
- Refinamiento de pseudocodigo de Ghidra/IDA a C limpio con nombres de funcion y variable recuperados.
- Descompilacion de ensamblador x86-64 crudo a C/C++ con reconstruccion de flujo de control.
- Recuperacion de simbolos en funciones sin simbolos (`FUN_0040xxxx`, `local_*`, `uVar*`).
- No se documentan capacidades de vision, audio ni multilingues.

## Casos de uso
- Analisis de malware en binarios stripped: el modelo recorre el arbol de llamadas de abajo arriba (funciones hoja, llamadores, `main`) usando `get_xrefs` y `decompile_function`, y propone nombres como `fatal` o `getcwd_safe`, reduciendo el tiempo de triaje manual.
- Ingenieria inversa de firmware o binarios propietarios: el modelo convierte el pseudocodigo del descompilador en C legible y elimina artefactos de compilador, lo que acelera la revision de logica de negocio en aplicaciones sin fuente.
- Integracion de un agente LLM en un pipeline de seguridad: el adaptador emite JSON valido de llamada a herramientas, por lo que puede conectarse a un servidor Ghidra MCP y automatizar renombrado y anotaciones sobre bases de codigo grandes.
- Formacion y documentacion: genera comentarios concisos y renombra simbolos para producir un informe de analisis legible sobre una muestra binaria.
- Reconstruccion de bibliotecas perdidas: a partir de ensamblador x86-64 de funciones como lectores de socket, reconstruye control de flujo y firmas C/C++ para comparar con versiones conocidas.
- Deteccion de vulnerabilidades asistida: al reconstruir C con nombres significativos (por ejemplo `stream_socket::read_some`), el revisor puede aplicar reglas estaticas o revision manual sobre codigo mas claro que el pseudocodigo crudo.
- Evaluacion comparativa en investigacion de LLM para descompilacion: el adaptador sirve como punto de partida para medir Token F1, F1 de recuperacion de identificadores y similitud de secuencia sobre `decompile-bench`.

## Benchmarks y rendimiento
Resultados de la suite de evaluacion held-out publicada en la model card (decodificacion voraz, sin modo de razonamiento):

| Benchmark | Metrica | Base Qwen4-35B-A3B | Reversing-Qwen4-35B (4 bits) | Mejora |
|---|---|---|---|---|
| Ghidra MCP Agent Tool-Calling (n=12) | Paso 1 (`decompile_function`) | 0,0 % | 100,0 % | +100,0 pts |
| Ghidra MCP Agent Tool-Calling (n=12) | Paso 2 (JSON multi-herramienta valido) | 8,3 % | 100,0 % | +91,7 pts |
| Ghidra MCP Agent Tool-Calling (n=12) | `rename_function` ejecutado | 0,0 % | 100,0 % | +100,0 pts |
| Ghidra / IDA Refinement (`RLforDecomp` test, n=15) | Token F1 | 58,1 % | 87,7 % | +29,6 pts (+51 %) |
| Ghidra / IDA Refinement (n=15) | F1 de recuperacion de identificadores | 42,7 % | 81,4 % | +38,7 pts (~2x) |
| Ghidra / IDA Refinement (n=15) | Similitud de secuencia | 25,8 % | 64,3 % | 2,5x |
| Ghidra / IDA Refinement (n=15) | Salida libre de artefactos | 86,7 % | 100,0 % | +13,3 pts |
| Asm x86-64 a C/C++ (`decompile-bench` held-out, n=8) | Token F1 | 22,7 % | 41,0 % | +18,3 pts (+80 %) |
| Asm x86-64 a C/C++ (n=8) | F1 de recuperacion de identificadores | 3,1 % | 11,4 % | 3,7x |
| Asm x86-64 a C/C++ (n=8) | Similitud de secuencia | 5,0 % | 11,5 % | 2,3x |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros benchmarks generalistas.

## Requisitos de hardware
- El adaptador LoRA se carga sobre el modelo base cuantizado a 4 bits (`unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`): se necesita VRAM adicional para el modelo base, no solo para el repositorio de 1,9 GB del adaptador.
- Con 35B parametros totales en 4 bits, la estimacion bruta de pesos ronda 17,5 GB (mas memoria para cache KV y activaciones); los 3B parametros activos reducen el computo por token pero no la huella de memoria.
- La model card no proporciona estimaciones de VRAM, GPU recomendadas, latencia ni throughput; estos datos no estan disponibles.
- El quickstart usa `load_in_4bit=True`, `max_seq_length=4096` y `offload_layers="auto"`, lo que sugiere que el modelo puede ejecutarse en GPU de consumo con descarga de capas a CPU si la VRAM es insuficiente.
- Opciones de despliegue: PEFT/Unsloth para servir sobre el modelo base; el repositorio no documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La cuantizacion citada es bnb-4bit, propia de bitsandbytes, no GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reversing-Qwen4-35B-4bit-Quantized | 35B totales / 3B activos (MoE, 4 bits) | no disponible | Reversing con Ghidra MCP y descompilacion | Apache 2.0 | Hugging Face, 0 descargas, 2 likes |
| `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit` (base) | 35B totales / 3B activos (MoE, 4 bits) | no disponible | Uso general y tool calling generico | no disponible en la informacion | Hugging Face |
| Modelos de descompilacion tipo LLM4Binary | no disponible | no disponible | Descompilacion (referencia de dataset `decompile-bench`) | no disponible | dataset en Hugging Face |
| Modelos generalistas para tool calling (Qwen/GPT) | no disponible | no disponible | Agentes y tool calling generico | no disponible | no disponible |

No hay comparativas adicionales publicadas en la informacion disponible; la unica comparacion directa con datos es la del modelo frente a su base en la seccion de benchmarks.

## Limitaciones y advertencias
- Los conjuntos de evaluacion son muy pequenos (n=12, n=15 y n=8): las mejoras reportadas, aunque grandes, tienen alta varianza y no garantizan generalizacion a binarios de otras arquitecturas, compiladores u ofuscaciones.
- El modelo esta especializado en x86-64 y en el ecosistema Ghidra/IDA; no se documenta soporte para ARM, MIPS, WebAssembly ni otros formatos.
- Riesgo de alucinacion en la reconstruccion de codigo: la descompilacion de ensamblador aun obtiene Token F1 de 41,0 % y F1 de identificadores de 11,4 %, por lo que el codigo generado debe revisarse manualmente en entornos criticos.
- El formato de prediccion depende de etiquetas `tool_call` y de un esquema JSON concreto; los cambios de esquema o del servidor Ghidra MCP pueden degradar la tasa de exito.
- El modelo es un adaptador LoRA: no puede desplegarse sin el modelo base cuantizado `unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`, y el repositorio de 1,9 GB no incluye el modelo base completo.
- Uso dual: aunque la licencia es Apache 2.0, la aplicacion de ingenieria inversa puede estar restringida por licencias de software, disclaimers de seguridad o legislacion local (por ejemplo, evasion de protecciones); corresponde al usuario verificar el contexto legal.
- No se documentan idiomas soportados ni sesgos conocidos; no hay informacion sobre composicion del dataset de entrenamiento ni sobre filtrado de datos maliciosos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shalevo/Reversing-Qwen4-35B-4bit-Quantized
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit
- Dataset de refinamiento: https://huggingface.co/datasets/Divij/RLforDecomp
- Benchmark de descompilacion: https://huggingface.co/datasets/LLM4Binary/decompile-bench
