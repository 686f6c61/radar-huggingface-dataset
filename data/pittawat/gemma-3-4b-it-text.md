# pittawat/gemma-3-4b-it-text

## Resumen

Gemma 3 4B IT text decoder es una extracción del decodificador de texto del modelo multimodal Gemma 3 4B IT de Google. El autor del checkpoint derivado, pittawat, ha eliminado el codificador de visión y el proyector multimodal del modelo original y ha reempaquetado únicamente los tensores del lenguaje bajo la clase `Gemma3ForCausalLM` de Transformers. El resultado es un modelo causal de solo texto de 3.880.263.168 parámetros que conserva los pesos originales en BF16 sin ninguna modificación de valores.

La relevancia de esta ficha es práctica: permite desplegar la parte lingüística de Gemma 3 4B IT en entornos donde no se necesita visión, reduciendo el peso del repositorio a 7,8 GB y simplificando la integración con pipelines de generación de texto estándar. El modelo hereda el tokenizador, la plantilla de chat, el vocabulario y los tokens de parada del checkpoint original de Google, y su licencia es la Gemma Terms of Use.

Se trata de un derivado, no de un modelo entrenado desde cero: no hay entrenamiento adicional, ajuste fino ni cambios en los datos. La validación realizada por el autor confirma que los logits y las continuaciones greedy coinciden con los del modelo original en conversaciones de un turno y multiturno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, extraccion del submodelo de texto) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 3 4B IT; consultar model card de Google) |
| Tipos de cuantizacion | pesos originales en BF16; no se documentan otras cuantizaciones en el repo |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (incluye politica de uso prohibido) |
| Formato de pesos | safetensors |
| Clase de carga | `Gemma3ForCausalLM` |
| Tamano del repositorio | 7,8 GB |
| Biblioteca | transformers |
| Modelo base | google/gemma-3-4b-it |

## Arquitectura y entrenamiento

El checkpoint es una extraccion estructural del decodificador de texto de Gemma 3 4B IT. El proceso de conversion elimina el codificador de vision y el proyector multimodal, reempaqueta los tensores del lenguaje bajo nombres independientes y expone el modelo como `Gemma3ForCausalLM`. La matriz de embeddings y la cabeza de salida comparten pesos, y todos los tensores conservan sus valores originales en BF16. No se ha realizado entrenamiento, ajuste fino, RLHF ni DPO adicional sobre este derivado.

El modelo subyacente, Gemma 3 4B IT, fue entrenado por Google con datos multimodales; los detalles de composicion del dataset, numero de tokens y tecnicas de alineacion no se recogen en la informacion disponible y deben consultarse en la model card de Google. La verificacion del autor comprueba byte a byte cada tensor exportado y confirma, en Transformers 5.16.1, que el modelo independiente y el original producen los mismos token IDs de chat, los mismos logits de siguiente token y las mismas continuaciones greedy de seis tokens en una conversacion de un turno y otra multiturno.

## Capacidades

- Generacion de texto conversacional con plantilla de chat heredada del checkpoint original.
- Razonamiento y respuesta a instrucciones, al ser la version instruction-tuned de Gemma 3 4B.
- Generacion de codigo y resolucion de problemas matematicos basicos (el ejemplo de la model card es una multiplicacion).
- Soporte de conversaciones multiturno mediante `apply_chat_template`.
- Capacidades multilingues heredadas del modelo base (idiomas concretos no documentados en esta ficha).
- No incluye vision: el codificador de vision y el proyector multimodal han sido eliminados.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de solo texto: el modelo puede gestionar dialogos multiturno usando la plantilla de chat y los tokens de parada originales, sin cargar el codificador de vision, lo que reduce el consumo de memoria en despliegues donde la imagen no aporta valor.
- Generacion de codigo en herramientas de desarrollo: al ser un modelo instruction-tuned de 4B, encaja en asistentes de autocompletado y explicacion de codigo dentro de IDE o scripts, con la ventaja de un repositorio de 7,8 GB facil de distribuir.
- Procesamiento por lotes de texto en servidores modestos: su tamano permite ejecutar inferencia en una sola GPU de gama media o incluso en CPU con cuantizacion, adecuado para clasificacion, resumen y reescritura de documentos.
- Educacion y tutoria automatizada: respuestas a preguntas de matematicas y explicaciones paso a paso, como el ejemplo de multiplicacion incluido en la model card.
- Generacion de contenido y redaccion asistida: borradores, parafrasis y respuestas a partir de instrucciones en lenguaje natural, integrable via `transformers` en pipelines existentes.
- Base para ajuste fino posterior: al ser un checkpoint limpio de solo texto con pesos verificados, sirve como punto de partida para fine-tuning con LoRA o QLoRA en tareas especificas sin arrastrar los parametros de vision.
- Prototipado e investigacion: permite comparar el comportamiento del decodificador de texto de Gemma 3 4B IT de forma aislada, sin la complejidad del pipeline multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es la comprobacion de equivalencia funcional con el modelo original (mismos token IDs, logits y continuaciones greedy en dos conversaciones de prueba).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 7,8 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para contexto moderado.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia comoda en BF16.
- GPU de consumo: cabe en tarjetas de 12-16 GB con cuantizacion (por ejemplo, 8 bits o 4 bits), aunque el repositorio no incluye pesos cuantizados y habria que generarlos.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"`; tambien es compatible con text-generation-inference segun los tags del repositorio. Para llama.cpp u Ollama seria necesario convertir los pesos a GGUF, conversion no incluida en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pittawat/gemma-3-4b-it-text | 3.880.263.168 | no disponible | Gemma Terms of Use | Hugging Face, safetensors |
| google/gemma-3-4b-it | no disponible en esta ficha | no disponible | Gemma Terms of Use | Hugging Face, multimodal |
| Modelos de ~4B de otras familias (p. ej. Llama 3.2 3B, Qwen 2.5 3B) | 3.000-4.000 millones | variable | licencias propias | Hugging Face |

La comparativa directa con alternativas de la misma categoria no puede completarse con datos verificados en la informacion proporcionada; los datos de rendimiento de los modelos comparables no se incluyen aqui.

## Limitaciones y advertencias

- Es un derivado estructural, no un modelo nuevo: hereda todos los sesgos y limitaciones del Gemma 3 4B IT original, incluidos los de su entrenamiento multimodal.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sin vision: cualquier tarea que requiera imagenes no es posible con este checkpoint.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento en castellano antes de usarlo en produccion.
- La licencia Gemma Terms of Use impone restricciones de uso (seccion 3.2) y una politica de uso prohibido; el uso comercial esta permitido bajo esas condiciones, pero requiere revision legal.
- El modelo fue creado en diciembre de 2026 segun los metadatos del repositorio; verificar la vigencia de la version de Transformers empleada en la validacion (5.16.1) frente a la instalada.
- No se incluyen pesos cuantizados ni archivos GGUF; el despliegue en CPU o GPUs pequenas requiere conversion adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pittawat/gemma-3-4b-it-text
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-3-4b-it
- Checkpoint fuente en la revision exportada: https://huggingface.co/google/gemma-3-4b-it/tree/093f9f388b31de276ce2de164bdc2081324b9767
- Licencia (LICENSE.md en el repo): https://huggingface.co/pittawat/gemma-3-4b-it-text/blob/main/LICENSE.md
- Politica de uso (USE_POLICY.md en el repo): https://huggingface.co/pittawat/gemma-3-4b-it-text/blob/main/USE_POLICY.md
- Aviso de modificacion (Notice en el repo): https://huggingface.co/pittawat/gemma-3-4b-it-text/blob/main/Notice
