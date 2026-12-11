# PapaJonas/ucu-hw4-mamaylm-4b-math-lora

## Resumen

ucu-hw4-mamaylm-4b-math-lora es un adaptador LoRA publicado por el usuario PapaJonas sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0. Se trata, por tanto, de un ajuste fino de bajo rango (Low-Rank Adaptation) que no constituye un modelo completo, sino un conjunto de pesos adicionales que deben cargarse junto al checkpoint base para poder realizar inferencia. El nombre del repositorio sugiere un entrenamiento orientado a tareas de matemáticas, aunque la model card no documenta el conjunto de datos, el procedimiento ni los hiperparámetros empleados.

El modelo base es MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el INSAIT-Institute (Bulgaria) a partir de la familia Gemma 3 de Google. Se trata de un modelo de 4.000 millones de parámetros con arquitectura transformer densa, ajustado para instrucciones y con un foco explícito en el idioma búlgaro. El adaptador hereda las capacidades del modelo base en la medida en que el ajuste LoRA no las degrade.

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero "likes", la model card es la plantilla por defecto de Hugging Face sin rellenar y no se aportan datos de entrenamiento ni evaluación. Cualquier evaluación rigurosa del adaptador requiere reproducir el entrenamiento o auditar los pesos, algo que no es posible con la información publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4.000 millones en el modelo base; el adaptador LoRA ocupa aproximadamente 0,2 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 3 4B soporta ventanas largas, pero no se confirma el valor exacto para esta variante) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizaciones estandar de Gemma 3 (no verificadas en esta ficha) |
| Idiomas soportados | no disponible; el modelo base esta orientado a bulgaro e ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA implementada en la libreria PEFT (version 0.22.0 segun la model card). LoRA congela los pesos del modelo base e inserta matrices de bajo rango en determinadas capas, de modo que solo se entrenan unos pocos millones de parametros adicionales. El repositorio pesa 0,2 GB, lo que es coherente con un adaptador de rango moderado sobre un modelo de 4.000 millones de parametros en precision de 16 bits.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de tokens, la composicion del corpus, el rango del adaptador, la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO. El nombre del repositorio ("math") sugiere un ajuste orientado a razonamiento matematico, pero no hay evidencia documentada en la model card. Tampoco se especifica si el adaptador se entreno sobre el modelo base completo o sobre una version cuantizada.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Gemma 3 4B IT.
- Razonamiento matematico potencial (segun el nombre del repositorio), sin evidencia publicada que lo respalde.
- Soporte de instrucciones en el estilo del modelo base (chat template de Gemma 3).
- Capacidades multilingues limitadas a las del modelo base, con foco en bulgaro e ingles.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- El adaptador debe combinarse con el modelo base para funcionar; por si solo no es utilizable.

## Casos de uso

- Experimentacion academica con LoRA: el adaptador sirve como ejemplo de ajuste fino de bajo rango sobre un modelo multilingue de 4B, util para comparar hiperparametros en entornos docentes o de investigacion.
- Reproduccion de pipelines PEFT: permite validar flujos de carga de adaptadores con la libreria peft y transformers en versiones recientes.
- Pruebas de razonamiento matematico supervisado: si el ajuste funciona como sugiere el nombre, podria emplearse para generar soluciones paso a paso en problemas aritmeticos, aunque requiere validacion previa.
- Evaluacion comparativa de adaptadores: util como punto de partida para medir la degradacion o mejora respecto al modelo base en tareas de matematicas.
- Entornos de investigacion en búlgaro: al heredar el modelo base MamayLM, podria emplearse en tareas de comprension y generacion en ese idioma, siempre que el ajuste no haya degradado esa capacidad.
- Fine-tuning posterior: el adaptador puede combinarse con otros adaptadores LoRA o servir de inicializacion para nuevos ajustes, gracias a la modularidad de PEFT.
- Docencia y talleres: por su tamano reducido (0,2 GB), es adecuado para demostrar el ciclo completo de entrenamiento y despliegue de un adaptador LoRA en un portatil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA requiere cargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0, de 4.000 millones de parametros.
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8-9 GB para el modelo base, mas el overhead del adaptador (inferior a 1 GB).
- VRAM estimada en cuantizacion de 4 bits (por ejemplo, bitsandbytes o GPTQ): aproximadamente 3-4 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o A100 (40/80 GB) para inferencia en precision completa; RTX 3090, RTX 4080 o RTX 4060 Ti de 16 GB para cuantizacion.
- Cabe en GPUs de consumo con al menos 8 GB de VRAM si se cuantiza el modelo base.
- Opciones de despliegue: transformers + peft (carga directa del adaptador), vLLM con soporte LoRA, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, y TGI con adaptadores PEFT.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion, sin datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ucu-hw4-mamaylm-4b-math-lora | 4B (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador sin documentacion ni evaluacion |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base sobre el que se entrena el adaptador |
| google/gemma-3-4b-it | 4B | 128K (segun documentacion publica de Gemma 3) | Gemma Terms of Use | Hugging Face, Vertex AI | Modelo original de Google, con evaluacion publica |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32K | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |

La comparacion es aproximada: no hay datos de rendimiento del adaptador y el modelo base no cuenta con evaluacion publica en esta ficha. La principal diferencia frente a alternativas como Qwen2.5-3B-Instruct es la licencia, que en el caso de Gemma 3 impone restricciones de uso comercial y en el adaptador no esta declarada.

## Limitaciones y advertencias

- La model card es la plantilla por defecto sin rellenar: no hay informacion sobre datos, hiperparametros, evaluacion ni uso previsto.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; ademas, el modelo base Gemma 3 esta sujeto a los Terminos de Uso de Gemma.
- El adaptador no es autonomo: requiere el modelo base MamayLM-Gemma-3-4B-IT-v1.0, cuya disponibilidad y licencia deben verificarse por separado.
- Riesgo elevado de alucinacion en tareas matematicas si el ajuste no fue validado; no hay benchmarks que lo respalden.
- Posible degradacion de capacidades del modelo base (olvido catastrofico) tras el ajuste LoRA, especialmente en idiomas distintos del objetivo del entrenamiento.
- El modelo base esta orientado a bulgaro e ingles; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Cero descargas y cero interacciones en Hugging Face: no hay evidencia de uso en produccion ni validacion por terceros.
- No se documenta el template de chat ni el formato de prompt esperado, lo que puede provocar resultados incorrectos si se usa con el template por defecto de Gemma 3.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/PapaJonas/ucu-hw4-mamaylm-4b-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Paper de LoRA (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Familia Gemma 3 de Google: https://huggingface.co/google/gemma-3-4b-it
