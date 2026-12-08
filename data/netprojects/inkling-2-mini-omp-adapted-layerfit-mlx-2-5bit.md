# netprojects/Inkling-2-Mini-omp-adapted-LayerFit-MLX-2.5bit

## Resumen

Inkling 2 Mini Oh My Pi-adapted LayerFit MLX 2.5-bit es una compilación cuantizada de precisión mixta para Apple Silicon del modelo multimodal Inkling 2 Mini, desarrollado originalmente por Thinking Machines y adaptado por Harness Hub mediante un adaptador Oh My Pi. Esta variante, publicada por el usuario netprojects, aplica el esquema de cuantización LayerFit en formato MLX con un peso medio de 2,5 bits, reduciendo el repositorio a 10,9 GB frente a los aproximadamente 52 GB que ocuparían los pesos en BF16 para sus 26.388.641.280 parámetros.

El modelo resuelve el problema de desplegar un modelo de visión-lenguaje de escala media en hardware de Apple Silicon con memoria unificada limitada, manteniendo las capacidades conversacionales, de tool calling y de razonamiento multi-turno del modelo base. La torre de visión conserva una cuantización de 4 bits verificada con precisión específica por módulo, mientras que las 96 proyecciones de atención fusionadas en BF16 se recuantizan al layout estándar de LayerFit.

Es relevante ahora porque permite ejecutar localmente un VLM de 26.000 millones de parámetros en equipos Mac con 16-24 GB de memoria unificada mediante `mlx-vlm`, con un servidor compatible con la API de OpenAI que soporta llamadas a funciones y continuación de resultados de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + modelo de lenguaje), inferencia vía MLX |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LayerFit MLX de precisión mixta, media de 2,5 bits; torre de visión en 4 bits con precisión por módulo; 96 proyecciones de atención recuantizadas desde BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 10,9 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal image-text-to-text. Se sabe que Inkling 2 Mini combina una torre de visión con un modelo de lenguaje, y que esta compilación concreta no incluye pesos de draft (sin decodificación especulativa). El proceso de cuantización parte del adaptador Oh My Pi de Harness Hub en el commit `606036379e8be58216e37fa27d6558baa010aa7c`, fusiona las 96 proyecciones de atención en BF16 y las recuantiza al layout LayerFit estándar, mientras que la torre de visión reutiliza un layout donante LayerFit de 4 bits verificado con precisión específica por módulo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas como decodificación especulativa (explícitamente ausente en esta build) o mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en formato compatible con la API de OpenAI.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Tool calling / function calling: la model card confirma que pasó una prueba de API compatible con OpenAI cubriendo nombre de función, argumentos y continuación de resultados de herramientas en dos turnos.
- Razonamiento multi-paso con herramientas dentro de un bucle de agente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Inferencia local en Apple Silicon mediante `mlx-vlm==0.8.2`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede mantener diálogos multi-turno con entrada de imágenes usando el servidor `mlx_vlm.server`, adecuado para prototipos y uso personal sin depender de la nube.
- Automatización de agentes con herramientas: gracias al soporte verificado de function calling y continuación de resultados, puede integrarse en bucles de agente que invoquen APIs externas y procesen sus respuestas.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, sirve para extraer información de capturas, diagramas o formularios en flujos locales.
- Desarrollo y pruebas de integraciones OpenAI-compatible: útil para validar clientes que esperan el esquema de la API de OpenAI antes de migrar a un backend mayor.
- Evaluación de cuantización agresiva: como build de 2,5 bits, permite medir la degradación de calidad frente al modelo base en tareas concretas antes de decidir un despliegue.
- Prototipado de asistentes visuales en investigación: investigadores pueden experimentar con un VLM de 26.000 millones de parámetros en hardware de consumo Apple sin infraestructura de GPU dedicada.
- Demos offline de visión-lenguaje: el servidor local funciona sin conexión, adecuado para entornos con requisitos de privacidad o sin red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las pruebas realizadas (una fixture de generación visual y una prueba de API de dos turnos) no constituyen un benchmark y no establecen compatibilidad con Oh My Pi.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 10,9 GB, por lo que se necesita al menos esa cantidad más overhead de runtime; se recomienda un mínimo de 16 GB de memoria unificada y 24 GB para margen cómodo.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente.
- GPU NVIDIA: no aplicable; los pesos están en formato MLX y requieren el stack de Apple.
- Despliegue: `python -m mlx_vlm.server --host 127.0.0.1 --port 8000 --model /path/to/snapshot` con `mlx-vlm==0.8.2`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini LayerFit MLX 2.5-bit (este) | 26.388.641.280 | no disponible | LayerFit MLX 2,5 bits media | Apache 2.0 | Hugging Face, MLX |
| Inkling 2 Mini omp-adapted (base de este build) | no disponible | no disponible | BF16 / sin cuantizar | Apache 2.0 (heredada) | Hugging Face |
| Inkling 2 Mini (original, Thinking Machines) | no disponible | no disponible | BF16 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización media de 2,5 bits es agresiva y puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- No incluye pesos de draft, por lo que no hay decodificación especulativa y la latencia puede ser mayor que en builds con draft.
- Solo funciona en Apple Silicon con MLX; no es desplegable en GPUs NVIDIA ni en stacks como vLLM o TGI.
- La model card advierte que las pruebas realizadas no constituyen un benchmark ni garantizan compatibilidad con el cliente Oh My Pi.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a modelos generativos de este tamaño.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del inglés sin evaluación.
- Longitud de contexto: no disponible, lo que impide planificar cargas con contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador pueden tener condiciones adicionales no reflejadas aquí.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; tratar como build experimental.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-omp-adapted-LayerFit-MLX-2.5bit
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador Oh My Pi: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted
- Librería de inferencia: https://github.com/Blaizzy/mlx-vlm
