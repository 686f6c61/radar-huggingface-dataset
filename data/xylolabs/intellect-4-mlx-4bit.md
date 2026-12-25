# Xylolabs/INTELLECT-4-MLX-4bit

## Resumen
INTELLECT-4-MLX-4bit es una cuantización de 4 bits para Apple Silicon (MLX) del modelo INTELLECT-4 de PrimeIntellect, un Mixture-of-Experts con 284.000 millones de parámetros totales y 13.000 millones activos. El checkpoint se publica en 44 shards que suman 164,07 GB y se carga con el modelo `deepseek_v4` de `mlx-vlm` 0.8.5 o superior. Está pensado para ejecutarse en Macs con 256 GB o más de memoria unificada, una opción relevante para desarrolladores que quieren probar modelos de gran escala en hardware local de Apple sin depender de servidores remotos.

El modelo base resuelve el problema del trabajo agéntico de larga duración: se ha entrenado de forma nativa como recursive language model (RLM), de modo que razona escribiendo Python en un kernel persistente, invoca herramientas desde código, compacta su propio contexto para superar la ventana y delega subtareas en subagentes. Con 1M de tokens de contexto, esfuerzos de razonamiento `low`, `high` y `max`, y licencia MIT, es una alternativa abierta a los modelos comerciales de agentes.

La cuantización de Xylolabs mantiene los expertos enrutados en 4 bits (group size 64) y conserva en MXFP8 la atención y los expertos compartidos; embeddings, `lm_head` y proyecciones `wo_a` quedan en 8 bits. Frente al checkpoint MXFP8 de referencia, alcanza una KL media de 0,030862 y un Top-1 medio del 94,09% en WikiText-2, chat y texto held-out.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (familia DeepSeek-V4-Flash, implementación `deepseek_v4` en MLX) |
| Parametros totales | 284B (modelo base INTELLECT-4) |
| Parametros activos | 13B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 4 bits en expertos enrutados (group size 64), MXFP8 en atención y expertos compartidos, 8 bits en embeddings, `lm_head` y `wo_a` |
| Idiomas soportados | no disponible |
| Licencia | MIT (misma que el upstream; `NOTICE` lista los cambios) |
| Formato de pesos | MLX safetensors, 44 shards, 164,07 GB |

## Arquitectura y entrenamiento
INTELLECT-4 parte de DeepSeek-V4-Flash-Base y se ha post-entrenado en PrimeIntellect para trabajo agéntico de horizonte largo: es un Mixture-of-Experts con 284B de parámetros totales y 13B activos, multimodalidad solo de texto, precisión MXFP8 en el checkpoint original y ventana de 1M de tokens. Soporta tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`) y se recomienda operarlo en el harness Prime Agent, que implementa el paradigma RLM: el modelo actúa escribiendo Python en un kernel persistente, llama a herramientas desde código, compacta su contexto y delega subtareas en subagentes. Usa un renderer propio del repositorio `renderers`, sin plantilla de chat Jinja.

El proceso de entrenamiento se apoya en los proyectos `prime-rl` (post-entrenamiento con RL) y `verifiers` (verificación de recompensas). La cuantización de esta ficha la firma Xylolabs sobre el commit `443d0b7be99c` de INTELLECT-4: los expertos enrutados se reducen a 4 bits con group size 64 mientras que atención, expertos compartidos y la mayoría de proyecciones conservan los pesos MXFP8 originales, lo que limita la pérdida de calidad. No se han detallado el número de tokens de entrenamiento ni la composición del dataset en la información disponible.

## Capacidades
- Generación de texto y razonamiento con tres niveles de esfuerzo configurables (`low`, `high`, `max`).
- Escritura y ejecución de código Python como mecanismo de acción: las llamadas a herramientas se formulan desde código dentro de un kernel persistente.
- Soporte nativo de tool calling y function calling integrado en el paradigma RLM.
- Comportamiento agéntico de horizonte largo: compactación autónoma del contexto para superar el límite de ventana y delegación de subtareas a subagentes.
- Contexto de hasta 1M de tokens, adecuado para repositorios, transcripciones y documentos extensos.
- Capacidad multilingüe: no disponible (no se documentan los idiomas soportados).
- Capacidades multimodales (visión o audio): no disponibles; el modelo es solo de texto.

## Casos de uso
- Agentes de programación autónomos: con Python como lenguaje de acción y 1M de contexto, el modelo puede navegar repositorios grandes, editar varios ficheros y encadenar ejecuciones de tests en una sola sesión sin perder el hilo.
- Automatización de tareas de conocimiento largas (investigación documental, extracción estructurada): la compactación de contexto propia del RLM permite procesar corpus que superan ampliamente la ventana de cualquier modelo convencional.
- Orquestación de subagentes: el modelo puede descomponer una tarea y delegar subtareas acotadas, útil en pipelines que requieren paralelización de trabajo agéntico.
- Evaluación local en Apple Silicon: desarrolladores que quieren probar un MoE de 284B en un Mac con 256 GB o más de memoria unificada, sin depender de servidores remotos, mediante `mlx-vlm`.
- Prototipado de herramientas de código abierto: la licencia MIT facilita integrar el modelo en productos internos y en herramientas de desarrollo propietarias sin restricciones de uso comercial.
- Pipelines de CI/CD con agentes de revisión: el modelo puede invocarse en un Mac de desarrollo de alto rendimiento para revisar cambios de código y ejecutar validaciones antes de subir a la rama principal.

## Benchmarks y rendimiento
| Métrica | Xylolabs MLX 4-bit (164,07 GB) |
|---|---:|
| Wiki KL | 0,060628 |
| Chat KL | 0,013632 |
| Held-out KL | 0,018327 |
| Mean KL | 0,030862 |
| Mean Top-1 (%) | 94,09 |

Las métricas comparan la cuantización MLX de 4 bits frente al checkpoint MXFP8 original sobre WikiText-2, chat y texto held-out, con 8.176 tokens predichos por split. La documentación de los benchmarks agénticos del modelo base queda cortada en la información disponible; no se facilita la tabla completa de puntuaciones (por ejemplo, los valores totales de 54,3% global, 43,2% en código y 62,0% en trabajo de conocimiento aparecen como descripción de una figura del modelo base, sin el resto de la tabla).

## Requisitos de hardware
- VRAM/memoria unificada: los pesos ocupan 164,07 GB; el propio autor recomienda un Mac con 256 GB o más de memoria unificada para cargarlos con margen de caché de contexto.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (configuraciones de 256 GB o superiores). No es ejecutable en GPUs NVIDIA con esta librería (los expertos enrutados en 4 bits son específicos de MLX); para NVIDIA existe la versión NVFP4 y la versión GGUF de Xylolabs.
- Compatibilidad con GPUs de consumo: no cabe en tarjetas de consumo tipo RTX 4090 (24 GB) ni en configuraciones de 48 GB; requiere un entorno con al menos 192 GB de memoria para el checkpoint de 4 bits.
- Opciones de despliegue: `mlx-vlm` 0.8.5 o superior (comando `mlx_vlm.generate`); también hay formatos GGUF, NVFP4 y Strata publicados por Xylolabs. El harness recomendado para uso agéntico es Prime Agent.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| INTELLECT-4-MLX-4bit (esta ficha) | 284B totales / 13B activos | 1M | MIT | Hugging Face, MLX | Cuantización 4-bit específica para Apple Silicon |
| PrimeIntellect/INTELLECT-4 (MXFP8/BF16) | 284B totales / 13B activos | 1M | MIT | Hugging Face | Checkpoint upstream de referencia, más grande en VRAM |
| DeepSeek-V4-Flash-Base | no especificado | 1M | consultar repositorio upstream | Hugging Face, deepseek-ai | Base del post-entrenamiento; sin el entrenamiento agéntico de INTELLECT |
| Xylolabs/INTELLECT-4-GGUF | 284B totales / 13B activos | 1M | MIT | Hugging Face | Mismo modelo en formato GGUF, para otras plataformas |

## Limitaciones y advertencias
- Solo texto: no admite entrada de imágenes, audio ni vídeo.
- El checkpoint es una cuantización de 4 bits; la KL media de 0,030862 supone cierta deriva frente al MXFP8 original, aunque el Top-1 del 94,09% es alto.
- Requiere un Mac con al menos 256 GB de memoria unificada; no es viable en estaciones de trabajo con GPU de consumo ni en servidores sin Apple Silicon.
- Depende de `mlx-vlm` 0.8.5 o superior y de la implementación `deepseek_v4`; el modelo base usa un renderer propio sin plantilla Jinja, por lo que integraciones que esperen plantillas estándar requerirán adaptación.
- Los idiomas soportados no están documentados; no asumir cobertura multilingüe sin evaluarla.
- Licencia MIT: permite uso comercial sin restricciones más allá de conservar avisos; el archivo `NOTICE` documenta los cambios de la cuantización.
- No hay benchmarks propios de la cuantización sobre las métricas agénticas del modelo base, solo métricas de fidelidad frente al MXFP8.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-MLX-4bit
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Versión GGUF: https://huggingface.co/Xylolabs/INTELLECT-4-GGUF
- Versión NVFP4: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4
- Versión Strata: https://huggingface.co/Xylolabs/INTELLECT-4-Strata-tt-model
- Checkpoint BF16 o MXFP8 del base: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Informe técnico: https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog de INTELLECT-4: https://www.primeintellect.ai/blog/intellect-4
- Repositorio prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- Repositorio verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Repositorio prime-agent: https://github.com/PrimeIntellect-ai/prime-agent
- Repositorio de renderers: https://github.com/PrimeIntellect-ai/renderers
- Repositorio de cuantizaciones Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
