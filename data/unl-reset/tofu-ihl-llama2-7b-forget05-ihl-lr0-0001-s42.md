# unl-reset/tofu-ihl-llama2-7b-forget05-ihl-lr0.0001-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget05-ihl-lr0.0001-s42` es un derivado de Llama 2 de 7.000 millones de parametros publicado por el grupo de investigacion unl-reset. Se trata de un modelo obtenido mediante un proceso de *machine unlearning* (desaprendizaje automatico) sobre el conjunto de datos TOFU (Task of Fictitious Unlearning), un benchmark academico disenado para medir la capacidad de un modelo de olvidar informacion concreta de su entrenamiento sin degradar sus capacidades generales.

Concretamente, el sufijo del identificador indica que se ha aplicado una variante de desaprendizaje denominada IHL sobre el subconjunto "forget05" (el 5 % de los autores ficticios de TOFU que deben olvidarse), con una tasa de aprendizaje de 0,0001 y semilla 42. Es, por tanto, un artefacto de investigacion orientado a reproducir experimentos de unlearning, no un modelo destinado a uso general en produccion.

Su interes radica en que permite a investigadores comparar metodologias de desaprendizaje sobre una base Llama 2 estandar, evaluando el equilibrio entre olvido efectivo y retencion de conocimiento (metricas de forget quality y model utility del benchmark TOFU). La model card es minima y remite a los ficheros LICENSE.txt y Notice del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (base Llama 2: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, probablemente fp16/bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y RoPE para codificacion posicional. El modelo parte de los pesos preentrenados de Llama 2 y ha sido sometido a un proceso de desaprendizaje (IHL) sobre el split "forget05" del dataset TOFU, con tasa de aprendizaje 0,0001 y semilla 42. No se documentan en la informacion disponible el numero de tokens adicionales vistos durante el desaprendizaje, la composicion exacta del dataset ni si se aplico RLHF o DPO posterior.

El objetivo tecnico del proceso es eliminar la influencia de un subconjunto concreto de datos de entrenamiento (autores ficticios de TOFU) minimizando a la vez la perdida de utilidad general del modelo. No se detalla en la model card la innovacion algorítmica concreta de IHL ni hiperparametros adicionales.

## Capacidades

- Generacion de texto autoregresiva en el estilo de Llama 2 7B.
- Razonamiento basico y respuesta a preguntas (heredado de la base, sujeto a posible degradacion por el desaprendizaje).
- Generacion de codigo y matematicas a nivel de Llama 2 7B (no verificado en este checkpoint).
- Soporte de tool calling / function calling: no disponible de forma nativa en Llama 2.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingues: no documentadas; Llama 2 esta orientado principalmente al ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion en machine unlearning: servir como checkpoint de referencia para medir la eficacia de la metodologia IHL frente a otras tecnicas sobre el benchmark TOFU.
- Reproducibilidad de experimentos: la semilla y la tasa de aprendizaje fijas permiten replicar resultados y comparar configuraciones.
- Evaluacion de forget quality: analizar hasta que punto el modelo ha olvidado a los autores del split forget05 mediante las metricas estandar de TOFU.
- Evaluacion de model utility: comprobar la retencion de conocimiento general tras el desaprendizaje con las tareas de retencion del benchmark.
- Estudio de degradacion por desaprendizaje: comparar la perplexidad y la calidad de generacion frente al Llama 2 7B original.
- Base para experimentos de privacidad: explorar tecnicas de eliminacion de datos personales o sujetos a derechos de supresion en modelos ya entrenados.
- Analisis de robustez frente a ataques de extraccion: evaluar si el conocimiento "olvidado" puede recuperarse mediante prompts adversarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13-14 GB en fp16/bf16 para los 6.738 millones de parametros; alrededor de 7-8 GB en cuantizacion de 8 bits y 4-5 GB en 4 bits.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o evaluacion por lotes; RTX 4090 (24 GB) suficiente para inferencia en fp16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en fp16 y en GPUs de 8-12 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers, vLLM, llama.cpp, Ollama, TGI (compatibles con la familia Llama 2).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tofu-ihl-llama2-7b-forget05-ihl-lr0.0001-s42 | 6.738 M | no disponible | Derivado Llama 2 con unlearning | llama2 | Hugging Face |
| Llama 2 7B (base) | 6.738 M | 4096 tokens | Modelo base | llama2 | Hugging Face / Meta |
| Llama 2 7B Chat | 6.738 M | 4096 tokens | Ajustado a instrucciones | llama2 | Hugging Face / Meta |
| Otros checkpoints TOFU de la familia Llama 2 | 6.738 M | 4096 tokens | Variantes de unlearning | llama2 | Hugging Face |

La comparacion con Llama 2 7B base y chat es la mas directa, ya que comparten arquitectura y pesos de partida; las diferencias se limitan al proceso de desaprendizaje aplicado.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para aplicaciones de usuario final.
- Posible degradacion de capacidades generales tras el desaprendizaje (perdida de model utility), no cuantificada en la informacion disponible.
- Riesgo de alucinacion inherente a la familia Llama 2, potencialmente agravado por el proceso de desaprendizaje.
- Sesgos conocidos de Llama 2 (sesgos de genero, raza, religion y otros) que persisten en el checkpoint.
- Idiomas: no documentados; probable sesgo hacia el ingles.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial, limites de usuarios mensuales y obligaciones de atribucion; consultar LICENSE.txt y Notice del repositorio.
- El olvido no es garantia de eliminacion completa: el conocimiento "desaprendido" podria ser recuperable mediante ataques de extraccion.
- La model card no documenta hiperparametros completos ni composicion del dataset, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget05-ihl-lr0.0001-s42
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Paper de TOFU (Task of Fictitious Unlearning): no disponible en la informacion proporcionada
- Repositorio de TOFU: no disponible en la informacion proporcionada
