# OmniDimen/OmniDimen-e-GGUF

## Resumen

OmniDimen-e es un modelo de lenguaje de gran tamano desarrollado por OmniDimen, obtenido mediante ajuste fino (fine-tuning) del modelo Qwen/Qwen3.8-27B. Esta especializado en reconocimiento de emociones y generacion de texto emocionalmente consciente, lo que lo diferencia de los modelos de proposito general. Con aproximadamente 26.900 millones de parametros, se distribuye tanto en pesos completos (safetensors) como en formato GGUF cuantizado para inferencia eficiente.

El modelo hereda las capacidades multimodales de su base, incluyendo entrada de imagen a traves de un proyector de vision (mmproj) incluido en el repositorio GGUF. Soporta una longitud de contexto por defecto de 262.144 tokens, extensible hasta 1.000.000 mediante escalado RoPE con YaRN. Esta orientado a tareas conversacionales y de generacion de texto, con soporte para modo de razonamiento (thinking), tool calling y decodificacion especulativa multi-token (MTP).

Su relevancia actual radica en la combinacion de un contexto muy largo, capacidades multimodales y una especializacion en el dominio emocional, todo bajo licencia MIT, lo que facilita su adopcion tanto en investigacion como en productos comerciales. La disponibilidad de cuantizaciones GGUF (F16, Q8_0, Q6_K, Q4_K_M) permite desplegarlo en un rango amplio de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), multimodal con proyector de vision |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens por defecto; extensible a 1.000.000 con RoPE scaling (YaRN) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q4_K_M (GGUF); safetensors en precision completa |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (F16 en 2 partes, Q8_0, Q6_K, Q4_K_M) y safetensors |

## Arquitectura y entrenamiento

OmniDimen-e es un ajuste fino de Qwen/Qwen3.8-27B, por lo que conserva la arquitectura transformer de su modelo base, con aproximadamente 26,9 mil millones de parametros. El modelo incorpora un proyector de vision (mmproj-F16.gguf, ~0,86 GB) que habilita la entrada de imagenes, lo que lo convierte en un modelo multimodal. No se especifica en la informacion disponible si emplea una arquitectura MoE ni el detalle de sus componentes internos.

En cuanto al entrenamiento, la model card indica que se trata de un fine-tuning especializado en reconocimiento de emociones y generacion de texto emocionalmente consciente, pero no se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo base Qwen3.8 aporta capacidades de razonamiento extendido y soporte para decodificacion especulativa multi-token (MTP), segun se refleja en los comandos de despliegue recomendados (por ejemplo, `--speculative-algo NEXTN` en SGLang o `qwen3_next_mtp` en vLLM).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 262K tokens por defecto).
- Reconocimiento de emociones y generacion de texto emocionalmente consciente (especializacion principal).
- Razonamiento con modo thinking (parser de razonamiento `qwen3`).
- Entrada multimodal de imagenes mediante el proyector de vision incluido.
- Soporte de tool calling / function calling (parser `qwen3_coder`).
- Decodificacion especulativa multi-token (MTP) para acelerar la inferencia.
- Capacidades multilingues limitadas a chino e ingles.
- Compatible con endpoints OpenAI (`endpoints_compatible`).

## Casos de uso

- Analisis de sentimiento y emociones en conversaciones: el modelo puede clasificar y describir el estado emocional en dialogos multi-turno, aprovechando su especializacion y su ventana de contexto de 262K tokens para procesar hilos conversacionales extensos.
- Atencion al cliente empatica: permite gestionar interacciones con matiz emocional, adaptando el tono de las respuestas y manteniendo coherencia en conversaciones largas gracias al contexto extendido.
- Moderacion de comunidades y foros: puede detectar tono emocional negativo, conflicto o frustracion en hilos largos, facilitando la priorizacion de intervenciones.
- Generacion de contenido narrativo con carga emocional: util para guiones, ficcion o copywriting donde el tono afectivo es relevante.
- Asistentes con vision: al aceptar imagenes mediante el proyector de vision, puede describir el contenido emocional de una imagen o combinar contexto visual y textual.
- Investigacion en psicologia computacional: sirve como base para experimentos de reconocimiento emocional y generacion afectiva, con licencia MIT que facilita su uso academico y comercial.
- Integracion en pipelines con tool calling: puede invocarse como agente que consulta APIs externas (por ejemplo, sistemas de ticketing) manteniendo el contexto emocional de la conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15,4 GB con Q4_K_M; ~20,6 GB con Q6_K; ~26,6 GB con Q8_0; ~50 GB (dos partes) con F16. A esto hay que sumar el proyector de vision (~0,86 GB) si se usa entrada de imagen y la memoria para la cache KV, que crece con el contexto.
- GPU recomendadas: para F16 se recomienda A100 80 GB o H100; para Q8_0/Q6_K, GPU de 24-32 GB como RTX 4090 o A6000; para Q4_K_M puede caber en GPU consumer de 16-24 GB (RTX 4080/4090) segun el contexto.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_M y Q6_K en tarjetas de 16-24 GB, reduciendo la ventana de contexto si aparece OOM.
- Opciones de despliegue: SGLang, vLLM (recomendados para produccion y alto throughput), LM Studio, Ollama y PocketPal para GGUF; KTransformers tambien mencionado por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor recomienda mantener al menos 128K tokens de contexto para preservar las capacidades de razonamiento, lo que incrementa el consumo de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OmniDimen-e | ~26,9 mil millones | 262.144 (hasta 1.000.000 con YaRN) | MIT | GGUF y safetensors en Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27 mil millones | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Alternativas especializadas en emociones | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos especializados en emociones en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido incorrecto o inventado, especialmente en tareas de reconocimiento emocional subjetivo.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de Qwen3.8 puede heredar sesgos de su dataset de entrenamiento; no hay evaluacion publicada.
- Contexto: aunque soporta hasta 1M tokens con YaRN, el autor advierte que reducir por debajo de 128K puede degradar el razonamiento; contextos muy largos elevan el consumo de VRAM.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8 si se redistribuye.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que dificulta la evaluacion en produccion.
- Fecha de creacion del repositorio (2026-12-02) y bajo numero de descargas (199) y likes (2): ecosistema y validacion comunitaria limitados.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OmniDimen/OmniDimen-e-GGUF
- Pesos safetensors: https://huggingface.co/OmniDimen/OmniDimen-e
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- PocketPal: https://github.com/a-ghorbani/pocketpal-ai
- SGLang: https://github.com/sgl-project/sglang
- Documentacion SGLang: https://docs.sglang.ai/get_started/install.html
- vLLM: https://github.com/vllm-project/vllm
- Documentacion vLLM: https://docs.vllm.ai/en/stable/
