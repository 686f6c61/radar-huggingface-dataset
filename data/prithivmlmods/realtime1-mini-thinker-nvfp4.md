# prithivMLmods/realtime1-mini-thinker-NVFP4

## Resumen

realtime1-mini-thinker-NVFP4 es una versión cuantizada en NVFP4 de fishaudio/realtime1-mini-thinker, un modelo de razonamiento de voz a texto (speech-in, text-out) con arquitectura Mixture-of-Experts de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por Fish Audio. El modelo actúa como el núcleo inteligente del agente de voz full-duplex Realtime1-Mini.

La cuantización NVFP4, realizada por prithivMLmods, almacena en 4 bits las proyecciones de atención, las proyecciones del experto compartido y todos los expertos enrutados (con tamaño de grupo 16, formato compressed-tensors), mientras que el codificador de audio, los embeddings, la cabeza LM, las capas de atención lineal, las compuertas del router MoE, las normas y la cabeza MTP permanecen en BF16. El checkpoint requiere el código de runtime personalizado `fish_omni` (`FishOmniModel`) o SGLang-Omni en lugar de `transformers.AutoModel` estándar.

Su relevancia radica en que permite ejecutar localmente un modelo de razonamiento de audio de 35B con ventana de contexto de 262.144 tokens en hardware Blackwell (RTX Pro 6000, B200, B300), algo inviable en BF16 para equipos de consumo. Se distribuye bajo la Fish Audio Community License 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts híbrida: backbone Qwen3.5-35B-A3B con 40 capas (30 Gated DeltaNet de atención lineal + 10 de atención completa con compuerta), 256 expertos enrutados top-8 + 1 experto compartido, cabeza MTP de 1 capa; codificador de audio causal en streaming de 32 capas |
| Parametros totales | 35B (según model card) |
| Parametros activos | 3B (según model card) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, group size 16, compressed-tensors, NVFP4A16) con capas residuales en BF16; también disponible en GGUF NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | fish-audio-community-license-1.1 (other) |
| Formato de pesos | safetensors (15 shards, ~25,5 GB en total); GGUF NVFP4 disponible en repo separado |

## Arquitectura y entrenamiento

El modelo combina un backbone híbrido Qwen3.5-35B-A3B con un codificador de audio causal de 32 capas en streaming. El backbone intercala 30 capas de atención lineal Gated DeltaNet con 10 capas de atención completa con compuerta, lo que reduce el coste computacional del contexto largo manteniendo capacidad de recuperación. El bloque MoE contiene 256 expertos enrutados con selección top-8 más un experto compartido, y una cabeza Multi-Token Prediction de una capa que habilita decodificación especulativa y predicción multi-token.

La cuantización NVFP4 es data-free y weight-only: se cuantizan 160 lineales densas y 30.720 matrices de expertos (sin expertos fusionados, cada uno con sus propios pesos), con 1.763 tensores copiados sin cambios. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Reconocimiento de voz y transcripción (speech-in, text-out) con codificador de audio en streaming.
- Razonamiento de audio en tiempo real y modo full-duplex para agentes de voz.
- Razonamiento de texto general y conversación multi-turno con contexto de 262.144 tokens.
- Decodificación especulativa y predicción multi-token (MTP) mediante cabeza dedicada y uso como draft model.
- Enrutamiento de expertos MoE con top-8 sobre 256 expertos.
- Capacidades multilingües limitadas a inglés y chino.
- Compatible con text-generation-inference y con llama.cpp (NVFP4 GGUF) mediante llama-cli.
- No se especifican capacidades de tool calling, function calling ni visión en la información disponible.

## Casos de uso

- Agentes de voz full-duplex en producción: el modelo sirve como núcleo de un asistente conversacional en tiempo real, procesando audio en streaming y generando texto con latencia reducida gracias a la cuantización NVFP4 y a la decodificación especulativa con la cabeza MTP.
- Transcripción y actas de reuniones: el codificador de audio en streaming transcribe conversaciones largas y el contexto de 262.144 tokens permite mantener el hilo de reuniones extensas sin truncar.
- Atención al cliente telefónica automatizada: gestiona diálogos multi-turno con contexto largo y respuesta en tiempo real, desplegado en GPU Blackwell para mantener el throughput necesario.
- Razonamiento sobre audio en aplicaciones de accesibilidad: convierte audio en texto razonado y estructurado para personas con discapacidad auditiva.
- Inferencia local en estaciones de trabajo Blackwell: el formato NVFP4 permite ejecutar un modelo de 35B en una RTX Pro 6000 o B200 sin salir a la nube, útil para entornos con requisitos de privacidad.
- Generación de borradores con decodificación especulativa: la cabeza MTP permite usarlo como draft model en pipelines de speculative decoding para acelerar modelos mayores.
- Investigación en modelos MoE cuantizados: sirve como referencia para estudiar el impacto de NVFP4 en calidad de inferencia sobre expertos enrutados y atención lineal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 25,5 GB en safetensors NVFP4; la inferencia completa requiere aproximadamente 26-28 GB de VRAM considerando pesos y overhead de contexto y activaciones.
- GPU recomendadas: NVIDIA Blackwell con soporte NVFP4, en concreto RTX Pro 6000, B200, B300 y GB202 (sm120).
- Cabe en GPU de consumo: no en RTX 4090 ni GPUs Ampere/Ada, que carecen de soporte nativo NVFP4; se requiere hardware Blackwell.
- Opciones de despliegue: runtime `fish_omni` (`FishOmniModel`), SGLang-Omni, text-generation-inference y llama.cpp con el GGUF NVFP4 (llama-cli).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| realtime1-mini-thinker-NVFP4 | 35B (3B activos) | 262.144 | Fish Audio Community License 1.1 | Hugging Face, safetensors y GGUF |
| fishaudio/realtime1-mini-thinker (base) | 35B (3B activos) | 262.144 | Fish Audio Community License 1.1 | Hugging Face, BF16 |
| Alternativas de audio-LLM open source | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de audio-LLM en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay soporte declarado para castellano.
- Requiere hardware NVIDIA Blackwell (sm120) para NVFP4; en GPUs anteriores el checkpoint no es utilizable sin conversión.
- No funciona con `transformers.AutoModel` estándar: necesita el código personalizado `fish_omni` o SGLang-Omni.
- La cuantización NVFP4 es weight-only y data-free, por lo que puede degradar la calidad respecto al modelo base en BF16; no se han publicado evaluaciones de esa degradación.
- Riesgo de alucinación en transcripción y razonamiento de audio no cuantificado en la información disponible.
- Licencia Fish Audio Community License 1.1: revisar restricciones de uso comercial antes de desplegar en producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se documentan sesgos conocidos ni capacidades de tool calling o visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/realtime1-mini-thinker-NVFP4
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Versión GGUF NVFP4: https://huggingface.co/prithivMLmods/realtime1-mini-thinker-GGUF
- Licencia: https://huggingface.co/fishaudio/realtime1-mini-thinker/blob/main/LICENSE
- Configuración: https://huggingface.co/prithivMLmods/realtime1-mini-thinker-NVFP4/blob/main/config.json
- Plantilla de chat: https://huggingface.co/prithivMLmods/realtime1-mini-thinker-NVFP4/blob/main/chat_template.jinja
