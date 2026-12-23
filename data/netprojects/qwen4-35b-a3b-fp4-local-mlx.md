# netprojects/Qwen4-35B-A3B-FP4-Local-MLX

## Resumen
Qwen4-35B-A3B-FP4-Local-MLX es una conversion a formato MLX de los pesos de 4 bits publicados por NVIDIA para su modelo Qwen4-35B-A3B en variante FP4-Local, pensada para ejecutarse en Macs con Apple Silicon. El modelo original es un mixto de expertos (MoE) de la familia Qwen4 desarrollado por el equipo Qwen (Alibaba), orientado a tareas de texto e imagen, con 35.000 millones de parametros totales y 3.000 millones activos por token.

La relevancia de esta version radica en que conserva bit a bit los tensores de lenguaje en NVFP4 (4 bits) y MXFP8 (8 bits) de NVIDIA, reordenados al layout que lee MLX sin recuantizar, lo que permite ejecutar un MoE multimodal de 35B en hardware de consumo de Apple. Incluye soporte de thinking mode, llamadas a herramientas, vision y una cabeza de prediccion multi-token (MTP) que acelera la decodificacion.

El repositorio ocupa 34,9 GB, esta bajo licencia Apache-2.0 y fue publicado por Paris Michalas (NetProjects), sin afiliacion con NVIDIA ni con el equipo Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixto de expertos (MoE) multimodal, con cabeza MTP y tabla de embeddings n-gram |
| Parametros totales | 35.000 millones (35B), segun la model card |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos enrutados y tabla n-gram; MXFP8 (8 bits) en atencion, expertos compartidos y cabeza de salida; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout MLX (libreria mlx) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura MoE multimodal: combina un transformer con expertos enrutados dispersos (activando 3.000 millones de los 35.000 millones de parametros por token) con una torre de vision en BF16, una tabla de embeddings de n-gram y una cabeza de prediccion multi-token (MTP). La atencion, los expertos compartidos y la cabeza de salida se almacenan en MXFP8 (8 bits), mientras que los expertos enrutados y la tabla n-gram lo hacen en NVFP4 (4 bits). El factor de escala unico de la tabla n-gram se multiplica en las dos matrices BF16 que la leen.

NVIDIA entreno este checkpoint mediante destilacion con conciencia de cuantizacion (quantization-aware distillation) para igualar al modelo original en 4 bits. El build MLX no reentrena ni recuantiza: reordena los pesos de NVIDIA a revision `fffdb878884da620f04712f9f7c787ef8c5cd546` (derivada de `Qwen/Qwen4-35B-A3B`, revision `849378c8`) manteniendo byte a byte los tensores empaquetados de 4 y 8 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni sobre el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento, con modo "thinking" activado por defecto mediante etiquetas think; se puede desactivar con `--no-enable-thinking`.
- Comprension de imagenes y respuesta a preguntas sobre imagenes (pipeline image-text-to-text).
- Generacion de codigo.
- Matematicas de nivel escolar (49 de 50 problemas de GSM8K correctos sin thinking, segun las comprobaciones del autor).
- Llamadas a herramientas (tool calling) verificadas por el autor.
- Decodificacion especulativa mediante la cabeza MTP integrada, usando el mismo repositorio como modelo borrador.
- Capacidades multilingues: no disponible.
- Generacion de respuestas en modo conversacional.

## Casos de uso
- Asistentes de programacion locales en macOS: el modelo puede ejecutarse con mlx-vlm y servir respuestas de codigo a 62 tokens por segundo (82 con MTP) en un MacBook Pro M5 Max, adecuado para entornos de desarrollo en Apple Silicon sin GPU externa.
- Atencion al cliente multimodal: el pipeline image-text-to-text y el contexto de hasta 1.048.576 tokens permiten mantener conversaciones largas o procesar documentos extensos con imagenes adjuntas.
- Analisis de documentos e imagenes en local: la torre de vision en BF16 permite hacer preguntas sobre capturas, fotos o diagramas manteniendo los datos en el dispositivo.
- Agentes con uso de herramientas: el soporte de tool calling y el modo thinking hacen viable construir flujos multi-paso (busqueda, calculo, generacion de codigo) locales.
- Extraccion y transformacion de datos: tareas como escribir parsers CSV o procesar texto estructurado, que el autor incluye entre los ejemplos de prueba con MTP.
- Despliegue como servidor compatible con OpenAI en estaciones de trabajo Apple: `mlx_vlm.server` expone el modelo en el puerto 8080 para integrarlo con clientes existentes.
- Investigacion sobre cuantizacion NVFP4/MXFP8 en Apple Silicon: el build permite evaluar el rendimiento de los formatos de NVIDIA reordenados en MLX sin perder la fidelidad de los pesos.

## Benchmarks y rendimiento
Resultados publicados por NVIDIA para el checkpoint base (el autor declara que no los ha vuelto a ejecutar):

| Peso | GPQA Diamond | IFBench | MMMU-Pro | SciCode | AA-LCR | Terminal-Bench 2.1 |
|---|---|---|---|---|---|---|
| Original (BF16) | 86,53 | 51,90 | 73,66 | 45,58 | 82,41 | 83,71 |
| NVIDIA FP4-Local | 85,77 | 53,21 | 72,68 | 45,97 | 82,81 | 84,27 |

Mediciones propias del build MLX (MacBook Pro M5 Max, mlx-vlm 0.8.6, 23 de diciembre de 2026):

| Metrica | Valor |
|---|---|
| Tokens por segundo escribiendo codigo (sin MTP) | 62 |
| Tokens por segundo escribiendo codigo (con MTP) | 82 |
| Tokens por segundo escribiendo prosa (sin MTP) | 61 |
| Tokens por segundo escribiendo prosa (con MTP) | 72 |
| Lectura de prompt de 7.634 tokens | 1.930 tokens por segundo |
| Memoria pico en pruebas | 37 GB |
| GSM8K (thinking desactivado) | 49/50 |

## Requisitos de hardware
- Memoria pico observada: 37 GB en un MacBook Pro M5 Max; el repositorio ocupa 34,9 GB en disco.
- Pensado para Apple Silicon con memoria unificada abundante; se recomienda al menos un equipo con 48 GB o 64 GB de memoria unificada.
- No cabe en GPUs de consumo NVIDIA de 24 GB como la RTX 4090, ya que el modelo completo requiere del orden de 35-40 GB.
- El despliegue se realiza con la libreria MLX y mlx-vlm (0.8.6 o superior): inferencia con `mlx_vlm.generate` y servidor compatible con OpenAI con `mlx_vlm.server`.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al tratarse de pesos en layout MLX con formatos NVFP4/MXFP8.
- Rendimiento medido: 61-62 tokens por segundo en generacion sin MTP y 72-82 con MTP; prefill de 1.930 tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nvidia/Qwen4-35B-A3B-FP4-Local | 35B (3B activos) | 1.048.576 | GPQA Diamond 85,77; IFBench 53,21; MMMU-Pro 72,68 | Apache-2.0 | Hugging Face, para GPUs Blackwell de NVIDIA |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (3B activos) | 1.048.576 | GPQA Diamond 86,53; IFBench 51,90; MMMU-Pro 73,66 | Apache-2.0 | Hugging Face, pesos completos BF16 |
| netprojects/Qwen4-35B-A3B-FP4-Local-MLX | 35B (3B activos) | 1.048.576 | Mismos pesos que NVIDIA FP4-Local; 62-82 tokens por segundo con MTP en M5 Max | Apache-2.0 | Hugging Face, 34,9 GB, solo MLX/Apple Silicon |

## Limitaciones y advertencias
- La model card no incluye informacion sobre idiomas soportados ni sobre sesgos conocidos.
- Como en cualquier modelo de lenguaje, existe riesgo de alucinacion; el modo thinking no elimina este riesgo y los benchmarks se heredan de NVIDIA sin verificacion independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el mismo dia de su publicacion; es una conversion reciente sin comunidad que la valide.
- Compatible unicamente con el ecosistema MLX y Apple Silicon; no puede cargarse en GPUs NVIDIA ni en frameworks como vLLM o llama.cpp.
- El requisito de memoria pico (37 GB) excluye equipos con 32 GB o menos de memoria unificada.
- Aunque la licencia es Apache-2.0, el autor no esta afiliado a NVIDIA ni al equipo Qwen; para producción conviene revisar el fichero `NOTICE` con los cambios realizados y la model card original de NVIDIA.
- No se verifican los parametros por el recuento automatico del repositorio; las cifras de tamano proceden de la model card del autor.

## Enlaces
- Repositorio MLX: https://huggingface.co/netprojects/Qwen4-35B-A3B-FP4-Local-MLX
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Autor: https://netprojects.com
