# Xnhyacinth/LongWorld-Checkpoints

## Resumen

LongWorld-Checkpoints es un repositorio de checkpoints experimentales publicados por el usuario Xnhyacinth en Hugging Face. No es un modelo único, sino un contenedor con tres variantes de ajuste fino supervisado completo (full-SFT) sobre la familia Qwen3.5-4B, orientadas a experimentos de contexto largo con ventanas de hasta 128k tokens (entrenamiento con `max_length` 133120).

Las tres variantes parten de Qwen3.5-4B Instruct y Qwen3.5-4B-Base y se entrenaron durante 680 pasos con recetas casi idénticas (GBS 16, learning rate 1e-5 con decaimiento coseno) sobre dos conjuntos de datos distintos: ACC y LongTraceRL. El autor las presenta explícitamente como líneas base de trabajo relacionado, no como el producto principal del flujo de trabajo LongWorld.

Su relevancia es acotada: se trata de checkpoints de investigación con 0 descargas y 0 likes en el momento de la consulta, sin evaluación de inferencia ejecutada durante la revisión de publicación, y con un subdirectorio `research-selected/` eliminado el 25 de diciembre de 2026 como parte de una limpieza aprobada por el propietario. Resultan útiles para reproducir experimentos de SFT en contexto largo, no como modelos listos para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (heredados del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k tokens (entrenamiento con `max_length` 133120) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con index, configuracion, tokenizer y processor por subcarpeta) |

## Arquitectura y entrenamiento

Las tres variantes son ajustes finos supervisados completos (full-SFT) sobre Qwen3.5-4B y Qwen3.5-4B-Base, con recetas muy similares: 680 pasos, `max_length` 133120, GBS 16 y learning rate 1e-5 con decaimiento coseno. Las variantes `acc-step680` y `base-acc-step680` usan datos ACC y reportan tanto pérdida de entrenamiento como de evaluación; `base-longtrace-step680` usa LongTraceRL y solo reporta pérdida de evaluación. Esta última se entrenó de forma independiente respecto a la variante ACC de base y se reanudó desde el checkpoint-300 tras un aborto de sesión de 24 horas.

Las pérdidas reportadas por el autor son: `acc-step680` con pérdida final 0.3645 (media 0.4327) y evaluación 0.37456; `base-acc-step680` con media 0.4382 (paso final 0.3725) y evaluación 0.37545; `base-longtrace-step680` con media 0.0623 (paso final 0.0040) y evaluación 0.17741. El mejor checkpoint de evaluación de la ejecución LongTrace fue el 200 (0.129), pero la carpeta publicada es la exportación alineada del paso 680, no el mejor por validación. No se documentan detalles sobre innovaciones técnicas de atención, datos de entrenamiento por número de tokens ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en contexto largo: entrenamiento con `max_length` 133120 y etiqueta explícita de 128k tokens.
- Ajuste fino supervisado completo (full-SFT) sobre modelos base e instruct.
- Capacidades heredadas del modelo base Qwen3.5-4B (no detalladas en la información disponible).
- Soporte de carga mediante `transformers` con `AutoModelForCausalLM` y `AutoProcessor`.
- Compatibilidad declarada con endpoints (`endpoints_compatible` en las etiquetas del repositorio).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Reproducción de experimentos de SFT en contexto largo: las tres variantes permiten comparar recetas ACC y LongTraceRL sobre el mismo modelo base con la misma configuración de entrenamiento, útil para líneas base en investigación.
- Estudio de degradación por longitud de contexto: la ventana de entrenamiento de 133120 tokens permite analizar cómo escala la pérdida de evaluación entre variantes con datos distintos.
- Evaluación de datos de entrenamiento: la comparativa entre `base-acc-step680` y `base-longtrace-step680` sirve para aislar el efecto del conjunto de datos (ACC frente a LongTraceRL) sobre el modelo base.
- Integración en pipelines de investigación con `transformers`: las subcarpetas son autocontenidas (pesos, index, configuración, tokenizer, processor), lo que facilita su carga independiente en notebooks y scripts de evaluación.
- Auditoría de checkpoints: `ARTIFACTS.json` registra rutas, tamaños y hashes SHA-256, lo que permite verificar integridad en estudios de reproducibilidad.
- Base para experimentos posteriores de ajuste: al ser checkpoints de paso 680 con recetas documentadas (`args.json` y mapa de restauración), pueden reutilizarse como punto de partida en investigaciones sobre contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo se reportan pérdidas de entrenamiento y evaluación:

| Variante | Modelo base | Datos | Pérdida de entrenamiento | Pérdida de evaluación (paso 680) |
|---|---|---|---|---|
| `acc-step680` | Qwen3.5-4B (instruct) | ACC | 0.3645 (paso final; media 0.4327) | 0.37456 |
| `base-acc-step680` | Qwen3.5-4B-Base | ACC | 0.4382 (media; paso final 0.3725) | 0.37545 |
| `base-longtrace-step680` | Qwen3.5-4B-Base | LongTraceRL | 0.0623 (media; paso final 0.0040) | 0.17741 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 4B parámetros en safetensors se requiere en torno a 8-10 GB en precisión de 16 bits (estimación orientativa a partir del tamaño de parámetros, no confirmada por el autor).
- GPU recomendadas: no disponibles; el autor indica únicamente que se use un stack de inferencia compatible con Qwen3.5.
- Cabe en GPU de consumo: probablemente sí (por el tamaño de 4B parámetros), pero no verificado por el autor.
- Opciones de despliegue: `transformers` (método de carga documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la validación estructural cubrió cabeceras de safetensors, índice de shards y archivos de carga, pero no se ejecutó inferencia durante la revisión de publicación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| LongWorld-Checkpoints (`acc-step680`, `base-acc-step680`, `base-longtrace-step680`) | 4B | 128k (entrenamiento) | Apache-2.0 | Checkpoints de investigación, 0 descargas |
| Qwen/Qwen3.5-4B | 4B | no disponible en esta ficha | Apache-2.0 | Modelo oficial del que derivan las variantes |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible en esta ficha | Apache-2.0 (según el autor) | Modelo base oficial |

No se dispone de datos de rendimiento de benchmarks para comparar el desempeño de las variantes con los modelos base ni con posibles alternativas de la misma categoría.

## Limitaciones y advertencias

- Son checkpoints de investigación: el autor los califica explícitamente como líneas base de trabajo relacionado, no como el producto LongWorld ni como selección del mejor checkpoint por validación.
- No se ejecutó inferencia durante la revisión de publicación; solo hubo validación estructural de cabeceras, índice y archivos de carga.
- El subdirectorio `research-selected/` fue eliminado el 25 de diciembre de 2026 por limpieza aprobada; las rutas del ejemplo de descarga de esa sección ya no resuelven.
- El autor señala que la evaluación de cuatro modelos usada en la versión seleccionada empleaba presupuestos de entrenamiento desiguales y no establece eficacia causal de los datos.
- Se reportó un fallo de formato del 100 % en la evaluación histórica de GraphWalks para la variante p64-base-step680 (precisión y recall cero, F1 parse-zero), lo que advierte de posibles problemas de formato en tareas estructuradas.
- La variante `base-longtrace-step680` se reanudó desde el paso 300 tras un aborto de sesión; la exportación corresponde al paso 680, no al mejor checkpoint por evaluación (paso 200, 0.129).
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos; al heredar el comportamiento de Qwen3.5-4B, el modelo debe evaluarse en el caso de uso concreto.
- Las métricas numéricas de entrenamiento y evaluación por paso se conservan en registros privados, no en el repositorio.
- La licencia Apache-2.0 cubre los pesos, pero los conjuntos de datos complementarios tienen sus propios términos.
- El tamaño del repositorio es de 54,5 GB, con archivos de tokenizer compartidos duplicados en cada subcarpeta; no hay ahorro de almacenamiento entre variantes.
- No se documentan cuantizaciones ni formatos GGUF; para uso en producción con modelos derivados puede ser necesario verificarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xnhyacinth/LongWorld-Checkpoints
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Conjunto de datos de líneas base 128k: https://huggingface.co/datasets/Xnhyacinth/LongWorld-128K-Baselines
- Registros privados de métricas (referencia en la model card): https://github.com/Xnhyacinth/longworld/blob/worlds/docs/research/baseline-training-metrics-20261030.json
- Repositorio GitHub LongWorld: https://github.com/Xnhyacinth/longworld
