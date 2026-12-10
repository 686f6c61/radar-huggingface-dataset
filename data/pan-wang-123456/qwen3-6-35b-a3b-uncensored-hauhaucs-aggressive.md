# Pan-Wang-123456/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive

## Resumen

Este repositorio es un espejo de servicio (mirror) del modelo Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, publicado originalmente por el usuario HauhauCS en Hugging Face. El autor de este repositorio, Pan-Wang-123456, lo replica unicamente como copia de seguridad ante una eventual retirada o cambio de licencia del repositorio original. No se trata de un modelo entrenado por el autor del espejo, sino de una redistribucion de pesos ya existentes en formato GGUF.

El modelo parte de una base Qwen3.6 de 35B de parametros totales con arquitectura de mezcla de expertos (MoE), de la que se activan aproximadamente 3B de parametros por token (de ahi el sufijo A3B). Sobre esa base se ha aplicado un proceso de "uncensoring" (eliminacion o relajacion de los filtros de rechazo) y un ajuste de estilo agresivo, segun indica el nombre. El repositorio incluye unicamente una cuantizacion Q4_K_M y el proyector multimodal en f16, lo que sugiere capacidades de vision.

La relevancia de este repositorio es limitada y practica: ofrece una copia descargable y estable de un modelo que, por su naturaleza "uncensored", puede ser retirado de la plataforma original. No aporta innovacion tecnica propia ni documentacion adicional sobre el entrenamiento o los datos utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura Qwen3.6 |
| Parametros totales | 34.660.610.688 (34,66 mil millones) |
| Parametros activos | aproximadamente 3 mil millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) y proyector multimodal f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M) y mmproj f16 |
| Tamano del repositorio | 22,1 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer con mezcla de expertos (MoE), heredada de la familia Qwen3.6. Con 34,66 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, el modelo sigue el patron de eficiencia computacional tipico de los MoE: alto numero de parametros almacenados pero bajo coste de inferencia por token. El repositorio incluye un archivo `mmproj` en f16, lo que indica que el modelo conserva la torre de vision del modelo base y puede procesar imagenes ademas de texto.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. El proceso de "uncensoring" y el ajuste de estilo agresivo no estan documentados tecnicamente en la model card: no se especifica que metodo se uso (fine-tuning supervisado, ablacion de direcciones de rechazo, DPO con datos especificos, etc.). Tampoco se detalla la innovacion tecnica del modelo base Qwen3.6, ya que este repositorio es solo un espejo.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Procesamiento de imagenes: la presencia del archivo `mmproj` f16 indica soporte multimodal (vision-lenguaje).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.6 (no verificado en esta copia).
- Comportamiento "uncensored": se espera una menor tasa de rechazos ante peticiones que el modelo base rechazaria, aunque no hay documentacion que lo cuantifique.
- Estilo de respuesta "agresivo", segun el nombre del modelo; no se especifica en que consiste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Idiomas: no disponible.

## Casos de uso

- Despliegue local en equipos con GPU de consumo: la cuantizacion Q4_K_M de 21,17 GB permite ejecutar el modelo en GPUs con 24 GB de VRAM (por ejemplo, RTX 4090) usando llama.cpp u Ollama, con offloading parcial si es necesario.
- Investigacion sobre alineacion y censura: el modelo permite estudiar como varia el comportamiento de rechazo respecto al Qwen3.6 original, comparando respuestas ante el mismo conjunto de prompts.
- Generacion de texto creativo sin restricciones tematicas: util para escritura de ficcion o guiones donde los filtros del modelo base resultan limitativos, siempre que el uso cumpla la legalidad vigente.
- Prototipado de asistentes conversacionales multimodales: el proyector `mmproj` permite procesar imagenes junto con texto en entornos de prueba con llama.cpp.
- Evaluacion comparativa de cuantizaciones: al ser una copia Q4_K_M, sirve para medir la perdida de calidad frente a pesos completos del modelo original.
- Archivo y continuidad: como espejo de respaldo, garantiza la disponibilidad del modelo si el repositorio original desaparece, util para proyectos que dependen de una version concreta (commit `f12a584`).
- Analisis de robustez y seguridad: permite auditar como responde un modelo sin filtros ante prompts adversarios, en el contexto de pruebas de red teaming controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21,2 GB para los pesos Q4_K_M, mas 0,9 GB del proyector multimodal f16, mas el espacio para el contexto KV cache (variable segun longitud de contexto).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para carga completa en Q4_K_M; A100 40/80 GB o H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: si, en GPUs de 24 GB de VRAM con la cuantizacion Q4_K_M, aunque el margen es ajustado y el contexto disponible sera limitado. En GPUs de 16 GB requerira offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con aproximadamente 3B parametros activos, el throughput por token deberia ser superior al de un modelo denso de 35B, pero no hay mediciones publicadas en esta informacion.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive (este) | 34,66B | ~3B | no disponible | Apache 2.0 | GGUF Q4_K_M |
| Qwen3.6-35B-A3B (base original) | 34,66B | ~3B | no disponible | no disponible | no disponible |
| Modelos densos de ~30-35B (familia Qwen/Llama) | ~30-35B | densos | variable | variable | safetensors, GGUF |

La comparacion con el modelo base original es la mas directa: comparten arquitectura y parametros, y la diferencia principal es el proceso de uncensoring y el ajuste de estilo, no documentados. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la eliminacion de filtros de rechazo aumenta el riesgo de generar contenido danino, ilegal o inseguro. No se recomienda su uso en produccion orientada al publico general sin capas de moderacion externas.
- Riesgo de alucinacion: no cuantificado, pero inherente a los modelos de lenguaje; el ajuste agresivo podria aumentar la confianza en respuestas incorrectas.
- Sin documentacion de entrenamiento: no se conocen los datos, el metodo de uncensoring ni las evaluaciones de calidad, lo que impide garantizar el comportamiento.
- Idiomas soportados no declarados: no hay garantia de calidad multilingue fuera de los idiomas del modelo base.
- Longitud de contexto no disponible: limita la planificacion de casos de uso con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor del espejo no es el titular original de los derechos; la responsabilidad legal del uso recae en el usuario.
- Repositorio espejo sin mantenimiento declarado: no hay garantia de actualizaciones, correcciones de errores ni soporte.
- Solo se ofrece una cuantizacion (Q4_K_M): no hay pesos completos ni otras precisiones en este repositorio.
- El nombre incluye "HauhauCS" y "Aggressive", terminos no estandarizados que no permiten inferir caracteristicas tecnicas verificables.

## Enlaces

- Repositorio espejo: https://huggingface.co/Pan-Wang-123456/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Repositorio original: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Commit de origen: `f12a584fecbeb5f20001130d8ecd66c9327ae685`
