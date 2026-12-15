# zhonglike/ZLAIM-Chat-0.6B-V1-GGUF

## Resumen

ZLAIM-Chat-0.6B-V1-GGUF es la version cuantizada en formato GGUF del modelo de conversacion ZLAIM-Chat-0.6B-V1, un ajuste fino por SFT de Qwen/Qwen3-0.6B orientado a chat en chino. Lo publica el usuario zhonglike y esta pensado para ejecutarse en local con llama.cpp o LM Studio en equipos modestos, incluidos moviles o maquinas sin GPU dedicada. El modelo base tiene 596.049.920 parametros y una ventana de contexto que no se detalla en la informacion disponible, aunque hereda la arquitectura de Qwen3-0.6B.

El autor declara explicitamente que no se trata de pesos entrenados desde cero, sino de un ajuste fino supervisado sobre Qwen3-0.6B con unos 43.600 ejemplos filtrados por licencia (COIG, oasst2, smol-smoltalk, tulu-3-sft-mixture y un dataset de destilacion de DeepSeek-R1, mas 228 semillas propias de personalidad). El entrenamiento se detuvo por limite de tiempo en 395 pasos (aproximadamente 0,16 epocas) sobre una Tesla T4, con perdida descendiendo de 1,84 a 1,53.

Es relevante ahora como ejemplo de modelo pequeno de chat en chino con licencia Apache-2.0 y distribucion en GGUF lista para consumo, aunque el propio autor lo etiqueta como version preliminar (V1) con capacidades limitadas y un rendimiento debil en tareas de comprension de humor o jerga de internet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-0.6B, no se detalla variante concreta) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (version safetensors en el repo zhonglike/ZLAIM-Chat-0.6B-V1) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6B parametros bajo licencia Apache-2.0. Sobre esa base se aplica un ajuste fino supervisado (SFT) de parametros completos. El conjunto de datos ronda los 43.600 ejemplos y proviene de fuentes verificadas por licencia: BAAI/COIG (Apache-2.0), OpenAssistant/oasst2 (Apache-2.0), HuggingFaceTB/smol-smoltalk (Apache-2.0), allenai/tulu-3-sft-mixture (ODC-BY, con filtrado de salidas de GPT y subconjuntos no comerciales) y Congliu/Chinese-DeepSeek-R1-Distill-data-110k-SFT (Apache-2.0, con profesor DeepSeek-R1 bajo licencia MIT). Se anaden 228 semillas propias de personalidad y memes con sobremuestreo. El autor indica que no se uso destilacion de salidas de modelos cerrados.

El entrenamiento se ejecuto en una Tesla T4 y se interrumpio a los 395 pasos (aproximadamente 0,16 epocas de las 3 planificadas) por un limite de tiempo, con la perdida bajando de 1,84 a 1,53. No se mencionan tecnicas de RLHF, DPO ni innovaciones de decodificacion especulativa. La model card advierte de que las respuestas pueden incluir un prefijo vacio de etiquetas think heredado del formato del modelo base.

## Capacidades

- Generacion de texto y conversacion multiturno en chino, con soporte secundario de ingles.
- Conversacion cotidiana y acompanamiento emocional como caso principal declarado.
- Seguimiento de instrucciones simples.
- Identidad propia configurada como ZLAIM mediante datos de personalidad.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito.
- Comprension de jerga y memes de internet debil: 55 de 109 aciertos (50,5%) en un test de opcion multiple de memes chinos.

## Casos de uso

- Chat de acompanamiento en chino en local: el modelo esta ajustado con datos de conversacion cotidiana y semillas de personalidad, por lo que puede sostener dialogos informales en un portatil o movil mediante llama.cpp sin depender de la nube.
- Prototipado de asistentes conversacionales en chino: util como primer paso para validar interfaces de chat antes de invertir en modelos mayores, dado su bajo coste de ejecucion (CPU a 21-30 tokens por segundo).
- Aplicaciones de escritorio o moviles offline: la cuantizacion Q4_K_M ocupa unos 397 MB, lo que permite empaquetarlo en apps sin conexion con requisitos de memoria reducidos.
- Educacion y demostraciones de ajuste fino: sirve como ejemplo reproducible de SFT sobre un modelo base Apache-2.0 con trazabilidad de licencias en el dataset.
- Generacion de respuestas cortas y plantillas en chino: para tareas de texto breve donde no se requiera precision factual ni conocimiento actualizado.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece Q4_K_M y Q8_0 con hashes SHA-256, util para medir el impacto de la cuantizacion en calidad y velocidad en un modelo pequeno.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Test de memes chinos (opcion multiple) | 55/109 (50,5%) | Evaluacion propia reportada por el autor |
| Perdida de entrenamiento | 1,84 -> 1,53 | Tras 395 pasos, 0,16 epocas |
| Velocidad en CPU (llama-cli) | ~30 t/s con Q4_K_M, ~21 t/s con Q8_0 | Prueba de humo del autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ocupa 396.704.704 bytes (~378 MiB) y Q8_0 ocupa 639.446.976 bytes (~610 MiB); la inferencia completa cabe comodamente en menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; el autor valida la ejecucion en CPU. Cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en CPU y dispositivos moviles.
- Opciones de despliegue: llama.cpp (llama-cli con -ngl 99), LM Studio, y cualquier runtime compatible con GGUF.
- Latencia y throughput: aproximadamente 30 tokens por segundo con Q4_K_M y 21 tokens por segundo con Q8_0 en CPU, segun la prueba de humo del autor; no se reportan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZLAIM-Chat-0.6B-V1-GGUF | 596M | no disponible | Apache-2.0 | GGUF | Ajuste fino de Qwen3-0.6B, chat en chino, V1 preliminar |
| Qwen/Qwen3-0.6B | 596M | no disponible | Apache-2.0 | safetensors, GGUF (comunidad) | Modelo base original, mas general y con soporte multilingue amplio |
| Qwen2.5-0.5B-Instruct | ~494M | 32K (segun documentacion de Qwen2.5) | Apache-2.0 | safetensors, GGUF | Alternativa oficial de Qwen para chat en tamano similar |

La comparativa se limita a estos modelos por ser los mas directamente relacionados con la base y el tamano; no se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Version preliminar (V1): el entrenamiento se interrumpio a 0,16 epocas, por lo que el ajuste esta incompleto respecto al plan de 3 epocas.
- Comprension de jerga y humor muy debil (50,5% en el test de memes) y tendencia a respuestas didacticas en preguntas humoristicas.
- Riesgo de alucinacion: el autor reconoce que el modelo inventa informacion en tiempo real (por ejemplo, el tiempo meteorologico) al no disponer de recuperacion.
- Puede emitir prefijos vacios de etiquetas think heredados de Qwen3, lo que requiere limpieza en postprocesado.
- Capacidades limitadas a conversacion cotidiana e instrucciones simples; no hay soporte documentado de tool calling, agentes ni razonamiento avanzado.
- Cobertura linguistica centrada en chino; el ingles es secundario y no se garantiza calidad.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor advierte de que el filtrado de licencias del dataset debe respetarse si se redistribuye o reentrena.
- No se especifica la longitud de contexto efectiva, lo que dificulta planificar conversaciones largas en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zhonglike/ZLAIM-Chat-0.6B-V1-GGUF
- Repositorio safetensors: https://huggingface.co/zhonglike/ZLAIM-Chat-0.6B-V1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Pagina de publicacion: https://zhonglike.tech/zlaim/
- Repositorio GitHub: https://github.com/zhonglike/zlaim
- Binarios de llama.cpp (referenciados en la model card): https://github.com/ggml-org/llama.cpp/releases
