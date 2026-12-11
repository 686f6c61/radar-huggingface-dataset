# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7` es un ajuste fino de un modelo de la familia Qwen 3.5, concretamente una variante de aproximadamente 2 mil millones de parametros, publicado por el usuario sanggusti en Hugging Face. El nombre del repositorio sugiere que se ha entrenado sobre el conjunto de datos GSM8K (problemas matematicos de nivel escolar) con una configuracion de idioma "medium" y mediante la tecnica KTO (Kahneman-Tversky Optimization), una variante de alineacion por preferencias. El identificador "r7" probablemente indica la septima iteracion o ronda de entrenamiento.

Se trata de un modelo de generacion de texto de tipo causal, empaquetado con la libreria transformers y pesos en formato safetensors. Cuenta con 1.881.825.088 parametros totales (aproximadamente 1,88 mil millones) y un tamano de repositorio de 3,9 GB, lo que es coherente con pesos en precision bf16 o fp16. La arquitectura subyacente corresponde a `qwen3_5_text`, segun la etiqueta de transformers, lo que indica un transformer decoder-only de la familia Qwen 3.5.

La relevancia de este modelo es limitada en terminos de impacto general, ya que se trata de un experimento de ajuste fino de autor individual, sin model card sustantiva ni resultados publicados. No obstante, resulta interesante como ejemplo de aplicacion de KTO sobre un modelo pequeno para tareas de razonamiento matematico, y puede servir como referencia para quienes exploren tecnicas de alineacion con feedback binario en modelos de menos de 2B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; el repo pesa 3,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tecnica de entrenamiento | KTO (Kahneman-Tversky Optimization) via TRL |
| Dataset de entrenamiento | GSM8K (segun el nombre del repositorio) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen 3.5, segun la etiqueta `qwen3_5_text` incluida en los metadatos del modelo. El numero de parametros (1,88B) situa al modelo en la gama de modelos pequenos, adecuados para inferencia en hardware de consumo. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni longitud de contexto nativa, ya que la model card no aporta estos detalles y no se han publicado configuraciones adicionales.

El entrenamiento se realizo mediante KTO (Kahneman-Tversky Optimization), una tecnica de alineacion por preferencias que, a diferencia de DPO, trabaja con senales binarias de deseabilidad (bueno/malo) en lugar de pares de preferencia. La libreria empleada fue TRL. El nombre del repositorio indica que el ajuste se realizo sobre el dataset GSM8K, orientado a problemas matematicos de nivel escolar, con una configuracion de idioma "medium" y en la septima ronda ("r7") de un proceso iterativo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros ni si hubo fases previas de SFT.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del modelo.
- Razonamiento matematico basico, dado el ajuste sobre GSM8K (problemas aritmeticos de nivel escolar).
- Generacion de texto autoregresiva estandar de un transformer decoder-only.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue en infraestructura de inferencia gestionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Experimentacion con KTO: el modelo sirve como referencia para estudiar como afecta KTO a un modelo pequeno cuando se entrena con senales binarias sobre un dataset de matematicas. Util para investigadores que quieran reproducir o comparar la tecnica.
- Evaluacion de ajuste fino sobre GSM8K: permite medir la mejora (o degradacion) en resolucion de problemas aritmeticos tras el ajuste, comparandolo con el modelo base Qwen 3.5 de ~2B.
- Prototipado rapido de asistentes matematicos: al ser un modelo pequeno, se puede desplegar en local para generar explicaciones paso a paso de problemas aritmeticos sencillos en entornos de prueba.
- Base para nuevos ajustes: su tamano reducido y su formato safetensors lo convierten en un punto de partida para fine-tuning adicional con LoRA o QLoRA en una unica GPU de consumo.
- Docencia y formacion: util como ejemplo practico de pipeline TRL + KTO en cursos sobre alineacion de modelos.
- Pruebas de integracion con transformers: sirve para validar flujos de carga de modelos, tokenizacion y generacion en pipelines propios antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en bf16/fp16 (coherente con 1,88B parametros y un repo de 3,9 GB); en cuantizacion de 8 bits, unos 2 GB; en 4 bits, alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16 (RTX 3060, RTX 4060, RTX 4070). Para cuantizacion 4 bits, basta con 4 GB (GTX 1650, RTX 3050).
- Cabe en GPU de consumo: si, en practicamente toda la gama actual, incluidas GPUs de portatil con 6 GB o mas.
- Opciones de despliegue: transformers (nativo), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7 | 1,88B | no disponible | no disponible | Hugging Face |
| Qwen 2.5 1.5B Instruct | 1,54B | 32K (segun model card oficial) | Apache 2.0 | Hugging Face |
| Qwen 2.5 3B Instruct | 3,09B | 32K (segun model card oficial) | Apache 2.0 (con condiciones para variantes grandes) | Hugging Face |
| SmolLM2 1.7B Instruct | 1,71B | 8K (segun model card oficial) | Apache 2.0 | Hugging Face |

La comparacion con Qwen 3.5 no es posible porque no se dispone de datos publicados del modelo base en la informacion proporcionada. Los modelos alternativos citados son referencias de la misma categoria de tamano, pero sus cifras de rendimiento no se incluyen aqui al no disponer de resultados del modelo evaluado.

## Limitaciones y advertencias

- La model card esta practicamente vacia (generada automaticamente), por lo que no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- El ajuste sobre GSM8K puede provocar sobreajuste a problemas aritmeticos y degradar capacidades generales del modelo base (olvido catastrofico).
- Riesgo de alucinacion elevado en tareas fuera del dominio matematico, dado el ajuste especifico.
- No se dispone de informacion sobre la licencia, lo que impide confirmar si el uso comercial esta permitido. Se recomienda contactar con el autor antes de cualquier uso en produccion.
- No se dispone de informacion sobre idiomas soportados; el nombre "su" en el identificador podria sugerir un idioma concreto, pero no esta confirmado.
- Longitud de contexto desconocida: no se puede garantizar el manejo de conversaciones largas.
- Modelo sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El identificador "r7" sugiere un proceso iterativo no documentado; no hay garantia de que esta version sea la final o la mejor.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7
- TRL (libreria de entrenamiento): https://github.com/huggingface/trl
- Paper de KTO (Kahneman-Tversky Optimization): https://arxiv.org/abs/2402.01306
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
