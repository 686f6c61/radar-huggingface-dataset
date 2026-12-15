# Younicorn/Medical-Whisper-Large-v3-CT2

## Resumen

Medical-Whisper-Large-v3-CT2 es una conversión a CTranslate2 del modelo de reconocimiento automático del habla Na0s/Medical-Whisper-Large-v3, un fine-tuning de Whisper Large v3 orientado al dominio médico. Lo publica el usuario Younicorn y su propósito es ofrecer el modelo en un formato optimizado para inferencia con la librería CTranslate2, que permite ejecutar el modelo en GPU CUDA o en CPU con distintos niveles de cuantización seleccionables en el momento de la carga.

El repositorio almacena dos variantes de precisión: `float16/` (3.090 MB) e `int8_float16/` (1.554 MB), de modo que el usuario puede elegir entre mayor fidelidad numérica o menor huella de memoria y descarga. La carpeta `float16/` admite carga como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este último para CPUs Intel); la carpeta `int8_float16/` ocupa la mitad y carga como tipos int8.

Es relevante para desarrolladores que necesiten transcripción de audio en entornos médicos con requisitos de rendimiento y despliegue controlados, ya que CTranslate2 reduce la latencia y el consumo de memoria frente a una ejecución estándar de Whisper, y la licencia Apache 2.0 facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper Large v3 (transformer encoder-decoder para reconocimiento automático del habla), convertido a CTranslate2 |
| Parámetros totales | no disponible (el modelo base Whisper Large v3 tiene aproximadamente 1.550 millones, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper, no confirmado en la información proporcionada) |
| Tipos de cuantización | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversión de formato, no un entrenamiento nuevo. Parte de Na0s/Medical-Whisper-Large-v3, un fine-tuning de Whisper Large v3 sobre datos del dominio médico. Whisper es una arquitectura transformer encoder-decoder diseñada para transcripción y traducción de voz, con una ventana de audio de 30 segundos por segmento. La conversión a CTranslate2 reempaqueta los pesos para aprovechar kernels optimizados de inferencia en CPU y CUDA.

No se dispone de información sobre el número de tokens de audio utilizados en el fine-tuning, la composición del dataset médico, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia conversión a CTranslate2 y la selección de tipo de cómputo en la carga.

## Capacidades

- Transcripción automática de voz (ASR) en el dominio médico, heredada del modelo base fine-tuneado.
- Selección de precisión en tiempo de carga: float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16.
- Ejecución en GPU CUDA y en CPU.
- Dos carpetas de pesos con distinto tamaño (3.090 MB y 1.554 MB) para equilibrar fidelidad y recursos.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling, agentes, visión, audio distinto de ASR o modo de razonamiento: no disponibles; el modelo es específicamente de transcripción de voz.

## Casos de uso

- Transcripción de dictados clínicos: el modelo convierte grabaciones de voz de profesionales sanitarios en texto para historiales electrónicos, aprovechando el fine-tuning en dominio médico para vocabulario especializado.
- Documentación de consultas y rondas hospitalarias: permite generar actas automáticas de conversaciones médico-paciente con menor latencia gracias a la ejecución optimizada en CTranslate2.
- Despliegue en entornos con recursos limitados: la variante `int8_float16/` de 1.554 MB permite ejecutar transcripción en servidores CPU o GPUs modestas sin renunciar a un modelo Large v3.
- Integración en pipelines de procesamiento batch: la ejecución en CPU con CTranslate2 facilita procesar grandes volúmenes de grabaciones sin depender de GPU.
- Sistemas de accesibilidad en aplicaciones sanitarias: transcripción en tiempo casi real de consultas para pacientes con dificultades auditivas, usando la variante float16 en GPU CUDA.
- Investigación en NLP clínico: generación de corpus transcritos de audio médico para entrenar o evaluar otros modelos, con licencia Apache 2.0 que permite uso académico y comercial.
- Telemedicina: transcripción de llamadas o videoconsultas para generar resúmenes y registros estructurados, eligiendo la precisión según el hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para la variante `float16/` (3.090 MB de pesos) y aproximadamente 1,5 GB para `int8_float16/` (1.554 MB), más overhead de activaciones y buffers de CTranslate2.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM para float16; GPUs como RTX 3060, RTX 4090, A100 o H100 son compatibles, aunque el modelo no requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, en GPUs consumer con 4 GB o más de VRAM en float16, y en GPUs con 2 GB o más usando int8_float16.
- Opciones de despliegue: CTranslate2 (librería nativa), así como envoltorios que lo soportan como faster-whisper; no se documentan otras opciones en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Medical-Whisper-Large-v3-CT2 | no disponible (base Whisper Large v3) | no disponible | Apache 2.0 | CTranslate2 | Hugging Face, 29 descargas |
| Na0s/Medical-Whisper-Large-v3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Whisper Large v3 (OpenAI) | ~1.550 M (no confirmado aquí) | 30 s de audio (no confirmado aquí) | MIT (no confirmado aquí) | safetensors / múltiples | Amplia disponibilidad |

Los datos de los modelos alternativos no están confirmados en la información proporcionada; la comparativa se limita a señalar la relación de dependencia con el modelo base y la diferencia de formato frente al Whisper original.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda todas las limitaciones del modelo base Na0s/Medical-Whisper-Large-v3, cuyas características de entrenamiento no están documentadas aquí.
- Riesgo de alucinación en transcripción: Whisper puede generar texto plausible en segmentos de silencio o audio ruidoso; en dominio médico esto es especialmente sensible.
- Idiomas soportados no disponibles: no se puede confirmar qué idiomas cubre el fine-tuning médico.
- Sesgos: no se documentan sesgos conocidos, pero al ser un fine-tuning médico podría tener sesgos de dominio y de acento no evaluados.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Na0s/Medical-Whisper-Large-v3, no indicada en la información disponible.
- Repositorio con muy poca tracción (29 descargas, 0 likes) y sin benchmarks publicados: no hay evidencia de calidad validada en producción.
- No es un modelo de propósito general: no soporta generación de texto, código, tool calling ni otras tareas fuera de ASR.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/Medical-Whisper-Large-v3-CT2
- Modelo base: https://huggingface.co/Na0s/Medical-Whisper-Large-v3
