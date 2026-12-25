# OSMIA1/OPO-IA-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF

## Resumen
OPO-IA-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es una redistribución en formato GGUF de un ajuste fino por destilación de Qwen/Qwen4-35B-A3B, un modelo MoE de 35.896.231.808 parámetros totales con unos 3B parámetros activos por token, entrenado sobre trayectorias de código y depuración ("Fable 5") del dataset DSFFGFG456/fable-5-coding-and-debugging-traces. El autor original del repósito redistribuido es banyohavlusu23 y la cuenta OSMIA1 lo reexpone; la licencia declarada es Apache 2.0, heredada del modelo base.

El interés práctico del modelo reside en combinar un estilo de resolución de problemas de programación (leer el problema, razonar, corregir y explicar) con un coste de inferencia reducido: al ser MoE con 3B parámetros activos permite ejecutar los expertos en RAM del sistema (`--n-cpu-moe`) y mantener en GPU solo las capas de atención, de modo que puede funcionar en portátiles con GPU de 8 GB siempre que se disponga de 48 GB o más de RAM. Se distribuye en siete cuantizaciones GGUF (Q8_0 a IQ2_XXS) más el adaptador LoRA BF16 original, y exige descargar aparte la tabla de engramas/PLE (`per_layer_token_embd.weight`, 20.5B valores) que los GGUF omiten.

La relevancia inmediata es doble: por un lado, ofrece una vía lista para llama.cpp con tool calling nativo de Qwen4 y compatibilidad con clientes OpenAI; por otro, introduce una dependencia operativa poco habitual (la tabla PLE externa pasada con `--ple`) que condiciona el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con tabla de engramas/PLE por capa; no se detallan en la información disponible el número de capas ni de expertos |
| Parametros totales | 35.896.231.808 (metadatos del Hub) |
| Parametros activos | 3B (según el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XS, IQ2_XXS; engrama PLE en Q8_0 o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador BF16 en safetensors (`adapter_bf16.safetensors`) |

## Arquitectura y entrenamiento
Se trata de un ajuste fino de 1 época mediante LoRA en BF16 nativo sobre Qwen/Qwen4-35B-A3B, fusionado en FP32 y convertido a shards BF16 antes de exportarse a GGUF. El dataset de destilación es DSFFGFG456/fable-5-coding-and-debugging-traces, formado por trazas de codificación y depuración generadas por el modelo profesor "Fable 5". No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases adicionales de RLHF o DPO.

La característica arquitectónica más destacada es la existencia de una tabla de embeddings n-grama por capa (engram/PLE, `per_layer_token_embd.weight`) con 20.5B valores. El ajuste fino no modifica esta tabla, por lo que los GGUF publicados la omiten para ahorrar aproximadamente 22 GB por descarga y deben cargarse junto a una tabla externa mediante el parámetro `--ple`; sin ella llama.cpp no arranca. La tabla se ubica en RAM del sistema (`-ot per_layer_token_embd=CPU`), de modo que no consume VRAM.

## Capacidades
- Generación de texto y razonamiento orientado a tareas de programación, con énfasis en depuración (lectura del problema, razonamiento, corrección y explicación).
- Tool calling nativo con el formato `<tool_call>` de Qwen4 mediante `llama-server --jinja`, compatible con clientes OpenAI.
- Uso en flujos agénticos y de razonamiento multietapa (etiquetas tag "agentic" y "reasoning").
- Integración directa con entornos de asistencia de código como OpenCode, Cline y Roo.
- Ejecución local en llama.cpp con cuantizaciones desde 13,7 GB hasta 39,6 GB.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento explícito, visión o audio: no disponibles.

## Casos de uso
- Corrección de errores en proyectos locales: el modelo recibe fragmentos de código, un traceback y el contexto del repositorio, y devuelve un parche con la explicación del fallo; es adecuado porque el destilado se entrenó específicamente con trazas de debugging.
- Asistente de código dentro de IDEs con clientes OpenAI: se levanta `llama-server --jinja` y se conecta OpenCode o Cline, aprovechando el tool calling nativo de Qwen4 para leer y escribir ficheros.
- Pipelines de revisión de código en CI: integración con un paso que invoque al modelo para señalar regresiones, explicar diffs o generar pruebas unitarias sobre el cambio.
- Despliegue en estaciones de trabajo sin GPU de gran VRAM: con Q4_K_M (22,0 GB) y los expertos en RAM del sistema (`--n-cpu-moe 99`), un portátil con 8 GB de VRAM y 48 GB de RAM puede atender tareas de programación en local.
- Agentes de multi-paso sobre repositorios: el soporte de tool calling y el tag "agentic" permiten encadenar búsquedas de ficheros, ejecución de pruebas y ediciones sucesivas dentro de un bucle de agente.
- Experimentación en investigación sobre destilación de modelos de código: la inclusión de `adapter_bf16.safetensors` permite fusionar el LoRA con otras compilaciones de Qwen4-35B-A3B y comparar efectos de la destilación.
- Generación asistida de documentación técnica: dado un módulo, el modelo produce explicaciones de diseño y comentarios, apoyándose en el patrón "razonar y explicar" aprendido durante el ajuste.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada según cuantización: Q8_0 39,6 GB; Q6_K 30,5 GB; Q4_K_M 22,0 GB; IQ4_XS 19,7 GB; Q3_K_M 17,4 GB; IQ2_XS e IQ2_XXS por debajo (el rango declarado va de 13,7 GB a 39,6 GB).
- Requisito adicional de RAM: la tabla PLE se carga en RAM del sistema y ocupa 21,8 GB en Q8_0 o 11,5 GB en IQ4_NL; no consume VRAM si se marca `-ot per_layer_token_embd=CPU`.
- GPU recomendadas por perfil según el autor: 48 GB+ de VRAM para Q8_0 (A6000, A100 80GB, H100); 32 GB para Q6_K; 24 GB para Q4_K_M (RTX 4090, RTX 3090, L4/L40S según disponibilidad); 20 GB para IQ4_XS; 16 GB para Q3_K_M con `--n-cpu-moe 8`.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con Q4_K_M o inferiores; en GPU de portátil de 8 GB con Q4_K_M siempre que se use `--n-cpu-moe 99` y se disponga de 48 GB o más de RAM del sistema.
- Equipos solo CPU o con 12–16 GB de VRAM: IQ2_XS o IQ2_XXS, emparejadas con la tabla engrama IQ4_NL.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`, imprescindible `--ple` para la tabla engrama); no se indica soporte de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| OPO-IA-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35.896.231.808 | ~3B | no disponible | Apache 2.0 | Destilado de código y debugging; requiere tabla PLE externa; 7 cuantizaciones GGUF |
| Qwen/Qwen4-35B-A3B | 35.896.231.808 | ~3B | no disponible | Apache 2.0 (heredada) | Modelo base sin ajuste de destilación; mismo requisito de tabla PLE |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35.896.231.808 | ~3B | no disponible | Apache 2.0 | Repositorio original del que este es una re-subida; mismo contenido |
| unsloth/Qwen4-35B-A3B-GGUF | 35.896.231.808 | ~3B | no disponible | Apache 2.0 | Cuantizaciones del base; proporciona la tabla engrama IQ4_NL reutilizable con `--ple` |

## Limitaciones y advertencias
- Dependencia de la tabla PLE externa: sin `per_layer_token_embd.weight` y `--ple` el modelo no arranca en llama.cpp; hay que presupuestar 21,8 GB (Q8_0) o 11,5 GB (IQ4_NL) de RAM adicionales.
- Contexto y idiomas no especificados: no hay información sobre la longitud máxima de contexto ni sobre las lenguas cubiertas más allá del inglés de la model card, lo que dificulta planificar tareas de contexto amplio o producción multilingüe.
- Riesgo de alucinación en código: al ser un destilado de trazas de un profesor externo sin benchmarks publicados, no hay evidencia cuantitativa de precisión en generación de código ni de tasa de corrección de parches.
- Sesgos: no hay documentación sobre sesgos del base ni del dataset de destilación; se recomienda auditoría propia antes de uso en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar del base Qwen4-35B-A3B conviene verificar las condiciones del modelo base y del dataset de trazas (DSFFGFG456/fable-5-coding-and-debugging-traces) antes de redistribuir.
- Cuantizaciones muy bajas (IQ2_XS, IQ2_XXS) degradan calidad; el autor las recomienda solo para equipos con 12–16 GB de VRAM o solo CPU.
- Repositorio re-subido: la cuenta OSMIA1 reexpone el trabajo de banyohavlusu23; la procedencia final de los cambios (salvo el LoRA BF16 incluido) no está auditada en esta ficha.
- Sin métricas de latencia ni de throughput publicadas: la planificación de capacidad en producción exige mediciones propias.
- La model card menciona un enlace a Discord externo; no debe considerarse una fuente técnica fiable.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Repositorio original redistribuido: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilación: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Tabla engrama PLE Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Cuantizaciones Qwen4-35B-A3B (Unsloth, incluye engrama IQ4_NL): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Colecciones del autor original: https://huggingface.co/banyohavlusu23/collections
- Colección Qwen4 Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Colección Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Colección Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Discord citado en la model card: https://discord.gg/hKrYsatX9X
