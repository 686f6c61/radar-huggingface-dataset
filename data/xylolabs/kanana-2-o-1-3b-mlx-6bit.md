# Xylolabs/kanana-2-o-1.3b-MLX-6bit

## Resumen

kanana-2-o-1.3b-MLX-6bit es una cuantizacion en 6 bits del modelo multimodal kanana-2-o-1.3b de Kakao, preparada por Xylolabs para su ejecucion nativa en Apple Silicon mediante la libreria MLX. El modelo original es un modelo omnimodal compacto (texto, imagen y audio como entrada, texto como salida) de aproximadamente 1.530 millones de parametros incluyendo los codificadores de vision y audio, disenado principalmente para coreano e ingles. Esta version cuantizada conserva unicamente el decodificador de texto: los modulos `model.visual` y `model.audio_tower` se han eliminado, por lo que el modelo resultante es exclusivamente de texto y procesa 1.455.663.872 parametros.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo bilingue coreano-ingles de origen coreano en hardware de consumo Apple con un consumo de memoria reducido (1,27 GB de pesos) y una perdida de fidelidad medida y documentada frente a la referencia BF16. La cuantizacion se ha realizado con calibracion Full-Hessian OBS y un reajuste acoplado de escala y sesgo por Gauss-Seidel sobre un corpus bilingue de coreano, ingles y codigo, lo que la distingue de una cuantizacion RTN generica.

El modelo se apoya en la arquitectura `step3p5` del decodificador de texto, con atencion de ventana deslizante en proporcion 3:1 combinada con atencion completa YaRN, y requiere `mlx-lm >= 0.31.3`. La licencia es la Kanana Open License Agreement, heredada sin modificaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder `step3p5` con atencion de ventana deslizante 3:1 y atencion completa YaRN (solo decodificador de texto) |
| Parametros totales | 1.455.663.872 (pesos safetensors); el modelo base completo declara ~1,53B incluyendo codificadores de vision y audio |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible de forma explicita; la model card indica que cabe en 8 GB+ de memoria unificada "con contexto de 32K+" |
| Tipos de cuantizacion | 6 bits g64 en proyecciones del decodificador (escalas y sesgos en bfloat16); `embed_tokens` y `lm_head` en 8 bits g64; normas en bfloat16. Existen variantes 8-bit, 4-bit y 3-bit del mismo autor |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (license: other), heredada del modelo base |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`, requiere `mlx-lm >= 0.31.3`) |

## Arquitectura y entrenamiento

El modelo base kanana-2-o-1.3b es un modelo omnimodal construido sobre el LLM kanana-2-1.3b-instruct de Kakao, al que se anaden el codificador de vision kanana-2-vision-encoder-tiny y el codificador de audio kanana-2-audio-encoder-tiny. El decodificador de texto emplea la arquitectura `step3p5`, que combina capas de atencion de ventana deslizante con atencion completa en una proporcion 3:1 y utiliza atencion completa YaRN, un esquema orientado a extender el contexto efectivo sin coste cuadratico en todas las capas. Esta version MLX elimina ambos codificadores y conserva solo el decodificador de texto.

La cuantizacion la ha realizado Xylolabs partiendo del commit `5112669c1f03` del modelo base. El proceso usa Full-Hessian OBS (Optimal Brain Surgeon) para la asignacion de bits, complementado con un reajuste acoplado de `(scale, bias)` mediante Gauss-Seidel sobre un corpus de calibracion bilingue (coreano, ingles y codigo) de 192 secuencias de 1024 tokens, con datos "held-out-clean". No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento general y respuesta a preguntas (el ejemplo de la model card es una pregunta sobre la capital de Corea del Sur).
- Generacion y comprension de codigo, dado que el corpus de calibracion incluye codigo.
- Soporte de tool calling en el modelo base (peticiones tipadas o habladas); en esta version MLX de solo texto se conserva la capacidad del decodificador, aunque no se documenta de forma especifica para la variante cuantizada.
- Capacidades multimodales (vision, audio, transcripcion con multiples hablantes, traduccion en streaming coreano-ingles) presentes en el modelo base pero **no disponibles** en esta version, al haberse omitido los codificadores.
- Capacidades multilingues limitadas a coreano e ingles.

## Casos de uso

- Asistente conversacional local en coreano e ingles: el modelo puede mantener dialogos multi-turno en un Mac con 8 GB o mas de memoria unificada, con un peso de solo 1,27 GB y soporte de contexto de 32K+ segun la model card, lo que lo hace adecuado para aplicaciones de escritorio y prototipos sin GPU dedicada.
- Generacion de codigo en entornos de desarrollo sobre Apple Silicon: al incluir codigo en el corpus de calibracion y conservar el decodificador del LLM base, puede integrarse en editores o asistentes locales para autocompletado y explicacion de fragmentos, con latencia baja gracias al backend MLX.
- Traduccion coreano-ingles en aplicaciones de escritorio: el modelo base esta entrenado para ambos idiomas y esta variante conserva el decodificador, por lo que sirve para traduccion de texto en herramientas ofimaticas o chats.
- Prototipado rapido de agentes con tool calling: el decodificador hereda la capacidad de function calling del modelo base, lo que permite construir agentes ligeros que invoquen APIs locales en un portatil Apple.
- Filtrado y clasificacion de texto bilingue en pipelines de datos: su tamano reducido permite ejecutarlo en lote sobre corpus coreano-ingles para tareas de etiquetado, resumen o normalizacion.
- Educacion y demostraciones de cuantizacion: la tabla de fidelidad publicada (KL y top-1 frente a BF16 en WikiText-2, Chat y held-out bilingue) lo convierte en un caso de estudio util para ensenar el impacto de la cuantizacion 6-bit frente a 8, 4 y 3 bits.
- Evaluacion comparativa de tecnicas de cuantizacion: al existir variantes 8/6/4/3-bit del mismo autor con metricas publicadas, sirve para medir el compromiso entre tamano y calidad en hardware Apple.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia MLX BF16 del decodificador de texto, medidas en `mlx-lm 0.31.3` sobre WikiText-2 (80×512), Chat (33×512) y un conjunto held-out bilingue (39×512). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| **MLX 6-bit** | **1,27 GB** | **0,003622** | **96,49%** | **0,003245** | **97,61%** | **0,003524** | **96,69%** | **6/7** |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

La referencia BF16 se valida con autocomprobacion KL de 0,000001 y 100,00% de top-1. La variante 6-bit mantiene una concordancia top-1 superior al 96% en las tres pruebas, con un aumento de KL de aproximadamente 3,3× respecto a la 8-bit pero muy por debajo de la 4-bit (KL ~9× mayor) y de la 3-bit (KL ~42× mayor).

## Requisitos de hardware

- VRAM/memoria: 1,27 GB de pesos en 6-bit; la model card indica que cabe comodamente en 8 GB o mas de memoria unificada de Apple Silicon con contexto de 32K+.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y posteriores) con backend MLX; no es compatible con CUDA ni con GPUs NVIDIA/AMD mediante este formato.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada. No aplica a GPUs de consumo tipo RTX 4090 porque el formato es MLX.
- Opciones de despliegue: `mlx-lm >= 0.31.3` mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-MLX-6bit (esta ficha) | 1,46B (solo texto) | 32K+ segun model card | ko, en | Kanana Open License | MLX (Apple Silicon) |
| kanana-2-o-1.3b (base) | ~1,53B (con vision y audio) | no disponible | ko, en | Kanana Open License | safetensors (multimodal) |
| Xylolabs kanana-2-o-1.3b-MLX-8bit | 1,46B (solo texto) | 32K+ segun model card | ko, en | Kanana Open License | MLX, 1,58 GB |
| Xylolabs kanana-2-o-1.3b-MLX-4bit | 1,46B (solo texto) | 32K+ segun model card | ko, en | Kanana Open License | MLX, 0,98 GB |

No se dispone de datos de benchmarks estandar que permitan comparar el rendimiento bruto con modelos de otros autores de tamano similar; la comparacion se limita a las variantes de cuantizacion del mismo modelo y al modelo base.

## Limitaciones y advertencias

- Esta variante ha eliminado los codificadores de vision y audio: no puede procesar imagenes ni audio, a diferencia del modelo base omnimodal.
- Solo soporta coreano e ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- La cuantizacion 6-bit introduce una degradacion medible (KL de 0,0036 en WikiText-2 frente a 0,0011 en 8-bit); para aplicaciones sensibles a la fidelidad se recomienda la variante 8-bit.
- Riesgo de alucinacion inherente a los modelos de lenguaje de ~1,5B parametros; no se han publicado evaluaciones de veracidad.
- No se han publicado datos sobre sesgos del modelo base ni de la variante cuantizada.
- La licencia Kanana Open License Agreement no es una licencia de codigo abierto estandar; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial, ya que puede contener restricciones especificas.
- Dependencia estricta de `mlx-lm >= 0.31.3` y de hardware Apple Silicon; no hay soporte documentado para otros backends.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente de las metricas publicadas.
- El contexto de 32K+ se menciona de forma cualitativa en la model card, sin especificacion exacta del limite maximo ni de su comportamiento con YaRN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Commit del modelo base referenciado: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- LLM base del modelo: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao sobre kanana-2-o-1.3b: https://tech.kakao.com/posts/853
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers citados en los tags (arXiv): 2605.27984 y 2604.19782 (no se dispone de titulo ni contenido en la informacion proporcionada)
