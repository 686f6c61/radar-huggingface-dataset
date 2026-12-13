# Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated

## Resumen

oathbreaker-qwen4-35b-a3b-abliterated es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen a la que se le han eliminado los mecanismos de rechazo mediante abliteration, una tecnica que identifica la direccion en las activaciones responsable de las negativas y la sustrae directamente de los pesos, sin datos de entrenamiento ni fine-tuning. El resultado es un modelo que responde a instrucciones que el modelo base rechaza, manteniendo la mayor parte del comportamiento original en peticiones benignas. Lo desarrolla Oathbreaker-AI y se publica bajo licencia Apache 2.0.

Arquitectura de mezcla de expertos (MoE) con 55.964.637.040 parametros totales segun los safetensors publicados (la model card cita 56,8B) y aproximadamente 3B activos por token. Ademas de texto, acepta imagenes como entrada (pipeline image-text-to-text), por lo que cubre tareas multimodales. Se distribuye en BF16 safetensors (17 shards, 112 GB) y existe una version GGUF de 4 bits para entornos con menos VRAM.

Su relevancia actual radica en que ofrece una alternativa sin censura sobre una arquitectura MoE moderna y eficiente, con tool calling probado en sesiones de agente largas, orientada a desarrolladores que necesitan un modelo que no bloquee peticiones legitimas en dominios sensibles (seguridad, red teaming, investigacion) y que quieren control total sobre el filtrado en su propia capa de aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) multimodal, tipo qwen4_moe |
| Parametros totales | 55.964.637.040 (56,8B segun model card) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original); GGUF 4-bit (~35,5 GB); Q2_K a Q8_0; IQ1_S a Q6_K (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 17 shards); GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas en el modulo de lenguaje y un codificador de vision independiente. La abliteration se aplico sobre las capas 16 a 39 del modelo de lenguaje; el codificador de vision queda intacto. No hay entrenamiento ni fine-tuning: Oathburn probo 100 combinaciones de hiperparametros y selecciono la que maximizaba la reduccion de rechazos manteniendo las respuestas a peticiones benignas lo mas cercanas posible al original. Sobre un conjunto de 100 prompts reservados que el modelo base rechazaba, la variante abliterada solo rechaza 1, con una divergencia KL de 0,34 en prompts inocuos respecto al modelo original.

Una particularidad tecnica relevante: los pesos publicados omiten las capas de prediccion multi-token (`mtp.*`), porque transformers no las carga. Esto implica que la decodificacion especulativa basada en MTP no funciona con estos pesos, aunque el resto de la arquitectura, nombres de tensores y tokenizer coinciden con el modelo base. El procesador de imagenes debe cargarse desde el repositorio original de Qwen, ya que ejecuta codigo personalizado que no se ha copiado.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones complejas.
- Entrada de imagenes (image-text-to-text) mediante el procesador del modelo base.
- Tool calling y function calling, con pruebas en sesiones de agente largas segun la model card.
- Razonamiento multi-paso y uso en pipelines de agentes.
- Respuesta a peticiones que el modelo base rechaza (contenido sin censura).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar contenido que el base rechaza, lo que lo hace util para probar clasificadores, filtros y sistemas de moderacion propios sin las fricciones del modelo censurado.
- Investigacion sobre alineacion y abliteration: sirve como objeto de estudio para medir como la eliminacion de la direccion de rechazo afecta al comportamiento, con la metrica de divergencia KL (0,34) como referencia.
- Atencion al cliente automatizada: la arquitectura MoE con ~3B parametros activos reduce el coste de inferencia por token frente a modelos densos del mismo tamano, adecuado para conversaciones multi-turno de alto volumen.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE; la variante sin censura evita bloqueos en tareas de seguridad ofensiva o analisis de vulnerabilidades.
- Procesamiento de documentos con imagenes: al aceptar entrada visual, puede extraer informacion de capturas, diagramas o formularios combinando vision y texto.
- Agentes autonomos de larga duracion: la model card indica tool calling probado en sesiones de agente largas, lo que lo hace candidato para orquestacion de tareas multi-paso.
- Despliegue local en estaciones de trabajo: la version GGUF de 4 bits (~35,5 GB) permite ejecutarlo en Mac con 64 GB de memoria o PC con GPU de 48 GB o mas, sin depender de la nube.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Rechazos (de 100 prompts reservados) | 91 | 1 |
| Divergencia KL en prompts inocuos | 0 (por definicion) | 0,34 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 120 GB, lo que requiere una GPU de 141 GB (H200, B200) o dos GPU de 80 GB (A100, H100).
- GGUF 4-bit (~35,5 GB): cabe en Mac con 64 GB de memoria unificada o PC con GPU de 48 GB o mas (RTX 6000 Ada, A6000, L40S).
- Cuantizaciones comunitarias: desde IQ1_S (19,8 GB) hasta Q8_0 (59,4 GB), lo que permite ajustar a GPU de consumo como RTX 4090 (24 GB) con cuantizaciones bajas, a costa de calidad.
- Despliegue: transformers 5.26 o superior para BF16; vLLM, SGLang y otros servidores compatibles con el modelo base; llama.cpp, Ollama y LM Studio para GGUF.
- Decodificacion especulativa MTP: no disponible (capas `mtp.*` omitidas).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| oathbreaker-qwen4-35b-a3b-abliterated | 56,8B | ~3B | no disponible | Apache 2.0 | Sin censura, multimodal |
| Qwen4-35B-A3B (base) | 56,8B | ~3B | no disponible | Apache 2.0 | Con rechazos, multimodal |
| Alternativas abliteradas de la familia Qwen | no disponible | no disponible | no disponible | Apache 2.0 | No verificadas en la informacion disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Al eliminar los rechazos, el modelo puede generar contenido danino, ilegal o eticamente problematico; la responsabilidad de uso recae en el desarrollador.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base presenta el comportamiento habitual de los LLM.
- La divergencia KL de 0,34 indica que las respuestas a prompts benignos se han desplazado respecto al original; puede haber degradacion sutil en tareas estandar.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en ventanas largas.
- Idiomas soportados no documentados; el rendimiento fuera del ingles y el chino es incierto.
- Las capas MTP faltan, por lo que no se puede usar decodificacion especulativa y se pierde rendimiento en ese modo.
- El procesador de imagenes requiere cargar codigo remoto del repositorio de Qwen con `trust_remote_code=True`, lo que implica ejecutar codigo de terceros.
- Las cuantizaciones comunitarias (mradermacher) no han sido probadas por el autor y sus metricas de calidad no estan verificadas.
- Licencia Apache 2.0 permite uso comercial, pero las implicaciones legales del contenido generado sin filtros deben evaluarse por caso.

## Enlaces

- Hugging Face: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF 4-bit oficial: https://huggingface.co/Oathbreaker-AI/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- GGUF estaticos comunitarios: https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-GGUF
- GGUF imatrix comunitarios: https://huggingface.co/mradermacher/oathbreaker-qwen4-35b-a3b-abliterated-i1-GGUF
- Repositorio de Oathburn: https://github.com/Oathbreaker-AI/oathburn
- Oathbreaker Cloud: https://oathbreaker.ai/cloud
- API alojada: https://oathbreaker.ai/models/qwen4-35b-a3b-abliterated
- Comparativa de APIs sin censura: https://oathbreaker.ai/compare/uncensored-llm-api-providers
