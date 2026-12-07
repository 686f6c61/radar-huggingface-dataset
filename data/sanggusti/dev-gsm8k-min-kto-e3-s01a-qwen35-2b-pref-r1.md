# sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1

## Resumen

El modelo `sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1` es un ajuste fino (fine-tuning) de la familia Qwen 3.5, concretamente sobre una variante de aproximadamente 2 mil millones de parametros (1.881.825.088 segun los safetensors del repositorio). Lo publica el usuario sanggusti en Hugging Face y esta etiquetado con la arquitectura `qwen3_5_text`, lo que indica que se trata de un modelo de texto puro derivado de Qwen 3.5, sin componente multimodal. El entrenamiento se ha realizado con TRL (Transformers Reinforcement Learning) aplicando KTO (Kahneman-Tversky Optimization), una tecnica de alineacion por preferencias que no requiere pares de comparacion, sino solo etiquetas binarias de deseabilidad.

El nombre del checkpoint sugiere que el ajuste se ha orientado a tareas de razonamiento matematico, concretamente al dataset GSM8K (min significa probablemente "minimal" o "mini", y pref indica "preference"). La relevancia de este modelo es limitada pero ilustrativa: muestra el flujo tipico de alineacion de un modelo pequeno con KTO sobre datos de matematicas, un patron util para quienes investigan tecnicas de preference optimization en modelos de menos de 2B de parametros. Sin embargo, la model card esta practicamente vacia (generada automaticamente por la plantilla de Hugging Face), no hay datos de benchmarks, no se especifican idiomas ni licencia, y el repositorio tiene cero descargas y cero likes en el momento de la consulta.

Se trata, por tanto, de un artefacto de investigacion o experimento personal mas que de un modelo listo para produccion. Cualquier evaluacion rigurosa de su calidad requeriria ejecutarlo y medirlo por cuenta propia, ya que el autor no ha publicado informacion tecnica sustantiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3,9 GB |
| Tecnica de alineacion | KTO (Kahneman-Tversky Optimization) via TRL |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5, segun el tag `qwen3_5_text` del repositorio. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, atencion (estandar o lineal), ni sobre la ventana de contexto efectiva. El tamano de 1,88 B de parametros situa al modelo en la gama pequena, adecuada para inferencia en hardware de consumo.

El entrenamiento parte de un modelo base Qwen 3.5 de ~2B y aplica KTO con TRL. KTO es una variante de optimizacion por preferencias que, a diferencia de DPO, no necesita pares (elegido/rechazado) sino una etiqueta binaria de si una respuesta es deseable o no, lo que reduce los requisitos de anotacion. El nombre del checkpoint (`dev-gsm8k-min-kto-e3-s01a-...-pref-r1`) sugiere un dataset de tipo GSM8K en version reducida ("min"), un numero de epocas ("e3"), una semilla o configuracion ("s01a") y una ronda ("r1"). No se han publicado hiperparametros, composicion del dataset, numero de tokens de entrenamiento ni detalles sobre RLHF/DPO adicionales. No hay innovaciones tecnicas documentadas (decodificacion especulativa, atencion linear, etc.).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico basico, presumiblemente orientado a problemas tipo GSM8K por el nombre del checkpoint, aunque no hay evaluacion publicada que lo confirme.
- Alineacion por preferencias mediante KTO, lo que en teoria mejora la calidad de las respuestas frente al modelo base.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (thinking mode, vision, audio): no disponible; el tag `qwen3_5_text` sugiere que es solo texto.

## Casos de uso

- Experimentacion con KTO: el modelo sirve como referencia para reproducir o comparar el efecto de KTO frente a DPO o RLHF en modelos de ~2B sobre tareas de matematicas. Se usaria cargandolo con `transformers` y evaluando en GSM8K.
- Fine-tuning posterior: al ser un checkpoint pequeno y abierto en safetensors, puede servir como punto de partida para ajustes adicionales en tareas de razonamiento o dominio especifico.
- Evaluacion de alineacion en modelos pequenos: util para investigadores que estudian como se comportan las tecnicas de preference optimization cuando el modelo base es de gama baja.
- Generacion de texto en entornos con recursos limitados: con 1,88 B de parametros, cabe en GPUs de consumo tras cuantizacion, lo que permite prototipado local.
- Docencia y demos: ejemplo practico de pipeline TRL + KTO para cursos o talleres de alineacion de modelos.
- Baseline en comparativas: punto de referencia para medir mejoras de modelos mas grandes o de otros metodos de alineacion sobre el mismo dataset (GSM8K).
- No se recomienda su uso en produccion sin una evaluacion previa, dado que no hay benchmarks, licencia ni documentacion de sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,8 GB solo para pesos (1,88 B × 2 bytes), mas overhead de activaciones y KV cache; en la practica, unos 5-6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: ~2 GB de pesos; en 4 bits: ~1 GB de pesos. La cuantizacion no viene incluida en el repositorio y requeriria convertir los safetensors a GGUF o AWQ/GPTQ con herramientas externas.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para fp16 con contexto corto; A100/H100 no son necesarias pero acelerarian el throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas; en 4 bits cabria incluso en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` (nativo), vLLM y TGI si se confirma compatibilidad con la arquitectura `qwen3_5_text`; llama.cpp/Ollama requeririan conversion a GGUF. No hay informacion sobre latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1 | ~1,88 B | no disponible | no disponible | Hugging Face (0 descargas) | Fine-tuning KTO sobre Qwen 3.5 2B, sin benchmarks |
| Qwen 2.5 1.5B Instruct | 1,54 B | 32k (tipico) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base consolidado, con benchmarks publicados |
| Qwen 2.5 3B Instruct | 3,09 B | 32k (tipico) | Apache 2.0 (variantes) | Hugging Face | Alternativa de gama similar con documentacion completa |
| SmolLM2 1.7B Instruct | 1,7 B | 8k (tipico) | Apache 2.0 | Hugging Face | Modelo pequeno con benchmarks y licencia clara |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que la comparacion se limita a parametros, licencia y disponibilidad. Los modelos alternativos citados cuentan con documentacion y evaluaciones publicas, a diferencia de este checkpoint.

## Limitaciones y advertencias

- Model card generada automaticamente y sin contenido tecnico: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion.
- Licencia no especificada: no se puede garantizar el uso comercial; hay que contactar con el autor o asumir riesgo legal.
- Idiomas no declarados: se desconoce si el modelo conserva el multilingueismo del base Qwen 3.5 o si el ajuste lo ha degradado.
- Riesgo de alucinacion: al ser un modelo pequeno (~1,88 B) y sin evaluacion, la fiabilidad factua es incierta y probablemente limitada.
- Sesgos desconocidos: no se ha documentado ningun analisis de sesgos; al derivar de Qwen 3.5, hereda los sesgos del base y los del dataset de preferencias usado en KTO.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.
- El nombre del checkpoint sugiere un ajuste muy especifico (GSM8K "min"), lo que podria implicar sobreajuste a ese dominio y degradacion en tareas generales.
- No se garantiza compatibilidad con vLLM, TGI o llama.cpp sin conversion previa.
- Fecha de creacion futura (2026-12-06) en los metadatos: posible inconsistencia que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1
- Paper de KTO (referenciado en el tag): no disponible enlace directo en la informacion proporcionada
- Paper de TRL: no disponible enlace directo en la informacion proporcionada
- Documentacion de TRL: https://huggingface.co/docs/trl
- Calculadora de impacto ambiental (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper citado en la model card: https://arxiv.org/abs/1910.09700
