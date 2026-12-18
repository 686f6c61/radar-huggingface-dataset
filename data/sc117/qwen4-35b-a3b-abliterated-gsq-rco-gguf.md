# SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF

## Resumen
Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF es una cuantización en formato GGUF de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales, con aproximadamente 3.000 millones activos por token. Lo publica el usuario SC117 sobre el modelo base cuantizado ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, y aplica una modificación de tipo "abliterated" (eliminación de direcciones de rechazo) que busca reducir las negativas del modelo a responder peticiones.

El modelo está pensado para inferencia local con llama.cpp y derivados, y emplea cuantizaciones mixtas de precisión reducida (etiquetadas IQ3_S, IQ3_XXS e IQ2_S) junto con las técnicas que el autor denomina GSQ y RCO. Su relevancia actual radica en que ofrece un MoE grande con un coste de cómputo por token bajo (3B activos) en un formato consumible por hardware de consumo, aunque con las advertencias habituales de las variantes "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; incluye MTP segun las etiquetas del autor |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo, sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones mixtas IQ3_S, IQ3_XXS e IQ2_S (segun la model card) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un Mixture-of-Experts de 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de tamaño equivalente. Las etiquetas del repositorio mencionan además MTP (multi-token prediction) y "tensor-transplant", lo que sugiere una modificación de pesos respecto al modelo original. La variante "abliterated" implica una intervención sobre las direcciones de activación asociadas al rechazo, orientada a eliminar las negativas del modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. Las siglas GSQ y RCO aparecen en el nombre y en las etiquetas, pero la información proporcionada no detalla qué técnicas representan ni cómo se aplicaron.

## Capacidades
- Generación de texto en inglés y chino.
- Razonamiento y generación de código (capacidades inferidas del modelo base Qwen4; no hay detalles específicos en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a en y zh según los metadatos.
- Modo "uncensored": el proceso de abliteration reduce los rechazos del modelo, lo que amplía el rango de peticiones que atiende.
- Inferencia local mediante llama.cpp gracias al formato GGUF.

## Casos de uso
- Inferencia local en estaciones de trabajo: el modelo puede ejecutarse con llama.cpp en equipos con GPU de consumo gracias a las cuantizaciones IQ3/IQ2 y a los 3B parámetros activos por token, lo que reduce la VRAM y el tiempo por token frente a un modelo denso de 35B.
- Despliegue en servidores con VRAM limitada: las variantes IQ2_S e IQ3_XXS permiten cargar el modelo en GPUs de 24 GB o incluso configuraciones con offload parcial a CPU, útil para prototipos y entornos de desarrollo.
- Generación de texto en inglés y chino: adecuado para aplicaciones bilingües en/zh, como asistentes de redacción o traducción asistida, dentro de los dos idiomas soportados.
- Investigación sobre alineación y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin las capas de rechazo, útil para analizar sesgos y mecanismos de negativa en modelos MoE.
- Evaluación de técnicas de cuantización: al combinar GSQ, RCO y cuantizaciones mixtas IQ, el repositorio sirve como caso de estudio para medir la pérdida de calidad de distintas estrategias de compresión en MoE.
- Entornos con restricciones de censura: para aplicaciones donde se requiere que el modelo no rechace peticiones legítimas sobre temas sensibles (por ejemplo, análisis de contenido o redacción creativa), aunque con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 75,4 GB en total, pero cada archivo GGUF individual es menor; con cuantizaciones IQ2_S/IQ3_XXS el peso de los pesos se sitúa aproximadamente entre 10 y 15 GB, aunque no se dispone del tamaño exacto por archivo en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de las cuantizaciones, GPUs de 24 GB (RTX 3090/4090) o superiores (A100, H100) son candidatas razonables, pero no hay confirmación del autor.
- Cabe en GPU de consumo: probablemente sí con las cuantizaciones IQ2_S/IQ3_XXS, aunque no confirmado en la información disponible.
- Opciones de despliegue: llama.cpp (etiqueta llama-cpp en el repositorio); otras herramientas como vLLM, Ollama o TGI no están confirmadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Variante abliterated, cuantizaciones IQ2/IQ3 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF | Modelo base cuantizado del que deriva |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | no disponible | GGUF | Variante UD del mismo autor |
| SC117/Qwen4-35B-A3B-abliterated-Strata | 35B totales / 3B activos | no disponible | no disponible | no disponible | Variante Strata del mismo autor |

## Limitaciones y advertencias
- La abliteration elimina los mecanismos de rechazo del modelo, por lo que puede generar contenido inapropiado, dañino o no seguro; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación: no hay datos específicos, pero es un riesgo inherente a los modelos de lenguaje; la cuantización agresiva (IQ2/IQ3) puede incrementar la degradación de calidad.
- Idiomas limitados a inglés y chino; no hay soporte declarado de español.
- La cuantización mixta IQ2_S/IQ3_XXS puede degradar el rendimiento respecto al modelo original en tareas de razonamiento y código.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y las modificaciones de terceros pueden tener condiciones adicionales no detalladas en la información disponible.
- No hay información sobre longitud de contexto, por lo que no se puede garantizar el comportamiento en ventanas largas.
- El tamaño total del repositorio (75,4 GB) implica que la descarga completa es costosa; conviene seleccionar solo el archivo GGUF de la cuantización deseada.

## Enlaces
- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante UD: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF/blob/main/README.zh-CN.md
