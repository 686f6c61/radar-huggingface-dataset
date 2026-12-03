# Yuzumi24/Llama-3.1-8B-Lexi-Uncensored-V2

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2 es un ajuste fino (fine-tune) del modelo Llama-3.1-8B-Instruct de Meta, publicado por el usuario Yuzumi24 en Hugging Face. El modelo se presenta como una variante "uncensored" o "sin alineacion", es decir, entrenada para eliminar o reducir los mecanismos de rechazo de peticiones que incorporan los modelos instructivos estandar. El objetivo declarado por el autor es ofrecer respuestas mas "compliant" (obedientes) y "smart" (capaces) que la version anterior, manteniendo la plantilla de chat oficial de Llama 3.1.

Se trata de un modelo denso de aproximadamente 8.030 millones de parametros (8B), con arquitectura transformer decoder-only derivada de Llama 3.1, y una ventana de contexto que hereda de la familia base (128.000 tokens, aunque no se explicita en la model card). Su relevancia practica es limitada y muy especifica: sirve para experimentacion con modelos sin capa de alineacion, investigacion sobre comportamiento de modelos y generacion creativa sin restricciones, pero no es adecuado para produccion orientada a usuarios finales sin una capa de moderacion externa.

El modelo tiene un volumen de uso muy bajo (224 descargas, 0 likes en el momento de la consulta) y una model card escueta que no documenta el dataset de entrenamiento, el proceso de fine-tuning ni los hiperparametros utilizados. Los benchmarks publicados corresponden a evaluaciones del Open LLM Leaderboard sobre el modelo original Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2, no necesariamente sobre esta variante concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.1) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3.1: 128.000 tokens) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; el autor menciona Q4 y Q8 en el contexto de GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). El modelo usa la misma plantilla de chat que Llama 3.1 Instruct, con tokens de sistema obligatorios durante la inferencia, incluso si el mensaje de sistema esta vacio.

El proceso de fine-tuning no esta documentado en la model card: no se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. El autor solo menciona que la V2 es "mas compliant" y "mas inteligente" que la V1, y recomienda un system prompt con instrucciones de razonamiento paso a paso. No se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El autor advierte que la cuantizacion Q4 parece degradar el comportamiento y producir rechazos en algunos casos, atribuyendolo a perdida del fine-tune durante la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno en el formato de chat de Llama 3.1.
- Razonamiento paso a paso si se le instruye mediante system prompt (el autor recomienda pedir razonamiento logico antes de responder).
- Generacion creativa sin restricciones de contenido, incluyendo temas que los modelos alineados suelen rechazar.
- Capacidad de seguir instrucciones en formato instruct (segun el benchmark IFEval reportado).
- Soporte de tool calling / function calling: no documentado en la model card (se heredaria parcialmente de Llama 3.1 Instruct, pero no esta verificado).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (se heredarian las de Llama 3.1, pero no verificadas).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un transformer de 8B sin capa de rechazo, comparando sus respuestas con las de Llama 3.1 Instruct en tareas sensibles.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que aborde temas que los modelos alineados rechazan, con el investigador o escritor como responsable del contenido.
- Pruebas de robustez de sistemas de moderacion: usar el modelo como generador adversarial para evaluar clasificadores de contenido y filtros de seguridad en pipelines propios.
- Experimentacion con cuantizacion: comparar el comportamiento del modelo en F16, Q8 y Q4 para estudiar la degradacion del fine-tune bajo cuantizacion, tal como advierte el autor.
- Asistente personal de uso privado: despliegue local en una sola GPU consumer para tareas de escritura y lluvia de ideas sin restricciones, asumiendo la responsabilidad del contenido generado.
- Fine-tuning posterior o destilacion: usar el modelo como base para experimentos de ajuste adicional, dado que la licencia Llama 3.1 permite ciertos usos derivados.
- Evaluacion comparativa de fine-tunes: incluirlo en estudios que comparan variantes "uncensored" frente a instructivos estandar en benchmarks como IFEval o MMLU-PRO.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (procedentes del Open LLM Leaderboard sobre Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2; no verificados de forma independiente para esta variante):

| Metrica | Valor |
|---|---|
| Avg. | 27,93 |
| IFEval (0-shot) | 77,92 |
| BBH (3-shot) | 29,69 |
| MATH Lvl 5 (4-shot) | 16,92 |
| GPQA (0-shot) | 4,36 |
| MuSR (0-shot) | 7,77 |
| MMLU-PRO (5-shot) | 30,90 |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otras metricas adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en F16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de KV cache; se recomienda al menos 24 GB.
- VRAM estimada en Q8: alrededor de 8-9 GB de pesos, mas overhead; cabe en GPUs de 12-16 GB.
- VRAM estimada en Q4: alrededor de 4,5-5 GB de pesos, mas overhead; cabe en GPUs de 8 GB, aunque el autor advierte de posibles problemas de rechazo en esta cuantizacion.
- GPU recomendadas: A100 40/80 GB o H100 para F16 con contexto largo; RTX 4090 (24 GB) para F16 con contexto moderado; RTX 3090/4080 (16-24 GB) para Q8; RTX 3060/4060 Ti (8-16 GB) para Q4.
- Cabe en GPU consumer: si, en RTX 3060 12 GB o superiores con cuantizacion Q4/Q8; en F16 requiere 24 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), vLLM, llama.cpp/Ollama (si se generan pesos GGUF), endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2 | ~8B | no disponible (heredado 128k) | Llama 3.1 | Fine-tune sin alineacion, benchmarks Open LLM Leaderboard |
| Llama-3.1-8B-Instruct (Meta) | ~8B | 128k | Llama 3.1 | Modelo base alineado, ampliamente documentado y verificado |
| Dolphin 2.9 Llama 3 8B (Cognitive Computations) | ~8B | 8k (segun variante) | Llama 3 | Fine-tune "uncensored" con dataset curado y documentado |
| Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2 | ~8B | no disponible | Llama 3.1 | Version original de la que deriva esta variante |

No se dispone de datos de rendimiento verificados de esta variante frente a las alternativas; los benchmarks de la tabla anterior corresponden al modelo original de Orenguteng.

## Limitaciones y advertencias

- Modelo sin alineacion: responde a peticiones eticas y no eticas por igual; el autor recomienda implementar una capa de alineacion propia antes de exponerlo como servicio.
- Riesgo elevado de contenido danino, sesgado o inexacto; no apto para uso directo por usuarios finales sin moderacion.
- La cuantizacion Q4 puede degradar el fine-tune y reintroducir rechazos; el autor recomienda F16 o Q8.
- No se documenta el dataset de entrenamiento ni el proceso de fine-tuning, lo que impide auditar sesgos o procedencia de datos.
- Los benchmarks publicados corresponden al modelo original Orenguteng, no a esta variante concreta, y no estan verificados de forma independiente.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- La licencia Llama 3.1 Community License impone restricciones (umbral de 700 millones de usuarios mensuales, obligaciones de atribucion, politica de uso aceptable de Meta); el uso comercial esta permitido dentro de esos terminos, pero el autor no anade garantias adicionales.
- Volumen de uso muy bajo (224 descargas) y sin comunidad activa; soporte y mantenimiento inciertos.
- No hay informacion sobre tool calling, agentes ni capacidades multimodales verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/Yuzumi24/Llama-3.1-8B-Lexi-Uncensored-V2
- Modelo original: https://huggingface.co/Orenguteng/Llama-3.1-8B-Lexi-Uncensored-V2
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- Detalle de resultados: https://huggingface.co/datasets/open-llm-leaderboard/details_Orenguteng__Llama-3.1-8B-Lexi-Uncensored-V2
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
