# Sorbett/VoiceMem-Jev

## Resumen

VoiceMem-Jev es un modelo clasificador de texto desarrollado por Sorbett que decide la profundidad de razonamiento (`ordinary` o `deep`) para un turno de conversación de voz. Combina la transcripción actual de ASR, el historial reciente de diálogo y observaciones opcionales del estado del habla (probabilidad de fin de turno, duración del silencio y duración del tramo con voz) para devolver una etiqueta y sus probabilidades.

Se distribuye en tres tamaños: S (110,1 M de parámetros), M (140,8 M) y L (307,5 M), con pesos en safetensors FP32 para CUDA y en ONNX (dinámico INT8 y FP32) para CPU. Está construido sobre los encoders multilingües `jhu-clsp/mmBERT-small` y `jhu-clsp/mmBERT-base`, soporta inglés y chino, y se publica bajo licencia Apache 2.0.

Su relevancia actual radica en que permite enrutar dinámicamente entre respuestas rápidas y respuestas con razonamiento profundo en agentes de voz, reduciendo coste y latencia sin sacrificar calidad en los turnos que realmente lo requieren. En la evaluación publicada, la variante S INT8 ONNX alcanza 488/500 aciertos y un Macro F1 de 0,964, frente a los 393/500 y 0,651 del router histórico Qwen3-0.6B de Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (mmBERT) con clasificador personalizado que fusiona representaciones de texto, historial y estado del habla |
| Parametros totales | 110,1 M (S), 140,8 M (M), 307,5 M (L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens por entrada de encoder; historial de los últimos 4 mensajes con hasta 128 caracteres del inicio y del final de cada uno |
| Tipos de cuantizacion | FP32 (safetensors y ONNX) e INT8 dinámico (ONNX) |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (CUDA, FP32) y ONNX (CPU, INT8 dinámico y FP32) |

## Arquitectura y entrenamiento

VoiceMem-Jev codifica por separado la transcripción actual y el diálogo reciente mediante encoders derivados de mmBERT. El clasificador combina ambas representaciones, su interacción elemento a elemento, los valores del estado del habla y máscaras de valores ausentes, de modo que el modelo distingue observaciones no disponibles de ceros observados. La variante S conserva seis capas de encoder; la L se inicializa desde `mmBERT-base` y las S y M parten de una versión anterior de VoiceMem-Jev.

El entrenamiento consta de dos épocas con entropía cruzada seguidas de cuatro épocas de RLCD (Reinforcement Learning from Calibrated Decisions). La supervisión combina distribuciones de un profesor Qwen3.8-27B con anotaciones de política de tarea. La calibración y la validación usan particiones separadas, y la adaptación RLCD sigue la implementación pública de Laya. El umbral y la temperatura de decisión se aplican en tiempo de ejecución desde `depth_encoder.json`.

## Capacidades

- Clasificación binaria de profundidad de razonamiento (`ordinary` o `deep`) con probabilidades `p_ordinary` y `p_deep`.
- Procesamiento conjunto de transcripción ASR actual e historial de conversación multi-turno.
- Integración de observaciones de estado del habla: probabilidad de fin de turno, duración del silencio y duración del tramo con voz.
- Manejo explícito de valores ausentes mediante máscaras, sin confundirlos con ceros.
- Soporte bilingüe inglés y chino.
- Ejecución en CPU mediante ONNX Runtime (NumPy y Tokenizers) y en GPU mediante backend eager con safetensors.
- Integración con VoiceMem Studio como adaptador de router, con gestión de planificación, cancelación, caché y admisión de dispositivos.
- No realiza generación de texto, tool calling, razonamiento multi-paso ni visión: el host aporta ASR, detección de turno, recuperación de memoria, respuestas y síntesis de voz.

## Casos de uso

- Enrutamiento de profundidad en agentes de voz: el modelo decide si un turno requiere razonamiento profundo o una respuesta ordinaria, permitiendo que el sistema reserve el modelo grande solo para consultas complejas y reduzca latencia y coste en el resto.
- Asistentes de atención al cliente bilingües: con soporte de inglés y chino, puede clasificar consultas de banca o soporte técnico y activar respuestas detalladas únicamente cuando el usuario plantea comparaciones o decisiones complejas.
- Integración en pipelines de voz en tiempo real: al aceptar observaciones de fin de turno y silencio, el router puede tomar decisiones informadas por el estado acústico de la conversación sin esperar a que el usuario termine de hablar.
- Despliegue en dispositivos sin GPU: la variante S INT8 ONNX (110,1 M) permite ejecutar el enrutamiento en CPU con un runtime ligero basado en ONNX Runtime, NumPy y Tokenizers.
- Sistemas de memoria conversacional: combinado con recuperación de memoria, el router decide cuándo recuperar y razonar sobre información histórica frente a responder de forma directa.
- Evaluación y monitorización de calidad de diálogo: las probabilidades devueltas permiten auditar decisiones de enrutamiento y ajustar umbrales por despliegue mediante `depth_encoder.json`.
- Investigación en enrutamiento adaptativo: el modelo sirve como componente reproducible para estudiar políticas de profundidad de razonamiento en agentes de voz con conjuntos de evaluación públicos.

## Benchmarks y rendimiento

Evaluación sobre 500 grabaciones humanas únicas (unos 114 minutos): 200 tareas estructuradas, 200 peticiones naturales en inglés y 100 peticiones de banca en chino. Se usa la transcripción ASR real y etiquetas de política o del profesor, con una segunda revisión de política sobre un subconjunto.

| Modelo | Correctos | Macro F1 | Falsos deep | Deep omitidos |
|---|---:|---:|---:|---:|
| Router histórico Qwen3-0.6B Studio | 393/500 | 0,651 | 39 | 68 |
| Jev S INT8 ONNX | 488/500 | 0,964 | 1 | 11 |
| Jev M CUDA | 486/500 | 0,958 | 5 | 9 |
| Jev L CUDA | 486/500 | 0,959 | 9 | 5 |

La mayor parte de la mejora proviene de las tareas estructuradas; la variante M obtuvo 186/200 en peticiones naturales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: las variantes CUDA en FP32 ocupan aproximadamente 0,44 GB (S, 110,1 M), 0,56 GB (M, 140,8 M) y 1,23 GB (L, 307,5 M) solo en pesos, más el overhead de activaciones y runtime.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM para la variante L en FP32; las variantes S y M caben en GPUs de gama baja.
- Cabe en GPU de consumo: sí, en cualquier RTX con soporte CUDA, incluidas RTX 3060, 4060 y 4090.
- Opciones de despliegue: backend eager con safetensors para CUDA, ONNX Runtime para CPU (INT8 dinámico o FP32), runtime Python propio (`voicemem_jev`) e integración como adaptador en VoiceMem Studio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (evaluación Jev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoiceMem-Jev S | 110,1 M | 384 tokens por encoder | 488/500, Macro F1 0,964 | Apache 2.0 | Hugging Face, ONNX y safetensors |
| VoiceMem-Jev M | 140,8 M | 384 tokens por encoder | 486/500, Macro F1 0,958 | Apache 2.0 | Hugging Face, safetensors |
| VoiceMem-Jev L | 307,5 M | 384 tokens por encoder | 486/500, Macro F1 0,959 | Apache 2.0 | Hugging Face, safetensors |
| Router histórico Qwen3-0.6B Studio | 0,6 B | No disponible | 393/500, Macro F1 0,651 | No disponible | Integrado en VoiceMem Studio |

No se dispone de comparativas con otros clasificadores de enrutamiento de profundidad de razonamiento en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo clasifica la profundidad de razonamiento; no genera respuestas ni ejecuta herramientas. El host debe aportar ASR, detección de turno, memoria, generación y síntesis.
- El contexto por encoder está limitado a 384 tokens y el historial a los últimos 4 mensajes con 128 caracteres del inicio y del final de cada uno, lo que puede perder información en conversaciones muy largas.
- Solo soporta inglés y chino; no hay evaluación publicada en otros idiomas.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de errores de clasificación: en la evaluación se observan falsos deep (hasta 9 en la variante L) y deep omitidos (hasta 11 en la variante S).
- El checkpoint mantiene una marca de despliegue experimental: la integración en Studio requiere `allow_prototype=true` de forma explícita.
- Debe usarse el mismo revision de pesos, tokenizador, metadatos y runtime Python; mezclar revisiones puede producir resultados inconsistentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base mmBERT y el profesor Qwen3.8-27B tienen sus propias condiciones que conviene revisar antes de producción.
- No se han publicado datos de sesgo, robustez ante ruido ASR extremo ni latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Sorbett/VoiceMem-Jev
- Revisión anterior del release: https://huggingface.co/Sorbett/VoiceMem-Jev/tree/57e65f37f34b922a847a538e95b1042e08769f82
- Implementación pública de Laya (RLCD): https://github.com/NandhaKishorM/laya/tree/80a1da1fa5448ea12163f4d977935625a0aea670
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
