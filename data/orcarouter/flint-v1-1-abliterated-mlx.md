# orcarouter/Flint-v1.1-abliterated-MLX

## Resumen

Flint-v1.1-abliterated-MLX es una conversión al formato MLX del modelo Flint v1.1, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por RecursiveSI y orientado a razonamiento, generación de código y flujos agénticos. Esta variante, publicada por el usuario orcarouter, aplica una técnica de "abliteration" (eliminación de las direcciones de activación asociadas al rechazo) sobre el modelo base y lo empaqueta en MLX con precisión mixta para su ejecución nativa en Apple Silicon. El resultado es un modelo sin las salvaguardas de rechazo del original, pensado para entornos de investigación y desarrollo controlados.

La relevancia de esta ficha reside en dos factores. Por un lado, MLX es el framework de Apple para cómputo en chips M-series, y las conversiones de modelos MoE a este formato siguen siendo escasas, lo que convierte a esta publicación en un recurso útil para quienes trabajan en Mac. Por otro lado, la variante abliterated elimina el comportamiento de rechazo, algo que interesa a investigadores que estudian alineamiento y robustez, pero que introduce riesgos evidentes en producción. El repositorio pesa 39,9 GB y está sujeto a acceso restringido (gated) en Hugging Face.

El modelo base declara soporte para inglés y chino, licencia Apache 2.0 y una arquitectura MoE con capacidades de razonamiento y tool calling. Los detalles concretos sobre número de parámetros, longitud de contexto y datos de entrenamiento no están disponibles en la información proporcionada y se indican como tales a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) según tags del repositorio; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE declarada, sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta (mixed-precision) en formato MLX; niveles concretos no disponibles |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); tamaño del repo 39,9 GB |
| Modelo base | RecursiveSI/flint-v1.1 |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Libreria | mlx |
| Hardware objetivo | Apple Silicon |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts, según los tags del repositorio, con un diseño orientado a razonamiento, código y uso agéntico. La variante aquí descrita es una conversión del modelo base RecursiveSI/flint-v1.1 realizada con MLX en precisión mixta, lo que reduce el peso del repositorio a 39,9 GB y permite su ejecución en chips de Apple. No se dispone de información sobre el número de parámetros totales o activos, el número de expertos, la composición del dataset de entrenamiento ni las etapas de alineamiento (RLHF/DPO) aplicadas al modelo original.

La innovación técnica diferencial de esta publicación es la abliteration: una modificación de los pesos que elimina las direcciones de activación responsables del comportamiento de rechazo, de modo que el modelo deja de declinar peticiones que el original rechazaría. Este proceso se aplica sobre el checkpoint base antes de la conversión a MLX. No se documentan en la información disponible detalles sobre el método exacto de abliteration, el conjunto de direcciones eliminadas ni el impacto cuantificado sobre capacidades como el razonamiento o la fidelidad factual.

## Capacidades

- Generación de texto y razonamiento multi-paso, según los tags "reasoning" y "agentic" del repositorio.
- Generación de código, indicada por el tag "coding".
- Soporte de flujos agénticos y tool calling, según el tag "agentic"; el detalle de la interfaz de funciones no está documentado.
- Capacidades multilingües limitadas a inglés y chino.
- Comportamiento sin rechazo (uncensored) gracias a la abliteration, orientado a investigación sobre alineamiento.
- Ejecución nativa en Apple Silicon mediante MLX con precisión mixta.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y seguridad: la variante abliterated permite estudiar cómo se comporta un modelo MoE cuando se eliminan las direcciones de rechazo, comparando respuestas con el modelo base original en el mismo conjunto de prompts.
- Desarrollo local en Mac: gracias al formato MLX y a la precisión mixta, el modelo puede ejecutarse en equipos Apple Silicon sin GPU dedicada, útil para prototipado de asistentes de código en estaciones de trabajo macOS.
- Generación de código en entornos de investigación: el tag "coding" sugiere uso en tareas de autocompletado y síntesis de funciones; conviene validar la calidad con benchmarks propios antes de integrarlo en pipelines.
- Experimentación con agentes: el tag "agentic" apunta a escenarios de razonamiento multi-paso y encadenamiento de herramientas; se puede usar como núcleo de un agente en pruebas controladas, con supervisión humana.
- Evaluación comparativa de cuantizaciones MLX: al ser una conversión en precisión mixta de un MoE, sirve para medir latencia, memoria y degradación de calidad frente al checkpoint original en FP16.
- Red-teaming y análisis de sesgos: la ausencia de rechazo facilita generar respuestas que el modelo original bloquearía, lo que resulta útil para auditar riesgos antes de desplegar sistemas basados en el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 39,9 GB en precisión mixta, por lo que se necesita al menos esa cantidad de memoria unificada más el overhead de ejecución; en la práctica, un Mac con 64 GB o más es el mínimo razonable.
- GPU recomendadas: exclusivamente Apple Silicon (M1/M2/M3/M4 en variantes Pro, Max o Ultra) por el formato MLX; no es ejecutable directamente en CUDA sin reconversión.
- ¿Cabe en GPU de consumo? No en GPUs NVIDIA de consumo sin convertir los pesos a GGUF u otro formato; en Apple Silicon, los chips Max y Ultra con 64-128 GB son los candidatos naturales.
- Opciones de despliegue: MLX (librería nativa) y mlx-lm para generación; vLLM, llama.cpp, Ollama y TGI no soportan MLX de forma nativa y requerirían conversión previa.
- Latencia y throughput: no disponibles; dependerán del chip concreto y del grado de cuantización efectivo de la precisión mixta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint-v1.1-abliterated-MLX (este) | no disponible (MoE) | no disponible | Apache 2.0 | MLX | Variante sin rechazo, solo Apple Silicon |
| RecursiveSI/flint-v1.1 (base) | no disponible (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original con salvaguardas |
| Alternativas MoE abliterated en MLX | no disponible | no disponible | no disponible | MLX | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas; los datos de parámetros y contexto del modelo base no están publicados en la información disponible.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o ilegal; no es apto para producción orientada al público sin capas adicionales de moderación.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fidelidad factual de esta variante frente al modelo base.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Licencia Apache 2.0 permisiva para uso comercial, pero el acceso al repositorio es restringido (gated) y requiere aceptar condiciones en Hugging Face; verificar los términos del modelo base antes de redistribuir.
- Solo ejecutable en Apple Silicon mediante MLX; no hay pesos GGUF ni safetensors estándar en este repositorio, lo que limita su portabilidad.
- El proceso de abliteration puede degradar capacidades de razonamiento o instrucción; no se documenta ninguna evaluación al respecto.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia comunitaria de validación ni reportes de uso.
- Fecha de creación indicada como 2026-12-03, posterior a la fecha habitual de referencia; conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/Flint-v1.1-abliterated-MLX
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Framework MLX: https://github.com/ml-explore/mlx
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
