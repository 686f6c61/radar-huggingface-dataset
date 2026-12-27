# Z3NN001/Qwen3-TTS-1.7B-Castilian-Spanish

## Resumen

Qwen3-TTS-1.7B-Castilian-Spanish es un modelo de texto a voz (TTS) con clonación de voz ajustado con fine-tuning a partir de Qwen/Qwen3-TTS-12Hz-1.7B-Base, desarrollado por el usuario Z3NN001. Su objetivo es reproducir el acento del castellano de España, en particular la distinción fonética entre «z/c» y «s» (pronunciación de «z/c» como /θ/ en palabras como «cinco» o «corazón»), a partir de una grabación corta de referencia.

El modelo se distribuye en formato MLX en bfloat16, pensado para ejecutarse en Apple Silicon, y cuenta con 1.928.677.440 parámetros según los metadatos del Hub. Es relevante porque la mayoría de los sistemas TTS multilingües entrenados sobre datos masivos convergen hacia variantes latinoamericanas del español; este ajuste específico aborda esa carencia con una licencia Apache 2.0 permisiva.

La model card reporta una prueba pequeña de pronunciación de «z/c» como /θ/: 20 aciertos de 22 frente a 8 de 22 del modelo base, clonando una única voz masculina grabada en inglés. El autor advierte de que es una muestra reducida y debe tomarse como indicio, no como evaluación concluyente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (arquitectura de texto a voz de la familia Qwen3-TTS; detalles internos no disponibles) |
| Parametros totales | 1.928.677.440 (≈1,93 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (pesos en formato MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | es (castellano, es-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-audio) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tune) de Qwen/Qwen3-TTS-12Hz-1.7B-Base, el modelo base de texto a voz de Qwen con 1,7 B de parámetros y representación de audio a 12 Hz. La model card no detalla la arquitectura interna del backbone (tipo de transformer, mecanismo de atención, codec de audio ni configuración de capas); la información pública se limita a la relación de fine-tuning respecto al modelo base y a la librería de inferencia empleada, mlx-audio, orientada a Apple Silicon.

El entrenamiento del ajuste utiliza datos de voz en castellano procedentes de CML-TTS (CC BY 4.0) y VoxPopuli (grabaciones del Parlamento Europeo), ambos filtrados y procesados. No se documenta el número de tokens de audio, la composición exacta del dataset, la duración total de las grabaciones ni si se aplicaron técnicas de alineamiento por preferencias (RLHF/DPO) o refuerzo. Tampoco se especifican hiperparámetros del fine-tuning ni la estrategia de congelación de capas.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en castellano de España.
- Clonación de voz zero-shot: genera audio con una voz cercana a la de una grabación de referencia corta.
- Pronunciación con acento peninsular: distinción de «z/c» como /θ/ (seseo evitado) en palabras como «cinco» o «corazón».
- Control de generación mediante parámetros de muestreo (temperature) y límite de tokens (max_tokens).
- Entrada de audio de referencia a 24 kHz (según el ejemplo de uso).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada más allá de la referencia de voz ni modo de razonamiento.

## Casos de uso

- Locución y doblaje para contenido en castellano de España: el modelo permite generar narraciones con acento peninsular a partir de una muestra de voz, útil para vídeos, podcasts o audiolibros dirigidos al mercado español.
- Audiolibros y lectura asistida: con una grabación corta de referencia se puede sintetizar texto largo manteniendo un timbre consistente; conviene ajustar max_tokens a 1,8 × caracteres + 60 para evitar salidas sin fin.
- Prototipado en macOS con Apple Silicon: al estar en formato MLX y usar mlx-audio, se integra en flujos locales de desarrollo sin GPU NVIDIA ni servicios en la nube.
- Pruebas de accesibilidad en aplicaciones en español: generación de avisos y mensajes hablados con acento local para validar experiencias de usuario antes de contratar un TTS comercial.
- Investigación en clonación de voz y ajuste fonético: sirve como referencia de fine-tuning de un modelo TTS base hacia una variante dialectal concreta, con una métrica simple de pronunciación.
- Generación de material didáctico de pronunciación: ejemplos de palabras con distinción /θ/–/s/ para prácticas de fonética del español peninsular.
- Desarrollo de asistentes de voz locales en castellano: integración en pipelines de síntesis en dispositivos Apple con requisitos de privacidad, siempre que se disponga de permiso sobre la voz clonada.

## Benchmarks y rendimiento

La model card solo reporta una prueba interna de pronunciación de «z/c» como /θ/, contabilizada con un reconocedor fonético, clonando una única voz masculina grabada en inglés. El autor indica que es una prueba pequeña y orientativa.

| Prueba | Modelo base | Este modelo |
|---|---|---|
| Pronunciación correcta de «z/c» como /θ/ | 8 de 22 | 20 de 22 |
| Acento latinoamericano con voces sintéticas diseñadas | no disponible | 11 de 22 |

No se han publicado resultados de benchmarks estandarizados (MOS, WER, similitud de hablante, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: con ~1,93 B de parámetros en bfloat16 los pesos ocupan aproximadamente 3,9 GB; el repositorio completo ocupa 4,5 GB. Hay que sumar el overhead de la librería MLX y del códec de audio, por lo que se recomienda disponer de 6–8 GB de memoria unificada como mínimo.
- GPU recomendadas: no disponibles para NVIDIA; el modelo está empaquetado para MLX y Apple Silicon (chips M-series). El ejemplo de uso no especifica modelo mínimo de chip.
- Cabe en consumer: sí, en equipos Apple Silicon con memoria unificada suficiente (orientativamente 8 GB o más); no se documenta soporte nativo para GPU NVIDIA de consumo.
- Opciones de despliegue: mlx-audio (librería indicada en el Hub); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-1.7B-Castilian-Spanish (este modelo) | ≈1,93 B | no disponible | TTS con clonación, castellano es-ES, MLX | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7 B (según nombre) | no disponible | TTS base, multilingüe/inglés, MLX | Apache 2.0 | Hugging Face |
| Alternativas TTS open source en español | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks comparativos frente a otros modelos TTS open source en castellano; la única comparación documentada es el conteo de pronunciación de «z/c» frente al modelo base (20 de 22 frente a 8 de 22).

## Limitaciones y advertencias

- La voz generada es similar a la de referencia, no idéntica; no hay garantía de fidelidad de timbre.
- Las voces sintéticas diseñadas tienden a conservar acento latinoamericano (11 de 22 en una prueba); funcionan mejor grabaciones reales.
- Cada generación es distinta (muestreo estocástico); se recomienda generar varias tomas y elegir la mejor.
- Sin max_tokens adecuado (orientativo 1,8 × caracteres + 60) pueden producirse salidas interminables.
- La evaluación de acento se basa en una única voz y una prueba de 22 casos; el rendimiento en otras voces, géneros y condiciones acústicas no está medido.
- Riesgo de uso indebido en suplantación, fraude o desinformación: el autor exige clonar solo voces con permiso y declarar que el audio es generado por IA.
- Licencia Apache 2.0 en los pesos modificados; los datos de entrenamiento tienen sus propias condiciones (CML-TTS CC BY 4.0; VoxPopuli con grabaciones del Parlamento Europeo), por lo que conviene revisar atribuciones si se redistribuye.
- Modelo independiente no afiliado al equipo Qwen ni a Alibaba Cloud.
- No se documentan sesgos lingüísticos detallados ni comportamiento fuera del castellano de España.

## Enlaces

- Hugging Face: https://huggingface.co/Z3NN001/Qwen3-TTS-1.7B-Castilian-Spanish
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Dataset CML-TTS: https://huggingface.co/datasets/ylacombe/cml-tts
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Librería mlx-audio: mencionada en la model card (sin enlace directo en la información disponible)
