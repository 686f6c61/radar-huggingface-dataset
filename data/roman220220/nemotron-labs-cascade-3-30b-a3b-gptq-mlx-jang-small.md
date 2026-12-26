# roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang-small

## Resumen

Cuantizacion en formato MLX, generada con GPTQ y el esquema de bits por componente JANG, del modelo NVIDIA Nemotron-Labs Cascade-3 30B-A3B. El autor del repositorio es roman220220 (IPSupport LLC), que parte del checkpoint BF16 original de NVIDIA y lo reduce a un paquete de 16,7 GB de pesos en 3 bits efectivos para ejecucion local en Apple Silicon. El modelo base es un transformer hibrido con mezcla de expertos (MoE) de 30.000 millones de parametros totales y unos 3.000 millones activos por token, disenado para codigo agentico, uso de terminal y llamadas a herramientas.

La relevancia de esta ficha esta en que permite ejecutar un modelo MoE de 30B en Macs de 24 GB de memoria unificada, algo inviable con los pesos BF16 (unos 60 GB). El coste medido es un aumento de perplejidad del 7,4 % en codigo y del 7,8 % en wikitext-2 frente al BF16, con una coincidencia del token top-1 del 82,5-88,0 %. Es una version "small" de dos builds publicadas por el mismo autor; la de 22 GB conserva mas calidad.

El modelo es solo texto, admite hasta 1M de tokens de contexto y utiliza etiquetas de razonamiento (modo "thinking") por defecto, desactivable mediante `enable_thinking: false` en `chat_template_kwargs`. La licencia es OpenMDW 1.1, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Mamba, atencion y expertos (MoE); tipo declarado `nemotron_h` |
| Parametros totales | 30B (aprox., segun la model card) |
| Parametros activos | 3B (aprox., segun la model card, formato A3B) |
| Longitud de contexto | Hasta 1M de tokens |
| Tipos de cuantizacion | GPTQ con bits por componente (JANG), group size 64: 8 bits en atencion, expertos compartidos y cabeza de salida; 6 bits en capas Mamba y embeddings; 3-4 bits en expertos enrutados (up 4 bits, down 3 bits); redondeo simple en cabeza de salida y embeddings. 3-bit efectivo declarado en tags |
| Idiomas soportados | No disponible (solo se indica que es un modelo de texto) |
| Licencia | OpenMDW License Agreement 1.1 (`other`, `openmdw-1.1`) |
| Formato de pesos | Safetensors para MLX (`mlx`, `safetensors`), repositorio de 16,8 GB con 16,7 GB de pesos |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de NVIDIA que combina capas de espacio de estado (Mamba), capas de atencion y capas de expertos enrutados. Con 30B de parametros totales y unos 3B activos por token, el coste de inferencia por token es comparable al de un modelo denso de 3B, pero la capacidad representacional es la de un 30B. Admite un contexto declarado de hasta 1 millon de tokens y esta orientado a tareas de ingenieria de software, uso de terminal y tool calling.

De los datos de entrenamiento del modelo base no se dispone informacion en el material consultado: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si esta documentado es el proceso de cuantizacion realizado por roman220220: GPTQ con asignacion de bits por componente (JANG), group size 64, calibrado con 64 secuencias de 512 tokens, mitad de `wikitext-2` train y mitad codigo Python de la libreria estandar. La cabeza de salida y los embeddings usan redondeo simple en lugar de GPTQ. El pipeline de cuantizacion esta publicado en el repositorio `quant-ternary`, carpeta `nemotron-extreme-quant`.

Las mediciones publicadas frente al BF16 en MLX, sobre 20 secuencias de 512 tokens de `wikitext-2` test y de codigo de la libreria estandar de Python, son las siguientes: perplejidad 6,904 frente a 6,404 en wikitext-2 (+7,8 %, KL 0,153, coincidencia de token top-1 del 82,5 %) y 4,019 frente a 3,742 en codigo (+7,4 %, KL 0,124, top-1 del 88,0 %).

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable con `enable_thinking: false` en `chat_template_kwargs`.
- Codigo: generacion, depuracion y correccion de errores; en la model card el build resolvio un bug de tipo off-by-one y dos prompts aritmeticos sencillos en una prueba de humo.
- Tool calling y function calling, con una llamada a herramienta correcta verificada en la prueba de humo.
- Uso de terminal y flujos agenticos de varios pasos por encima del prompting: el modelo base esta etiquetado como `agentic-coding` y `tool-use`.
- Contexto largo de hasta 1M de tokens, utiles para repositorios completos o sesiones prolongadas.
- Solo texto: no hay soporte de vision ni audio.
- Multilingue: no hay lista de idiomas disponible en la informacion consultada.

## Casos de uso

- Agente de codigo en local sobre Apple Silicon: el modelo puede analizar, parchear y probar repositorios usando tool calling y un contexto de hasta 1M de tokens, sin enviar codigo a la nube.
- Automatizacion de terminal: tareas encadenadas de shell donde el modelo interpreta la salida de comandos y decide el siguiente paso, con la ventaja de que la inferencia ocurre en el propio Mac.
- Asistente de depuracion interactivo: sesiones multi-turno en las que se pega un stack trace y el fragmento relevante del codigo, aprovechando el contexto largo para no truncar archivos enteros.
- Servidor compatible con OpenAI en macOS: `mlx_lm.server` expone una API HTTP con la que conectar clientes existentes (editores, scripts, agentes) apuntando a `localhost`.
- Generacion de codigo en pipelines de CI locales: scripts que llaman al servidor MLX para generar tests o documentacion en pre-commit, con coste marginal cero y sin dependencia de red.
- Prototipado de agentes con razonamiento visible: el modo thinking permite inspeccionar la traza de razonamiento durante el desarrollo de prompts y herramientas, y desactivarlo despues para reducir latencia.
- Evaluacion de cuantizaciones: por sus metricas de perplejidad y KL publicadas frente al BF16, sirve como referencia para comparar esquemas de cuantizacion en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este build cuantizado. Las unicas metricas disponibles son las mediciones de degradacion de la cuantizacion frente al BF16 en MLX:

| Metrica | BF16 | Este build (3-bit JANG small) | Diferencia |
|---|---|---|---|
| Perplejidad, wikitext-2 test | 6,404 | 6,904 | +7,8 % |
| Perplejidad, codigo Python | 3,742 | 4,019 | +7,4 % |
| KL divergencia, wikitext-2 | — | 0,153 | — |
| KL divergencia, codigo | — | 0,124 | — |
| Coincidencia token top-1, wikitext-2 | — | 82,5 % | — |
| Coincidencia token top-1, codigo | — | 88,0 % | — |

Medido sobre 20 secuencias de 512 tokens por conjunto. Las puntuaciones publicadas por NVIDIA corresponden al modelo BF16, no a este build. La velocidad en Mac no esta medida.

## Requisitos de hardware

- Memoria: los pesos ocupan 16,7 GB, por lo que el modelo cabe en Macs con 24 GB de memoria unificada, aunque de forma ajustada; el autor recomienda cerrar otras aplicaciones y mantener el contexto corto.
- GPU: disenado para Apple Silicon via MLX. No esta pensado para CUDA y no se ha validado en GPUs NVIDIA.
- Consumer GPU: no aplica directamente; para tarjetas NVIDIA habria que usar el build GGUF del mismo autor (`Nemotron-Labs-Cascade-3-30B-A3B-GGUF-jang-imatrix`), con memoria estimada no disponible en la informacion consultada.
- Despliegue: `mlx-lm` (`mlx_lm.server --model roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang-small --temp 1.0 --top-p 0.95`), o la aplicacion LLMTray en macOS con API compatible con OpenAI.
- Alternativa de mayor calidad: el build de 22 GB (`Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang`) si la memoria del equipo lo permite.
- Latencia y throughput: no disponibles; no se han medido en Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Activos/token | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este build (Cascade-3 30B-A3B, GPTQ JANG small, MLX) | 30B | 3B | 1M | OpenMDW 1.1 | Safetensors MLX, 16,7 GB | PPL +7,4-7,8 % frente a BF16 |
| Cascade-3 30B-A3B, GPTQ JANG, MLX | 30B | 3B | 1M | OpenMDW 1.1 | Safetensors MLX, 22 GB | Build mas grande del mismo autor, menor perdida |
| Cascade-3 30B-A3B, GGUF JANG imatrix | 30B | 3B | 1M | OpenMDW 1.1 | GGUF | Orientado a llama.cpp, no validado aqui |
| Nemotron-Labs Cascade-3 30B-A3B (BF16 original) | 30B | 3B | 1M | OpenMDW 1.1 | Safetensors BF16 | Referencia de calidad, licencia de NVIDIA |

No se comparan con modelos de otros fabricantes porque no hay datos de benchmarks en la informacion disponible que permitan una comparacion rigurosa; las unicas cifras publicadas son de perplejidad frente al BF16.

## Limitaciones y advertencias

- La perdida por cuantizacion es apreciable: +7,8 % de perplejidad en texto y +7,4 % en codigo, con una coincidencia de token top-1 del 82,5 % en wikitext-2. Para tareas sensibles a la precision, el build de 22 GB o el BF16 son preferibles.
- En Macs de 24 GB de memoria unificada el margen es muy estrecho: el contexto largo de 1M de tokens no sera practicable con este build, ya que la cache KV consume memoria adicional.
- Riesgo de alucinacion presente como en cualquier LLM; el modo thinking no lo elimina y aumenta el consumo de tokens.
- Comportamiento agentico y tool calling verificado solo con una prueba de humo (una llamada correcta); no hay evaluacion sistematica de fiabilidad en agentes.
- Solo texto: no hay capacidades multimodales.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta verificado.
- Licencia OpenMDW 1.1: es una licencia con terminos propios, no una licencia permisiva tipo Apache o MIT. Conviene revisar el fichero `LICENSE` y los terminos del modelo base antes de uso comercial.
- El repositorio es una conversion de terceros, distribuida "as is" y sin garantias; el autor no ha entrenado el modelo ni responde por sus salidas.
- La infraestructura de la model card incluye promocion de productos del autor (LLMTray, IPSupport Code); no afecta al funcionamiento del modelo, pero conviene separar el contenido tecnico de la promocion.
- Codigo personalizado: el repo usa `custom_code`, por lo que la ejecucion requiere confiar en el codigo del repositorio (MLX lo carga con `trust_remote_code` segun el caso).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang-small
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build MLX de 22 GB: https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-gptq-mlx-jang
- Build GGUF: https://huggingface.co/roman220220/Nemotron-Labs-Cascade-3-30B-A3B-GGUF-jang-imatrix
- Pipeline de cuantizacion: https://github.com/rromenskyi/quant-ternary/tree/main/nemotron-extreme-quant
- LLMTray (aplicacion macOS): https://www.ipsupport.us/llmtray/
- LLMTray (repositorio): https://github.com/ipsupport-llc/llmtray
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
