# Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image

## Resumen

MedGemma 2 E4B es un modelo multimodal de Google (pipeline image-text-to-text) especializado en aplicaciones de salud, publicado bajo la licencia Health AI Developer Foundations. Esta ficha cubre una distribucion concreta del mismo: `Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image`, una imagen de arranque USB que empaqueta el modelo cuantizado en Q4_K_M junto con su codificador de vision, modelos de voz (Kokoro para TTS y Moonshine para ASR), un sistema operativo de appliance (LexiOS), un motor de inferencia en Rust (LexiEngine) y un panel de control (LexiPanel).

El modelo base, `google/medgemma-2-E4B-it`, es un modelo de la familia Gemma 4 (segun los tags del repositorio) afinado para el dominio medico. El repositorio no documenta parametros totales, arquitectura interna ni composicion del dataset de entrenamiento; la informacion disponible se centra en el empaquetado, la cuantizacion y las mediciones de rendimiento sobre hardware Radeon.

La relevancia de esta distribucion es operativa: permite desplegar un modelo medico multimodal en local sobre una GPU AMD RDNA3 (RX 7900 XTX, 24 GB) arrancando desde un USB, sin instalacion de stack de inferencia. Esta en estado "development" y no esta pensada para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4, multimodal image-text-to-text) |
| Parametros totales | no disponible (la designacion E4B sugiere del orden de 4B efectivos, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion medida en las pruebas) |
| Tipos de cuantizacion | Q4_K_M (unico peso incluido en la imagen); codificador de vision en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Health AI Developer Foundations (other); terminos en developers.google.com/health-ai-developer-foundations/terms |
| Formato de pesos | GGUF (modelo y codificador de vision); imagen de disco `.img.xz` para el conjunto |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, mecanismos de atencion, numero de capas o dimensiones) ni sobre el proceso de entrenamiento (volumen de tokens, composicion del dataset, uso de RLHF o DPO). La model card del repositorio distribuido se limita al empaquetado y no reproduce la ficha tecnica de Google.

Lo que si esta documentado es la composicion del artefacto distribuido: un peso GGUF Q4_K_M de 5.538.381.888 bytes (`medgemma-2-E4B-q4_k_m.gguf`), un codificador de vision GGUF en BF16 de 338.740.128 bytes (`medgemma-2-E4B-it-vision-v2-bf16.gguf`), y los modelos de voz Kokoro (TTS) y Moonshine (ASR en streaming). Todo ello se integra en LexiEngine, un motor de inferencia escrito en Rust con backend Vulkan para GPU RDNA3, dentro de una imagen de arranque de 11,7 GB descomprimida con certificado de desarrollo para Secure Boot.

## Capacidades

- Generacion de texto en el dominio medico y conversacion multi-turno con contexto de hasta 65.536 tokens.
- Procesamiento de imagenes (PNG, JPEG) mediante el codificador de vision: entrada `image_url` como data URL en `/v1/chat/completions` o adjunto en el chat del panel. La vision esta desactivada por defecto y requiere `LEXI_GEMMA4_VISION=1` y el flag `--mmproj`.
- Entrada de voz mediante Moonshine (ASR en streaming) y salida de voz mediante Kokoro (TTS), integrados en la imagen.
- API compatible con el endpoint `/v1/chat/completions`, lo que facilita la integracion con clientes tipo OpenAI.
- Ejecucion local completa sobre GPU AMD mediante Vulkan, sin dependencia de servicios en la nube.
- Soporte de agentes: la version `ad31b74` incluye LexiAgent, un agente propio del sistema.
- No se documenta soporte explicito de tool calling ni de modo thinking en la informacion disponible.

## Casos de uso

- Despliegue de un asistente medico de demostracion en entornos sin conectividad: la imagen arranca desde USB y ejecuta el modelo en local sobre una RX 7900 XTX, util para ferias, aulas o evaluaciones en campo.
- Prototipado de aplicaciones de salud con imagen: el codificador de vision permite enviar radiografias, fotografias de lesiones o capturas de informes y obtener descripciones en texto, siempre con validacion posterior por un profesional.
- Transcripcion y resumen de consultas: la combinacion de Moonshine (ASR) y el modelo permite convertir audio en texto y generar resumenes estructurados de la conversacion en un solo equipo.
- Lectura asistida de documentos clinicos: con 65.536 tokens de contexto se pueden procesar informes largos o historiales extensos y formular preguntas sobre ellos.
- Evaluacion comparativa de motores de inferencia: el repositorio publica mediciones frente a llama.cpp con el mismo GGUF, lo que sirve para analizar rendimiento de LexiEngine en Vulkan sobre RDNA3.
- Formacion y divulgacion tecnica: el stack completo en Rust (motor, panel, kernel, OS) es un caso de estudio para quienes construyen appliances de IA local.
- Interfaz por voz para personal sanitario: dictado y respuesta hablada en un puesto de trabajo sin teclado, usando TTS y ASR incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El repositorio si incluye mediciones de throughput de inferencia sobre una Radeon RX 7900 XTX (24 GB), contexto de 65.536 tokens y una peticion simultanea, comparando LexiEngine `ad31b74` con llama.cpp b13023:

| Escenario | LexiEngine (tok/s) | llama.cpp b13023 (tok/s) |
|---|---:|---:|
| Generacion tras prompt de 31 tokens | 148,8 | 130,5 |
| Generacion tras prompt de 3.554 tokens | 140,9 | 125,2 |
| Generacion tras prompt de 13.970 tokens | 125,1 | 118,0 |
| Generacion tras prompt de 56.123 tokens | 86,4 | 97,5 |
| Lectura de prompt de 3.554 tokens | 5.834 | 5.535 |
| Lectura de prompt de 13.970 tokens | 4.798 | 5.257 |
| Lectura de prompt de 56.123 tokens | 2.942 | 3.3xx (dato truncado en la fuente) |

## Requisitos de hardware

- VRAM estimada: el peso Q4_K_M ocupa unos 5,5 GB y el codificador de vision unos 0,34 GB; con cache KV para 65.536 tokens el consumo real supera ampliamente esa cifra. No se publica el consumo total medido.
- GPU recomendada por el autor: Radeon RX 7900 XTX (24 GB, RDNA3) con backend Vulkan. El soporte declarado se limita a RDNA3 y Vulkan.
- Cabe en GPU de consumo con al menos 8-12 GB de VRAM para contexto corto; con contexto largo se recomienda 24 GB.
- Despliegue: la via documentada es la imagen de arranque LexiSuite (USB de 16 GB o mas) con LexiEngine. El GGUF tambien puede cargarse en otros motores compatibles, aunque el autor solo ha validado el suyo y compara contra llama.cpp.
- Throughput medido: 148,8 tok/s de generacion con prompt corto y 86,4 tok/s con prompt de 56.123 tokens; lectura de prompt entre 2.942 y 5.834 tok/s.
- Secure Boot: requiere inscribir el certificado de desarrollo incluido en el firmware o desactivar Secure Boot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MedGemma 2 E4B (esta distribucion) | no disponible (E4B) | 65.536 | Health AI Developer Foundations | GGUF Q4_K_M + imagen | Multimodal, solo ingles, validado en RX 7900 XTX |
| google/medgemma-2-E4B-it (base) | no disponible (E4B) | no disponible | Health AI Developer Foundations | safetensors (presumible) | Modelo original de Google, sin cuantizar |
| llama.cpp b13023 con el mismo GGUF | no disponible | 65.536 | MIT (llama.cpp) | GGUF | Motor de referencia usado en la comparativa de rendimiento |

No se dispone de datos de benchmarks que permitan comparar calidad con otros modelos medicos de tamano similar.

## Limitaciones y advertencias

- No apto para uso clinico: el propio autor lo declara. La salida no es diagnostico ni consejo terapeutico y debe validarse para cualquier aplicacion.
- Licencia restrictiva: los terminos Health AI Developer Foundations de Google se aplican tambien a los ficheros dentro de la imagen; revisar condiciones antes de uso comercial.
- Solo ingles: no se documenta soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente critico en dominio medico.
- Estado "development": la version `ad31b74` es una imagen de desarrollo con certificado de Secure Boot de desarrollo, no una release estable.
- Compatibilidad de hardware limitada: backend Vulkan y GPU RDNA3 (RX 7900 XTX) como referencia; no se garantiza funcionamiento en otras GPU.
- La vision esta desactivada por defecto y requiere variables de entorno y flags especificos.
- Sin datos publicados sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; trazabilidad y soporte limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Imagen LexiSuite sin modelo: https://huggingface.co/Wa1k3r/LexiSuite
- Notas de version: https://github.com/W61k3r/LexiSuite-Releases/wiki/Release-Notes
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
