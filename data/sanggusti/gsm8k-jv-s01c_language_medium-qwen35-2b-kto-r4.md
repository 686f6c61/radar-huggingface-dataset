# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4` es un ajuste fino (fine-tuning) del modelo base Qwen 3.5 de 2B de parametros, desarrollado por el usuario sanggusti y publicado en Hugging Face. El modelo se ha entrenado mediante KTO (Kahneman-Tversky Optimization), una variante de optimizacion por preferencias que no requiere pares de comparacion, sobre el conjunto de datos GSM8K, un benchmark de problemas matematicos de nivel escolar. El nombre del repositorio sugiere un experimento centrado en el razonamiento matematico y en el idioma javanes (`jv`), aunque la model card no confirma estos extremos.

La relevancia de este modelo es acotada: se trata de un checkpoint de investigacion con cero descargas y cero "likes" en el momento de redactar esta ficha, con una model card generada automaticamente y sin informacion sustantiva sobre datos, hiperparametros, evaluacion o licencia. No obstante, su interes tecnico radica en dos factores: por un lado, demuestra la aplicacion de KTO a un modelo pequeno (1.881.825.088 parametros reales segun safetensors) para una tarea concreta de razonamiento; por otro, ilustra el uso del identificador de arquitectura `qwen3_5_text`, que apunta a una generacion de modelos Qwen aun no documentada publicamente en la informacion disponible.

Dado el estado de la documentacion, esta ficha debe leerse como una evaluacion de un artefacto de investigacion reproducible, no como la de un modelo listo para produccion. Cualquier uso en entornos reales exige una validacion empirica previa por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (identificador `qwen3_5_text` en transformers) |
| Parametros totales | 1.881.825.088 (1,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible (el nombre del repo sugiere javanes, sin confirmar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Metodo de ajuste | KTO (Kahneman-Tversky Optimization) via TRL |
| Modelo base | Qwen 3.5 2B (inferido del nombre del repo) |
| Dataset de entrenamiento | GSM8K (inferido del nombre del repo) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de aproximadamente 1,88 mil millones de parametros, derivado de la familia Qwen 3.5 en su variante de 2B. El identificador de arquitectura `qwen3_5_text` confirma que se trata de la rama exclusivamente textual de la familia, sin componentes multimodales. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, atencion (estandar o con variantes como GQA), ni sobre la longitud de contexto nativa del modelo base.

El ajuste se realizo con KTO, un algoritmo de optimizacion por preferencias implementado en la libreria TRL. A diferencia de DPO, KTO no necesita pares (respuesta preferida, respuesta rechazada), sino etiquetas binarias de deseabilidad por ejemplo, y optimiza una funcion de utilidad inspirada en la teoria de prospectos de Kahneman y Tversky. El nombre del checkpoint sugiere que el entrenamiento se realizo sobre GSM8K, lo que implicaria un ajuste orientado a razonamiento aritmetico de nivel escolar. No se especifican hiperparametros como tasa de aprendizaje, numero de pasos, tamano de lote, ni la composicion exacta del dataset de preferencias. Tampoco se documenta si hubo etapas previas de SFT o si el KTO se aplico directamente sobre el modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento matematico de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K.
- Razonamiento multi-paso orientado a la resolucion de problemas aritmeticos.
- Soporte de tool calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible; el sufijo `jv` en el nombre podria indicar javanes, pero no se confirma.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente textual).
- Modo "thinking" explicito: no disponible.

## Casos de uso

- Evaluacion de tecnicas KTO en modelos pequenos: el checkpoint sirve como referencia reproducible para investigadores que quieran comparar KTO frente a DPO o RLHF en un modelo de 2B sobre una tarea acotada de razonamiento.
- Experimentos de razonamiento aritmetico: util como linea base para estudiar como el ajuste por preferencias afecta a la precision en problemas tipo GSM8K en modelos por debajo de 3B.
- Prototipado de tutores matematicos: con validacion previa, podria integrarse en un asistente educativo que resuelva problemas de primaria y secundaria, siempre que se midan tasas de error antes de exponerlo a usuarios.
- Investigacion sobre multilingueismo de bajos recursos: si el sufijo `jv` confirma javanes, el modelo seria un caso de estudio para evaluar la transferencia de razonamiento matematico a idiomas con pocos datos.
- Generacion de cadenas de razonamiento sinteticas: util para producir datos de entrenamiento de razonamiento paso a paso, que luego se filtren y se usen en el ajuste de modelos mayores.
- Pruebas de infraestructura de despliegue: por su tamano (3,9 GB en safetensors), es adecuado para validar pipelines de serving (vLLM, TGI, transformers) antes de escalar a modelos mayores.
- Analisis de robustez y alucinacion: permite estudiar como un ajuste por preferencias sobre un dataset estrecho afecta a la calibracion y a la tendencia a inventar pasos intermedios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tabla de evaluacion, y el autor no reporta metricas de GSM8K, MMLU ni de ningun otro conjunto. No deben inferirse cifras a partir del nombre del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 7,5 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en bf16/fp16: aproximadamente 3,8 GB para pesos; con cache KV y overhead, entre 5 y 6 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits (si se generan pesos GGUF o AWQ, no publicados): aproximadamente 1,2 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070) es suficiente en bf16; una RTX 4090 o A100/H100 sobran para este tamano y permiten lotes grandes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas en bf16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo, dado el identificador `qwen3_5_text`), vLLM y TGI si la arquitectura esta soportada por esas librerias; llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4 | 1,88 B | no disponible | no disponible | Hugging Face (0 descargas) | Ajuste KTO sobre GSM8K, model card vacia |
| Qwen 2.5 1.5B Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente adoptado | Modelo base estable, con benchmarks publicados |
| Qwen 2.5 3B Instruct | 3,09 B | 32.768 tokens | Apache 2.0 (con condiciones para 3B) | Hugging Face | Alternativa de mayor capacidad en la misma familia |
| SmolLM2 1.7B Instruct | 1,71 B | 8.192 tokens | Apache 2.0 | Hugging Face | Modelo pequeno de Hugging Face con documentacion completa |

La comparacion con Qwen 3.5 2B no es posible porque la informacion disponible no incluye sus especificaciones. Las cifras de los modelos alternativos corresponden a sus versiones publicas y documentadas; el checkpoint objeto de esta ficha no permite una comparacion de rendimiento por ausencia de benchmarks.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto, lo que impide auditar el modelo.
- Licencia no especificada: no puede asumirse uso comercial; la licencia del modelo base Qwen 3.5 tampoco se detalla en la informacion disponible.
- Riesgo elevado de alucinacion en razonamiento matematico: un ajuste KTO sobre GSM8K puede sobreajustar al formato del dataset y degradar el rendimiento fuera de distribucion.
- Sesgos desconocidos: al no documentarse la composicion del dataset de preferencias, no es posible evaluar sesgos de genero, idioma o culturales.
- Idiomas no confirmados: el sufijo `jv` sugiere javanes, pero no hay evidencia en la model card; el comportamiento multilingue es incierto.
- Contexto desconocido: sin la longitud de contexto documentada, no se puede garantizar el manejo de conversaciones largas o documentos extensos.
- Cero adopcion: con 0 descargas y 0 "likes", no hay retroalimentacion de la comunidad ni casos de uso validados.
- Fecha de creacion futura (2026-12-10): el checkpoint podria ser un artefacto de prueba o un repositorio con metadatos anomalos; conviene verificar su integridad antes de usarlo.
- No apto para produccion sin validacion: cualquier despliegue real requiere evaluacion empirica propia en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-kto-r4
- Paper de KTO (Kahneman-Tversky Optimization): https://arxiv.org/abs/2402.01306
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Repositorio de TRL (libreria de ajuste): https://github.com/huggingface/trl
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
