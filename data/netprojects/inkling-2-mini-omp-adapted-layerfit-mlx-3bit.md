# netprojects/Inkling-2-Mini-omp-adapted-LayerFit-MLX-3bit

## Resumen

Inkling 2 Mini Oh My Pi-adapted · LayerFit MLX 3-bit es una cuantización de precisión mixta para Apple Silicon derivada del adaptador Oh My Pi de Harness Hub, que a su vez parte de thinkingmachines/Inkling-2-Mini. El modelo resultante es multimodal (image-text-to-text) y está empaquetado en formato MLX con safetensors, con un total de 26.388.641.280 parámetros según los pesos reales del repositorio. Lo publica el usuario netprojects bajo licencia Apache 2.0.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización experimental, no de un modelo nuevo. El autor indica que las 96 proyecciones de atención fusionadas en BF16 se recuantizaron al layout estándar de LayerFit, y que se conservan los pesos draft originales del bundle, aunque la decodificación especulativa no se probó en esta release. El pipeline declarado es image-text-to-text y la librería es MLX, lo que orienta el uso a equipos con chips Apple (M-series) mediante mlx-vlm.

No hay información publicada sobre el entrenamiento del modelo base, la composición del dataset, los idiomas soportados ni resultados de benchmarks. La model card se limita a describir el proceso de cuantización y una ruta de servidor offline probada con mlx-vlm 0.8.2, que pasó un fixture local de generación con visión y una prueba de API compatible con OpenAI de dos turnos cubriendo nombre de función, argumentos y continuación con resultado de herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit de precisión mixta (LayerFit) sobre base cuantizada 4-bit; proyecciones de atención en BF16 recuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini: no se especifica si emplea atención completa, atención lineal, mezcla de expertos o una combinación híbrida, ni el número de capas, cabezas o dimensión oculta. Lo que sí consta es que el artefacto es multimodal con pipeline image-text-to-text y que el proceso de cuantización afectó a 96 proyecciones de atención, originalmente fusionadas en BF16, que se recuantizaron al layout stock de LayerFit en 3 bits de precisión mixta. El repositorio base del adaptador es harness-hub/Inkling-2-Mini-omp-adapted, fijado en el commit 606036379e8be58216e37fa27d6558baa010aa7c.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se documenta ninguna innovación técnica más allá de la retención de los pesos draft para decodificación especulativa, que el autor declara no haber probado en esta release. El tamaño del repositorio es de 14,8 GB, coherente con un modelo de 26.400 millones de parámetros cuantizado a 3-4 bits con precisión mixta.

## Capacidades

- Generación de texto conversacional en formato multi-turno, según la prueba de API compatible con OpenAI de dos turnos reportada por el autor.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), con al menos un fixture de generación con visión superado localmente.
- Soporte de function calling / tool calling: la prueba reportada cubre nombre de función, argumentos y continuación con resultado de herramienta.
- Integración con servidor compatible con OpenAI mediante `mlx_vlm.server`, lo que permite conectar clientes que hablen ese protocolo.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Prototipado local de asistentes multimodales en Apple Silicon: el formato MLX y la cuantización 3-bit permiten cargar un modelo de 26.400 millones de parámetros en equipos con memoria unificada alta, sirviendo para validar flujos de imagen y texto antes de pasar a producción en GPU.
- Integración de tool calling en agentes ligeros: al exponer una API compatible con OpenAI y haber superado una prueba de función, argumentos y continuación con resultado, encaja en orquestadores que ya consumen ese protocolo sin adaptadores adicionales.
- Evaluación de pipelines de visión en local: investigadores pueden montar un servidor con `mlx_vlm.server` y alimentar imágenes con preguntas para comparar respuestas cualitativas frente a otros modelos, aunque sin métricas publicadas de referencia.
- Desarrollo de demos offline: al no requerir conexión y ejecutarse sobre MLX, es adecuado para entornos aislados o con requisitos de privacidad donde las imágenes no deben salir del dispositivo.
- Pruebas de compatibilidad de clientes: útil para verificar que un cliente que habla la API de OpenAI gestiona correctamente llamadas a funciones y turnos múltiples contra un backend local.
- Base para experimentos de cuantización: dado que es un artefacto LayerFit con precisión mixta, sirve como punto de partida para estudiar el impacto de recuantizar proyecciones de atención en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la prueba realizada "no es un benchmark" y no establece compatibilidad con Oh My Pi.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 14,8 GB en disco; la carga en memoria requiere al menos esa cifra más overhead de ejecución, por lo que se recomienda un mínimo de 16-24 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon de la familia M-series con memoria unificada suficiente (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max y superiores). No aplica a GPU NVIDIA o AMD por el formato MLX.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada de 24 GB o más; en configuraciones de 16 GB el margen es ajustado.
- Opciones de despliegue: `mlx-vlm==0.8.2` con `python -m mlx_vlm.server`; otros backends como vLLM, llama.cpp, Ollama o TGI no son compatibles con pesos MLX.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento. El propio autor advierte que no se ha establecido compatibilidad con Oh My Pi, por lo que no procede compararlo con ese sistema.

## Limitaciones y advertencias

- Artefacto experimental: es una cuantización comunitaria de un adaptador, no una release oficial de thinkingmachines ni de Harness Hub.
- Decodificación especulativa no probada: los pesos draft se conservan, pero el autor declara que no se validó su funcionamiento en esta release.
- Sin benchmarks: no hay métricas de calidad, por lo que se desconoce la degradación introducida por la cuantización 3-bit frente al modelo base en BF16.
- Idiomas no documentados: no se puede asumir cobertura multilingüe ni calidad uniforme entre idiomas.
- Contexto no documentado: se desconoce la ventana máxima, lo que impide planificar cargas de contexto largo.
- Riesgo de alucinación: no cuantificado; aplicable el riesgo habitual de los modelos generativos, agravado por la falta de evaluaciones.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del artefacto cuantizado.
- Dependencia de ecosistema: solo funciona con MLX y mlx-vlm; no hay ruta de despliegue en servidores NVIDIA ni en infraestructura x86 convencional.
- Advertencia del autor: la prueba local no establece compatibilidad con clientes de Oh My Pi.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-omp-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador base: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
