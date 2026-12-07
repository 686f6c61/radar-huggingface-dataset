# sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1

## Resumen

El modelo `sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1` es un ajuste fino publicado en Hugging Face por el usuario sanggusti. Por su identificador y sus etiquetas (`dpo`, `trl`, `gsm8k`), se trata de un experimento de alineacion mediante Direct Preference Optimization (DPO) sobre un modelo base de la familia Qwen 3.5, orientado a mejorar el razonamiento matematico en el conjunto de datos GSM8K. El sufijo "smoke" sugiere que es una ejecucion de prueba o validacion de un pipeline de entrenamiento, no un modelo destinado a produccion.

El checkpoint contiene 1.881.825.088 parametros en formato safetensors (aproximadamente 1,88 mil millones), lo que lo situa en la gama de modelos pequenos capaces de ejecutarse en GPU de consumo. El repositorio ocupa 3,9 GB, coherente con pesos en precision de 16 bits.

La relevancia de esta ficha es limitada: la model card ha sido generada automaticamente y no contiene informacion sustantiva sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia. Se trata, por tanto, de un artefacto de investigacion temprana sin documentacion publica verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer, familia qwen3_5_text (segun tag de Hugging Face) |
| Parametros totales | 1.881.825.088 (1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3,9 GB |
| Tecnica de ajuste | DPO (Direct Preference Optimization) via TRL |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia `qwen3_5_text`, un transformer decoder-only segun la etiqueta de Hugging Face. El modelo ha sido sometido a un ajuste con DPO empleando la libreria TRL, tal como indican las etiquetas `dpo` y `trl`. El nombre del checkpoint ("gsm8k", "min", "sigmoid", "smoke", "pref", "r1") apunta a un entrenamiento sobre preferencias derivadas de GSM8K, probablemente con una variante de perdida DPO con funcion sigmoide, en una ejecucion de prueba ("smoke test") y posiblemente en una sola ronda ("r1").

No se dispone de informacion sobre el modelo base exacto, el volumen de tokens de entrenamiento, la composicion del dataset de preferencias, ni si hubo etapas previas de SFT o RLHF. La model card no documenta hiperparametros, infraestructura de computo ni procedimiento de preprocesado. Tampoco se detalla ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, modos de razonamiento explicitos, etc.).

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento matematico orientado a problemas de tipo GSM8K, por el proposito declarado en el identificador.
- Ajuste por preferencias (DPO), lo que en principio favorece respuestas alineadas con el criterio del dataset de preferencias empleado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Evaluacion de pipelines DPO: el checkpoint sirve como artefacto de referencia para comprobar que un flujo de entrenamiento con TRL y DPO se ejecuta de principio a fin antes de lanzar entrenamientos a mayor escala.
- Experimentacion academica con GSM8K: util para reproducir o comparar variantes de la perdida DPO (por ejemplo, la variante sigmoide) sobre un modelo pequeno de 1,88 mil millones de parametros.
- Pruebas de inferencia en hardware de consumo: su tamano permite cargarlo en GPU con 8-16 GB de VRAM para validar pipelines de generacion sin necesidad de infraestructura dedicada.
- Desarrollo de harness de evaluacion: sirve como sujeto de prueba para herramientas de benchmarking de razonamiento matematico en entornos de integracion continua.
- Investigacion sobre alineacion de modelos pequenos: permite estudiar como afecta DPO al comportamiento de un modelo de menos de 2 mil millones de parametros en tareas de aritmetica.
- Docencia y formacion: ejemplo practico de como se publica un checkpoint ajustado con TRL en el Hub y de las carencias documentales habituales en artefactos de investigacion temprana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos, y no se dispone de cifras de MMLU, GSM8K, HumanEval ni de ninguna otra metrica para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: en torno a 1,2 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, A10, L4, A100, H100). Cabe holgadamente en GPU de consumo.
- Despliegue: compatible con transformers de forma nativa; para cuantizacion y servidores ligeros seria necesario convertir los pesos a GGUF (llama.cpp, Ollama) o a formatos AWQ/GPTQ, ya que el repositorio solo publica safetensors. vLLM y TGI requeririan verificacion de compatibilidad con la arquitectura `qwen3_5_text`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparacion se limita a caracteristicas estructurales. Se incluyen alternativas de tamano comparable de la familia Qwen.

| Modelo | Parametros | Contexto | Licencia | Formato | Documentacion |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1 | 1,88 B | no disponible | no disponible | safetensors | model card automatica, sin datos |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens | Apache 2.0 | safetensors, GGUF | model card completa con benchmarks |
| Qwen2.5-Math-1.5B-Instruct | 1,54 B | 4 096 tokens | Apache 2.0 | safetensors | model card con evaluacion en GSM8K y MATH |
| SmolLM2-1.7B-Instruct | 1,71 B | 8 192 tokens | Apache 2.0 | safetensors, GGUF | model card completa con benchmarks |

La comparacion de rendimiento con estos modelos no es posible con la informacion disponible.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no contiene informacion sobre sesgos, riesgos ni usos fuera de alcance.
- No se documenta la licencia, por lo que el uso comercial no esta autorizado de forma explicita y debe considerarse restringido hasta confirmacion del autor.
- El sufijo "smoke" indica que probablemente se trata de una ejecucion de prueba; la calidad del ajuste DPO no esta validada.
- Riesgo elevado de alucinacion y de respuestas incorrectas en matematicas, dado el tamano reducido del modelo y la ausencia de evaluacion publicada.
- No se especifican idiomas soportados; el comportamiento multilingue es incierto.
- No se conoce la longitud de contexto efectiva, lo que impide planificar su uso en tareas de contexto largo.
- No hay garantia de compatibilidad con vLLM, TGI u otros servidores de inferencia sin verificacion previa de la arquitectura `qwen3_5_text`.
- Ausencia de informacion sobre el modelo base exacto, lo que dificulta la reproducibilidad.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1
- Paper de DPO (Direct Preference Optimization): https://arxiv.org/abs/2305.18290
- Paper de TRL: https://arxiv.org/abs/2203.02155
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre estimacion de emisiones: https://arxiv.org/abs/1910.09700
