# VkrntD/hindi-collections-call-checker

## Resumen

Hindi collections call checker es un modelo de audio a texto especializado en el análisis de llamadas de recuperación de deudas en hindi y hinglish. Lo desarrolla Mnemio AI para un cliente del sector financiero indio y lo publica en abierto bajo licencia Apache 2.0. Se trata de un ajuste fino del modelo multimodal Gemma 4 E2B de Google, convertido a formato MLX para su ejecución local en Apple silicon, con un total de 4.935.753.283 parámetros y un único fichero de pesos de 3,4 GB en cuantización de 4 bits.

El modelo resuelve un problema regulatorio concreto: las directrices de enmienda del Banco de Reserva de la India (RBI) sobre recuperación de préstamos, que entran en vigor el 1 de enero de 2027, obligan a los prestamistas a grabar y registrar todas las llamadas de cobro, informar al prestatario de que la conversación se graba y evitar siete métodos considerados abusivos. Escuchar miles de grabaciones diarias es inviable manualmente, de modo que este modelo actúa como filtro automático que transcribe y clasifica cada llamada, generando un informe JSON con las posibles infracciones y la frase exacta del agente que las evidencia.

La relevancia del modelo radica en su enfoque vertical: no es un asistente conversacional general, sino un clasificador de cumplimiento normativo entrenado sobre 3.300 llamadas reales, con un 96 % de acierto en la ordenación de llamadas según la model card. Su ejecución completamente local (sin salida de audio de la máquina) responde a los requisitos de confidencialidad del sector bancario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B), ajuste fino para audio-text-to-text |
| Parametros totales | 4.935.753.283 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (version principal); 16 bits (version bf16 separada) |
| Idiomas soportados | hindi (hi), ingles (en); incluye hinglish en el dominio de entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B, un modelo multimodal de Google que procesa audio y texto, y se ajusta mediante fine-tuning supervisado sobre 3.300 llamadas de recuperación de deudas en hindi y hinglish. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición exacta del dataset más allá del dominio declarado (llamadas de cobro bancario en India). Tampoco se documenta si se aplicaron técnicas de RLHF o DPO; la model card únicamente menciona el ajuste fino sobre las llamadas.

La innovación principal no es arquitectónica sino de aplicación: el modelo se entrena con un prompt exacto que le pide extraer un JSON estructurado con campos como `answered_by`, `recording_disclosed`, `violations` (siete tipos de métodos abusivos con cita textual), `promise_to_pay`, `hardship`, `dispute` y `callback_time`. El script `check_call.py` segmenta la grabación en clips de 30 segundos o menos, invoca el modelo con ese prompt y añade comprobaciones derivadas del registro de llamadas del prestamista (horario, número de llamadas del día). La versión cuantizada a 4 bits ocupa 3,4 GB y requiere menos de 5 GB de memoria; la versión bf16 ocupa 9,9 GB y unos 13 GB de memoria.

## Capacidades

- Clasificación de llamadas de cobro: detecta siete tipos de métodos abusivos (`threat_violence`, `shaming_threat`, `abusive_language`, `false_claim`, `third_party_disclosure`, `persistent_calling`, `insensitive_to_crisis`), cada uno con la frase del agente como evidencia.
- Verificación de aviso de grabación: determina si el agente informó al prestatario de que la llamada se grababa.
- Identificación del interlocutor: distingue si respondió el prestatario u otra persona.
- Extracción de compromisos de pago: captura importe y fecha prometidos por el prestatario.
- Detección de dificultades y disputas: identifica situaciones de hardship (por ejemplo, médicas) y disputas sobre la deuda.
- Registro de petición de devolución de llamada: extrae la hora solicitada por el prestatario.
- Procesamiento de audio en hindi y hinglish, con salida en JSON estructurado.
- Ejecución local en Apple silicon mediante MLX, sin envío de audio a servidores externos.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso más allá del pipeline de clasificación descrito.

## Casos de uso

- Auditoría de cumplimiento normativo: el modelo procesa las grabaciones diarias de un prestamista y genera informes JSON con las infracciones detectadas, de modo que el equipo de compliance revisa únicamente las llamadas marcadas como `needs_review`, en lugar de escuchar miles de grabaciones.
- Detección de lenguaje abusivo en tiempo casi real: con un tiempo de inferencia de unos 2 segundos por llamada en un Apple M5 Pro, el modelo puede integrarse en un flujo post-llamada que marque automáticamente las conversaciones con amenazas o humillaciones para revisión humana inmediata.
- Verificación del aviso de grabación: el campo `recording_disclosed` permite comprobar de forma sistemática si los agentes comunican al prestatario que la llamada se graba, requisito explícito de las directrices del RBI.
- Control de terceras personas: el campo `answered_by` y la detección de `third_party_disclosure` permiten identificar llamadas en las que se discutieron las deudas con personas distintas del prestatario o avalista, lo que constituye una infracción.
- Seguimiento de compromisos de pago: la extracción de `promise_to_pay` (importe y fecha) alimenta sistemas de gestión de cobros que programan recordatorios y verifican el cumplimiento de lo prometido.
- Detección de insensibilidad ante crisis: el campo `hardship` y la infracción `insensitive_to_crisis` permiten identificar llamadas en las que el agente ignoró una emergencia médica o un fallecimiento, supuesto que las directrices prohíben expresamente.
- Supervisión de agencias de recuperación externas: el prestamista puede auditar las llamadas de sus agencias con un modelo que corre localmente, sin compartir grabaciones con terceros, y usar los informes para exigir responsabilidades contractuales.

## Benchmarks y rendimiento

La model card indica que el modelo acierta en la ordenación del 96 % de las llamadas sobre 1.000 llamadas de validación reservadas, tanto en la versión cuantizada a 4 bits como en la versión bf16. No se detallan métricas por campo (precisión, recall, F1) ni resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a esta tarea especializada.

| Metrica | Version 4 bits | Version bf16 |
|---|---|---|
| Llamadas ordenadas correctamente | 96 % | 96 % |
| Memoria requerida | menos de 5 GB | unos 13 GB |
| Tamano del fichero | 3,4 GB | 9,9 GB |
| Tiempo por llamada | unos 2 s (Apple M5 Pro) | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: menos de 5 GB para la versión cuantizada a 4 bits; unos 13 GB para la versión bf16.
- GPU recomendadas: Apple silicon (M5 Pro citado en la model card con unos 2 segundos por llamada). No se documentan requisitos para GPU NVIDIA o AMD; la versión bf16 se ofrece para convertir el modelo a otros formatos, por ejemplo para servidores Linux.
- Cabe en GPU de consumo: la versión de 4 bits está pensada para Macs con Apple silicon; no se especifica compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: MLX (librería `mlx-vlm`), con el script `check_call.py` incluido en el repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 2 segundos por llamada en un Apple M5 Pro con la versión cuantizada; no se dispone de datos de throughput para otros hardware.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (clasificación de cumplimiento en llamadas de cobro en hindi). Como referencia del modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hindi collections call checker | 4.935.753.283 | no disponible | Clasificacion de llamadas de cobro (audio-text-to-text) | Apache 2.0 | Hugging Face, formato MLX |
| google/gemma-4-E2B-it | no disponible en la informacion | no disponible | Modelo multimodal general | no disponible en la informacion | Hugging Face |
| Version bf16 del mismo modelo | 4.935.753.283 | no disponible | Igual, sin cuantizar | Apache 2.0 | Hugging Face |

No se conocen alternativas públicas especializadas en esta tarea con las que establecer una comparación directa.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está entrenado exclusivamente para llamadas de recuperación de deudas en hindi y hinglish; su comportamiento fuera de ese dominio no está documentado.
- Idiomas limitados: solo hindi e inglés (con hinglish); no se garantiza un rendimiento adecuado en otras lenguas de la India.
- Riesgo de alucinación en la extracción de campos: el JSON generado puede contener citas o importes incorrectos, por lo que la model card recomienda revisión humana de las llamadas marcadas.
- Dependencia de la plataforma: la versión principal está en formato MLX y requiere Apple silicon; el despliegue en servidores Linux exige convertir la versión bf16 a otro formato, un proceso no documentado en detalle.
- El modelo no sustituye al asesoramiento jurídico: la propia model card advierte de que no constituye asesoramiento legal y que cada prestamista debe leer las directrices aplicables a su tipo de entidad.
- Las comprobaciones de horario y número de llamadas no las realiza el modelo, sino el script a partir del registro de llamadas del prestamista; errores en ese registro producen informes incorrectos.
- No se documentan sesgos específicos más allá de los inherentes al dataset de 3.300 llamadas de un cliente concreto, lo que puede limitar la generalización a otros prestamistas, acentos o dialectos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con la advertencia de que los resultados deben validarse antes de tomar decisiones disciplinarias o legales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VkrntD/hindi-collections-call-checker
- Versión bf16: https://huggingface.co/VkrntD/hindi-collections-call-checker-bf16
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Blog de Mnemio AI: https://mnemio.ai/blog/ai-loan-recovery-call-checker
- Sitio de Mnemio AI: https://mnemio.ai
- Librería MLX: https://github.com/ml-explore/mlx
- Directriz del RBI para bancos comerciales: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13665&Mode=0
- Directriz del RBI para NBFC: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13672&Mode=0
