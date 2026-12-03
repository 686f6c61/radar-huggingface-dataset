# Tensward/DeepSeek-V4.1-Flash-1017-Coding-2bit-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017 Coding 2-bit (GGUF) es una cuantización de precisión mixta del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario Tensward. El modelo base cuenta con 748.494.643.824 parámetros (aproximadamente 748,5 mil millones) y está orientado a tareas de programación y uso como agente con tool calling. Esta ficha describe exclusivamente la versión cuantizada en formato GGUF, no los pesos originales.

La particularidad de esta publicación es que mantiene los expertos enrutados en 2 bits (Q2_K) mientras conserva en precisiones superiores las capas críticas (atención y expertos compartidos en Q8_0, indexador y compresor en BF16), lo que permite ejecutar un modelo de casi 750 mil millones de parámetros en una única GPU H100 de 80 GB con unos 230 GB de RAM de host. El repositorio ocupa 392,9 GB repartidos en nueve shards, con un promedio de 4,2 bits por peso.

Es relevante ahora porque demuestra que es posible servir un modelo de esta escala en hardware de un solo nodo sin pérdida medible de calidad en tareas de código y agentes, según las pruebas del propio autor, y porque requiere un fork específico de llama.cpp (el de Unsloth) para funcionar. La licencia es MIT, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1017; la model card no detalla la arquitectura interna más allá de la presencia de expertos enrutados y expertos compartidos) |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64k, según la línea de lanzamiento de ejemplo) |
| Tipos de cuantizacion | Precisión mixta: Q2_K (expertos enrutados), MXFP4 (proyecciones down de las tres primeras capas), Q8_0 (atención y expertos compartidos), Q8_0/Q6_K (embedding de token y salida), Q6_K (`engram_kv`), BF16 (indexador y compresor), F32 (`hc_*`), MXFP8 (tabla de embedding n-grama `per_layer_token_embd`); promedio de 4,2 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (9 shards, 392,9 GB en total) |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura del modelo base más allá de los componentes que aparecen en la tabla de tipos de cuantización: hay expertos enrutados (routed experts), expertos compartidos (shared experts), un indexador, un compresor, una tabla de embedding n-grama por capa (`per_layer_token_embd`) y tensores `engram_kv` y `hc_*`. La presencia de expertos enrutados y compartidos es coherente con una arquitectura de mezcla de expertos (MoE), pero el número de expertos, la dimensión oculta y otros detalles no están disponibles en la información proporcionada.

El proceso de cuantización sí está documentado: se generó con `llama-quantize` del fork de llama.cpp de Unsloth (`b12776-mix-ef2df21`) a partir del GGUF `UD-Q8_K_XL` de Unsloth. La matriz de importancia (imatrix) se calculó sobre unos 12.000 tokens de código, tool calls y prosa general; la imatrix de Unsloth cubrió el 2,3 % de las porciones de expertos que el texto propio no alcanzó, además de 7 tensores completos, incluido `output.weight`. No hay información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en esta ficha.

## Capacidades

- Generación de texto conversacional (el repositorio incluye la etiqueta `conversational`).
- Generación y razonamiento sobre código: la cuantización está optimizada explícitamente para "coding-agent work", con imatrix calculada sobre texto de programación.
- Tool calling / function calling: la model card incluye pruebas específicas de selección de herramienta y argumentos exactos (19/20 en el conjunto de test del autor).
- Razonamiento agéntico multi-turno con ejecución real de herramientas: probado en tareas de corrección de bugs en repositorios pequeños (30/30).
- Contexto largo: probado con recuperación de detalles en repositorios de 30.000 a 54.000 tokens (20/20).
- Modo thinking: el modelo base lo soporta y se puede desactivar pasando `"chat_template_kwargs": {"enable_thinking": false}` en la plantilla de chat; las pruebas de calidad del autor se hicieron en modo no-thinking.
- Decodificación especulativa: soportada mediante un modelo draft (`dspark-DeepSeek-V4.1-Flash-1017-Q8_0.gguf`) y los parámetros `--spec-type draft-dspark` y `--spec-draft-n-max 4`.
- Idiomas: no disponible.

## Casos de uso

- Asistente de programación en producción: el modelo puede generar funciones a partir de una especificación escrita y superar tests ocultos (38/40 en el conjunto del autor), lo que lo hace adecuado para pipelines de generación de código con verificación automática.
- Agente de corrección de bugs: con soporte de tool calling y ejecución real de herramientas, puede recibir un repositorio pequeño, inspeccionar archivos, ejecutar tests y aplicar parches en conversaciones multi-turno.
- Revisión de código en repositorios de tamaño medio: su ventana de 64k tokens permite cargar repositorios completos de hasta 54.000 tokens (según las pruebas del autor) y localizar detalles alejados del final del contexto.
- Automatización de tareas de CI/CD con agentes: integrado mediante llama-server con la API compatible con OpenAI (`endpoints_compatible`), puede actuar como backend de un agente que invoca herramientas de build, test y despliegue.
- Servicio de asistencia técnica especializado en desarrollo: al ejecutarse en un solo H100 con 64k de contexto y decodificación a ~99 tok/s, es viable para un usuario concurrente con respuestas en tiempo casi interactivo.
- Investigación sobre cuantización extrema: sirve como caso de estudio reproducible de cuantización mixta a 2 bits en un MoE de 748B, con metodología de imatrix documentada y comparación contra dos proveedores de API en FP8.
- Despliegue en entornos con GPU única y mucha RAM: útil cuando no se dispone de un clúster multi-GPU pero sí de un nodo con 80 GB de VRAM y ~230 GB de RAM, gracias a la descarga de expertos a CPU (`-ot` y `--moe-cache-*`).

## Benchmarks y rendimiento

El autor publica una comparación contra dos proveedores de API que sirven el mismo modelo en FP8, sobre 110 tareas propias (ninguna de benchmarks públicos), en modo no-thinking, mayoría de 3 muestras a temperatura 1.0:

| Conjunto | Proveedor A (FP8) | Proveedor B (FP8) | Este archivo (2-bit GGUF) |
|---|---|---|---|
| Código: funciones a especificación inventada, tests ocultos (40) | 38 | 38 | 38 |
| Agente: corrección multi-turno en repos pequeños, ejecución real (30) | 30 | 30 | 30 |
| Contexto largo: detalle lejos del final en repo de 30k-54k tokens (20) | 20 | 20 | 20 |
| Tool calls: herramienta correcta y argumentos exactos (20) | 19 | 19 | 19 |

El propio autor advierte de los límites del test: no puede descartar una pérdida neta de hasta 2 tareas en los conjuntos de código y tool calls, no puede detectar pérdidas en agente y contexto largo (todos sacaron plena puntuación) y no evalúa el modo thinking. La referencia son dos servicios FP8 del modelo, no los pesos originales.

Rendimiento medido en una H100 80 GB con 230 GB de RAM, con la línea de lanzamiento indicada y build sin parchear: mediana de decodificación de 99 tok/s en el conjunto de código y 90 tok/s en turnos de agente; prefill de aproximadamente 680 tok/s en prompts de 53k tokens.

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: una GPU de 80 GB es suficiente según el autor (probado en H100 80 GB), con aproximadamente 230 GB de RAM de host. El repositorio completo son 392,9 GB en disco, pero el shard 8 (202,8 GB, tabla de embedding n-grama en MXFP8) se lee de forma perezosa desde disco.
- GPU recomendadas: H100 80 GB (única configuración probada). No hay datos para A100, RTX 4090 u otras GPU.
- GPU de consumo: no cabe en GPU de consumo; el modelo requiere 80 GB de VRAM más RAM de host y descarga de expertos a CPU.
- Despliegue: llama-server del fork de llama.cpp de Unsloth (probado con `b12823-mix-034de92`); no funciona con llama.cpp upstream según la model card. Parámetros clave de la línea de ejemplo: `-ngl 99 -fa on -c 65536 -np 1 --cache-ram 8192`, `-ot 'per_layer_token_embd=CPU,blk\.[0-9]+\.ffn_.*_exps=CPU'`, `--moe-cache-mib 55000 --moe-cache-cpu-share 0.80`, `-b 4096 -ub 4096`, `-t` igual al número de núcleos físicos y `-tb 24`. Compatible con endpoints estilo OpenAI.
- Decodificación especulativa: requiere el draft `dspark-DeepSeek-V4.1-Flash-1017-Q8_0.gguf` de Unsloth y `--spec-type draft-dspark --spec-draft-n-max 4`.
- Latencia y throughput: mediana de 99 tok/s en decodificación (código), 90 tok/s en turnos de agente y ~680 tok/s de prefill en prompts de 53k tokens, en la configuración indicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (Tensward, 2-bit GGUF) | 748,5B | 64k | Mixta, 4,2 bits/peso | MIT | Hugging Face, 177 descargas |
| DeepSeek-V4.1-Flash-1017 (original) | 748,5B | no disponible | BF16/FP8 (original) | MIT | Hugging Face (deepseek-ai) |
| Unsloth UD-Q8_K_XL (GGUF) | 748,5B | no disponible | Q8_K_XL | MIT | Hugging Face (unsloth) |

No se dispone de datos de benchmarks públicos ni de otros modelos comparables de la misma categoría en la información proporcionada, por lo que la comparación se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización a 2 bits de los expertos enrutados puede introducir degradación no detectada por el test del autor: el propio autor reconoce que no puede descartar una pérdida neta de hasta 2 tareas en código y tool calls.
- Las pruebas de calidad se hicieron en modo no-thinking; el rendimiento en modo thinking no está evaluado.
- La referencia son dos servicios FP8 del modelo, no los pesos originales, por lo que la comparación no mide la pérdida absoluta frente al modelo sin cuantizar.
- Requiere un fork específico de llama.cpp (Unsloth); no es compatible con llama.cpp upstream según la model card, lo que limita la portabilidad y el soporte.
- El despliegue exige 80 GB de VRAM más ~230 GB de RAM y lectura perezosa de un shard de 202,8 GB desde disco; el rendimiento depende en gran medida del almacenamiento y de la configuración de caché de expertos.
- La matriz de importancia se calculó sobre solo ~12.000 tokens de texto propio; el 2,3 % de las porciones de expertos y 7 tensores completos se cubrieron con la imatrix de Unsloth, lo que puede dejar zonas subrepresentadas.
- Idiomas soportados: no disponible; no se puede confirmar el comportamiento multilingüe.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el riesgo habitual de los modelos generativos.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright y verificar las licencias de las fuentes de la imatrix (PSF para extractos de la librería estándar de Python 3.12 y CC BY-SA para el fragmento de WikiText-2), que no se redistribuyen en el repositorio.
- Solo 177 descargas y 1 like en el momento de la consulta: es una publicación reciente (creada el 29 de noviembre de 2026) con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tensward/DeepSeek-V4.1-Flash-1017-Coding-2bit-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- llama.cpp (autores ggml/llama.cpp): https://github.com/ggml-org/llama.cpp
