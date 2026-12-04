# SEE7/Astheral-Developer-1-8B

## Resumen

Astheral Developer 1-8B es un adaptador LoRA publicado por el usuario SEE7 sobre el modelo base Qwen/Qwen3-8B-Base (revision `49e3418fbbbca6ecbdf9608b4d22e5a407081db4`). No se trata de un modelo completo, sino de un conjunto de pesos PEFT que debe cargarse junto al base para su uso. El adaptador está orientado a tareas de sistemas operativos (osdev) y razonamiento técnico de tipo sistemas, según se desprende del uso de trazas del simulador OSTEP y ejercicios de sistemas generados en su mezcla de entrenamiento.

El entrenamiento reportado es muy acotado: 450 pasos de optimizador en la última ejecución, lo que sugiere un ajuste fino ligero más que un entrenamiento extensivo. El autor incluye el tokenizador y la plantilla de chat de Qwen, y publica artefactos de evaluación (manifiesto de particiones, informes por ítem) que permiten auditar el proceso.

Su relevancia es limitada y de nicho: se trata de un adaptador experimental con muy poca tracción (15 descargas, 0 likes) que demuestra un flujo de evaluación reproducible sobre un subconjunto de preguntas de sistemas operativos, comparándose con Kimi K3.1 Pro en un conjunto de 120 preguntas. Es útil como ejemplo de adaptación LoRA especializada y de auditoría de benchmarks, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-8B-Base; arquitectura del base: transformer decoder-only (no se detalla en la información disponible) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA añade un número de parámetros no especificado (repo de 0.1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-8B-Base; no confirmada en la información) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización dependería del base) |
| Idiomas soportados | no disponibles (la evaluación se realiza en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base Qwen/Qwen3-8B-Base |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre Qwen3-8B-Base mediante la librería PEFT. No se modifican los pesos del base; el adaptador añade matrices de bajo rango entrenadas para especializar el comportamiento del modelo. La model card indica que el adaptador completó 450 pasos de optimizador en su última ejecución de entrenamiento, un volumen reducido que apunta a un ajuste fino ligero.

La mezcla de entrenamiento combina trazas del simulador OSTEP (material docente de la Universidad de Wisconsin) y ejercicios de sistemas generados. El autor remite a `training.json` para los totales de tokens y la composición exacta, y a `benchmarks/split-manifest.json` para el rango de semillas de test y la comprobación de solapamiento exacto de prompts. No se especifica en la información disponible si hubo RLHF, DPO ni otras fases de alineamiento, ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y de respuesta a preguntas técnicas, con especialización en temas de sistemas operativos (planificación, memoria, concurrencia, según el material OSTEP empleado).
- Razonamiento de tipo numérico y resolución de ejercicios con respuesta final identificable (el autor emplea un marcador explícito "Final answer").
- Respuesta a preguntas de opción múltiple sobre sistemas operativos (evaluado en el subconjunto en inglés de CS-Bench).
- Soporte de plantilla de chat de Qwen (se incluye el tokenizer y la plantilla).
- Capacidades multilingües: no documentadas; la evaluación disponible es en inglés.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking, visión o audio: no documentado.

## Casos de uso

- Tutoría de sistemas operativos: el adaptador puede responder preguntas sobre planificación de CPU, gestión de memoria o concurrencia usando el material OSTEP como referencia, adecuado para entornos educativos donde se busca una especialización ligera sobre un base de 8B.
- Resolución de ejercicios de simulación OSTEP: dado un enunciado con trazas de planificación o paginación, el modelo puede calcular y devolver una respuesta numérica final, aprovechando el formato de respuesta con marcador "Final answer" que el autor entrenó y evaluó.
- Generación de preguntas de práctica de sistemas: a partir de conceptos del temario, el modelo puede producir ejercicios y soluciones para material docente, dado su ajuste sobre ejercicios generados de sistemas.
- Asistente de estudio para exámenes tipo test: su rendimiento en el subconjunto de opción múltiple de CS-Bench (192/262) lo hace utilizable como apoyo para repaso de preguntas de sistemas, siempre con verificación humana.
- Base para experimentación con LoRA: sirve como ejemplo reproducible de adaptación PEFT sobre Qwen3-8B-Base, con artefactos de evaluación auditables, útil para investigadores que quieran replicar el flujo de entrenamiento y evaluación.
- Evaluación comparativa de modelos: el conjunto de 120 preguntas OSTEP con auditoría por ítem puede reutilizarse como banco de pruebas para comparar modelos en tareas de sistemas, como hizo el autor frente a Kimi K3.1 Pro.

## Benchmarks y rendimiento

| Benchmark | Astheral Developer 1-8B | Kimi K3.1 Pro |
|---|---:|---:|
| OSTEP fresh prompts (120, límite 768 tokens), respuesta entera estricta | 99/120 | 109/120 |
| OSTEP fresh prompts, respuesta semántica auditada | 99/120 | 109/120 |
| OSTEP, respuestas ausentes | 0 | 0 |
| OSTEP, respuestas no parseadas | 0 | 0 |
| CS-Bench, subconjunto inglés de opción múltiple sobre sistemas operativos (modo directo) | 192/262 | no disponible |

En el conjunto de 120 preguntas con respuesta final identificable en ambos modelos, Astheral acertó 10 que Kimi falló, y Kimi acertó 20 que Astheral falló. Astheral usó decodificación greedy y marcador "Final answer" explícito; Kimi usó temperatura 1 y esfuerzo de razonamiento bajo en el endpoint público de Runpod. Los resultados describen esta ejecución concreta de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del base Qwen3-8B-Base. En FP16, aproximadamente 16 GB para los pesos del base más overhead; el adaptador LoRA añade una cantidad marginal (repo de 0.1 GB).
- En cuantización de 8 bits, el base requiere del orden de 8-9 GB de VRAM; en 4 bits, del orden de 5-6 GB (estimaciones estándar para un modelo de 8B, no confirmadas en la información disponible).
- GPU recomendadas: A100 o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090/4080 o superiores para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más usando cuantización de 4-8 bits, siempre que la herramienta de despliegue soporte la carga de adaptadores PEFT.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor); vLLM, llama.cpp, Ollama o TGI requerirían fusionar el adaptador con el base o soportar LoRA en caliente (no documentado para este adaptador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento OSTEP (120) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Astheral Developer 1-8B (LoRA sobre Qwen3-8B-Base) | 8B + adaptador | no disponible | 99/120 | apache-2.0 | Hugging Face (15 descargas) |
| Qwen3-8B-Base (modelo base) | 8B | no disponible | no disponible | no disponible en la información | Hugging Face |
| Kimi K3.1 Pro | no disponible | no disponible | 109/120 | no disponible | endpoint público de Runpod |

No se dispone de datos de benchmarks del base Qwen3-8B-Base ni de otros adaptadores comparables en la información proporcionada, por lo que la comparación cuantitativa se limita al contraste con Kimi K3.1 Pro reportado por el autor.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere descargar y cargar Qwen/Qwen3-8B-Base en la revisión exacta indicada para funcionar correctamente.
- Entrenamiento muy corto (450 pasos de optimizador): la especialización es limitada y puede degradar capacidades generales del base fuera del dominio de sistemas.
- Evaluación acotada a un único conjunto de 120 preguntas OSTEP y a un subconjunto de CS-Bench; no hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks generales.
- Riesgo de alucinación en respuestas numéricas y de razonamiento técnico; el propio autor aplica auditoría semántica y marca de respuesta final, lo que sugiere que el parseo no es trivial.
- Idiomas soportados no documentados; la evaluación es en inglés y no hay evidencia de rendimiento en castellano.
- Sesgos conocidos: no documentados.
- Licencia apache-2.0 para el adaptador, pero el uso comercial debe verificar también la licencia del modelo base Qwen3-8B-Base.
- Tracción mínima (15 descargas, 0 likes): no hay validación comunitaria ni informes independientes de calidad.
- No hay información sobre tool calling, agentes, modo thinking ni cuantizaciones publicadas del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SEE7/Astheral-Developer-1-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Material OSTEP (ejercicios y simulador): https://pages.cs.wisc.edu/~remzi/OSTEP/Homework/homework.html
- CS-Bench: https://github.com/csbench/csbench
- Artefactos de entrenamiento y evaluación citados en la model card: `training.json` y `benchmarks/split-manifest.json` (dentro del repositorio del modelo)
