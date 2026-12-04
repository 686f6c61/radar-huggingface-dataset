# SusanHill/zils-lite-ex6

## Resumen

zils-lite-ex6 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-0.8B, publicado por el usuario SusanHill bajo licencia Apache-2.0. El modelo se presenta como un "cuerpo soup d3-lite" (una mezcla de adaptadores o checkpoints) especializado en tareas de decisión: tool calling, razonamiento, clasificación de emociones e ironía, inferencia de lenguaje natural y recuperación de información. Con 852.985.920 parámetros (aproximadamente 0,85 mil millones), se posiciona como un modelo compacto orientado a la toma de decisiones estructuradas más que a la generación creativa de texto.

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer denso de la familia Qwen, y se distribuye en formato safetensors con código personalizado (custom_code), lo que implica que requiere confiar en implementaciones de modelado no estándar para su carga. El repositorio ocupa 1,7 GB y acumula 27 descargas con 0 likes en el momento de la consulta, lo que sugiere una adopción muy temprana o limitada.

La relevancia de este modelo radica en su enfoque: en lugar de competir en capacidades generativas generales, se entrena sobre conjuntos de datos de decisión (Glaive para tool calling, SIQA/PIQA/CSQA/GSM8K/BIG-bench para razonamiento, 20 Newsgroups/Banking77/QNLI/CLINC para recuperación). Esto lo hace potencialmente útil para pipelines de clasificación, enrutamiento y agentes ligeros donde el coste computacional es crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-0.8B, tag qwen3_5) |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,85 mil millones de parámetros. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) sobre lo que el autor denomina "d3-lite soup", es decir, una mezcla de checkpoints o adaptadores previos. El entrenamiento utiliza ítems de decisión del split de entrenamiento público, abarcando tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), tareas artísticas (emotion, irony, sarcasm, sentiment), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación (20 Newsgroups, Banking77, QNLI, CLINC).

No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO. La presencia de la etiqueta custom_code indica que el modelo requiere código de modelado personalizado para su carga, probablemente debido a modificaciones en la cabeza de clasificación o en el flujo de decisión. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Tool calling / function calling: entrenado explícitamente con el dataset Glaive para invocar herramientas y estructurar llamadas a funciones.
- Razonamiento de sentido común: ajustado sobre SIQA, PIQA, CSQA y BIG-bench, lo que cubre preguntas de sentido común, física intuitiva y razonamiento social.
- Razonamiento matemático básico: incluye GSM8K en el entrenamiento, orientado a problemas aritméticos de varios pasos.
- Clasificación de emociones, ironía, sarcasmo y sentimiento: tareas de análisis afectivo y pragmático.
- Inferencia de lenguaje natural: MNLI, ANLI, RTE y STS-B para entailment, contradicción y similitud semántica.
- Recuperación y clasificación de intenciones: 20 Newsgroups, Banking77, QNLI y CLINC para enrutamiento de consultas y clasificación de dominios.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo puede clasificar la intención del usuario (CLINC, Banking77) y decidir si debe escalar a un agente humano o invocar una herramienta, gracias a su entrenamiento en clasificación de intenciones y tool calling.
- Agentes ligeros de function calling: integrado en un orquestador, el modelo puede seleccionar y estructurar llamadas a APIs (Glaive) con un coste computacional bajo, adecuado para despliegues en CPU o GPU de gama baja.
- Análisis de sentimiento y detección de ironía en redes sociales: su ajuste en emotion, irony, sarcasm y sentiment lo hace útil para monitorización de reputación de marca o moderación de contenido.
- Clasificación de documentos y noticias: con 20 Newsgroups y QNLI, puede etiquetar tickets, correos o artículos por temática y determinar si un documento responde a una consulta dada.
- Razonamiento de sentido común en asistentes educativos: SIQA, PIQA y CSQA permiten responder preguntas de comprensión social y física en entornos de aprendizaje automatizado.
- Resolución de problemas aritméticos simples en pipelines de validación: GSM8K le permite verificar cálculos en facturación o formularios, aunque con las limitaciones de un modelo de 0,85B.
- Filtrado y priorización de tickets en soporte técnico: combinando entailment (MNLI, RTE) y clasificación de intenciones, puede asignar prioridad y equipo a cada incidencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 2 y 3 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits, aproximadamente 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) puede ejecutar el modelo en FP16; para cuantización 4 bits basta con 2 GB.
- GPU de datacenter: A100, H100 o L4 no son necesarias para inferencia, pero pueden usarse para lotes grandes o fine-tuning adicional.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: llama.cpp y Ollama si se genera un GGUF a partir de los pesos (no incluido en el repo); vLLM y TGI requerirían soporte para el custom_code, lo que puede no estar disponible de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| zils-lite-ex6 | 0,85B | No disponible | Apache-2.0 | Ajuste LoRA especializado en decisión y tool calling |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | Apache-2.0 | Modelo generalista sin ajuste específico |
| Qwen2.5-0.5B | 0,5B | 32k (típico en la familia) | Apache-2.0 | Alternativa más pequeña de la misma familia |
| SmolLM2-1.7B | 1,7B | 8k (típico) | Apache-2.0 | Modelo compacto generalista con buen rendimiento en razonamiento básico |

La comparativa se limita a características estructurales; no hay datos de benchmarks publicados para zils-lite-ex6 que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datasets públicos como Glaive y BIG-bench, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: presente como en cualquier modelo de 0,85B; su especialización en decisión no elimina la generación de respuestas plausibles pero incorrectas.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni los idiomas soportados; el uso en producción multilingüe requiere validación previa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el custom_code y la dependencia del modelo base Qwen3.5-0.8B deben cumplir también con las condiciones de dicho modelo base.
- Caveat para producción: la etiqueta custom_code implica que la carga estándar con transformers puede fallar sin el código personalizado del autor; es necesario revisar y confiar en dicho código antes de desplegar.
- Madurez: 27 descargas y 0 likes indican un modelo muy reciente o poco validado por la comunidad; no hay evidencia de evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-lite-ex6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset Glaive (referencia de tool calling): no disponible en la informacion proporcionada
- Paper de Qwen3.5: no disponible en la informacion proporcionada
- Repositorio de llama.cpp (para conversión a GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
