# perfectdev/g31-decision

## Resumen

`perfectdev/g31-decision` es un modelo de lenguaje publicado en Hugging Face por el usuario `perfectdev` bajo licencia Apache 2.0. Por los tags del repositorio, se etiqueta como perteneciente a la familia `gemma4`, lo que sugiere que deriva de la arquitectura Gemma de Google, aunque no se dispone de documentación oficial que lo confirme. El modelo cuenta con 31.273.088.876 parámetros según los pesos en formato safetensors, lo que lo sitúa en la franja de los 31 mil millones de parámetros, un tamaño intermedio-alto dentro de las familias abiertas actuales.

El repositorio tiene un tamaño de 62,6 GB, coherente con pesos en precisión de 16 bits para ese número de parámetros. El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargarlo. El número de descargas (4) y de likes (0) indica que se trata de una publicación muy reciente y con escasa tracción, creada el 29 de noviembre de 2026.

La información pública disponible es muy limitada: no se especifican idiomas, pipeline ni detalles de entrenamiento. Esta ficha se limita a los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no puede confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag `gemma4`, sin confirmacion documental) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna más allá del tag `gemma4`, que apunta a una posible base Gemma de cuarta generación. No se confirma si se trata de un transformer denso, un modelo MoE o una arquitectura híbrida. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO o técnicas de alineación, ni sobre innovaciones como decodificación especulativa o atención lineal.

El único dato técnico verificable es el recuento de parámetros (31.273.088.876) y el tamaño del repositorio (62,6 GB), compatible con pesos en bf16/fp16. Cualquier afirmación adicional sobre el proceso de entrenamiento sería especulativa y no se incluye.

## Capacidades

- Generación de texto: capacidad esperable por el tipo de modelo, aunque no documentada.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

No se ha publicado ninguna model card con detalles funcionales, por lo que no es posible confirmar capacidades concretas más allá de la inferencia de texto propia de un modelo de lenguaje de este tamaño.

## Casos de uso

Dado que no hay documentación funcional, los casos de uso son hipotéticos y deben validarse empíricamente antes de llevarlos a producción:

- Experimentación e investigación: serviría como base para evaluar el comportamiento de un modelo de 31B bajo licencia Apache 2.0 en entornos controlados, comparándolo con otras alternativas del mismo rango.
- Fine-tuning supervisado: al ser Apache 2.0 y publicarse en safetensors, puede adaptarse con SFT/LoRA a dominios concretos (legal, sanitario, atención al cliente) sin restricciones de licencia comercial.
- Generación de texto asistida en pipelines internos: integrable en flujos de resumen o redacción siempre que se valide su calidad y latencia en el hardware disponible.
- Prototipado de asistentes conversacionales: útil para construir demos multi-turno antes de decidir si se adopta un modelo con documentación más completa.
- Evaluación comparativa de checkpoints comunitarios: permite medir si un derivado etiquetado como `gemma4` mantiene el rendimiento de la familia base en tareas estándar.
- Despliegue self-hosted con requisitos de licencia permisiva: Apache 2.0 facilita su uso en productos comerciales sin las cláusulas de uso aceptable de otras licencias (sujeto a las condiciones del acceso gated).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y KV cache (estimación práctica de 70-80 GB para contexto corto).
- Cuantización a 8 bits: en torno a 32-35 GB de VRAM.
- Cuantización a 4 bits: en torno a 17-20 GB de VRAM.
- GPU recomendadas: A100 80 GB o H100 para precisión completa; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) solo viable con cuantización de 4 bits y contexto limitado.
- Cabe en GPU de consumo: sí, únicamente con cuantización agresiva (4 bits) en tarjetas de 24 GB como la RTX 4090 o la RTX 3090.
- Opciones de despliegue: vLLM y TGI para safetensors en servidor; llama.cpp/Ollama si se generan cuantizaciones GGUF (no confirmadas en el repo).
- Latencia y throughput: no disponibles; dependen del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `perfectdev/g31-decision` | 31,27 B | No disponible | Apache 2.0 | Gated en Hugging Face |
| Gemma 2 27B (Google) | 27 B | 8K | Gemma License | Abierto en HF |
| Qwen2.5 32B (Alibaba) | 32,5 B | 128K | Apache 2.0 | Abierto en HF |
| Mistral Small 24B | 24 B | 128K | Apache 2.0 | Abierto en HF |

La comparativa se basa únicamente en parámetros y licencia, ya que no hay datos de rendimiento publicados para `g31-decision`. La ventaja principal frente a Gemma 2 27B es la licencia Apache 2.0, más permisiva que la Gemma License; frente a Qwen2.5 32B y Mistral Small, la diferencia clave sería el contexto, desconocido en este caso, y la documentación, muy inferior.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre entrenamiento, datos, alineación ni evaluación, lo que impide auditar sesgos o riesgos.
- Riesgo elevado de alucinación no cuantificado: sin benchmarks ni evaluaciones publicadas no puede estimarse su fiabilidad.
- Idiomas no declarados: no se puede garantizar un rendimiento aceptable en castellano u otras lenguas.
- Contexto desconocido: limita el diseño de aplicaciones que dependan de ventanas largas.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que puede afectar a la automatización de descargas en CI/CD.
- Tracción mínima (4 descargas, 0 likes): no hay comunidad que haya validado el modelo; úsese con cautela en producción.
- Aunque la licencia es Apache 2.0, conviene verificar que el checkpoint base (posiblemente Gemma) no imponga restricciones adicionales por derivación.
- No se confirma la existencia de cuantizaciones oficiales; habría que generarlas localmente.

## Enlaces

- Hugging Face: https://huggingface.co/perfectdev/g31-decision
