# Xylolabs/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4

## Resumen

Kanana 2 30B-A3B Instruct 2601 Uncensored NVFP4 es una cuantizacion en NVFP4 de 8 bits del modelo coreano kakaocorp/kanana-2-30b-a3b-instruct-2601, publicada por Xylolabs. El modelo base es un transformer con arquitectura Mixture of Experts (MoE), identificada internamente como deepseek_v3, con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La variante de Xylolabs aplica una intervencion de tipo "abliterated" para eliminar los mecanismos de rechazo del modelo original, orientandola a generacion de texto sin restricciones de contenido.

El modelo esta pensado para generacion de texto y conversacion en coreano e ingles, y su relevancia radica en que combina un MoE de gran tamano con una cuantizacion NVFP4 que reduce el espacio de pesos a 20,5 GB en el repositorio, lo que permite desplegarlo en GPUs de gama alta para consumidores o en una unica GPU de datacenter. Al derivar de un modelo con arquitectura deepseek_v3, hereda las capacidades conversacionales y de razonamiento del original, aunque con las salvedades propias de una version sin filtros y cuantizada.

La ficha se limita a los datos disponibles en la informacion proporcionada; los detalles de entrenamiento, benchmarks y rendimiento que no constan se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia deepseek_v3) |
| Parametros totales | 30B (segun el identificador del modelo; recuento de parametros sin verificar) |
| Parametros activos | ~3B (segun el identificador A3B; sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (8 bits, compressed-tensors) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | kanana-license-agreement (licencia "other") |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de kakaocorp/kanana-2-30b-a3b-instruct-2601, que emplea una arquitectura MoE de tipo deepseek_v3 con 30B de parametros totales y aproximadamente 3B activos por token, lo que le permite obtener calidad de un modelo de mayor tamano con un coste de inferencia mas cercano al de un 3B denso. El modelo base fue entrenado por Kakao Corp. para tareas de generacion de texto y conversacion, con soporte para coreano e ingles.

La version publicada por Xylolabs aplica una tecnica de "abliteration" para suprimir las respuestas de rechazo del modelo instruct original, y despues cuantiza los pesos a NVFP4 (formato de punto flotante de 4 bits de NVIDIA con bloque de escalado, usado bajo la libreria compressed-tensors). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni sobre innovaciones tecnicas adicionales del modelo base o de la cuantizacion mas alla de lo indicado en las etiquetas del repositorio.

## Capacidades

- Generacion de texto en coreano e ingles.
- Conversacion multi-turno (pipeline text-generation, tarea conversational).
- Instrucciones y respuestas a prompts del usuario (version instruct heredada del modelo base).
- Razonamiento general y respuesta a preguntas, segun la herencia del modelo instruct original.
- Capacidad de "abliteration": el modelo no aplica las restricciones de rechazo del original, respondiendo a peticiones que el modelo base declinaria.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio o modo thinking.

## Casos de uso

- Generacion de contenido creativo sin filtros editoriales: el modelo puede producir narrativa, guiones y texto largo en coreano e ingles sin los rechazos del modelo instruct original, lo que resulta util en investigacion sobre comportamiento de modelos sin alineacion.
- Investigacion en seguridad de IA y red-teaming: permite evaluar como un modelo de 30B MoE se comporta cuando se le eliminan los mecanismos de rechazo, como referencia para estudios de jailbreaks y abliteration.
- Asistentes conversacionales en coreano: al heredar del modelo instruct de Kakao, mantiene la calidad de conversacion en coreano del base, util para prototipos de atencion al cliente en ese idioma (con las advertencias legales de la licencia).
- Experimentacion con cuantizacion NVFP4: sirve como caso de estudio para medir la degradacion de calidad y el ahorro de VRAM de NVFP4 frente al modelo base en BF16.
- Generacion de texto para pipelines de datos sinteticos: con 30B totales y 3B activos, ofrece un coste por token bajo en GPUs que soporten NVFP4, adecuado para generar datasets en coreano a escala.
- Despliegue en una sola GPU con vLLM o SGLang: el repositorio ocupa 20,5 GB, lo que permite servicio de inferencia local en GPUs de datacenter o de gama alta para consumidores con soporte de NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso del repositorio: 20,5 GB en NVFP4, por lo que la inferencia requiere al menos ~21 GB de VRAM solo para pesos, mas memoria para KV cache y overhead.
- GPU recomendadas: NVIDIA H100, B200 o cualquier GPU con soporte nativo de NVFP4 (Blackwell); en GPUs Ampere/Ada la ejecucion de NVFP4 puede requerir fallback o no estar soportada por el kernel de compressed-tensors.
- Cabe en GPU de consumidor de gama alta (RTX 5090 con 32 GB) si el backend soporta NVFP4; en RTX 4090 (24 GB) puede quedar muy justo y es probable que no quepa con contexto largo.
- Opciones de despliegue: vLLM y SGLang (con soporte compressed-tensors/NVFP4), TensorRT-LLM. No se indica soporte de llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4 | 30B totales / ~3B activos | No disponible | kanana-license-agreement | Gated en Hugging Face |
| kakaocorp/kanana-2-30b-a3b-instruct-2601 | 30B totales / ~3B activos | No disponible | kanana-license-agreement | Modelo base en Hugging Face |
| Modelos MoE coreanos comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento para comparar con alternativas en la misma categoria.

## Limitaciones y advertencias

- El modelo ha sido "abliterated": elimina los rechazos de seguridad del original, por lo que puede generar contenido danino, ilegal o no apropiado; no debe desplegarse en productos orientados al publico sin filtros adicionales.
- La cuantizacion NVFP4 puede degradar la calidad respecto al modelo base en BF16; no hay datos publicados de esa degradacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de benchmarks publicados.
- Solo soporta coreano e ingles; no hay evidencia de cobertura de otros idiomas.
- La licencia kanana-license-agreement impone condiciones de uso que deben revisarse antes de cualquier uso comercial; el acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.
- Al derivar de un modelo con arquitectura deepseek_v3, la carga en backends que no soporten las capas de compressed-tensors/NVFP4 puede fallar.
- No se dispone de informacion sobre longitud de contexto maxima, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- Repositorio con 455 descargas y 0 likes en la fecha de consulta: comunidad muy reducida, sin validacion externa de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-30b-a3b-instruct-2601-Uncensored-NVFP4
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-30b-a3b-instruct-2601
- Libreria de cuantizacion: https://github.com/neuralmagic/compressed-tensors (libreria compressed-tensors, no consta enlace directo en la informacion proporcionada)
