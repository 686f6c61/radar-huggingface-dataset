# tvt76697/Haru-4B-codex

## Resumen

Haru-4B es un modelo fundacional de diálogo hablado continuo en modo full-duplex, desarrollado por el equipo de higurashi-ai (publicado en Hugging Face por el usuario tvt76697). Su particularidad es que escucha y habla al mismo tiempo, como en una llamada telefónica real, en lugar de alternar turnos de escucha y respuesta. Cada 133 ms procesa un fotograma de audio del usuario y genera simultáneamente un fotograma de audio propio y el texto correspondiente, integrando las tres modalidades (audio del usuario, audio del modelo y texto del modelo) en una única posición del modelo de lenguaje.

Técnicamente se apoya en un backbone de texto Qwen3.5-4B (32 capas, dimensión oculta 2560) al que se añaden proyecciones de audio de entrada, una cabeza MLP de 4 capas con muestreo MeanFlow que genera el audio en un solo paso y un códec acústico causal de VibeVoice a 24 kHz. El resultado son aproximadamente 5.270 millones de parámetros almacenados en bfloat16 (unos 10,6 GB de repositorio), con soporte para nueve idiomas: inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano.

Es relevante porque aborda un problema que los modelos de voz por turnos no resuelven bien: la latencia y la naturalidad de la conversación continua. Al operar a 7,5 Hz con audio latente continuo (64 dimensiones por fotograma) y sin tokens de audio discretos, evita la cuantización rígida del audio y permite solapamiento real entre escucha y habla. Se distribuye como modelo base preentrenado para investigación bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto Qwen3.5-4B) con proyecciones de audio, cabeza MLP MeanFlow y códec acústico VibeVoice |
| Parametros totales | 5.270.000.897 (aproximadamente 5,27 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

La arquitectura combina un modelo de lenguaje de texto Qwen3.5-4B de 32 capas y dimensión oculta 2560 con un sistema de audio full-duplex. En cada fotograma de 133 ms (frecuencia de 7,5 Hz), el latente de audio del usuario, el token de texto previo del modelo y el latente de audio previo del modelo se suman en una única posición del modelo de lenguaje. La salida de esa posición predice a la vez el siguiente token de texto y el siguiente latente de audio. El audio se representa como un latente continuo de 64 dimensiones por fotograma, generado por una cabeza MLP de 4 capas con muestreo MeanFlow en un único paso, con escala de guía entre 1 y 2 (valor por defecto 1,5). No hay transformer de audio separado ni tokens de audio discretos.

El códec acústico es el tokenizador acústico de VibeVoice, causal, a 24 kHz, con 3200 muestras por latente (equivalentes a los 133 ms por fotograma). El modelo permite control de personaje mediante una tarjeta de texto en el system prompt y control de voz mediante un clip de referencia de un solo hablante de entre 3 segundos y 3 minutos. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; la model card lo describe explícitamente como modelo base preentrenado para investigación, no como asistente ajustado por instrucciones.

## Capacidades

- Diálogo hablado continuo full-duplex: escucha y habla simultáneamente a 7,5 Hz, sin esperar al final del turno del usuario.
- Generación conjunta de audio y texto en cada fotograma de 133 ms.
- Síntesis de voz condicionada por un clip de referencia (clonación de voz con consentimiento y derechos sobre la voz).
- Control de personaje mediante una tarjeta de texto con formato fijo en el system prompt.
- Multilingüismo en nueve idiomas: en, es, pt, de, fr, zh, ja, ru, ko.
- Generación de texto integrada en el bucle de diálogo (el backbone es un modelo de lenguaje de texto).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio de entrada más allá del flujo conversacional.

## Casos de uso

- Atención al cliente telefónica: el modelo puede mantener una conversación de voz continua con solapamiento natural entre hablante y agente, reduciendo la sensación de latencia típica de los sistemas por turnos. Adecuado para centralitas y líneas de soporte donde la naturalidad importa.
- Asistentes de voz embebidos en aplicaciones de escritorio: con la implementación MLX y la app nativa de macOS del repositorio, se puede integrar un asistente conversacional local que escucha y responde en tiempo real.
- Investigación en interacción humano-máquina: sirve como base para estudiar diálogo full-duplex, sincronización de turnos y solapamiento conversacional en un entorno reproducible con pesos abiertos.
- Prototipos de personajes virtuales o compañeros conversacionales: la tarjeta de personaje y el clip de voz de referencia permiten definir personalidad y timbre sin reentrenar el modelo.
- Evaluación de clonación de voz y síntesis condicionada: útil para experimentos controlados sobre calidad y similitud de voz con clips de referencia de 3 segundos a 3 minutos.
- Demostraciones multilingües de voz: al cubrir nueve idiomas, permite construir demos de conversación hablada en español, portugués, alemán, francés, chino, japonés, ruso y coreano con un único checkpoint.
- Servicio de inferencia con vLLM-Omni: el plugin del repositorio permite desplegar el modelo en un servidor con GPU NVIDIA para experimentación a mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB de memoria GPU según la model card, con pesos en bfloat16.
- GPU recomendadas: NVIDIA con al menos 12 GB de VRAM para el servidor de referencia; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe en GPU de consumo con 12 GB o más de VRAM (por ejemplo, gamas RTX xx70/xx80 con 12-16 GB), aunque no se confirma oficialmente ningún modelo concreto.
- Opciones de despliegue: servidor PyTorch incluido en el repositorio (`python -m haru.server`), implementación MLX con app nativa de macOS y plugin para vLLM-Omni.
- Latencia: el diseño apunta a baja latencia con fotogramas de 133 ms; se recomienda audio por cable, ya que Bluetooth añade 100 ms o más.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haru-4B | 5,27 mil millones | No disponible | Audio full-duplex + texto | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (diálogo hablado full-duplex con pesos abiertos) en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Es un modelo base preentrenado para investigación: no es una fuente fiable de datos y no sigue instrucciones como un asistente ajustado.
- Riesgo de alucinación en el contenido textual generado, especialmente en consultas factuales.
- Puede imitar la voz de un clip de referencia; solo debe usarse con voces sobre las que se tengan derechos y con consentimiento del hablante.
- No se documentan sesgos conocidos, pero al ser un modelo multilingüe entrenado con datos no especificados, cabe esperar sesgos lingüísticos y culturales no caracterizados.
- La longitud de contexto no está publicada, lo que limita la planificación de conversaciones largas.
- No se documentan mecanismos de seguridad, moderación ni filtrado de contenido.
- La latencia depende del hardware y del audio: dispositivos Bluetooth añaden 100 ms o más, lo que puede degradar la experiencia full-duplex.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el uso de voces clonadas y el cumplimiento normativo sobre síntesis de voz son responsabilidad del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/tvt76697/Haru-4B-codex
- Repositorio de código: https://github.com/higurashi-ai/Haru
- Blog técnico: https://blog.higurashi.ai/melte/haru4b/
- Blog técnico en japonés: https://blog.higurashi.ai/melte/haru4b-ja/
