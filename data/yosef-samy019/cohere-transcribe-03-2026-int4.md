# yosef-samy019/cohere-transcribe-03-2026-int4

## Resumen
Cohere Transcribe 03-2026 INT4 es una versión cuantizada a 4 bits (NF4 mediante bitsandbytes) del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-03-2026, publicado por el usuario yosef-samy019. El modelo base lo desarrolla CohereLabs y está orientado a la transcripción de audio a texto (pipeline automatic-speech-recognition) con la librería transformers y una clase específica, CohereAsrForConditionalGeneration, dentro de la arquitectura cohere_asr.

El checkpoint cuantizado pesa aproximadamente 1,5 GB y contiene 2.065.770.752 parámetros (dato real de safetensors). La cuantización NF4 reduce el peso en memoria frente al modelo original en precisión completa, lo que facilita su despliegue en GPU de gama media, a cambio de requerir CUDA para la ruta de bitsandbytes y de no ser un checkpoint GPTQ/AWQ.

Es relevante porque permite ejecutar un modelo ASR de unos 2.000 millones de parámetros en entornos con VRAM limitada, manteniendo la licencia Apache-2.0 del modelo base. La información publicada es escasa: no hay datos de benchmarks, idiomas soportados ni detalles de entrenamiento en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | cohere_asr (clase CohereAsrForConditionalGeneration, transformers) |
| Parámetros totales | 2.065.770.752 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit NF4 (bitsandbytes); no es GPTQ/AWQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con configuración de cuantización en config.json) |

## Arquitectura y entrenamiento
El modelo es un derivado cuantizado del checkpoint CohereLabs/cohere-transcribe-03-2026, un sistema de reconocimiento automático del habla que se carga mediante la clase CohereAsrForConditionalGeneration y un procesador AutoProcessor. La arquitectura concreta del modelo base (número de capas, mecanismo de atención, encoder de audio) no se detalla en la información disponible; solo se identifica el tipo cohere_asr y su integración en transformers.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO o técnicas de alineación. La aportación de este repositorio es exclusivamente la cuantización a 4 bits NF4 con bitsandbytes, que almacena la configuración en config.json y requiere CUDA para la inferencia. No se documentan innovaciones técnicas adicionales más allá de la propia cuantización.

## Capacidades
- Reconocimiento automático del habla (transcripción de audio a texto) como tarea principal del pipeline.
- Carga mediante AutoProcessor y CohereAsrForConditionalGeneration en transformers.
- Inferencia en 4 bits NF4, lo que reduce el uso de VRAM respecto al modelo base.
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- Capacidades especiales (visión, audio adicional, thinking mode): no disponibles.

## Casos de uso
- Transcripción de reuniones y notas de voz: el modelo puede convertir audio en texto en entornos con GPU de gama media gracias a su tamaño de 1,5 GB en 4 bits, adecuado para servicios de actas automáticas.
- Subtitulado de vídeo y podcasts: integración en pipelines de postproducción para generar subtítulos a partir de pistas de audio, con la ventaja de un peso reducido que permite ejecutarlo junto a otros servicios en la misma GPU.
- Atención al cliente con voz: transcripción de llamadas o mensajes de voz en sistemas de soporte, donde el bajo consumo de VRAM permite desplegar varias instancias en un solo servidor.
- Investigación en ASR: punto de partida para experimentos de evaluación y ajuste fino sobre un modelo cuantizado, útil cuando el presupuesto de memoria es limitado.
- Prototipado rápido en portátiles con GPU: al requerir CUDA pero ocupar poco espacio, permite probar flujos de transcripción en equipos consumer antes de escalar al modelo completo.
- Procesamiento por lotes de archivos de audio: generación de transcripciones masivas en pipelines offline donde prima el coste por hora de GPU sobre la latencia individual.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 1,5 GB en 4 bits; se recomienda al menos 4-6 GB de VRAM para el modelo más overhead del procesador y buffers de audio (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y suficiente VRAM; A100, H100, L4, RTX 4090, RTX 3090, RTX 3060 (12 GB) o superiores.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060 Ti, RTX 4070 y superiores, siempre que se disponga de CUDA.
- Opciones de despliegue: transformers con bitsandbytes (ruta oficial documentada); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 03-2026 INT4 (este) | 2.065.770.752 | no disponible | 4-bit NF4 | apache-2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-03-2026 (base) | no disponible | no disponible | precisión completa | apache-2.0 | Hugging Face |
| Whisper large-v3 (referencia ASR) | ~1.550 M | 30 s de audio | múltiples | MIT | Hugging Face |
| Otros modelos ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La cuantización NF4 puede degradar la precisión de transcripción respecto al modelo base; no se han publicado métricas comparativas.
- Requiere CUDA para la ruta de bitsandbytes; no funciona en CPU con esta configuración.
- No es un checkpoint GPTQ/AWQ, por lo que no es compatible con motores de inferencia que solo aceptan esos formatos.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación en audio ruidoso o con habla solapada: no evaluado en la información disponible.
- Uso comercial permitido por la licencia Apache-2.0, pero debe conservarse la atribución y los términos del modelo base.
- Repositorio con muy poca tracción (25 descargas, 0 likes) y sin validación comunitaria; conviene verificar la calidad de la transcripción antes de usarlo en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yosef-samy019/cohere-transcribe-03-2026-int4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
