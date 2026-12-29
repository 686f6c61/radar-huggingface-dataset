# one-chimera-project/Qwen3.8-27B-Stage-4-v2

## Resumen

Qwen3.8-27B-Stage-4-v2 es un ajuste fino (SFT) del modelo base unsloth/Qwen3.8-27B, publicado por el autor one-chimera-project en Hugging Face. Se trata de la cuarta etapa de una cadena de ajustes («Stage-4»), lo que sugiere un proceso iterativo de especializacion sobre el modelo base. El entrenamiento se realizo con TRL 1.20.0 en hardware H200 mediante Hugging Face Jobs, con el framework Transformers 5.27.1 y PyTorch 2.11.0.

El repositorio ocupa 1,0 GB y se distribuye en formato safetensors para la libreria transformers. No se ha publicado informacion sobre el dataset de entrenamiento, la licencia, los idiomas soportados ni resultados de benchmarks. La model card incluye unicamente el procedimiento minimo de entrenamiento y un ejemplo de uso con `pipeline`.

Su relevancia actual es limitada: se publica el mismo dia de la consulta (29 de diciembre de 2026) con 0 descargas y 0 likes, y carece de documentacion sobre el ajuste. Resulta util como referencia de un experimento reproducible con TRL y Hugging Face Jobs, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de unsloth/Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 27B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card contiene el campo «licence: license», sin concretar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base unsloth/Qwen3.8-27B, de 27B de parametros segun la nomenclatura. No se publican detalles sobre numero de capas, dimensiones, atencion, ventana de contexto ni si emplea mecanismos como attention lineal o decodificacion especulativa. Tampoco se indica si el base es MoE.

El ajuste se realizo mediante SFT (supervised fine-tuning) con TRL 1.20.0 sobre hardware H200 en Hugging Face Jobs. Las versiones del entorno son Transformers 5.27.1, PyTorch 2.11.0+cu128, Datasets 5.2.0 y Tokenizers 0.23.3. No se especifica el dataset, el numero de tokens, la composicion de datos, ni si hubo etapas previas de RLHF o DPO. El nombre «Stage-4-v2» indica que existe una cadena de ajustes previos, pero no se documenta que etapas la componen ni que cambia respecto a versiones anteriores.

## Capacidades

- Generacion de texto autoregresiva mediante `pipeline` de transformers.
- Conversacion de un turno en el ejemplo de la model card (mensaje de rol `user`).
- Capacidad de razonamiento, codigo, matematicas o vision: no documentada.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Capacidades de audio: no documentadas.

## Casos de uso

- Experimentacion reproducible con TRL: el modelo sirve como ejemplo de ajuste SFT sobre un base de 27B ejecutado con Hugging Face Jobs en H200, util para replicar pipelines de entrenamiento.
- Evaluacion comparativa de checkpoints: al ser una cuarta etapa sobre el mismo base, permite comparar el impacto de sucesivos ajustes SFT frente a unsloth/Qwen3.8-27B.
- Generacion de texto conversacional simple: el ejemplo de la model card muestra un caso de pregunta-respuesta de un turno, adecuado para pruebas de integracion con `transformers.pipeline`.
- Prototipado de asistentes de un solo turno: para demos internas donde no se requiera tool calling ni contexto largo, siempre que se valide la calidad del ajuste.
- Base para nuevos ajustes: el checkpoint puede emplearse como punto de partida en cadenas SFT posteriores si la licencia del base lo permite (no confirmado).
- Pruebas de cuantizacion y despliegue: permite validar pipelines de cuantizacion sobre safetensors de 27B en infraestructura de inferencia propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de 27B en bf16 se requiere aproximadamente 54 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion int8 rondaria 27 GB y en int4 unos 14 GB (estimaciones genericas, no verificadas para este checkpoint).
- GPU recomendadas: no disponibles. El entrenamiento se realizo en H200, pero no se documentan requisitos de inferencia.
- GPU de consumo: un 27B en bf16 no cabe en RTX 4090 (24 GB); con cuantizacion int4 podria caber en 24 GB, aunque este repo no publica pesos cuantizados.
- Opciones de despliegue: transformers (documentado en la model card). vLLM, llama.cpp, Ollama o TGI: no documentados para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Stage-4-v2 | 27B (segun nombre) | no disponible | no disponible | no disponible | safetensors en HF |
| unsloth/Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | safetensors en HF |
| Alternativas de 27B de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del base en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia sin concretar: la model card contiene «licence: license» sin texto de licencia, por lo que no se puede confirmar el uso comercial.
- Sin documentacion del dataset de entrenamiento: no se puede evaluar sesgos, contaminacion de benchmarks ni calidad del ajuste.
- Riesgo de alucinacion: al ser un SFT de un modelo base sin datos de evaluacion, no hay garantias de fidelidad factual.
- Estado de publicacion: 0 descargas y 0 likes el mismo dia de su creacion; es un checkpoint reciente y sin validacion de la comunidad.
- Idiomas y contexto no documentados: no se puede asumir soporte multilingue ni ventana larga.
- Ciclo de entrenamiento sin cerrar: el sufijo «Stage-4-v2» sugiere experimentos en curso; la version puede cambiar o desaparecer.
- Compatibilidad: requiere versiones recientes de Transformers (5.27.1) y PyTorch (2.11.0), lo que puede limitar el despliegue en entornos con versiones antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/one-chimera-project/Qwen3.8-27B-Stage-4-v2
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
