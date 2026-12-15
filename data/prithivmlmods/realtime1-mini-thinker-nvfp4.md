# prithivMLmods/realtime1-mini-thinker-NVFP4

## Resumen

realtime1-mini-thinker-NVFP4 es la version cuantizada a 4 bits NVFP4 de fishaudio/realtime1-mini-thinker, un modelo de razonamiento de entrada de audio y salida de texto con arquitectura Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos por token. Es el nucleo de inteligencia del agente de voz full-duplex Realtime1-Mini de Fish Audio, y combina un backbone hibrido Qwen3.5-35B-A3B con un codificador de audio en streaming causal de 32 capas.

La cuantizacion NVFP4 (formato de punto flotante de 4 bits de NVIDIA para arquitecturas Blackwell) reduce el peso del checkpoint a unos 25,5 GB en 15 shards de safetensors, manteniendo en BF16 el codificador de audio, los embeddings, la cabeza LM, las capas de atencion lineal, las puertas del router MoE, las normas y la cabeza MTP. El modelo esta pensado para inferencia local en GPU Blackwell (RTX Pro 6000, B200, B300) y para despliegue mediante llama.cpp con GGUF NVFP4 o mediante el runtime SGLang-Omni.

Su relevancia actual radica en que demuestra que un modelo de voz conversacional full-duplex con razonamiento y ventana de contexto de 262.144 tokens puede ejecutarse en hardware local de gama alta mediante cuantizacion FP4 nativa, sin depender de APIs en la nube. La distribucion se realiza bajo la Fish Audio Community License 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (Qwen3.5-35B-A3B): 40 capas, 30 de atencion lineal Gated DeltaNet y 10 de atencion completa con compuerta; 256 expertos enrutados top-8 mas 1 experto compartido; cabeza MTP de 1 capa; codificador de audio causal en streaming de 32 capas |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, compressed-tensors, group size 16, layout NVFP4A16); cuantizacion data-free weight-only |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Fish Audio Community License 1.1 |
| Formato de pesos | Safetensors (15 shards, ~25,5 GB); GGUF NVFP4 disponible en repo separado |

## Arquitectura y entrenamiento

El backbone es un transformer hibrido con 40 capas que intercalan 30 capas de atencion lineal Gated DeltaNet con 10 capas de atencion completa con compuerta. La capa MoE contiene 256 expertos enrutados con seleccion top-8 mas un experto compartido, lo que permite 35B parametros totales con solo 3B activos por token. Se anade una cabeza de Multi-Token Prediction (MTP) de 1 capa que habilita decodificacion especulativa y sirve como draft model. El codificador de audio es causal, de 32 capas, y procesa audio en streaming para habilitar conversacion full-duplex.

La cuantizacion de esta release es NVFP4A16 en formato compressed-tensors con group size 16: 160 lineales densas y 30.720 matrices de expertos se almacenan en 4 bits (30.880 claves `weight_packed`), mientras que 1.763 tensores se copian sin cambios. Los expertos enrutados se dejan sin fusionar en pesos por experto. El codificador de audio, embeddings, LM head, capas de atencion lineal, puertas del router, normas y cabeza MTP permanecen en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto con razonamiento (modo "think", etiquetas think) a partir de entrada de audio o texto.
- Transcripcion de audio (speech-in, text-out) con codificador de audio en streaming.
- Razonamiento sobre audio (audio-reasoning) y comprension multimodal audio-texto.
- Conversacion full-duplex para agentes de voz en tiempo real.
- Decodificacion especulativa mediante Multi-Token Prediction y uso como draft model.
- Enrutamiento de expertos MoE con seleccion top-8.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con text-generation-inference y endpoints.
- No se especifica soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Agentes de voz en tiempo real: el modelo actua como nucleo de un agente conversacional full-duplex, procesando audio en streaming gracias al codificador causal de 32 capas y respondiendo en texto con baja latencia.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener el historial completo de una sesion larga sin truncar.
- Transcripcion y analisis de reuniones: convierte audio en texto y razona sobre el contenido, extrayendo resumenes y acciones gracias a sus capacidades de audio-reasoning.
- Despliegue local en estaciones de trabajo: la cuantizacion NVFP4 permite ejecutar el modelo en GPU Blackwell (RTX Pro 6000, B200, B300) sin depender de servicios en la nube.
- Asistentes de voz para aplicaciones en chino e ingles: el soporte bilingue en y zh cubre escenarios de atencion en ambos idiomas.
- Investigacion en decodificacion especulativa: la cabeza MTP de 1 capa permite experimentar con draft models y aceleracion de inferencia en pipelines de generacion.
- Generacion de subtitulos y descripcion de audio en tiempo real: combinando transcripcion y razonamiento sobre el contenido auditivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 25,5 GB de pesos en NVFP4, mas overhead de activaciones y KV cache; se recomienda al menos 32 GB de VRAM para contexto moderado.
- GPU recomendadas: NVIDIA Blackwell, explicitamente RTX Pro 6000, B200 y B300 (sm120, gb202); el formato NVFP4 requiere hardware Blackwell para aceleracion nativa.
- Cabe en GPU consumer: no se confirma compatibilidad con RTX 4090 u otras GPU no Blackwell; el formato NVFP4 esta orientado a arquitecturas Blackwell.
- Opciones de despliegue: llama.cpp con GGUF NVFP4 (llama-cli), SGLang-Omni, text-generation-inference; requiere el runtime personalizado `fish_omni` (`FishOmniModel`) en lugar de `transformers.AutoModel`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| realtime1-mini-thinker-NVFP4 | 35B totales / 3B activos | 262.144 tokens | Fish Audio Community License 1.1 | Hugging Face (safetensors + GGUF NVFP4) |
| fishaudio/realtime1-mini-thinker (base) | 35B totales / 3B activos | 262.144 tokens | Fish Audio Community License 1.1 | Hugging Face |
| Alternativas de audio-LLM comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no se documenta evaluacion especifica.
- Limitaciones de contexto o idioma: solo ingles y chino; no se declara soporte de otros idiomas.
- Restricciones de licencia: Fish Audio Community License 1.1; es necesario revisar los terminos para uso comercial antes de desplegar en produccion.
- Requiere runtime personalizado `fish_omni` (`FishOmniModel`) o SGLang-Omni; no funciona con `transformers.AutoModel` estandar.
- La cuantizacion NVFP4 esta orientada a hardware Blackwell; en GPU no Blackwell puede no haber aceleracion nativa o no ser compatible.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se documenta soporte de tool calling ni function calling.
- El checkpoint tiene 0 descargas y 1 like en el momento de la consulta; es una release reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/realtime1-mini-thinker-NVFP4
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- GGUF NVFP4: https://huggingface.co/prithivMLmods/realtime1-mini-thinker-GGUF
- Licencia: https://huggingface.co/fishaudio/realtime1-mini-thinker/blob/main/LICENSE
- Chat template: https://huggingface.co/prithivMLmods/realtime1-mini-thinker-NVFP4/blob/main/chat_template.jinja
- Configuracion: https://huggingface.co/prithivMLmods/realtime1-mini-thinker-NVFP4/blob/main/config.json
