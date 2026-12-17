# Rumiii/Qwen4-35B-A3B-Fable-5-Coder

## Resumen

Qwen4-35B-A3B-Fable-5-Coder es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Rumiii en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de clase 35B con aproximadamente 3B de parametros activos por token, orientado a tareas de programacion, depuracion, llamada a herramientas (tool calling) y seguimiento estricto de instrucciones en contextos agenticos.

El modelo hereda del base la capacidad multimodal de tipo image-text-to-text y una ventana de contexto declarada de hasta 1.048.576 tokens (limite arquitectonico), e incorpora un modo de razonamiento configurable mediante `reasoning_effort` con cuatro niveles (`xhigh`, `high`, `low`, `off`). Los pesos se distribuyen en BF16 listos para usar, sin adaptadores, y existe un repositorio hermano con 16 cuantizaciones GGUF para llama.cpp, Ollama y LM Studio.

Su relevancia actual radica en que combina un coste de inferencia bajo (3B activos) con una ventana de contexto muy grande y soporte nativo de tool calling y agentes, lo que lo hace adecuado para bucles agenticos de codigo donde la latencia y el consumo de memoria importan. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo transformer; tag `qwen4_moe` |
| Parametros totales | Clase 35B (el recuento de parametros del repo no esta verificado) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (limite arquitectonico) |
| Tipos de cuantizacion | BF16 (repo principal); GGUF con 16 cuantizaciones, entre ellas Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M y Q2_K |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un finetune del base Qwen/Qwen4-35B-A3B, un Mixture-of-Experts de clase 35B con unos 3B de parametros activos por token. La model card no detalla el numero de expertos, la dimension del modelo ni la composicion exacta de las capas; tampoco se especifica si el base emplea atencion lineal, decodificacion especulativa u otras innovaciones, aunque la documentacion de despliegue menciona una cabeza MTP (multi-token prediction) integrada en el base para decodificacion especulativa en vLLM.

El ajuste fino se realizo sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, orientado a trazas de programacion y depuracion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. El modelo soporta un modo de razonamiento con niveles `xhigh`, `high`, `low` y `off`, controlado mediante `reasoning_effort` en el chat template, y los parsers `qwen4` de vLLM separan el contenido de razonamiento (etiquetas think) del contenido final.

## Capacidades

- Generacion de codigo en Python, TypeScript/JavaScript, Go, Rust, Java, C/C++, C#, Ruby, Bash y PowerShell.
- Depuracion: analiza tests fallidos, stack traces y errores de build para identificar la causa y proponer la correccion.
- Tool calling y function calling: selecciona la herramienta adecuada, rellena argumentos a partir del contexto real, emite llamadas independientes en paralelo, ordena llamadas dependientes, se recupera de fallos de herramientas y solicita informacion faltante en lugar de inventarla.
- Soporte de agentes y razonamiento multi-paso, con persistencia de estado a lo largo de muchos turnos.
- Seguimiento estricto de instrucciones: respeta formato, longitud y reglas definidas, e informa cuando una peticion no es posible con las herramientas disponibles.
- Modo de razonamiento configurable (`xhigh`, `high`, `low`, `off`) en un mismo modelo.
- Capacidad multimodal image-text-to-text heredada del base (pipeline declarado `image-text-to-text`).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Agente de programacion autonomo: el modelo puede leer errores de compilacion o tests fallidos, localizar la causa y generar un parche, encadenando llamadas a herramientas (lectura de ficheros, ejecucion de tests) gracias a su soporte de tool calling y su ventana de contexto de hasta 1.048.576 tokens, que permite incluir repositorios o trazas extensas.
- Integracion en pipelines de CI/CD: con `reasoning_effort="off"` para bucles rapidos, puede analizar logs de build y proponer correcciones automaticas con baja latencia al activar solo 3B de parametros por token.
- Asistente de depuracion interactivo: ante un stack trace o un error de runtime, el modelo identifica la causa raiz y sugiere la correccion, manteniendo el estado de la conversacion a lo largo de multiples turnos.
- Automatizacion de tareas con herramientas externas: puede orquestar llamadas a APIs y funciones con argumentos derivados del contexto, gestionar fallos y pedir datos faltantes, lo que lo hace util en agentes de operaciones o soporte tecnico.
- Generacion de codigo en produccion: soporta function calling y puede integrarse en editores o asistentes de IDE para completar y refactorizar codigo en los diez lenguajes declarados.
- Analisis de imagenes con texto asociado: al heredar el pipeline image-text-to-text del base, puede procesar capturas de pantalla de errores o diagramas junto con instrucciones de codigo.
- Evaluacion y revision de codigo: con el modo de razonamiento `high` o `xhigh`, puede revisar cambios y razonar sobre casos limite antes de emitir una respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 114,2 GB, por lo que la inferencia a precision completa requiere del orden de 70-80 GB de VRAM solo para pesos, mas memoria para KV cache; no se dispone de una cifra oficial.
- Cuantizaciones GGUF: desde 23,27 GiB (Q2_K) hasta 55,87 GiB (Q8_0); Q4_K_M ocupa 33,60 GiB y se presenta como el mejor equilibrio para la mayoria de usuarios.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el BF16 requiere GPUs de clase A100/H100 de 80 GB o configuraciones multi-GPU, mientras que las cuantizaciones Q4_K_M y menores pueden caber en GPUs consumer de 48 GB o en configuraciones de 24-32 GB con cuantizaciones mas agresivas (Q2_K, Q3_K_M).
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, con parsers `qwen4` para tool calls y razonamiento y decodificacion especulativa con la cabeza MTP), SGLang (imagen `lmsysorg/sglang:qwen4`), Transformers, llama.cpp (`llama-server`), Ollama y LM Studio mediante el repositorio GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se posiciona frente a otros MoE de clase 30-40B con pocos parametros activos, pero no se pueden establecer comparaciones cuantitativas sin datos publicados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coder | Clase 35B, ~3B activos | 1.048.576 tokens | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen4-35B-A3B (base) | Clase 35B, ~3B activos | 1.048.576 tokens | no disponible | Hugging Face |
| Alternativas de clase similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: la model card solo declara ingles (`en`); no hay soporte multilingue documentado, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Alucinacion: el modelo esta entrenado para pedir informacion faltante en lugar de inventarla en el contexto de tool calling, pero no hay evaluaciones publicadas de tasas de alucinacion.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar las obligaciones de atribucion y las condiciones del modelo base.
- Recuento de parametros no verificado: el tamano de 35B proviene del nombre y de la model card, no de un recuento verificado; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir del recuento del repositorio.
- Contexto: los 1.048.576 tokens son el limite arquitectonico; el rendimiento efectivo en contextos muy largos no esta documentado.
- Despliegue: Qwen4 es una arquitectura reciente y requiere imagenes de servicio especificas (`vllm/vllm-openai:qwen4`, `lmsysorg/sglang:qwen4`) o versiones muy recientes de las librerias; el uso de `--trust-remote-code` es necesario en vLLM y SGLang.
- Datos de entrenamiento: no se detalla la composicion del dataset de ajuste fino ni si contiene datos con licencias restrictivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Fable-5-Coder
- Versiones GGUF: https://huggingface.co/Rumiii/Qwen4-35B-A3B-Fable-5-Coder-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Guia de SGLang para Qwen4: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Receta de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
