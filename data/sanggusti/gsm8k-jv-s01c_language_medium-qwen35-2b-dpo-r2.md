# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2

## Resumen

El modelo `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2` es un ajuste fino por DPO (Direct Preference Optimization) de un modelo base de la familia Qwen 3.5, concretamente una variante de aproximadamente 1.880 millones de parametros (1.881.825.088 segun los pesos en safetensors). Lo publica el usuario sanggusti en Hugging Face y su nombre sugiere un entrenamiento orientado a tareas de razonamiento matematico sobre GSM8K, con una variante linguistica identificada como "jv" (probablemente javanes) y un nivel de dificultad "medium". El identificador de arquitectura declarado en los tags es `qwen3_5_text`, lo que indica que se trata de un modelo de texto puro, sin componentes multimodales.

El modelo se distribuye unicamente en formato safetensors para `transformers`, con un tamano de repositorio de 3,9 GB, y fue creado el 10 de diciembre de 2026. No cuenta con descargas ni likes en el momento de redactar esta ficha, y la model card es la plantilla autogenerada de Hugging Face sin informacion sustantiva: no declara licencia, idiomas, datos de entrenamiento ni resultados de evaluacion. Por tanto, esta ficha se apoya en los metadatos tecnicos disponibles (parametros, arquitectura declarada, tags de entrenamiento) y marca explicitamente como "no disponible" todo aquello que el autor no ha documentado.

Su relevancia es limitada pero concreta: se trata de un experimento de ajuste por preferencias sobre un modelo pequeno (~1,9B), un rango de tamano que permite inferencia en GPU de consumo y despliegue local, y cuyo nombre apunta a un caso de uso muy especifico (razonamiento aritmetico en GSM8K con posible enfoque multilingue hacia javanes). Es util como referencia para quien investigue ajustes DPO de bajo coste sobre modelos Qwen pequenos, pero no debe tratarse como un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de texto (tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors); al ser un modelo transformers estandar es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible (el nombre sugiere javanes, sin confirmacion) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer decoder-only de la familia Qwen 3.5 en su variante de texto (`qwen3_5_text`), con aproximadamente 1,88 mil millones de parametros. El modelo parte de un checkpoint base de Qwen 3.5 de ese tamano y ha sido ajustado mediante DPO, segun los tags `trl` y `dpo` y el propio nombre del repositorio (`-dpo-r2`, que sugiere una segunda ronda de DPO). El framework de entrenamiento es TRL sobre `transformers`.

No hay informacion publicada sobre el dataset de preferencias utilizado, el numero de pasos de entrenamiento, los hiperparametros de DPO (beta, learning rate, numero de epocas) ni sobre si hubo una fase previa de SFT. El nombre incluye referencias a GSM8K (conjunto de problemas aritmeticos de nivel escolar), a una variante linguistica "jv" y a un nivel "medium", lo que apunta a un ajuste orientado a mejorar el razonamiento matematico, posiblemente en javanes, pero el autor no lo confirma en ningun momento. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento extendido) mas alla de las que herede del modelo base Qwen 3.5, que no se detallan.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`), heredado del pipeline `text-generation`.
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K, segun el proposito inferido del nombre del repositorio (no verificado con evaluaciones).
- Ajuste por preferencias (DPO) que, en teoria, alinea las respuestas hacia las preferencias del dataset de entrenamiento; el efecto real no esta documentado.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`), lo que permite desplegarlo en Inference Endpoints de Hugging Face.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponible; el identificador "jv" sugiere javanes pero no hay confirmacion.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el tag `qwen3_5_text` descarta vision.

## Casos de uso

- Evaluacion de tecnicas DPO en modelos pequenos: el modelo sirve como caso de estudio para comparar el efecto de una segunda ronda de DPO (`r2`) sobre un base Qwen 3.5 de ~1,9B en tareas de razonamiento aritmetico, midiendo la variacion en exactitud sobre GSM8K antes y despues del ajuste.
- Prototipado local de asistentes matematicos: con ~1,9B de parametros, el modelo puede ejecutarse en una GPU de consumo (por ejemplo, una RTX 3060 de 12 GB en fp16 o cuantizado en 8 bits) para experimentar con tutoria de problemas aritmeticos sin depender de APIs externas.
- Investigacion en adaptacion linguistica de bajo recursos: si la hipotesis del javanes se confirma, seria util para estudiar como el DPO afecta al rendimiento en un idioma de bajos recursos frente al ingles de GSM8K.
- Generacion de datos sinteticos de razonamiento: el modelo puede emplearse para producir cadenas de razonamiento candidatas que luego se filtren y se usen en pipelines de destilacion o aumento de datos.
- Despliegue en entornos con restricciones de hardware: al ser un modelo de menos de 2B, cabe en CPU con cuantizacion a 4 bits (via llama.cpp u Ollama tras conversion) para tareas de generacion de texto de baja latencia critica.
- Base para ajustes posteriores: sirve como punto de partida para SFT o RLHF adicionales en dominios especificos, dado su tamano manejable y su compatibilidad con el ecosistema `transformers`/TRL.
- Pruebas de regresion en pipelines de evaluacion: util para validar harnesses de evaluacion de matematicas (por ejemplo, lm-evaluation-harness) con un checkpoint pequeno y rapido de ejecutar en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,8 GB solo para pesos (1,88B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 3070, RTX 4070) para fp16; A10G, L4 o A100 para despliegue con mayor concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas; tambien en CPU con cuantizacion 4 bits.
- Opciones de despliegue: `transformers` (referencia), vLLM y TGI para servidores con concurrencia, llama.cpp/Ollama tras conversion a GGUF, y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles; al no haber datos publicados, deben medirse en el hardware objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2 | ~1,88B | no disponible | no disponible | safetensors | Ajuste DPO sobre Qwen 3.5; sin benchmarks publicados |
| Qwen 2.5 1.5B Instruct | ~1,54B | 32.768 tokens (segun model card oficial) | Apache 2.0 (segun model card oficial) | safetensors, GGUF | Base generalista con benchmarks publicados |
| Qwen 2.5 3B Instruct | ~3,09B | 32.768 tokens (segun model card oficial) | Apache 2.0 (segun model card oficial) | safetensors, GGUF | Mayor capacidad, mismo ecosistema |
| SmolLM2 1.7B Instruct | ~1,7B | 8.192 tokens (segun model card oficial) | Apache 2.0 (segun model card oficial) | safetensors, GGUF | Alternativa pequena con documentacion completa |

La comparacion directa de rendimiento no es posible porque el modelo de sanggusti no publica resultados. Frente a las alternativas, su principal desventaja es la ausencia de licencia e idiomas declarados y la falta de evaluacion; su ventaja potencial es el ajuste DPO especifico para GSM8K, que habria que verificar empiricamente.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla autogenerada, sin datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: el sufijo "jv" sugiere javanes, pero no se confirma; el rendimiento en castellano es desconocido.
- Riesgo de alucinacion: inherente a los modelos de ~2B, especialmente en razonamiento aritmetico multi-paso, donde los modelos pequenos fallan con frecuencia; el ajuste DPO no elimina este problema.
- Sesgos: no documentados; al desconocerse el dataset de preferencias, no se puede evaluar que sesgos se han reforzado o mitigado.
- Sobreajuste al dataset de preferencias: una segunda ronda de DPO (`r2`) sobre un modelo pequeno puede degradar la diversidad y la calidad general del texto si el dataset es estrecho.
- Sin cuantizaciones oficiales: no hay GGUF ni AWQ publicados por el autor; cualquier conversion corre por cuenta del usuario y puede alterar el comportamiento.
- Cero adopcion (0 descargas, 0 likes): no hay evidencia de la comunidad sobre su calidad ni informes de fallos.
- Fecha de creacion futura (2026-12-10): conviene verificar la integridad del repositorio y su procedencia antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r2
- Paper de DPO (referencia del metodo): https://arxiv.org/abs/2305.18290
- Paper de TRL: https://arxiv.org/abs/2005.02657
- Documentacion de TRL: https://huggingface.co/docs/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) sobre emisiones: https://arxiv.org/abs/1910.09700
