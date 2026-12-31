# netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-3bit

## Resumen

Qwen3.6-35B-A3B-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen3.6-35B-A3B de Qwen (Alibaba Cloud), publicada por el usuario netprojects bajo el metodo propietario LayerFit. El modelo base es un transformer de mezcla de expertos (MoE) con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con una ventana de contexto de 262.000 tokens y capacidad de entrada de imagen y texto (pipeline image-text-to-text).

La relevancia de esta ficha concreta radica en su estrategia de cuantizacion: en lugar de aplicar el mismo numero de bits a todas las capas, LayerFit mide la sensibilidad de cada bloque (expertos enrutados, experto compartido, bloques de atencion y atencion lineal, embeddings y cabeza de salida) y reparte un presupuesto fijo de bits donde mas aporta. Segun el autor, con el mismo tamano de pesos que una cuantizacion uniforme de 3 bits, la concordancia top-1 con bf16 sube del 80,4 % al 91,1 % y la divergencia KL baja de 0,2258 a 0,0445.

El resultado ocupa 16,1 GB en disco, conserva la torre de vision en bf16 y se carga con las herramientas estandar mlx-vlm y mlx-lm, lo que permite ejecutar un modelo MoE de 35B en Macs Apple Silicon de 32 GB de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal y atencion completa (familia Qwen3.5 MoE, tag `qwen3_5_moe`) |
| Parametros totales | ~35B (segun el nombre del modelo base; recuento no verificado en el repo) |
| Parametros activos | ~3B por token (segun el nombre del modelo base) |
| Longitud de contexto | 262.000 tokens |
| Tipos de cuantizacion | 3 bits con precision mixta (LayerFit); router y puerta del experto compartido en bf16; torre de vision en bf16 |
| Idiomas soportados | No disponible (el modelo base es multilingue, pero el autor no publica la lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos de la familia Qwen3.5, con bloques de atencion completa y bloques de atencion lineal combinados, un router que selecciona expertos enrutados por token y un experto compartido con su propia puerta. La ficha no detalla el numero de capas, la dimension del estado oculto ni el numero de expertos por capa, por lo que esos datos se consideran no disponibles.

Esta version concreta es una cuantizacion post-entrenamiento, no un reentrenamiento. LayerFit aplica una busqueda por capa sobre un presupuesto fijo de bits: primero mide la degradacion de cada componente al reducir precision (expertos enrutados, experto compartido, bloques de atencion y atencion lineal por capa, embeddings y cabeza de salida) y despues asigna mas bits a los componentes mas sensibles. El router y la puerta del experto compartido se mantienen en bf16, y la torre de vision no se cuantiza. La receta exacta esta en `layerfit-recipe.json` dentro del repositorio. No se publican datos sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo chat, con modo de razonamiento (thinking) activado por defecto y desactivable mediante `enable_thinking: false` en los argumentos de la plantilla de chat.
- Entrada multimodal imagen-texto: el pipeline declarado es image-text-to-text y la torre de vision se conserva en bf16. La prueba de humo del autor cubre preguntas sobre una imagen, preguntas con thinking y dos imagenes.
- Razonamiento matematico: el autor reporta 18/20 en GSM8K con thinking desactivado.
- Codigo y llamadas a herramientas: el arnes de evaluacion de LayerFit incluye pasajes de codigo, tool calls y matematicas, lo que indica que el modelo base soporta function calling.
- Capacidades de agente y razonamiento multi-paso: no documentadas de forma explicita en la informacion disponible, aunque el modo thinking y el soporte de tool calls del modelo base son la base habitual para estos flujos.
- Multilingue: el arnes de evaluacion incluye ingles y "otros idiomas", pero no se publica la lista de idiomas soportados.

## Casos de uso

- Asistente local en Mac con 32 GB: el modelo cabe en 16,1 GB de memoria unificada y se ejecuta con mlx-lm o mlx-vlm, lo que permite tener un MoE de 35B con 3B activos en un portatil Apple Silicon sin GPU dedicada.
- Analisis de documentos e imagenes en local: la torre de vision en bf16 y la ventana de 262.000 tokens permiten pasar capturas, diagramas o paginas escaneadas junto con texto largo y pedir resumenes o extraccion estructurada sin enviar datos a la nube.
- Atencion al cliente automatizada: el contexto de 262.000 tokens admite historiales multi-turno muy largos y bases de conocimiento inyectadas en el prompt; el modo thinking se puede desactivar para reducir latencia en respuestas simples.
- Generacion de codigo asistida en el editor: el soporte de tool calls del modelo base y la carga mediante mlx-lm permiten integrarlo en flujos de autocompletado o refactorizacion local, con la ventaja de que los 3B activos por token mantienen el coste de decodificacion bajo.
- Razonamiento matematico y resolucion de problemas: con thinking activado y los parametros de muestreo recomendados (temperature 1.0, top_p 0.95, top_k 20, presence_penalty 1.5), el modelo sirve para tutoria o verificacion de ejercicios; el autor reporta 18/20 en GSM8K-20 con thinking desactivado.
- Prototipado de agentes con herramientas: al soportar tool calling y razonamiento multi-paso, se puede usar como planificador local en pipelines que consultan APIs o ejecutan scripts, manteniendo los datos en la maquina.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye builds de 2, 2.5, 3 y 4 bits con la misma receta LayerFit, lo que permite medir el compromiso entre tamano y fidelidad en un mismo hardware.

## Benchmarks y rendimiento

El autor publica una comparacion interna entre cuantizacion uniforme de 3 bits y LayerFit 3 bits, medida con el arnes propio (solo pesos del modelo de lenguaje, vision excluida, 32 pasajes de 512 tokens en ingles, otros idiomas, codigo, tool calls y matematicas, frente a su conversion MLX bf16 de Qwen/Qwen3.6-35B-A3B):

| Build | Pesos del modelo de lenguaje | Concordancia top-1 con bf16 | Error (KL) |
|---|---|---|---|
| 3 bits uniforme (mismos bits en todas las capas) | 15,2 GB | 80,4 % | 0,2258 |
| LayerFit 3 bits (este build) | 15,2 GB | 91,1 % | 0,0445 |

Resultado adicional reportado: GSM8K-20 con thinking desactivado, 18/20. Medicion realizada en un MacBook Pro M5 Max el 28 de noviembre de 2026. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; el autor remite a la model card de Qwen3.6-35B-A3B para los resultados oficiales del modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,1 GB de pesos en disco; el autor recomienda este build para Macs de 32 GB de memoria unificada, con opcion de "stretch" en 24 GB cerrando aplicaciones y ajustando `sudo sysctl iogpu.wired_limit_mb` a aproximadamente el 75 % de la RAM.
- Alternativas del mismo autor para otros equipos: build de 2 bits (10,3 GB) para 16 GB en modo stretch y solo texto; build de 2,5 bits (13,7 GB) para 24 GB; build de 4 bits (21,6 GB) para 32 GB en stretch o 48 GB.
- GPU recomendadas: exclusivamente Apple Silicon (el formato MLX no se ejecuta en GPU NVIDIA o AMD). El autor midio en un MacBook Pro M5 Max.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 32 GB o superior; no es compatible con GPUs consumer NVIDIA/AMD por el formato.
- Opciones de despliegue: mlx-vlm (multimodal), mlx-lm (texto), y LM Studio segun los tags del repositorio.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-LayerFit-MLX-3bit (este) | ~35B totales, ~3B activos | 262K | MLX safetensors, 3 bits | Apache-2.0 | Hugging Face, 54 descargas |
| Qwen3.6-35B-A3B (base) | ~35B totales, ~3B activos | 262K | Safetensors bf16 | Apache-2.0 | Hugging Face (oficial de Qwen) |
| Qwen3.6-35B-A3B-LayerFit-MLX-4bit (mismo autor) | ~35B totales, ~3B activos | 262K | MLX safetensors, 4 bits, 21,6 GB | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B-LayerFit-MLX-2bit (mismo autor) | ~35B totales, ~3B activos | 262K | MLX safetensors, 2 bits, 10,3 GB | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 3 bits: aunque LayerFit reduce la perdida frente a una cuantizacion uniforme, la concordancia top-1 con bf16 es del 91,1 %, no del 100 %, por lo que puede haber degradacion en tareas sensibles a precision.
- El arnes de evaluacion del autor es propio (32 pasajes de 512 tokens) y no equivale a benchmarks estandar; los numeros de GSM8K-20 (18/20) son una muestra pequena.
- El modelo solo se ejecuta en Apple Silicon mediante MLX; no hay version GGUF ni soporte para CUDA en este repositorio.
- La torre de vision se mantiene en bf16 y no se ha evaluado en el arnes de cuantizacion, por lo que su fidelidad depende del modelo base sin cuantizar.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los heredados del modelo base Qwen3.6-35B-A3B.
- La lista de idiomas soportados no esta publicada; el arnes menciona "otros idiomas" sin detallarlos.
- El recuento de parametros del repositorio no esta verificado y los datos de 35B/3B activos provienen del nombre del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio.
- El proyecto no esta afiliado a Alibaba Cloud ni al equipo de Qwen; LayerFit es una marca registrada de NetProjects.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-4bit
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
