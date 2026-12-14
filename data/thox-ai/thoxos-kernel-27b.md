# Thox-ai/ThoxOS-Kernel-27B

## Resumen

ThoxOS-Kernel-27B es un ajuste fino de parámetros completos realizado por THOX.ai sobre el modelo comunitario JonathanColetti/Qwen3.8-27B-Uncensored, una variante sin censura de la familia Qwen 3.8. El modelo está especializado en tareas de kernel Linux, administración de sistemas, runbooks de servicio y shell, diagnóstico de compilaciones de ThoxOS y operaciones de MeshStack sobre hosts de THOX. Además de su uso directo, actúa como modelo profesor para la familia reducida de modelos ThoxOS-Kernel.

El modelo se distribuye en safetensors y en cuantizaciones GGUF Q8_0 y Q4_K_M, con soporte para llama.cpp y Ollama, y está pensado para ejecutarse en PC o GPU (no en los dispositivos THOX de 12 GB de RAM, dado que el archivo Q4_K_M ocupa 16,55 GB). La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

La relevancia actual del modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, se orienta a tareas de operación de sistemas con un formato de evaluación propio (THOX standard evaluation) que mide precisión en razonamiento, uso de herramientas y comportamiento ante ausencia de herramientas aplicables. El autor publica tanto los resultados del ajuste como los del modelo base con las mismas semillas, lo que permite comparar el efecto del fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.8; tag `qwen3_5` en Hugging Face) |
| Parametros totales | 27B (según denominación del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (16,55 GB), Q8_0 (28,60 GB), safetensors en dos shards (49,83 GB + 4,89 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de JonathanColetti/Qwen3.8-27B-Uncensored, un build comunitario de la familia Qwen 3.8, y THOX.ai realizó sobre él un ajuste fino de parámetros completos (no LoRA ni adaptadores). El repositorio incluye además un archivo `model-mtp.safetensors` de 849 MB, compatible con decodificación especulativa multi-token (MTP), aunque la model card no detalla su uso ni su configuración.

El entrenamiento se orientó a datos de operación de sistemas: kernel Linux, runbooks de servicios y shell, compilación y diagnóstico de ThoxOS y operaciones de MeshStack. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El autor declara que el modelo pasó sus puertas de evaluación (GATE-PASSED) bajo el alcance de puntuación de respuesta final el 2026-11-01, con veredicto HELD para el alcance de completado bruto, y que los pesos publicados son byte-idénticos al artefacto evaluado (verificación SHA-256 archivo por archivo).

## Capacidades

- Generación de texto y razonamiento en tareas de matemáticas y ciencia (evaluado con GSM8K, MATH niveles 1–4 y ARC-Challenge).
- Uso nativo de herramientas (function calling): 94% de llamadas nativas realizadas en el conjunto de evaluación del autor.
- Rechazo de llamadas cuando ninguna herramienta ofrecida es aplicable: 100% en el conjunto de 100 preguntas sin herramienta adecuada.
- Conocimiento especializado en kernel Linux, administración de sistemas, shell y runbooks de servicio.
- Soporte de modo de razonamiento (thinking), con etiquetas think, activado durante la evaluación publicada.
- Capacidades de agente para tareas de operación de sistemas y diagnóstico.
- Multilingüe: no disponible; el modelo declara únicamente inglés.
- Visión y audio: no disponibles.

## Casos de uso

- Asistencia en administración de sistemas Linux: el modelo puede interpretar salidas de comandos, proponer secuencias de diagnóstico y redactar runbooks de servicio, aprovechando su ajuste específico sobre datos de sysadmin y shell.
- Automatización de operaciones con tool calling: con un 94% de llamadas nativas correctas en el conjunto del autor, es adecuado para agentes que invocan herramientas de sistema (consulta de estado, reinicio de servicios, lectura de logs) en pipelines controlados.
- Diagnóstico de compilaciones de ThoxOS: el ajuste incluye datos de build y diagnóstico del sistema operativo propio de THOX, por lo que puede asistir en la interpretación de errores de compilación y en la propuesta de correcciones.
- Generación de runbooks y documentación operativa: puede redactar procedimientos paso a paso para servicios y tareas de mantenimiento a partir de descripciones de infraestructura.
- Modelo profesor para destilación: el autor lo emplea como teacher de la familia ThoxOS-Kernel, de modo que puede usarse para generar datos de entrenamiento de modelos más pequeños especializados en operación de sistemas.
- Despliegue local en estación de trabajo con GPU: al estar disponible en GGUF Q4_K_M (16,55 GB), puede ejecutarse con Ollama o llama.cpp en equipos con GPU de consumo de gama alta, manteniendo los datos de infraestructura en local.
- Agente de operaciones con rechazo seguro: su 100% de no-llamada cuando ninguna herramienta encaja lo hace apto para entornos donde una invocación incorrecta de herramienta tiene coste operativo.

## Benchmarks y rendimiento

Resultados de la THOX standard evaluation publicada el 2026-12-13 (50 ítems por conjunto, Ollama 0.40.22, thinking activado, semilla por ítem, NVIDIA L40S). El autor advierte de ±4 puntos a 150 ítems y ±7 a 50 ítems, por lo que diferencias pequeñas deben tratarse como empates.

| Test | Base (Qwen3.8-27B-Uncensored) | ThoxOS-Kernel-27B |
|---|---|---|
| GSM8K accuracy | 88,0% | 90,0% |
| MATH L1–4 accuracy | 78,0% | 70,0% |
| ARC-Challenge accuracy | 98,0% | 96,0% |
| Tool calls: llamada nativa realizada | 100,0% | 94,0% |
| Tool calls: coincidencia exacta | 60,0% | 38,0% |
| Sin llamada cuando ninguna herramienta encaja | 96,0% | 100,0% |
| GSM8K mediana de tokens de respuesta | 222 | 213 |
| MATH mediana de tokens de respuesta | 280 | 244 |
| ARC mediana de tokens de respuesta | 108 | 178 |

| Cuantizacion | Tamano | GSM8K | MATH L1–4 | ARC-C | Tool calls (nativas / exactas) |
|---|---|---|---|---|---|
| Q4_K_M | 16,55 GB | 90,0% | 70,0% | 96,0% | 94% / 38,0% |
| Q8_0 | 28,60 GB | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 16,55 GB, por lo que se necesita al menos esa cantidad de VRAM o de memoria unificada para inferencia completa en GPU; el Q8_0 ocupa 28,60 GB.
- GPU recomendadas: el autor evaluó en una instancia AWS con NVIDIA L40S; por tamaño, encajan GPU con 24 GB o más (RTX 3090, RTX 4090, A10G, L40S, A100, H100). En GPUs de 24 GB el Q4_K_M deja poco margen para contexto largo.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 con la cuantización Q4_K_M; no cabe en los dispositivos THOX (ThoxMini y ThoxClip, 12 GB de RAM), según advierte el propio autor.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxos-kernel-27b`), llama.cpp y safetensors para servidores de inferencia compatibles; la model card no confirma soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxOS-Kernel-27B | 27B (no verificado) | no disponible | Kernel Linux y operaciones de sistemas, tool calling | Apache 2.0 | Hugging Face, Ollama, GGUF |
| JonathanColetti/Qwen3.8-27B-Uncensored (base) | 27B (no verificado) | no disponible | Modelo general sin censura | no disponible en la informacion | Hugging Face |
| Qwen 3.8 27B (familia original) | 27B (no verificado) | no disponible | Modelo general | no disponible en la informacion | Hugging Face |

La comparación cuantitativa solo es posible frente al modelo base, ya que el autor publica los resultados de ambos con las mismas semillas. Frente a otros modelos de la misma categoría no se han publicado comparaciones en la información disponible.

## Limitaciones y advertencias

- El ajuste empeora varios indicadores respecto al base: MATH L1–4 baja de 78% a 70%, ARC-Challenge de 98% a 96%, la coincidencia exacta en tool calls cae de 60% a 38% y las llamadas nativas de 100% a 94%. El modelo gana en GSM8K y en rechazo de llamadas, pero pierde precisión general.
- La coincidencia exacta en tool calls del 38% implica que, aunque invoque herramientas, el formato o los argumentos pueden no ser exactos; requiere validación en producción.
- El modelo base es un build "uncensored", lo que implica ausencia de filtros de seguridad; en entornos de producción con exposición a usuarios finales debe añadirse una capa de moderación.
- Idioma limitado al inglés; no se declara soporte de castellano ni de otros idiomas.
- Longitud de contexto no disponible, lo que impide planificar tareas con ventanas largas sin verificación previa.
- Los conjuntos de evaluación son pequeños (50 ítems por conjunto, ±7 puntos), por lo que las diferencias frente al base deben interpretarse con cautela.
- El modelo no está dimensionado para los dispositivos THOX de 12 GB; el despliegue requiere PC o GPU.
- Riesgo de alucinación en comandos de sistema: al operar sobre shell y kernel, una sugerencia incorrecta puede tener consecuencias destructivas; se recomienda ejecución supervisada y sandbox.
- El veredicto de evaluación para completado bruto fue HELD, según declara el propio autor; solo pasó las puertas bajo el alcance de respuesta final.

## Enlaces

- [Hugging Face: Thox-ai/ThoxOS-Kernel-27B](https://huggingface.co/Thox-ai/ThoxOS-Kernel-27B)
- [Modelo base: JonathanColetti/Qwen3.8-27B-Uncensored](https://huggingface.co/JonathanColetti/Qwen3.8-27B-Uncensored)
- [Imagen de badges del modelo](https://huggingface.co/Thox-ai/ThoxOS-Kernel-27B/resolve/main/assets/thoxos-kernel-27b-badges.png)
- [Diagrama de construccion y ejecucion](https://huggingface.co/Thox-ai/ThoxOS-Kernel-27B/resolve/main/assets/thoxos-kernel-27b-stack.png)
- [Grafico de precision en razonamiento](https://huggingface.co/Thox-ai/ThoxOS-Kernel-27B/resolve/main/assets/thoxos-kernel-27b-accuracy.png)
- [Grafico de tool calling](https://huggingface.co/Thox-ai/ThoxOS-Kernel-27B/resolve/main/assets/thoxos-kernel-27b-tools.png)
- [Grafico de longitud de respuesta](https://huggingface.co/Thox-ai/ThoxOS-Kernel-27B/resolve/main/assets/thoxos-kernel-27b-tokens.png)
