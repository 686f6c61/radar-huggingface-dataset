# seleixi/BAE

## Resumen

BAE (Machine Translation Evaluation Beyond Semantic Adequacy) es un evaluador de calidad de traducción automática sin referencia, interpretable y entrenado sobre modelos Qwen3.5. Lo desarrolla el autor de Hugging Face `seleixi` junto con un equipo de coautores (Kwok, Lu, Wang, Zhang, Dai, Liu y otros), y se distribuye como dos adaptadores LoRA (r=16, alpha=32) sobre Qwen/Qwen3.5-9B y Qwen/Qwen3.5-4B. El modelo resuelve un problema concreto: los evaluadores automáticos habituales (COMET, BLEURT, métricas neuronales) se centran en la adecuación semántica y descuidan la fluidez, el registro, el tono y la naturalidad, dimensiones críticas en producción editorial y localización.

La propuesta de BAE es devolver, para un par (texto fuente, traducción candidata), una puntuación global de 1 a 5 junto con una justificación estructurada en siete dimensiones organizadas en una rúbrica jerárquica: tres dimensiones centrales (S1 precisión semántica, S2 gramática y fluidez, S3 equivalencia funcional e intención) y cuatro dimensiones "más allá de la adecuación" (SA1 expresión nativa y colocación, SA2 refinamiento estilístico, SA3 ajuste de registro y género, SA4 consistencia de tono y formalidad).

Es relevante ahora porque demuestra que un adaptador LoRA de bajo coste sobre un modelo pequeño (4B) puede superar a métricas aprendidas consolidadas en correlación con juicio humano, con generalización cross-lingual zero-shot. El repositorio ocupa 0,3 GB y contiene los dos adaptadores; la fecha de creación indicada es 2026-12-08.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 9B (BAE-9B) y 4B (BAE-4B) en el modelo base; el adaptador LoRA es de rango bajo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; admite las cuantizaciones del base vía transformers/peft) |
| Idiomas soportados | en, zh (entrenamiento y evaluación); generalización cross-lingual zero-shot demostrada en MQM24 En-De |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

BAE no es un modelo desde cero: son dos adaptadores LoRA de rango 16 y alpha 32 montados sobre Qwen/Qwen3.5-9B y Qwen/Qwen3.5-4B. El entrenamiento combina SFT (supervised fine-tuning) seguido de GRPO (Group Relative Policy Optimization), una técnica de RL que optimiza la política del modelo frente a recompensas de grupo. El objetivo es que el modelo produzca una justificación en formato JSON estricto con las claves `overall`, `nominal_label` y `rationale`, siguiendo la rúbrica BAE de siete dimensiones.

La innovación principal es el enfoque "beyond adequacy": frente a métricas que solo miden fidelidad semántica, BAE obliga al modelo a razonar explícitamente sobre fluidez, naturalidad, estilo, registro y tono, y a ponderar cada dimensión según el contexto (título, dirección de traducción, género). El prompt de sistema y el de usuario están fijados literalmente en la model card para reproducir los resultados del paper; el autor advierte que hay que mantener el formato verbatim (incluido el espacio ausente antes de `Context/title`) para que las puntuaciones coincidan. El número de tokens de entrenamiento y la composición exacta del dataset no se detallan en la información disponible.

## Capacidades

- Evaluación de calidad de traducción automática sin referencia (reference-free), devolviendo puntuación 1-5 y justificación.
- Razonamiento estructurado sobre siete dimensiones: S1, S2, S3, SA1, SA2, SA3 y SA4.
- Salida en JSON estricto con las claves `overall`, `nominal_label` y `rationale`.
- Evaluación por pares (pairwise) y fuera de dominio, recomendada para BAE-9B.
- Generalización cross-lingual zero-shot (evaluada en MQM24 En-De).
- Soporte bilingüe en/zh en entrenamiento; capacidad de evaluar direcciones como en2zh.
- No se documentan tool calling, function calling, capacidades de agente ni visión en la información disponible.

## Casos de uso

- Control de calidad en pipelines de localización: integrar BAE como filtro automático que puntúa cada traducción candidata de 1 a 5 y descarta las que caen por debajo de un umbral, con la ventaja de que la justificación permite auditar por qué se rechazó.
- Evaluación de sistemas de MT en producción: comparar dos versiones de un motor de traducción (por ejemplo, un modelo anterior y uno nuevo) usando BAE-9B en modo pairwise, que es el recomendado para uso fuera de dominio.
- Detección de problemas de registro y tono: en documentación legal, marketing o atención al cliente, usar las dimensiones SA3 y SA4 para detectar traducciones semánticamente correctas pero con registro inadecuado.
- Revisión asistida por humanos: usar el `rationale` como borrador de informe para revisores humanos, reduciendo el tiempo de revisión al señalar qué dimensión falla.
- Investigación en métricas de MT: reproducir BAE-Bench, T-index y MQM24 con el pipeline de `evaluation/` del repositorio GitHub para comparar con otras métricas aprendidas.
- Evaluación multilingüe zero-shot: aplicar el modelo a pares de idiomas no vistos en entrenamiento (como En-De en MQM24) para estimar calidad cuando no hay datos anotados.
- Filtrado de datos de entrenamiento: puntuar grandes corpus paralelos sintéticos y conservar solo segmentos con puntuación alta en las siete dimensiones.

## Benchmarks y rendimiento

| Modelo | BAE-Bench Spearman | T-index (Human) | MQM24 En-De |
|---|---:|---:|---:|
| BAE-9B | 0,776 | 77,3 | 72,2 |
| BAE-4B | 0,802 | 74,7 | 68,3 |

Según la model card, BAE supera a todas las métricas aprendidas evaluadas, con mejoras relativas del 28 % en Spearman y del 24 % en Pearson sobre la métrica aprendida más fuerte. BAE-4B es el mejor en BAE-Bench; BAE-9B es la recomendación por defecto para uso fuera de dominio y pairwise. No se publican resultados de MMLU, HumanEval ni GSM8K (no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada: BAE-9B requiere aproximadamente 18-20 GB en bf16 (9B parámetros más el adaptador); BAE-4B requiere aproximadamente 8-10 GB en bf16. Con cuantización de 4 bits, BAE-9B puede bajar a unos 6-7 GB y BAE-4B a unos 3-4 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para BAE-9B en bf16 con lotes grandes; RTX 4090 (24 GB) para BAE-9B en bf16 con lotes pequeños o BAE-4B en bf16 con holgura.
- Cabe en GPU de consumo: BAE-4B en bf16 cabe en RTX 4090, RTX 3090 y RTX 4080 (16 GB); BAE-9B en bf16 cabe en RTX 4090 con margen ajustado.
- Despliegue: transformers + peft + accelerate (el stack documentado en la model card). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, aunque al ser adaptadores PEFT sobre Qwen3.5 podrían adaptarse.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAE-9B / BAE-4B | Evaluador MT (LoRA sobre Qwen3.5) | 9B / 4B | no disponible | no disponible | Hugging Face (`seleixi/BAE`) |
| COMET (Unbabel) | Métrica neuronal de MT | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| BLEURT (Google) | Métrica neuronal de MT | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| MetricX (Google) | Métrica neuronal de MT | no disponible en esta ficha | no disponible | no disponible | Hugging Face |

La model card solo indica que BAE supera a "todas las métricas aprendidas evaluadas" con mejoras relativas del 28 % (Spearman) y 24 % (Pearson), pero no detalla los valores numéricos de los baselines. No se dispone de una comparativa fila a fila con COMET, BLEURT o MetricX en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre en/zh, el comportamiento en otros pares de idiomas puede degradarse aunque se demuestre generalización zero-shot en En-De.
- Riesgo de alucinación: el modelo genera una justificación en lenguaje natural; el `rationale` puede contener afirmaciones no sustentadas, aunque la puntuación numérica sea la señal principal.
- Dependencia estricta del prompt: el autor advierte que hay que mantener el formato verbatim (incluido el espacio ausente antes de `Context/title`) para reproducir los resultados del paper; pequeñas variaciones pueden alterar las puntuaciones.
- Limitaciones de contexto e idioma: la longitud de contexto heredada de Qwen3.5 no se especifica; el entrenamiento se limita a en y zh.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial. Es un caveat crítico para producción.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el paper figura como "arXiv coming soon"; conviene tratar los resultados como preliminares hasta la revisión por pares.
- Requiere el modelo base completo: el adaptador no es autónomo; hay que descargar Qwen3.5-9B o Qwen3.5-4B además del LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/seleixi/BAE
- Subcarpeta BAE-9B: https://huggingface.co/seleixi/BAE/tree/main/BAE-9B
- Subcarpeta BAE-4B: https://huggingface.co/seleixi/BAE/tree/main/BAE-4B
- GitHub del proyecto: https://github.com/SeleiXi/BAE
- Pipeline de evaluación: https://github.com/SeleiXi/BAE/tree/main/evaluation
- Figura del framework: https://raw.githubusercontent.com/SeleiXi/BAE/main/assets/framework.png
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: no disponible (arXiv "coming soon")
