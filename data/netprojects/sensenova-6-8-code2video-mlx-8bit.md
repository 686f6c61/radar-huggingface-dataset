# netprojects/SenseNova-6.8-Code2Video-MLX-8bit

## Resumen

SenseNova 6.8 Code2Video es un modelo agéntico de 27.356.728.560 parámetros desarrollado por SenseTime (familia SenseNova), afinado a partir de Qwen3.8-27B, especializado en la creación de vídeo programático: planifica una pieza audiovisual, escribe las escenas como código, las renderiza con las herramientas de la skill `code-video` de SenseNova, inspecciona los fotogramas y revisa iterativamente turno tras turno. La ficha que nos ocupa es una conversión no oficial a formato MLX realizada por NetProjects (Internet Projects Ltd), cuantizada a 8 bits (afín, grupo 64) para el modelo de lenguaje, manteniendo la torre de visión en bf16.

El modelo base combina comprensión de imagen y texto (pipeline `image-text-to-text`) con generación de código y razonamiento multi-paso, lo que lo hace adecuado para tareas de motion design, explainers, tipografía cinética y data stories generadas íntegramente mediante código. La conversión MLX está pensada para Apple Silicon y se ejecuta con `mlx-vlm`, ofreciendo también un servidor compatible con la API de chat de OpenAI con soporte de tool calling.

Esta build de 8 bits ocupa 29,5 GB y conserva el escalado YaRN rope (factor 2) del config original, con contexto verificado de hasta 64K tokens. NetProjects publica además builds de 6 bits (22,8 GB, recomendada para agentes) y 4 bits (16,1 GB). La licencia es Apache-2.0, igual que el modelo original y Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.8-27B, con torre de vision; tag `qwen3_5` |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 64K tokens verificados en esta build (YaRN rope factor 2); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | 8-bit afín grupo 64 (LM) + bf16 (torre de vision); existen builds 6-bit y 4-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Qwen3.8-27B, con una torre de visión que procesa imágenes junto al texto (pipeline `image-text-to-text`). El checkpoint upstream no incluye cabeza de multi-token-prediction (MTP), por lo que estas builds tampoco la tienen. La conversión MLX mantiene el escalado YaRN rope con factor 2 del config original, lo que permite trabajar con contextos largos; NetProjects verificó la recuperación exacta de un dato situado en un prompt de 65.586 tokens en la build de 8 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La build de 8 bits cuantiza el modelo de lenguaje con cuantización afín de grupo 64 y conserva la torre de visión en bf16, con un tamaño de repo de 29,5 GB. NetProjects verificó la paridad con bf16 sobre 20 turnos reales de las trayectorias de producción de SenseNova (10.406 tokens puntuados): NLL medio de −0,001 frente a bf16 y 98,3% de coincidencia en el siguiente token; en 12 prompts fijos (878 posiciones teacher-forced) la coincidencia fue del 99,1%.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas agénticas.
- Generación de código: escribe escenas y piezas audiovisuales como código ejecutable.
- Comprensión de imágenes: describe y revisa fotogramas renderizados (verificado en las builds 4, 6 y 8 bits).
- Tool calling / function calling: emite bloques `<tool_call>` de Qwen3 bien formados; `mlx_vlm.server` los devuelve como tool calls parseadas de OpenAI (`finish_reason: tool_calls`).
- Soporte de agentes: flujo iterativo planificar → escribir código → renderizar → inspeccionar → revisar.
- Creación de vídeo programático: motion design, explainers, tipografía cinética y data stories.
- Contexto largo: hasta 64K tokens verificados, útil para trayectorias agénticas extensas.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de vídeo programático: el modelo planifica una pieza breve, escribe las escenas como código y las renderiza con las herramientas de la skill `code-video`; adecuado para prototipos rápidos de motion design sin editor gráfico.
- Tipografía cinética y intros: puede planificar escenas, tiempos y colores para animaciones de texto (por ejemplo, una intro de 10 segundos para una palabra), como se muestra en los ejemplos de la model card.
- Explainers y data stories: genera código que produce visualizaciones animadas a partir de datos, aprovechando su capacidad de razonamiento y de escritura de código.
- Revisión automática de renders: con la torre de visión puede analizar un fotograma renderizado y proponer cambios de layout, color o composición, cerrando el bucle de revisión.
- Agente local en Apple Silicon: desplegado con `mlx_vlm.server`, actúa como endpoint compatible con OpenAI para harnesses agénticos que necesiten tool calling y contexto largo.
- Automatización de pipelines de creación de contenido: integrado en un flujo que genere, renderice y valide piezas de vídeo de forma iterativa, con revisión humana antes de publicar.
- Asistente de código para gráficos y animación: puede ayudar a escribir código de renderizado y a depurar escenas en proyectos de motion graphics.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son las métricas de paridad de la cuantización frente a bf16:

| Metrica | 8-bit | 6-bit | 4-bit |
|---|---|---|---|
| Tamano | 29,5 GB | 22,8 GB | 16,1 GB |
| Mismo siguiente token que bf16 (turnos agénticos) | 98,3% | 96,8% | 91,7% |
| NLL vs bf16 (turnos agénticos) | −0,001 | ±0,000 | +0,032 |
| Mismo siguiente token que bf16 (12 prompts fijos, 878 posiciones) | 99,1% | 98,7% | 97,3% |

Verificaciones adicionales en la build de 8 bits: recuperación exacta de un dato en un prompt de 65.586 tokens; tool call bien formada con función y argumentos correctos; descripción correcta de una imagen de prueba.

## Requisitos de hardware

- VRAM/unified memory estimada: 29,5 GB de pesos en 8 bits, más overhead de contexto y activaciones; se recomienda al menos 36-48 GB de memoria unificada para contextos largos.
- Hardware verificado: MacBook Pro M5 Max con 128 GB, mlx 0.32.4, mlx-lm 0.32.2 y mlx-vlm 0.7.11.
- GPU: orientado a Apple Silicon (MLX); no es una build para CUDA. Para GPUs NVIDIA habría que usar el checkpoint original o sus conversiones GGUF/safetensors.
- Cabe en consumer hardware de Apple Silicon con memoria suficiente; las builds de 6 bits (22,8 GB) y 4 bits (16,1 GB) reducen el requisito.
- Despliegue: `mlx-vlm` (`mlx_vlm.generate`), `mlx_vlm.server` (API compatible con OpenAI con tool calls), integración con LM Studio según los tags.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SenseNova-6.8-Code2Video-MLX-8bit (esta ficha) | 27,36B | 64K verificado | MLX safetensors 8-bit | Apache-2.0 | Conversion no oficial para Apple Silicon |
| SenseNova-6.8-Code2Video-MLX-6bit | 27,36B | 64K verificado | MLX safetensors 6-bit | Apache-2.0 | Recomendada para agentes; 22,8 GB |
| SenseNova-6.8-Code2Video-MLX-4bit | 27,36B | 64K verificado | MLX safetensors 4-bit | Apache-2.0 | 16,1 GB; mayor deriva en turnos largos |
| sensenova/SenseNova-6.8-Code2Video (original) | 27,36B | no disponible | safetensors (bf16) | Apache-2.0 | Checkpoint upstream; requiere hardware no Apple o conversion |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial de NetProjects, no afiliada a SenseTime ni a Alibaba Cloud; para producción conviene validar frente al checkpoint original.
- La build de 4 bits deriva más de bf16 en turnos agénticos largos (91,7% de coincidencia en el siguiente token); para agentes se recomienda 6 u 8 bits.
- El código generado debe ejecutarse en un sandbox controlado y los renders revisarse antes de publicarse.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de sesgo en la información disponible.
- Idiomas soportados no documentados; el rendimiento fuera de inglés no está verificado.
- Contexto verificado de 64K tokens en esta build; superar ese límite puede degradar la calidad.
- No incluye cabeza MTP, por lo que no se beneficia de decodificación multi-token especulativa.
- Orientado a Apple Silicon; no es directamente desplegable en CUDA sin usar el checkpoint original.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` que acredita a SenseTime SenseNova y Alibaba Cloud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-8bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-6.8-Code2Video
- Build 6-bit: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-6bit
- Build 4-bit: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-4bit
- Repositorio GitHub de SenseNova (skill, guías y prompts): https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video
- Otros modelos MLX de NetProjects: https://huggingface.co/netprojects
- SenseNova-Loop-9B-Preview MLX: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-6bit
- Sitio de NetProjects: https://netprojects.com
