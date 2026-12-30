# Xylolabs/MiniCPM-o-5_5-NVFP4

## Resumen

MiniCPM-o-5_5-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo openbmb/MiniCPM-o-5_5, preparado por Xylolabs para su despliegue en vLLM. El modelo base es un modelo agente omnicanal (texto, imagen y audio) con arquitectura MoE de 35B de parámetros totales y 3B activos, desarrollado por OpenBMB, que combina conversación full-duplex con razonamiento y ejecución de herramientas.

La relevancia de esta variante reside en la eficiencia: aplica NVFP4 a los expertos de texto y FP8 a proyecciones selectivas de atención, manteniendo en BF16 los codificadores de visión y audio, el generador de voz y la cabeza de lenguaje. El resultado es un checkpoint de 24,140 GB en safetensors con una pérdida media de KL de 0,03262 y un 93,66% de acuerdo top-1 frente al BF16 original sobre H200, lo que permite servir un modelo omnicanal de esta escala con requisitos de memoria notablemente reducidos.

El checkpoint se publica con licencia Apache 2.0 y está pensado para entornos de producción con vLLM (requiere un commit concreto posterior a la versión 0.36.0) y con soporte de entrada image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (35B-A3B) omnicanal con codificadores de visión y audio, generador de voz y cabeza de lenguaje; cuantizada en NVFP4/FP8 |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa --max-model-len 4096) |
| Tipos de cuantizacion | NVFP4 para expertos de texto, FP8 para proyecciones selectivas de atencion, BF16 para codificadores de visión/audio, generador de voz y cabeza de lenguaje; etiqueta global 8-bit / modelopt |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 25,5 GB; 24,140 GB contabilizados en shards); soporte ONNX declarado en tags |
| Libreria | transformers (con custom_code); inferencia via vLLM |
| Modelo base | openbmb/MiniCPM-o-5_5 (commit 34ee18cb) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o 5.5 sigue una arquitectura MoE de 35B parámetros totales con 3B activos. Es un modelo omnicanal que integra de forma nativa entrada de texto, imagen y audio, así como salida de voz, y está diseñado para interacción full-duplex: puede escuchar, observar y hablar mientras razona y actúa. Incorpora una capacidad denominada OmniAgent-Flow, que extiende Omni-Flow mediante multiplexación por división temporal para que vídeo en directo, audio, habla, razonamiento y llamadas a herramientas compartan una única línea temporal. El model card menciona también Lookahead Expert Scheduling 2.0 (LES 2.0), que amplía la planificación de expertos lookahead desde la decodificación hasta el prefill y reduce en un 82% la huella de memoria en dispositivos (de 42,4 a 7,58 GiB).

Esta variante concreta no es un entrenamiento nuevo, sino una cuantización post-entrenamiento realizada por Xylolabs: los expertos de texto se almacenan en NVFP4 y determinadas proyecciones de atención en FP8, mientras que los codificadores de visión y audio, el generador de voz y la cabeza de lenguaje permanecen en BF16. El model card no detalla la composición del dataset de entrenamiento, el número de tokens, ni si el modelo base utilizó RLHF o DPO. Los tags incluyen dos referencias arXiv (2604.27393 y 2408.01800) asociadas al modelo, pero su contenido no está incluido en la información disponible.

## Capacidades

- Generación de texto con razonamiento y ejecución de herramientas en tiempo real.
- Comprensión nativa de imagen y audio (pipeline image-text-to-text, con codificadores de visión y audio en BF16).
- Conversación full-duplex: escucha, observa y habla simultáneamente, y puede iniciar acciones mientras el usuario habla.
- Llamada a herramientas omnicanal nativa (OmniAgent-Flow) con multiplexación temporal de tareas y capacidad de reaccionar a interrupciones o redirecciones del usuario.
- Interacción personalizable mediante DuFlex: el desarrollador define qué observa el agente, cuándo habla o actúa en silencio, qué herramientas usa y en qué formato presenta los resultados.
- Razonamiento multi-paso y colaboración humano-agente en tiempo real.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: el modelo base se describe como capaz de "pensar y actuar", aunque la información disponible no detalla etiquetas think concretas.

## Casos de uso

- Atención al cliente con voz y vídeo en tiempo real: el modelo puede mantener conversaciones full-duplex, gestionar interrupciones y consultar herramientas de CRM mientras el usuario sigue hablando, gracias a su arquitectura omni y a OmniAgent-Flow.
- Asistencia para personas con discapacidad visual: procesamiento simultáneo de vídeo y audio en dispositivo (por ejemplo, M4 iPad con 7,58 GiB de memoria) para describir el entorno y responder preguntas en tiempo real.
- Automatización de escritorio con agentes de código: mediante CPM-o Desktop, el modelo se combina con Codex y Claude Code para ejecutar tareas en segundo plano mientras continúa la interacción en directo.
- Transcripción, resumen y respuesta de reuniones multilenguaje: ingestión de audio y vídeo con generación de actas y respuesta hablada, aprovechando los codificadores en BF16 para preservar fidelidad.
- Evaluación de calidad en pipelines de visión industrial: análisis image-text-to-text sobre frames de cámara con descripciones y alertas automatizadas en tiempo real.
- Prototipado de interfaces conversacionales personalizadas con DuFlex: definición del comportamiento de observación, habla y llamadas a herramientas sin añadir andamiaje adicional.
- Investigación en modelos omnicanal: uso del checkpoint NVFP4 como referencia en H200 para comparar pérdida KL y acuerdo top-1 frente al BF16 original (los resultados publicados indican 6/7 respuestas de texto correctas en ambos y verificaciones de imagen y audio superadas).

## Benchmarks y rendimiento

Tabla publicada por Xylolabs sobre H200 (comparación frente a OpenBMB BF16):

| Proveedor | Cuantizacion | Tamano (GB) | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Media KL / top-1 |
|---|---|---:|---:|---:|---:|---:|
| Xylolabs | NVFP4 | 24,140 | 0,02767 / 93,01% | 0,04218 / 94,44% | 0,02801 / 93,53% | 0,03262 / 93,66% |

Resultados cualitativos publicados en el model card:

- Generación de texto desde texto, imagen y audio en vLLM sobre H200 verificada.
- BF16 y NVFP4 respondieron correctamente 6 de 7 preguntas de texto y superaron las pruebas de imagen y audio.

Resultados del modelo base MiniCPM-o 5.5 recogidos en el model card (no son benchmarks de esta cuantización):

- Omni-StreamingEval: 76,6 (frente a omni-modal <100B).
- FDB v1.5: 86,4 (comparativa citada: GPT-Live-1, 80,1).
- FDB v3: 60,0 (comparativa citada: Doubao-Seed-Realtime-1.0, 61,5; Gemini 4 Live, 59,0).

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño de checkpoint: 24,140 GB en safetensors; el directorio del repositorio ocupa 25,5 GB.
- Cuantización: NVFP4 (expertos de texto) + FP8 (atención) + BF16 (codificadores de visión/audio, generador de voz y cabeza). La VRAM estimada de inferencia no está publicada; debe dimensionarse por encima del tamaño de los shards más activaciones y caché KV.
- GPU recomendadas: NVIDIA H200 verificada en el model card. No se confirma compatibilidad con A100, H100, RTX 4090 u otras GPUs en la información disponible; NVFP4 está asociado a GPUs Blackwell/NVIDIA de última generación, pero el checkpoint no lo detalla.
- Dispositivo optimizado del modelo base: M4 iPad (7,58 GiB de huella tras LES 2.0 en el modelo base, no en esta cuantización).
- Despliegue: vLLM en commit d3e02700 (posterior a la versión 0.36.0), con `--trust-remote-code --quantization modelopt_mixed --max-model-len 4096 --enforce-eager`. El wheel indicado es `vllm-0.36.0rc1.dev927+gd3e027001-cp311-abi3-manylinux_2_28_x86_64.whl`.
- Latencia y throughput: no disponibles para esta cuantización. Como referencia del modelo base, la latencia P95 por frame baja de 2,28 s a 0,88 s en M4 iPad con LES 2.0.

## Comparativa con modelos similares

| Modelo | Tamano / activos | Contexto | Benchmark relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o-5_5-NVFP4 (esta ficha) | 35B-A3B (24,140 GB cuantizado) | 4096 en el ejemplo de despliegue | Media KL 0,03262, top-1 93,66% vs BF16 | Apache 2.0 | HF + vLLM |
| openbmb/MiniCPM-o-5_5 (BF16) | 35B-A3B | No disponible | Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0 | Apache 2.0 | HF |
| MiniCPM-V 4.7 | No disponible | No disponible | Same category vision-language | No disponible | HF |
| Doubao-Seed-Realtime-1.0 | No disponible | No disponible | FDB v3: 61,5 (frente a 60,0 del MiniCPM-o 5.5) | Propietaria | API |
| GPT-Live-1 | No disponible | No disponible | FDB v1.5: 80,1 (frente a 86,4 del MiniCPM-o 5.5) | Propietaria | API |
| Gemini 4 Live | No disponible | No disponible | FDB v3: 59,0 (frente a 60,0 del MiniCPM-o 5.5) | Propietaria | API |

## Limitaciones y advertencias

- Checkpoint derivado por cuantización post-entrenamiento: introduce pérdida de fidelidad respecto al BF16 (KL media 0,03262, top-1 93,66%), no es un modelo entrenado desde cero.
- Requiere versión específica de vLLM (commit d3e02700) y `--trust-remote-code`, lo que implica ejecutar código personalizado del repositorio.
- La longitud de contexto no aparece documentada en el model card; el ejemplo oficial usa `--max-model-len 4096`, por lo que cualquier uso más allá de 4096 tokens debe validarse.
- Idiomas soportados no disponibles en la información proporcionada; no se puede asumir multilingüismo sin verificación.
- Sesgos conocidos: no disponibles; al ser un modelo de visión y audio, existe riesgo de sesgos en la interpretación de imágenes, acentos y entornos audiovisuales.
- Riesgo de alucinación en generación multimodal y en la toma de decisiones de agentes en tiempo real: los resultados cualitativos publicados muestran 6/7 respuestas de texto correctas, lo que deja margen de error en producción.
- Algunos módulos permanecen en BF16 (codificadores, generador de voz y cabeza de lenguaje), por lo que el ahorro de VRAM es parcial respecto a una cuantización integral.
- No se proporcionan garantías de latencia o throughput para este checkpoint en GPUs de consumo.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; revisar LICENSE y NOTICE del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5/tree/34ee18cb3b8aa669e401bb21311d606e22bf51d1
- Repositorio GitHub de MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o
- Commit de vLLM requerido: https://github.com/vllm-project/vllm/commit/d3e02700
- Wheel de vLLM: https://wheels.vllm.ai/d3e0270018e5f77054b3de951855007238176cd9/vllm-0.36.0rc1.dev927%2Bgd3e027001-cp311-abi3-manylinux_2_28_x86_64.whl
- Documentación DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog del modelo base: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground global: https://platform.modelbest.ai/playground/duplex
- Playground CN: https://platform.modelbest.cn/playground/duplex
- Guía de API global: https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API CN: https://platform.modelbest.cn/console/docs/api/o5_5
- Benchmark adicional: ./BENCHMARKS.md y ./accuracy-by-size.csv (en el repositorio)
- Referencias arXiv: https://arxiv.org/abs/2604.27393 y https://arxiv.org/abs/2408.01800
