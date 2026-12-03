# netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-3bit

## Resumen

Inkling-2-Mini-hermes-adapted-LayerFit-MLX-3bit es una compilación cuantizada del modelo multimodal Inkling-2-Mini, concretamente de la variante adaptada con el LoRA Hermes publicado por Harness Hub. El autor de esta build es el usuario netprojects, que parte del modelo base harness-hub/Inkling-2-Mini-hermes-adapted y aplica una cuantización mixta de 3 bits en formato MLX para su ejecución en Apple Silicon. No se trata de un modelo nuevo entrenado desde cero, sino de una redistribución optimizada para inferencia local en hardware de Apple.

El modelo resuelve el problema de desplegar un modelo de imagen-texto de aproximadamente 26.400 millones de parámetros en equipos con memoria unificada limitada, manteniendo el adaptador Hermes ya fusionado en los pesos. La build emplea el esquema LayerFit en precisión mixta (no uniforme), con los tensores de atención adaptados cuantizados al layout estándar de LayerFit y el resto de tensores preservados.

Es relevante ahora porque permite probar un pipeline image-text-to-text con soporte de tool calling sobre macOS mediante mlx-vlm, sin necesidad de GPUs dedicadas. La licencia Apache-2.0 facilita su uso comercial, aunque el autor advierte que las pruebas realizadas son smoke tests y no reproducen los resultados de benchmark publicados de Hermes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no especificados) |
| Parametros totales | 26.388.641.280 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en precision mixta (LayerFit), con tensores de atención adaptados cuantizados y resto preservado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (no se especifica si es transformer denso, MoE o híbrido). Lo que sí se documenta es el proceso de esta build: se parte de harness-hub/Inkling-2-Mini-hermes-adapted, un modelo con un LoRA Hermes ya fusionado, y se cuantizan los tensores de atención adaptados en BF16 al layout estándar de LayerFit. El resto de tensores y assets se preservan sin modificar.

Se trata de una cuantización de precisión mixta, no uniforme, y el archivo autoquant-recipe.json heredado describe el layout estándar, no una recalibración del modelo adaptado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El autor indica que el draft de decodificación especulativa incluido no fue validado para esta adaptación, por lo que recomienda usar decodificación simple.

## Capacidades

- Generación de texto conversacional, heredada del adaptador Hermes fusionado.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de entrada visual.
- Tool calling / function calling: el autor verificó una llamada a herramienta vía API compatible con OpenAI y una continuación que usó el resultado de la herramienta.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Prototipado local de asistentes multimodales en macOS: el modelo se sirve con mlx_vlm.server y permite probar conversaciones imagen-texto en Apple Silicon sin GPU dedicada, gracias a su formato MLX de 3 bits y sus ~14,8 GB de repo.
- Integración de tool calling en agentes ligeros: al soportar llamadas a funciones vía API compatible con OpenAI, puede conectarse a herramientas externas en flujos de automatización de escritorio.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, puede describir o extraer información de capturas y figuras en pipelines de procesamiento local.
- Evaluación de adaptadores Hermes fusionados: sirve como banco de pruebas para comparar el comportamiento del LoRA Hermes en precisión reducida frente a la build de referencia 4/8 bits.
- Desarrollo y depuración de servidores de inferencia: el comando mlx_vlm.server con host y puerto permite levantar un endpoint local para pruebas de integración de aplicaciones cliente.
- Experimentación académica con cuantización mixta: útil para estudiar el impacto de LayerFit a 3 bits en tareas multimodales, dado que el autor documenta que es precisión mixta y no uniforme.
- Despliegue en entornos con memoria unificada limitada: al ocupar ~14,8 GB en disco, es viable en equipos Apple con 32 GB o más de memoria unificada, aunque este dato es estimado a partir del tamaño del repo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que las pruebas realizadas (fixture de visión local, tool call vía API compatible con OpenAI y continuación con el resultado) son smoke tests y no una reproducción de las puntuaciones publicadas de Hermes.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 14,8 GB en disco; en memoria unificada se requiere un margen adicional para el runtime de MLX y el contexto, por lo que se recomienda al menos 32 GB de memoria unificada (estimación a partir del tamaño del repo, no confirmada por el autor).
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y superiores); no se documenta soporte para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPUs discretas de consumo tipo RTX 4090 por el formato MLX.
- Opciones de despliegue: mlx-vlm (probado con la versión 0.8.2) mediante mlx_vlm.server; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-3bit | ~26,4 mil millones | no disponible | 3 bits LayerFit (MLX) | Apache-2.0 | Hugging Face, 36 descargas |
| netprojects/Inkling-2-Mini-hermes-adapted-MLX-4-8bit | no disponible | no disponible | mixta 4/8 bits (MLX) | Apache-2.0 (presumible) | Hugging Face; build de referencia según el autor |
| harness-hub/Inkling-2-Mini-hermes-adapted | no disponible | no disponible | BF16 (modelo base) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Las pruebas realizadas por el autor son smoke tests; no garantizan el rendimiento de los benchmarks publicados de Hermes.
- El draft de decodificación especulativa incluido no fue validado para esta adaptación; se recomienda decodificación simple.
- El archivo autoquant-recipe.json heredado describe el layout estándar de LayerFit, no una recalibración del modelo adaptado, por lo que la cuantización puede no ser óptima para los pesos modificados.
- La cuantización a 3 bits en precisión mixta puede degradar la calidad respecto a la build de referencia 4/8 bits; el autor recomienda usar esta última como referencia.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, aunque son inherentes a modelos de este tipo.
- Idiomas soportados y longitud de contexto: no disponibles, lo que limita la planificación de despliegues multilingües o con contexto largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe revisarse LICENSE y NOTICE para la atribución y las modificaciones.
- Compatibilidad limitada al ecosistema MLX y Apple Silicon; no hay soporte documentado para CUDA ni otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted
- Build de referencia 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-MLX-4-8bit
