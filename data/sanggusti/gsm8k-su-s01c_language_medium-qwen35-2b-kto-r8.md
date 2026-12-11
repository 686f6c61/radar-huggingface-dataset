# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8` es un ajuste fino (fine-tuning) del modelo Qwen3.5 de 2B de parametros, publicado por el usuario sanggusti en Hugging Face. El modelo ha sido entrenado con la tecnica KTO (Kahneman-Tversky Optimization), una variante de alineacion por preferencias implementada en la libreria TRL, y el nombre del repositorio sugiere que el entrenamiento se ha realizado sobre el dataset GSM8K (problemas matematicos de nivel escolar) con variaciones de idioma y dificultad.

El modelo cuenta con 1.881.825.088 parametros reales segun los pesos en safetensors, lo que lo situa en la categoria de modelos pequenos (aproximadamente 2B). La arquitectura declarada es `qwen3_5_text`, orientada a generacion de texto conversacional. El repositorio ocupa 3,9 GB, lo que es coherente con pesos en precision bf16/fp16 para un modelo de este tamano.

La relevancia de este modelo es limitada y muy especifica: se trata de un experimento de ajuste fino con KTO sobre una tarea concreta (razonamiento matematico en GSM8K), sin model card sustantiva, sin licencia declarada y sin resultados de evaluacion publicados. Es util como referencia para quienes investigan tecnicas de alineacion con KTO sobre modelos pequenos, pero no como modelo de proposito general para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 text (transformer decoder-only, segun tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aproximadamente 1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | no disponible (el nombre sugiere variaciones de idioma, sin detalle) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5 en su variante de texto (`qwen3_5_text`), un transformer decoder-only. El modelo base es Qwen3.5 de 2B de parametros, sobre el que se ha aplicado un ajuste fino supervisado por preferencias mediante KTO (Kahneman-Tversky Optimization), una alternativa a DPO/RLHF que trabaja con etiquetas binarias de deseabilidad (bueno/malo) en lugar de pares de preferencia. La implementacion procede de la libreria TRL, segun los tags del repositorio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset (el nombre apunta a GSM8K con variantes de idioma y dificultad `medium`), hiperparametros, regimen de precision ni si hubo etapas adicionales de RLHF. La model card es la plantilla automatica de Hugging Face sin rellenar, por lo que todos los campos de entrenamiento figuran como "More Information Needed".

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento matematico orientado a problemas tipo GSM8K, segun el nombre del repositorio.
- Ajuste por preferencias con KTO, lo que en teoria alinea las respuestas hacia formatos considerados deseables durante el entrenamiento.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponible (el nombre sugiere variacion de idioma, sin confirmar).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre KTO: el modelo sirve como caso de estudio reproducible de ajuste fino con Kahneman-Tversky Optimization sobre un modelo pequeno, util para comparar curvas de alineacion frente a DPO o RLHF.
- Evaluacion de razonamiento matematico en modelos pequenos: permite medir hasta que punto un modelo de 2B ajustado sobre GSM8K mejora en aritmetica de nivel escolar, comparandolo con el modelo base.
- Generacion de explicaciones paso a paso en problemas matematicos: adecuado para prototipos de tutoria automatica donde se necesita descomponer un problema en pasos, aunque con verificacion humana obligatoria.
- Experimentos de destilacion o evaluacion comparativa: al ser un checkpoint pequeno, se puede usar como referencia en pipelines de evaluacion de tecnicas de alineacion.
- Pruebas de robustez multilingue: si el entrenamiento incluyo variantes de idioma, sirve para estudiar como afecta el ajuste fino a la competencia linguistica del modelo base.
- Docencia y formacion: ejemplo practico de como se publica un checkpoint ajustado con TRL y KTO en el Hub, util en cursos de fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion practica de 5-6 GB en contexto corto).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 2 GB para pesos; en 4 bits, aproximadamente 1 GB (cuantizaciones no publicadas, requeriria conversion manual).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para lotes grandes; cualquier GPU consumer con 6 GB o mas deberia poder ejecutarlo en bf16.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6 GB o mas en bf16, y en 4 GB o mas si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp/Ollama (previa conversion a GGUF), ya que es un transformer decoder-only estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8 | 1,88B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen3.5 2B (modelo base) | aproximadamente 2B | no disponible en esta ficha | segun Qwen (habitualmente Apache 2.0) | Hugging Face |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms | Hugging Face |
| SmolLM2 1.7B | 1,7B | 8K | Apache 2.0 | Hugging Face |

La comparacion con alternativas es aproximada: no hay datos de rendimiento publicados para este checkpoint, por lo que no es posible establecer una comparacion cuantitativa con los modelos de la tabla.

## Limitaciones y advertencias

- Model card automatica sin rellenar: no hay informacion sobre datos de entrenamiento, sesgos, licencia ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base Qwen3.5.
- Riesgo de alucinacion: inherente a modelos de 2B, especialmente en razonamiento matematico multi-paso; las respuestas deben verificarse.
- Sesgos: desconocidos, al no documentarse la composicion del dataset de ajuste.
- Limitacion de contexto: no disponible; los modelos de 2B suelen tener ventanas mas cortas que sus versiones mayores.
- Sobreajuste a GSM8K: el ajuste fino sobre una tarea concreta puede degradar capacidades generales del modelo base.
- Sin resultados de evaluacion: no hay evidencia publicada de mejora frente al modelo base.
- Sin descargas ni likes: no hay senales de uso comunitario ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r8
- Paper de KTO (referencia en tags): https://arxiv.org/abs/2402.01306
- Paper de TRL (referencia en tags): https://arxiv.org/abs/1910.09700
- Libreria TRL: https://github.com/huggingface/trl
- Calculadora de impacto ambiental (referenciada en la model card): https://mlco2.github.io/impact
