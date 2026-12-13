# RhizomeResearch/ast-base-patch16-speechcommands-v2-10-10-0-9812

## Resumen

AST (Audio Spectrogram Transformer) es el primer clasificador de audio puramente basado en atención, sin convoluciones. Desarrollado por Yuan Gong, Yu-An Chung y James Glass (MIT CSAIL), convierte un espectrograma log-Mel de 128 bins en parches solapados de 16x16 y los procesa con un transformer tipo Vision Transformer inicializado con pesos de ImageNet. Este repositorio concreto es una conversión no oficial de los pesos de `MIT/ast-finetuned-speech-commands-v2` al formato JAX/Equinox de la librería Meristax.

El checkpoint está afinado sobre Speech Commands V2, un corpus de 35 palabras clave en inglés (comandos de voz como "yes", "no", "up", "down", "stop", "go"), lo que lo convierte en una pieza útil para prototipos de wake-word detection y clasificación de comandos cortos. No es un modelo generativo ni un LLM: es un clasificador de audio de 85,4 millones de parámetros con una ventana de entrada fija de espectrograma.

La relevancia de esta ficha radica en su naturaleza de conversión reproducible: los pesos se han validado contra la implementación original de PyTorch con un error absoluto máximo de 1,12e-05, lo que permite usar AST en stacks JAX sin perder fidelidad numérica. La licencia BSD 3-Clause se hereda del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (ViT adaptado a espectrogramas), patch size 16, base |
| Parametros totales | 85.395.491 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de espectrograma; típicamente ~10 s de audio a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32) |
| Idiomas soportados | no disponible (clasificación de 35 palabras clave en inglés) |
| Licencia | BSD 3-Clause |
| Formato de pesos | safetensors (JAX/Equinox) |

## Arquitectura y entrenamiento

AST aplica la arquitectura Vision Transformer (ViT-Base, patch 16) a espectrogramas log-Mel. La entrada es un espectrograma de 128 bins Mel dividido en parches solapados de 16x16 con stride 10, que se proyectan linealmente y se procesan con 12 capas de self-attention. El modelo base se inicializa desde pesos de ImageNet (ViT-B/16) y luego se afina. El checkpoint aquí publicado corresponde al fine-tuning de Speech Commands V2 (35 clases), partiendo del modelo ya afinado en AudioSet (527 clases) por el equipo de MIT.

No se dispone de información sobre el número exacto de tokens de entrenamiento, composición del dataset más allá de Speech Commands V2, ni sobre el uso de RLHF/DPO (no aplica a un clasificador). La innovación técnica principal es la eliminación de convoluciones en el front-end de audio, sustituyéndolas por atención pura sobre parches de espectrograma, lo que permite reutilizar el ecosistema ViT. La conversión a JAX/Equinox ha sido validada numéricamente contra la implementación original.

## Capacidades

- Clasificación de audio en 35 clases de comandos de voz (Speech Commands V2): "yes", "no", "up", "down", "left", "right", "on", "off", "stop", "go", "zero" a "nine", nombres de personas y palabras de control.
- Procesamiento de espectrogramas log-Mel de 128 bins como entrada.
- Inferencia en JAX con soporte para `jax.vmap` para lotes y `dtype=`/`device=` para precisión y acelerador.
- Verificación de integridad SHA-256 de los pesos descargados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No soporta visión, audio generativo ni diálogo.
- Capacidades multilingües: no disponibles; las clases están definidas en inglés.

## Casos de uso

- Detección de wake-word en dispositivos embebidos: el modelo clasifica comandos cortos de 1 segundo con 35 clases, adecuado para prototipos de activación por voz en JAX sobre aceleradores ligeros.
- Clasificación de comandos en asistentes domésticos: integrable en pipelines de audio continuo donde se segmenta el flujo y se clasifica cada ventana contra las 35 etiquetas.
- Preprocesado en sistemas de transcripción: usar AST como filtro de comandos antes de enviar audio a un ASR más pesado, reduciendo coste computacional.
- Investigación en representaciones de audio: al ser una conversión fiel a JAX, sirve para estudiar atención sobre espectrogramas y comparar con implementaciones PyTorch.
- Benchmarking de stacks JAX: validar pipelines de inferencia JAX/Equinox contra referencia PyTorch con tolerancias numéricas conocidas (1,12e-05 max abs error).
- Educación y docencia: ejemplo canónico de ViT aplicado a audio, con pesos pequeños (341,6 MB) y código de carga sencillo.
- Prototipado de interfaces de voz en robótica: clasificación de comandos direccionales ("up", "down", "left", "right") para control de bajo nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la validación de la conversión numérica: error absoluto máximo 1,12e-05 y error absoluto medio 1,2e-06 frente a la implementación upstream.

## Requisitos de hardware

- VRAM estimada: ~0,4 GB en fp32 para los 85,4 M de parámetros (341,6 MB de pesos + activaciones); holgado en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte JAX/CUDA (RTX 3060 en adelante); también CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en todas las NVIDIA modernas e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: JAX + Equinox vía `meristax`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un ViT-Base sobre espectrograma, se espera latencia de milisegundos por muestra en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AST base patch16 (este) | 85,4 M | espectrograma 128 bins | Clasificación 35 comandos | BSD 3-Clause | Hugging Face (JAX/Equinox) |
| MIT/ast-finetuned-speech-commands-v2 | ~85 M | espectrograma 128 bins | Clasificación 35 comandos | BSD 3-Clause | Hugging Face (PyTorch) |
| Whisper tiny | ~39 M | audio 30 s | ASR multilingüe | MIT | Hugging Face (PyTorch) |
| YAMNet | ~3,7 M | audio 0,975 s | Clasificación AudioSet 521 clases | Apache 2.0 | TensorFlow Hub |

La comparación con Whisper tiny es solo orientativa: Whisper transcribe, AST clasifica. YAMNet es mucho más pequeño pero cubre más clases de eventos sonoros, no comandos específicos.

## Limitaciones y advertencias

- Modelo de clasificación cerrado a 35 clases; cualquier audio fuera de ese vocabulario se mapeará a una de las clases existentes (riesgo de falsos positivos).
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre Speech Commands V2, probablemente herede sesgos de acento, género y ruido de fondo del corpus.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí de clasificación errónea con alta confianza en audio fuera de distribución.
- Limitaciones de idioma: las clases están en inglés; el rendimiento en otros idiomas no está caracterizado.
- Restricciones de licencia: BSD 3-Clause permite uso comercial con atribución; consultar el LICENSE y NOTICE del repo. Es una conversión no oficial, sin endorsement de los autores originales.
- Para producción: validar contra el checkpoint PyTorch original en el dominio objetivo; la ventana de entrada y el preprocesado de espectrograma deben replicarse exactamente (128 bins Mel, normalización) para mantener la fidelidad numérica.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/ast-base-patch16-speechcommands-v2-10-10-0-9812
- Modelo upstream: https://huggingface.co/MIT/ast-finetuned-speech-commands-v2
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio AST original: https://github.com/YuanGongND/ast
- Paper AST (Interspeech 2021): https://arxiv.org/abs/2104.01778
- Licencia upstream: https://github.com/YuanGongND/ast/blob/master/LICENSE
