# vlm-policy/ckpts

## Resumen

vlm-policy/ckpts es un repositorio de checkpoints publicados por el usuario vlm-policy que recoge los pesos del proyecto *mllm-as-policy*, un conjunto de modelos de lenguaje multimodal (MLLM) ajustados para emitir acciones de robot directamente como texto, sin cabeza de accion dedicada. El repositorio no contiene un unico modelo, sino una coleccion organizada por experimentos (`<experiment>/<model>/`), con directorios de modelo independientes que incluyen `config.json`, shards safetensors, procesador y plantilla de chat, ademas de metadatos de trazabilidad (`SOURCE_CKPT.txt`) y, en algunos casos, resultados de evaluacion en JSON.

La relevancia del proyecto reside en su enfoque de vision-language-action (VLA) sin cabeza de accion: se parte de modelos Qwen2.5-VL-3B, Qwen3.5-9B y Qwen3.8-27B y se les ensena a generar secuencias de acciones como tokens de texto, lo que permite reutilizar la pila de inferencia estandar de los LLM. Los checkpoints cubren ablaciones de receta (N1-N8), inyeccion de propriocepcion, cadenas de razonamiento, interfaces de tool-calling para waypoints entre robots, formato de accion y un primer ciclo de RL con GRPO, todos evaluados sobre el benchmark LIBERO.

El repositorio es grande (532,5 GB) y esta pensado para descarga selectiva por patron de experimento mediante `snapshot_download`, no para clonado completo. La licencia es Apache 2.0 y el pipeline declarado en Hugging Face es `robotics`. No se declaran idiomas soportados ni se publican cifras agregadas de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (MLLM) basada en Qwen2.5-VL-3B, Qwen3.5-9B y Qwen3.8-27B; salida de acciones como texto, sin cabeza de accion |
| Parametros totales | Variable por checkpoint: 3B (Qwen2.5-VL-3B), 9B (Qwen3.5-9B), 27B (Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que los modelos base sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados son safetensors; se menciona LoRA-64 como variante de entrenamiento, no de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards), con `config.json`, procesador y plantilla de chat por modelo |

## Arquitectura y entrenamiento

El proyecto parte de modelos multimodales Qwen (Qwen2.5-VL-3B, Qwen3.5-9B y Qwen3.8-27B) y los ajusta mediante SFT para que emitan acciones de robot como texto plano, eliminando la cabeza de accion especifica de las arquitecturas VLA clasicas. El repositorio documenta una progresion de recetas: la serie `pre_3b_recipe/` compara 14 variantes N1-N8 sobre Qwen2.5-VL-3B (nativo, enmascarado, jitter, LoRA-64, tasas de aprendizaje 5e-5/1e-5/5e-6, intercalado, ventana aleatoria, CoT, epocas y variantes sin ventana o leaf), mientras que `pre_9b_recipe/` replica las recetas N3 y N5 sobre Qwen3.5-9B en full fine-tuning y LoRA-64.

Sobre esa base se construyen los experimentos principales: `exp0_q27_n3` con Qwen3.8-27B; `exp1_schema_proprio` con un diseno 2x2 que cruza prompt de semantica de accion y propriocepcion; `exp2_proprio_seeds` con semillas y ablaciones de propriocepcion en 3B y 9B; `exp3_cot_proprio` con semillas de cadena de razonamiento y combinacion CoT + estado; `exp4_tool_waypoint` con una interfaz de tool-calling para waypoints entre robots sobre Qwen3.5-9B; y `exp6_action_format` con ablaciones de formato de accion (W4c, reach, multi-turno W4). Ademas, `pre_rl_grpo/` contiene el primer ciclo de GRPO sobre la receta N3 de 3B, con checkpoints en los pasos 100 y 200. El entrenamiento se ejecuto en infraestructura Amazon y en nodos H800/H200 (shaipower). No se especifican en la informacion disponible el volumen de tokens, la composicion del dataset ni detalles de RLHF/DPO mas alla del mencionado GRPO.

## Capacidades

- Generacion de acciones de robot como texto a partir de observaciones visuales e instrucciones en lenguaje natural, sin cabeza de accion.
- Control visuomotor en el benchmark LIBERO, con variantes que incorporan propriocepcion del brazo.
- Razonamiento multi-paso mediante cadenas de razonamiento (variantes CoT) antes de emitir la accion.
- Tool calling para una interfaz de waypoints entre robots distintos (experimento `exp4_tool_waypoint`).
- Ejecucion multi-turno en el formato de accion W4 (`sft_q9_tool_w4_mt_libero`).
- Ajuste fino eficiente mediante LoRA-64 ademas de full fine-tuning.
- Capacidades multimodales heredadas de los modelos base Qwen2.5-VL y Qwen3.5 (vision y lenguaje), aunque el repositorio no las documenta de forma explicita.
- Alineacion por RL con GRPO sobre la receta N3 de 3B.

## Casos de uso

- Manipulacion robotica en entornos simulados tipo LIBERO: los checkpoints `sft_*_libero` estan entrenados y evaluados en tareas de manipulacion de LIBERO, por lo que sirven como punto de partida para reproducir o extender esos resultados.
- Investigacion en VLA sin cabeza de accion: permite comparar directamente el enfoque de acciones como texto frente a arquitecturas con cabeza dedicada reutilizando la pila de inferencia de un LLM estandar.
- Ablaciones controladas de receta de entrenamiento: la serie `pre_3b_recipe/` ofrece 14 variantes N1-N8 con el mismo modelo base, util para estudiar el efecto de jitter, enmascarado, LoRA, tasas de aprendizaje y CoT.
- Estudio de la propriocepcion en politicas multimodales: los experimentos `exp1_schema_proprio` y `exp2_proprio_seeds` permiten aislar la contribucion del estado del brazo y del prompt de semantica de accion.
- Interfaces de waypoints entre robots heterogeneos: `exp4_tool_waypoint` implementa un tool-call de waypoint que abstrae la morfologia del robot, adecuado para integraciones multi-robot.
- Ajuste fino con recursos limitados: las variantes LoRA-64 (`sft_n3_lora64_libero`, `sft_q9_n3_lora64_libero`) permiten adaptar el modelo a un robot o tarea nuevos sin reentrenar todos los parametros.
- Linea base para RL aplicado a politicas VLA: los checkpoints GRPO en los pasos 100 y 200 sirven como referencia para estudiar la estabilidad y el rendimiento del RL sobre acciones textuales.
- Evaluacion comparativa de formatos de accion: `exp6_action_format` proporciona variantes W4c, reach y multi-turno para medir el impacto del formato en la tasa de exito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona directorios `eval/` con resultados JSON en algunos modelos y el benchmark LIBERO como entorno de evaluacion, pero no se incluyen cifras concretas (tasas de exito, MMLU, HumanEval, GSM8K ni equivalentes) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de parametros, un modelo de 3B en precision completa requiere del orden de 6-8 GB solo para pesos, uno de 9B alrededor de 18-20 GB y uno de 27B en torno a 54-60 GB, sin contar cache KV ni el codificador visual (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: los entrenamientos se ejecutaron en nodos H800 y H200 (shaipower) y en infraestructura Amazon; para inferencia de las variantes 3B y 9B son suficientes GPU como A100 40/80 GB o H100; las variantes 27B requieren A100 80 GB, H100 o H200 en precision completa.
- Cabe en GPU de consumo: las variantes de 3B son las unicas plausibles en GPU de consumo (RTX 4090 de 24 GB o similares) en cuantizacion de 8 o 4 bits; las de 9B y 27B no caben en consumer GPU en precision completa.
- Opciones de despliegue: al ser pesos safetensors de modelos Qwen, son compatibles con pilas estandar de inferencia de LLM/VLM como vLLM, TGI o transformers; no se documenta soporte especifico de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vlm-policy/ckpts (este repositorio) | 3B / 9B / 27B segun checkpoint | no disponible | MLLM con acciones como texto, sin cabeza de accion | Apache 2.0 | Hugging Face (repo de 532,5 GB, descarga selectiva) |
| OpenVLA | 7B | no disponible en esta ficha | VLA con cabeza de accion dedicada | no disponible en esta ficha | Hugging Face |
| RT-2 | no disponible | no disponible | VLA basado en modelo vision-lenguaje | no disponible (propietario) | no disponible |
| pi0 | no disponible | no disponible | VLA con flow matching | no disponible en esta ficha | Hugging Face |

La comparativa se limita a categorias conocidas de VLA; no se dispone de cifras de rendimiento comparables en la informacion proporcionada para establecer una tabla cuantitativa.

## Limitaciones y advertencias

- El repositorio agrupa decenas de checkpoints de experimentos distintos; no existe un unico modelo "oficial" y es necesario seleccionar el experimento y el paso concretos.
- El tamano total de 532,5 GB hace inviable una descarga completa en la mayoria de entornos; debe usarse `allow_patterns` para bajar solo el modelo deseado.
- Los modelos estan entrenados y evaluados sobre LIBERO; no hay evidencia en la informacion disponible de generalizacion a robots o tareas reales fuera de ese benchmark.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma; los idiomas soportados figuran como no disponibles.
- Al emitir acciones como texto, la salida debe parsearse y validarse antes de enviarla a un controlador real; errores de formato pueden traducirse en comandos invalidos.
- El proyecto hace referencia a un repositorio de desarrollo privado (`#N`), por lo que parte de la documentacion y del codigo de entrenamiento no es publica.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de los modelos base Qwen subyacentes deben verificarse por separado.
- El repositorio se migro desde `williamium/vlm-policy-amazon` y ModelScope con verificacion sha256; conviene comprobar la integridad de los shards tras la descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vlm-policy/ckpts
- Repositorio de origen en Hugging Face: https://huggingface.co/williamium/vlm-policy-amazon
- Repositorio de origen en ModelScope: https://modelscope.cn/models/williamium/vlm-policy
- Benchmark LIBERO: no disponible en la informacion proporcionada
- Paper del proyecto: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
