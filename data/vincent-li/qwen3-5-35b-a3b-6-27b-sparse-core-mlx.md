# Vincent-Li/Qwen3.5-35B-A3B-6.27B-Sparse-Core-MLX

## Resumen

Qwen3.5-35B-A3B-6.27B-Sparse-Core-MLX es un checkpoint de investigación derivado de Qwen3.5-35B-A3B, publicado por el usuario Vincent-Li. Se trata de una aplicación independiente de una técnica de poda estructurada ("pruning") sobre los expertos enrutados de un modelo Mixture-of-Experts (MoE) de 35B parámetros totales con 3B activos (A3B), que reduce el núcleo de texto a 6,27B parámetros efectivos. El objetivo declarado es estudiar qué decisiones sobreviven al proceso de poda, con fines experimentales y de investigación.

El checkpoint está adaptado específicamente para MLX en Apple Silicon y funciona completamente offline mediante un cargador Python incluido en el repositorio. No es un modelo listo para producción: no soporta visión, audio, ejecución de herramientas ni servicio de inferencia, y sus pruebas se limitan a selección restringida entre dos opciones, no a razonamiento general.

Su relevancia actual es metodológica: demuestra que es posible reducir drásticamente la huella de memoria de un MoE de 35B (hasta unos 9,7 GB de snapshot) manteniendo la mayor parte de la precisión en tareas de selección acotada, todo sobre memoria unificada de 16 GB en un Apple M1 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 40 capas y 256 expertos enrutados por capa; backbone de texto con proyecciones cuantizadas a 4 bits y expertos modificados empaquetados a 6 bits en grupos de 32 |
| Parametros totales | 6,27B en el núcleo disperso (2,448B de backbone + expertos supervivientes antes del empaquetado), aproximadamente el 18,09% de los 34,66B de parámetros de texto del modelo original |
| Parametros activos | No disponible en el checkpoint; el modelo base es A3B (3B activos por token) |
| Longitud de contexto | Límite de prompt de 256 tokens, incluyendo el formato de chat, en el runner incluido |
| Tipos de cuantizacion | Backbone a 4 bits; expertos modificados a 6 bits en grupos de 32; el layout físico incluye padding, metadatos de cuantización y slots vacíos |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards MLX propietarios con cargador Python personalizado; no cargable con `mlx_lm.load` ni Transformers estándar |

## Arquitectura y entrenamiento

El modelo parte de la conversión a 4 bits de MLX Community del Qwen3.5-35B-A3B de Qwen. Sobre esa base se extrajo un núcleo disperso aplicando una adaptación del método T0 de Cale: con 128 prompts generales de calibración (9.388 tokens) se clasificaron los canales enrutados por energía de activación y energía de columna de salida, reteniendo un mínimo de cuatro por experto. El proceso empleó poda de segundo orden, reajuste de la proyección de salida y restauración de la norma de salida por capa. No hubo entrenamiento por gradiente ni uso de etiquetas de respuestas de benchmarks en la reconstrucción.

La adaptación acotada en memoria utiliza un Hessian de entrada compartido y una escala global por capa. Se conservan las 40 capas y los 256 expertos enrutados por capa del modelo original. El backbone de texto mantiene proyecciones cuantizadas a 4 bits y los expertos modificados se empaquetan a 6 bits en grupos de 32. El recuento de 6,27B corresponde a los pesos antes del empaquetado; el layout físico real incluye además relleno y slots a cero. El autor no reclama ninguna mejora de velocidad de inferencia.

## Capacidades

- Generación de texto en inglés, con decodificación greedy sobre el vocabulario completo.
- Selección restringida entre dos opciones (tareas de elección múltiple de dos alternativas) y resolución de expresiones temporales simples.
- Plantilla de chat en modo "no thinking" con mensaje de sistema por defecto que solicita una respuesta breve.
- Soporte de `--system` para reemplazar el mensaje de sistema y `--max-tokens` configurable entre 1 y 64.
- Generación de expresiones Python sencillas a partir de instrucciones (sin ejecución de código).
- Sin capacidades de visión, audio, ejecución de herramientas, recuperación externa ni entrenamiento.

## Casos de uso

- Estudio de poda de MoE: investigadores que quieran analizar qué expertos y canales pueden eliminarse de un Qwen3.5-35B-A3B sin perder la mayor parte de la precisión en tareas de selección acotada. El checkpoint ofrece el modelo resultante y el runner de referencia para reproducir comparativas.
- Evaluación de técnicas de reconstrucción: la poda de segundo orden y la restauración de norma de salida pueden compararse contra el modelo base intacto para validar que el pipeline de extracción no introduce colapsos sistemáticos.
- Desarrollo de flujos MLX offline en Apple Silicon: el cargador incluido sirve como ejemplo de carga de shards personalizados con límite de memoria (target de 1.536 MiB y caché de 16 MiB), útil para proyectos que requieran inferencia local sin red.
- Validación de pipelines de chat con plantillas no-thinking: el modelo permite calibrar el comportamiento de la plantilla de chat y el mensaje de sistema en un entorno pequeño (12 tokens de salida por defecto).
- Pruebas de selección binaria automatizada: tareas donde se presenten dos opciones (por ejemplo, consultas SQL, expresiones aritméticas o elecciones entre eventos) y el modelo devuelva solo la opción elegida.
- Prototipos de generación de expresiones simbólicas: la salida del modelo se puede usar como borrador de expresiones Python que un validador externo analice, dado que el runner no ejecuta nada.
- Benchmarking de huella de memoria: medir el espacio real en disco y memoria unificada de un MoE de 35B podado a 6,27B sobre configuraciones Apple Silicon domésticas.

## Benchmarks y rendimiento

| Prueba piloto local | Qwen3.5 intacto | Núcleo disperso |
|---|---:|---:|
| Pesos de texto contados | 34,66B | 6,27B |
| Precisión en selección entre dos opciones (14 familias, 672 pares) | 607/672 (90,3%) | 570/672 (84,8%) |
| Resoluciones correctas en solicitudes opuestas en ambos órdenes | 125/168 | 116/168 |
| Resta de tiempo transcurrido | 34/48 | 5/48 |

Los tests presentaron dos expresiones y puntuaron el primer token en diferir tras el prefijo común. Las cuatro presentaciones de cada par están correlacionadas. El autor advierte que estas cifras miden selección restringida y no establecen capacidad de razonamiento general ni permiten inferir eliminación fiable de conocimiento factual.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Snapshot completo en disco: unos 9,7 GB para el repositorio, más espacio para el entorno Python.
- Memoria unificada: probado con éxito en Apple M1 Pro con 16 GB y macOS 15.5, Python 3.13 arm64 nativo.
- Runner MLX con target de memoria de 1.536 MiB y caché de 16 MiB; estos límites no acotan la memoria total del proceso ni del sistema.
- Streaming de pesos: intercambia latencia por memoria, con una pausa previsible antes de la primera respuesta.
- Ejecución en serie: una instancia a la vez; el runner vigila periódicamente la presión de memoria de macOS y se detiene si sube.
- Sin opciones de despliegue estándar: vLLM, llama.cpp, Ollama y TGI no son compatibles con el layout de shards personalizado; solo el `run.py` incluido los carga.
- Throughput y latencia exactos: no disponibles; el autor no reclama mejora de velocidad respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultados piloto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (original) | 35B totales / 3B activos | No disponible | 90,3% en 14 familias binarias | Apache 2.0 (según el modelo referenciado) | Hugging Face (Qwen) |
| mlx-community/Qwen3.5-35B-A3B-4bit | 35B totales / 3B activos, cuantizado a 4 bits | No disponible | No disponible | Apache 2.0 (cuantización de Qwen) | Hugging Face (MLX) |
| Vincent-Li/Qwen3.5-35B-A3B-6.27B-Sparse-Core-MLX | 6,27B núcleo disperso (34,66B base) | 256 tokens de prompt en el runner | 84,8% en 14 familias binarias | Apache 2.0 | Hugging Face (MLX, este checkpoint) |

## Limitaciones y advertencias

- Diseñado como checkpoint de investigación: las pruebas son exploratorias, con presentaciones correlacionadas, y no constituyen un conjunto de validación retenido.
- La precisión cae notablemente en tareas de resta temporal (34/48 → 5/48), lo que sugiere fragilidad en razonamiento aritmético y temporal.
- Idiomas: solo inglés. No se declara soporte multilingüe.
- Contexto muy corto: 256 tokens incluyendo formato de chat. Prompts más largos disparan un aviso de límite y pueden truncar la respuesta.
- Salida limitada a 1–64 tokens; por defecto 12, insuficiente para respuestas extensas.
- Riesgo de alucinación en expresiones generadas: el autor pide tratarlas como no confiables y validarlas externamente; el runner nunca ejecuta código ni herramientas.
- Plantilla de chat no-thinking: no utiliza modo razonamiento y no dispone de etiquetas think activas.
- Un solo prompt por proceso; no hay servidor HTTP ni API de servicio de producción.
- Licencia Apache 2.0 favorable para uso comercial del propio artefacto, pero la naturaleza experimental y la ausencia de garantías desaconsejan su uso directo en producción.
- No se ha verificado la eliminación de conocimiento sensible ni la equidad del modelo; no hay evaluaciones de sesgo publicadas en la información disponible.
- Requiere verificar integridad (`SHA256SUMS`) antes de ejecutar; los archivos pequeños de puntero o snapshots parciales son insuficientes.
- El layout físico incluye padding, metadatos de cuantización y slots vacíos, por lo que el tamaño en disco (9,7 GB) no coincide con el recuento de 6,27B parámetros.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Vincent-Li/Qwen3.5-35B-A3B-6.27B-Sparse-Core-MLX
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen3.5-35B-A3B-4bit/tree/1e20fd8d42056f870933bf98ca6211024744f7ec
- Modelo original Qwen3.5-35B-A3B: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Repositorio de la técnica de extracción T0 (Cale): https://github.com/ParkingSoman/Cale_Experimentation/blob/0fec5b98a1b0248b546b04191ddc96b3ceb202ea/labs/decomposition/hyperlab/transition_core_6b_lab.py
