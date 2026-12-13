# ranadebsaha/career-agent-gemma4-stage1-7

## Resumen

Career-agent-gemma4-stage1-7 es un fine-tuning del modelo Gemma 4 26B A4B MoE de Google DeepMind, publicado por el usuario ranadebsaha en Hugging Face. El modelo base pertenece a la familia Gemma 4, una coleccion de modelos multimodales open-weights que procesan texto e imagen (y audio en las variantes E2B, E4B y 12B) y generan texto. Este checkpoint concreto se distribuye con la etiqueta "halo" y el pipeline image-text-to-text, lo que sugiere una especializacion orientada a agentes conversacionales con entrada multimodal.

El modelo hereda la arquitectura Mixture-of-Experts del Gemma 4 26B A4B: 25.200 millones de parametros totales con 3.800 millones activos por token, 30 capas, ventana de contexto de 256K tokens y vocabulario de 262K entradas. Incorpora atencion hibrida que intercala atencion local de ventana deslizante con atencion global, junto con Proportional RoPE (p-RoPE) y claves y valores unificados en las capas globales para reducir el consumo de memoria en contextos largos.

El checkpoint pesa 51,7 GB en safetensors (25.805.933.872 parametros reales, ligeramente por encima de los 25,2B del modelo base, probablemente por cabeceras adicionales del fine-tuning). Se publica bajo licencia Apache 2.0 segun la model card, aunque el enlace de licencia apunta a los terminos especificos de Gemma 4 de Google. No registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Mixture-of-Experts (MoE) con atencion hibrida (sliding window + global) |
| Parametros totales | 25.805.933.872 (25,8B); modelo base: 25,2B |
| Parametros activos | 3,8B (8 expertos activos de 128 totales mas 1 compartido) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (formato nativo safetensors en bf16/fp16 presumiblemente) |
| Idiomas soportados | Mas de 140 idiomas (segun model card del modelo base); no se detalla lista para el fine-tuning |
| Licencia | Apache 2.0 (con enlace a la licencia especifica de Gemma 4) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B emplea una arquitectura Mixture-of-Experts con 30 capas, 128 expertos totales de los que se activan 8 por token mas un experto compartido, resultando en 3,8B parametros activos sobre 25,2B totales. La atencion es hibrida: intercala capas con atencion local de ventana deslizante de 1024 tokens con capas de atencion global, garantizando que la capa final sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar el uso de memoria en contextos largos. El vocabulario es de 262K tokens y el codificador de vision aporta aproximadamente 550M parametros. Soporta texto e imagen como entrada.

La model card del modelo base indica que Gemma 4 se distribuye en variantes preentrenada e instruction-tuned, con modos de razonamiento (thinking) configurables y soporte nativo del rol `system`. No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla el proceso de fine-tuning especifico que produjo este checkpoint "stage1-7", mas alla de la etiqueta "halo" y su orientacion a agentes conversacionales.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento (thinking) configurables, heredados de Gemma 4.
- Comprension de imagen (image-text-to-text) mediante codificador de vision de aproximadamente 550M parametros.
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores de Gemma, segun la model card del base.
- Soporte nativo de function calling / tool calling para flujos de agentes.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Multilingue: mas de 140 idiomas en el modelo base.
- Capacidad de razonamiento multi-paso orientada a agentes autonomos.
- Contexto largo de 256K tokens para documentos extensos o historiales de conversacion prolongados.

## Casos de uso

- Agente conversacional de orientacion profesional: el checkpoint, etiquetado como "career-agent", puede gestionar dialogos multi-turno sobre busqueda de empleo, revision de CV o planificacion de carrera, aprovechando el contexto de 256K tokens para mantener historiales largos y el rol `system` para fijar el comportamiento del asistente.
- Analisis de imagenes en flujos de RRHH: al aceptar entrada image-text-to-text, puede procesar capturas de perfiles, certificados o documentos escaneados junto con instrucciones textuales para extraer y estructurar informacion.
- Automatizacion con tool calling: integrado en pipelines de agentes que invocan APIs externas (portales de empleo, calendarios, bases de datos de candidatos) mediante function calling nativo.
- Procesamiento de documentos largos: informes, transcripciones de entrevistas o descripciones de puesto extensas caben en la ventana de 256K tokens sin necesidad de chunking agresivo.
- Asistencia multilingue: atencion a candidatos en mas de 140 idiomas gracias al soporte multilingue del modelo base.
- Razonamiento multi-paso para evaluacion de candidatos: el modo thinking permite descomponer criterios de seleccion complejos en pasos intermedios verificables.
- Prototipado en GPUs de consumo: al activar solo 3,8B parametros por token, el modelo MoE es viable en estaciones de trabajo con menos VRAM que un denso de 25B equivalente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 50-52 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 64-80 GB de VRAM para contexto largo.
- Cuantizacion a 8 bits: en torno a 26-28 GB de VRAM; a 4 bits: en torno a 14-16 GB, aunque no se confirma soporte oficial de GGUF en la informacion disponible.
- GPUs recomendadas: A100 80GB, H100 80GB o multi-GPU para bf16; RTX 6000 Ada / RTX 4090 (24 GB) solo con cuantizacion agresiva y contexto reducido.
- Cabe en GPU de consumo (RTX 4090, 3090) unicamente con cuantizacion a 4-8 bits y ventanas de contexto moderadas; la ventana completa de 256K requiere mucha mas memoria por la cache KV.
- Opciones de despliegue: transformers (libreria declarada), endpoints_compatible segun tags; vLLM, TGI o llama.cpp no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| career-agent-gemma4-stage1-7 (este) | 25,8B / 3,8B | 256K | Texto, imagen | Apache 2.0 | Hugging Face, 0 descargas |
| Gemma 4 26B A4B (base) | 25,2B / 3,8B | 256K | Texto, imagen | Apache 2.0 | Hugging Face, coleccion oficial Google |
| Gemma 4 31B Dense | 30,7B / denso | 256K | Texto, imagen | Apache 2.0 | Hugging Face |
| Gemma 4 12B Unified | 11,95B / denso | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) para este checkpoint en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de autor individual (ranadebsaha) sin descargas ni validacion de la comunidad; no es un lanzamiento oficial de Google DeepMind y su calidad no esta contrastada.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la falta de evaluacion publicada del fine-tuning.
- No se documenta el dataset de fine-tuning ni posibles sesgos introducidos en la especializacion "career-agent".
- La licencia Apache 2.0 declarada convive con un enlace a la licencia especifica de Gemma 4 de Google; conviene verificar los terminos reales antes de uso comercial.
- El soporte de audio presente en otras variantes de Gemma 4 (E2B, E4B, 12B) no esta confirmado para este checkpoint MoE de 26B, que en su base solo cubre texto e imagen.
- La ventana de 256K tokens implica un coste elevado de memoria en cache KV; en produccion puede requerir tecnicas de atencion eficiente no documentadas para este checkpoint.
- Idiomas exactos soportados por el fine-tuning no disponibles; el multilingue se hereda del base pero no se valida aqui.
- Ausencia de benchmarks, evaluaciones de seguridad o auditorias publicadas; no recomendable para produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/ranadebsaha/career-agent-gemma4-stage1-7
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
