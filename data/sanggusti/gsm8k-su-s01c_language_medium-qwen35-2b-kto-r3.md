# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3` es un ajuste fino (fine-tuning) de un modelo de la familia Qwen 3.5, concretamente una variante de aproximadamente 2B parametros, publicado por el usuario `sanggusti` en Hugging Face. El modelo se ha entrenado con KTO (Kahneman-Tversky Optimization), una tecnica de alineacion por preferencias implementada a traves de la libreria TRL, tal y como indican las etiquetas del repositorio. El nombre del checkpoint sugiere un entrenamiento orientado a tareas de razonamiento matematico (referencia a GSM8K) y a un idioma concreto (posiblemente sundanés, por el prefijo "su").

El modelo se distribuye en formato safetensors con 1.881.825.088 parametros reales y un tamano de repositorio de 3,9 GB. La arquitectura declarada es `qwen3_5_text`, una variante de texto de la familia Qwen 3.5, y la libreria de referencia es transformers. La model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva sobre datos de entrenamiento, hiperparametros, evaluacion ni licencia.

La relevancia de esta ficha es limitada pero util como ejemplo de checkpoint derivado de Qwen 3.5 con alineacion KTO sobre un dataset de matematicas. No obstante, la ausencia casi total de documentacion tecnica obliga a tratar cualquier dato no verificado como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (variante de texto de Qwen 3.5) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 3,9 GB |
| Metodo de alineacion | KTO (TRL) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen3_5_text`, lo que indica que se trata de un modelo transformer de la familia Qwen 3.5 en su variante exclusivamente de texto (sin torre de vision). Con 1.881.825.088 parametros, corresponde a la clase de modelos de aproximadamente 2B, adecuada para inferencia en GPU de consumo. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

En cuanto al entrenamiento, la unica informacion fiable es que se ha aplicado KTO mediante TRL, una tecnica de optimizacion por preferencias que no requiere pares de comparacion explicita sino etiquetas binarias de deseabilidad. El nombre del checkpoint ("gsm8k-su-s01c_language_medium") sugiere un dataset derivado de GSM8K, probablemente en un idioma distinto del ingles (posiblemente sundanés), y una configuracion de dificultad "medium". No se documentan el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros, ni si hubo una fase previa de SFT o RLHF. La model card no aporta ningun detalle adicional.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento matematico basico, presumiblemente reforzado por el ajuste sobre GSM8K (no verificado con benchmarks).
- Alineacion por preferencias mediante KTO, lo que en teoria mejora la utilidad percibida de las respuestas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el nombre sugiere un idioma especifico distinto del ingles, pero no se confirma.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de tecnicas KTO sobre modelos pequenos: el checkpoint sirve como referencia para investigadores que quieran reproducir o comparar el efecto de KTO frente a DPO o RLHF en modelos de 2B.
- Generacion de respuestas a problemas aritmeticos de nivel escolar: el ajuste sobre GSM8K sugiere utilidad en tareas de razonamiento matematico elemental, aunque sin benchmarks publicados no puede garantizarse su calidad.
- Prototipado de asistentes conversacionales en entornos con recursos limitados: al ser un modelo de ~2B, cabe en GPU de consumo y permite iteracion rapida en local.
- Experimentos de alineacion en idiomas de bajos recursos: si el sufijo "su" se refiere a sundanés, el modelo puede emplearse para estudiar como KTO afecta al rendimiento en lenguas no inglesas.
- Base para fine-tuning posterior: al estar en formato safetensors y ser compatible con transformers, puede servir como punto de partida para ajustes especificos en dominios concretos.
- Docencia y demostraciones de pipelines TRL: util para ilustrar el flujo completo de entrenamiento KTO con transformers y TRL en un caso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa de 5-6 GB en contexto corto).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1,2 GB para pesos.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100; cualquier GPU con al menos 8 GB de VRAM deberia bastar en FP16.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas en FP16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp y Ollama previa conversion a GGUF (no se distribuyen pesos GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3 | 1,88B | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B-Instruct | 1,54B | 4.096 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparativa es aproximada: no se dispone de datos de contexto ni de rendimiento del modelo evaluado, por lo que la comparacion se limita a tamano y disponibilidad. Los modelos Qwen y SmolLM citados son alternativas de proposito general con licencias permisivas y documentacion completa, a diferencia del checkpoint analizado.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y no contiene informacion sobre sesgos, riesgos o usos previstos.
- No se especifica licencia, lo que impide determinar si el uso comercial esta permitido; debe contactarse con el autor antes de cualquier despliegue en produccion.
- No se documentan los idiomas soportados ni el dataset de entrenamiento, por lo que el comportamiento fuera del dominio matematico es incierto.
- Riesgo de alucinacion: sin evaluacion publicada, no puede descartarse que el modelo genere razonamientos plausibles pero incorrectos, especialmente en matematicas.
- El ajuste KTO sobre un dataset estrecho (GSM8K) puede degradar capacidades generales del modelo base (olvido catastrofico).
- No se distribuyen pesos cuantizados (GGUF, AWQ, GPTQ), lo que anade friccion para despliegues en entornos con poca VRAM.
- El repositorio tiene 0 descargas y 0 likes, por lo que no ha sido validado por la comunidad.
- No se indica si el modelo base Qwen 3.5 tiene restricciones de uso adicionales que se hereden en este checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3
- Paper de KTO (Kahneman-Tversky Optimization): no disponible en la informacion proporcionada
- Paper de TRL: no disponible en la informacion proporcionada
- Paper de Qwen 3.5: no disponible en la informacion proporcionada
- Paper de GSM8K: no disponible en la informacion proporcionada
- Calculadora de impacto de carbono (referenciada en la model card): https://mlco2.github.io/impact#compute
- Paper de Lacoste et al. (2019) sobre estimacion de emisiones: https://arxiv.org/abs/1910.09700
