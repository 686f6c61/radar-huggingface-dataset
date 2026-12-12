# PyRin/cohere-transcribe-2.0-nano-lid

## Resumen

Nano LID es un modelo de identificación de idioma hablado (spoken language identification, LID) derivado de Cohere Transcribe 2 Nano, publicado por el usuario independiente PyRin. Clasifica directamente 14 idiomas a partir de audio, sin generar transcripción alguna, devolviendo una distribución de probabilidad sobre un conjunto fijo de etiquetas. Es, por tanto, un derivado comunitario de un modelo ASR de Cohere Labs, no un modelo oficial de la compañía.

El modelo reutiliza la arquitectura FastConformer del modelo base, pero solo entrena la cabeza de clasificación y congela los bloques del encoder que conserva. Con 91,9 millones de parámetros totales y un repositorio de 0,2 GB, está pensado para inferencia local ligera, incluso en CPU, y ofrece dos modos de uso: `detect` para grabaciones completas y `stream` para actualizaciones con marca temporal sobre audio reciente.

Su relevancia práctica está en el enrutamiento previo de audio multilingüe: decidir en qué idioma se habla antes de invocar un ASR, un traductor o un sistema de atención multilingüe, con un coste computacional muy bajo y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de Cohere Transcribe 2 Nano, bloques congelados) con cabeza de clasificación entrenada |
| Parametros totales | 91.947.918 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 0,5, 1, 2 o 4 s; sin contexto de texto |
| Tipos de cuantizacion | FP32 en CPU, BF16 en encoder CUDA; variante Q4 (matrices empaquetadas en grupos de 64, sin kernel 4-bit dedicado) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors 184,0 MB; q4/model.safetensors 49,2 MB) |

## Arquitectura y entrenamiento

El modelo parte de Cohere Transcribe 2 Nano y conserva seis bloques del encoder FastConformer junto con el subsampler de entrada. Solo se entrena la cabeza de clasificación; los bloques retenidos permanecen congelados. El resultado es un clasificador de audio que opera sobre ventanas de 0,5 a 4 segundos y produce una distribución normalizada sobre 14 etiquetas de idioma. No se ha publicado información sobre el volumen de datos de entrenamiento ni sobre el uso de RLHF o DPO; el único conjunto de datos citado es google/fleurs, empleado en la evaluación.

El pipeline de inferencia incluye un preprocesado específico: `detect` lee la grabación completa, promedia canales, remuestrea a 16 kHz y aplica una puerta de energía que retiene tramas de 20 ms por encima del 1 % del RMS de pico. Las tramas retenidas se agrupan en ventanas no solapadas de 2 s por defecto, se rellena la última y se promedian las distribuciones ponderadas por duración sin relleno. En modo streaming, cada evento puntúa de forma independiente la ventana trailing completa, con actualizaciones cada 0,2 s por defecto. La variante Q4 empaqueta matrices seleccionadas en grupos de 4 bits de 64 elementos y las expande al arrancar; no dispone de kernel de inferencia 4-bit dedicado.

## Capacidades

- Identificación de idioma hablado sobre 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino mandarín.
- Modo `detect` para grabaciones completas, con agregación ponderada por duración y salida de `duration` y `retained_seconds`.
- Modo `stream` con eventos temporizados (`start`, `end`, `language`, `probabilities`) y ventanas configurables de 0,5, 1, 2 o 4 s.
- Abstención explícita: silencio total devuelve `reason="silence"` y menos de 0,5 s tras la puerta de energía devuelve `reason="too_short"` en `detect`.
- Ejecución en CPU (FP32) y en CUDA (BF16 en el encoder), con soporte opcional de CUDA Graphs para streams de tamaño fijo.
- No realiza transcripción, traducción, diarización ni detección de cambios de idioma; el llamador controla el suavizado y la detección de cambios.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador de audio, no un modelo generativo.

## Casos de uso

- Enrutamiento previo a ASR multilingüe: el modelo identifica el idioma de cada grabación con `detect` y permite seleccionar el modelo de transcripción o el prompt adecuado, evitando cargar un ASR multilingüe pesado para cada audio.
- Atención al cliente en centros de contacto: integrado en el pipeline de entrada de llamadas, clasifica el idioma en ventanas de 2 s y deriva la llamada al agente o al flujo automatizado correspondiente.
- Moderación y analítica de contenido audiovisual: procesa lotes de vídeos o pódcast y etiqueta el idioma predominante por fragmento, útil para indexación y búsqueda multilingüe.
- Subtitulado y traducción automática: actúa como paso previo para decidir la lengua de destino y el modelo de traducción, con un coste de 91,9 M de parámetros por inferencia.
- Investigación en lingüística computacional: permite medir la evidencia de idioma por ventana temporal en corpus de FLEURS u otros, con salida de probabilidades por etiqueta y métricas de retención de audio.
- Despliegue en dispositivos con recursos limitados: la variante Q4 (49,2 MB) y la ejecución en CPU permiten incorporar LID en entornos sin GPU, como aplicaciones de escritorio o servicios edge.
- Monitorización de streams en directo: el modo `stream` con ventanas de 0,5 s y actualizaciones cada 0,2 s sirve para detectar cambios de idioma en retransmisiones o reuniones, dejando al llamador la lógica de suavizado.

## Benchmarks y rendimiento

La model card reporta resultados top-1 sobre un subconjunto equilibrado y pequeño de Google FLEURS: 32 grabaciones por idioma, 448 grabaciones en total, evaluadas en CUDA sobre una RTX 5080. Ambas variantes se abstuvieron en una grabación del test offline por defecto, contabilizada como incorrecta. No se detallan los valores numéricos por idioma ni la comparación con otros modelos en la información disponible.

| Conjunto | Grabaciones | Métrica | Resultado |
|---|---|---|---|
| Google FLEURS (subconjunto equilibrado) | 448 (32 por idioma) | Top-1 | no disponible (solo se indica que hubo una abstención contada como error) |

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el checkpoint completo ocupa 184,0 MB y la variante Q4 49,2 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 1-2 GB libres.
- GPU recomendadas: cualquier GPU CUDA compatible con BF16; la evaluación se realizó en una RTX 5080. Para CPU, basta con un procesador moderno de 4 hilos (`torch.set_num_threads(4)` en el ejemplo).
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente con soporte BF16; también funciona en CPU en FP32.
- Opciones de despliegue: módulo PyTorch personalizado (`NanoLID`) con el encoder de Transformers; no es compatible con el pipeline estándar de audio-classification de Transformers. Requiere `huggingface-hub>=2.4,<3` y las dependencias de `requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma numérica; el modo streaming emite el primer evento a los 2,0 s con los valores por defecto y actualizaciones cada 0,2 s. El CLI reproduce archivos sin sincronización en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PyRin/cohere-transcribe-2.0-nano-lid | 91,9 M | 14 | ventanas de 0,5-4 s | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas LID de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- La puntuación más alta puede ser engañosa aunque sea muy elevada: idiomas no soportados, música y ruido de fondo también pueden producir una predicción de idioma.
- El agregado de `detect` describe la evidencia global de idioma de la grabación, no estima la fracción de tiempo dedicada a cada idioma.
- En streaming no se aplica ninguna puerta adicional aparte de la comprobación de ventana totalmente silenciosa; se recomienda usar un detector de voz separado cuando sea necesario.
- El modelo no transcribe ni traduce; cualquier uso que requiera texto necesita un ASR adicional.
- Solo se ha evaluado sobre un subconjunto pequeño de FLEURS (32 grabaciones por idioma), por lo que la generalización a dominios, acentos y ruido reales no está caracterizada.
- La variante Q4 no tiene kernel de inferencia 4-bit dedicado: solo reduce el tamaño de descarga y disco, no acelera necesariamente la inferencia.
- Es un derivado comunitario independiente de Cohere y Cohere Labs; no cuenta con el respaldo oficial de la compañía.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo NOTICE y las condiciones del modelo base.
- El código de inferencia se distribuye como script descargable (`nano_lid.py`); la model card recomienda revisarlo antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PyRin/cohere-transcribe-2.0-nano-lid
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- README en japonés: https://huggingface.co/PyRin/cohere-transcribe-2.0-nano-lid/blob/main/README.ja.md
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
- Paper de referencia citado (arXiv 2205.12446): https://arxiv.org/abs/2205.12446
