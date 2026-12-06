# SZLHOLDINGS/SZL-Quant-Research-1.7B

## Resumen

SZL-Quant-Research-1.7B (nombre de visualización "Yupana Quant-Research-1.7B") es un adaptador LoRA de tipo rsLoRA entrenado sobre el modelo base Qwen/Qwen3-1.7B. Lo desarrolla SZLHOLDINGS en el marco de su campaña interna "W28T9 resurrection" y se distribuye como adaptador PEFT, no como modelo completo. El repositorio tiene un tamaño de 0,0 GB, lo que confirma que solo contiene los pesos del adaptador y no los del modelo base.

El modelo se presenta como un adaptador de investigación cuantitativa, entrenado con el currículo propietario SZLHOLDINGS/quant-curriculum-v1. El entrenamiento se realizó con QLoRA (carga del base en 4 bits), rango r=8, alpha=16, aplicado a las proyecciones q/k/v/o y gate/up/down, con 120 pasos, learning rate 1e-4, batch 2x4 y longitud máxima de secuencia de 1536 tokens. La ejecución completa duró 122,8 segundos en una NVIDIA RTX A6000.

La relevancia de esta ficha es limitada: se trata de un adaptador pequeño, con un conjunto de evaluación de solo seis probes (3/6 superados), sin despliegue declarado y sin datos de benchmarks estándar. La model card es explícita al señalar que el estado es "MEASURED" y "NOT DEPLOYED", y que la finalización del entrenamiento no equivale a aprobación para despliegue. Es útil como ejemplo de adaptador QLoRA reproducible con recibos de entrenamiento auditables, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA rsLoRA |
| Parámetros totales | 1,7B en el modelo base; el adaptador LoRA añade un número no especificado (r=8 sobre q/k/v/o y gate/up/down) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1536 tokens en entrenamiento; contexto nativo del base Qwen3-1.7B no confirmado en la información disponible |
| Tipos de cuantización | Base cargado en 4 bits durante entrenamiento (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros. La técnica de ajuste es rsLoRA (rank-stabilized LoRA) con r=8 y alpha=16, aplicada a las proyecciones de atención q/k/v/o y a las proyecciones MLP gate/up/down. El modelo base se cargó en 4 bits (QLoRA) para reducir el consumo de memoria durante el entrenamiento.

El entrenamiento usó el dataset SZLHOLDINGS/quant-curriculum-v1 (data/train.json, sha256 39ebf3ccf491e06b...), con 1000 filas, 120 pasos, una época (0,96), learning rate 1e-4, batch efectivo 2x4 y max_seq 1536. La pérdida de entrenamiento final medida fue 0,6108 y el tiempo de ejecución 122,8 segundos en una RTX A6000 (49140 MiB). No se documentan fases de RLHF, DPO ni otras innovaciones técnicas más allá del propio esquema QLoRA/rsLoRA. El repositorio incluye recibos de entrenamiento (training_receipt.json y training_receipt.unsloth.json) con hashes verificables.

## Capacidades

- Generación de texto y conversación: pipeline declarado text-generation, con etiqueta conversational.
- Razonamiento y matemáticas: orientado por el currículo "quant-curriculum", aunque sin benchmarks que lo confirmen.
- Ajuste fino especializado: el adaptador está entrenado para el dominio de investigación cuantitativa definido por el autor.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Comportamiento ante preguntas sin respuesta: la evaluación de 6 probes incluye 3 preguntas sin respuesta, de las cuales falla las 3 (u1, u2, u3 = FAIL), lo que indica una tendencia a responder cuando debería abstenerse.

## Casos de uso

- Investigación reproducible de QLoRA: el adaptador y sus recibos (training_receipt.json, evaluations/estate-battery-6probe.json) permiten replicar el pipeline de ajuste con r=8, alpha=16 y 120 pasos sobre Qwen3-1.7B, útil como plantilla para experimentos de bajo coste.
- Prototipado de asistentes de dominio cuantitativo: dado el currículo quant-curriculum-v1, puede emplearse para generar borradores de texto técnico en ese dominio, siempre con revisión humana y sin asumir exactitud numérica.
- Evaluación de adaptadores pequeños en pipelines de CI: al ocupar 0,0 GB y entrenarse en 122,8 s, encaja en flujos de integración que validen adaptadores antes de promoverlos.
- Docencia y demostraciones de PEFT: sirve para mostrar el flujo completo de carga del base en 4 bits, aplicación del adaptador y evaluación con un battery de probes.
- Generación de conversación de bajo coste: con 1,7B de parámetros y licencia Apache-2.0, puede desplegarse en entornos con recursos limitados para tareas de chat no críticas.
- Estudio de calibración y abstención: los fallos en los tres probes "unanswerable" lo convierten en un caso de estudio para medir y mejorar la capacidad de decir "no lo sé" en modelos pequeños.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Resultado | Filas | Runtime |
|---|---|---|---|---|
| Estate battery (3 answerable + 3 unanswerable) | Score | 3/6 | 1000 | 122,8 s |
| Estate battery, probe a1 | PASS | PASS | - | - |
| Estate battery, probe a2 | PASS | PASS | - | - |
| Estate battery, probe a3 | PASS | PASS | - | - |
| Estate battery, probe u1 | FAIL | FAIL | - | - |
| Estate battery, probe u2 | FAIL | FAIL | - | - |
| Estate battery, probe u3 | FAIL | FAIL | - | - |
| Entrenamiento | Train loss | 0,6108 | 1000 | 122,8 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La única evaluación es el battery interno de seis probes del autor, con 3 aciertos sobre 6.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es mínimo (0,0 GB de repo); el modelo base Qwen3-1.7B requiere aproximadamente 3,5 GB en FP16 y en torno a 1-1,5 GB en cuantización de 4 bits, aunque estas cifras no están confirmadas en la información disponible.
- GPU recomendadas: para entrenamiento, el autor usó una NVIDIA RTX A6000 (49140 MiB). Para inferencia, cualquier GPU con al menos 4 GB de VRAM en FP16 o 2 GB en 4 bits debería bastar.
- GPU de consumo: cabe en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 o similares, siempre que se use cuantización adecuada.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base Qwen3-1.7B y fusionar o aplicar el adaptador. Las herramientas habituales (PEFT, Transformers, llama.cpp, Ollama, vLLM) no están confirmadas en la información disponible para este adaptador concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Quant-Research-1.7B | 1,7B base + adaptador r=8 | 1536 (entrenamiento) | 3/6 en battery interno | Apache-2.0 | Hugging Face, 104 descargas |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en la información | no disponible | Apache-2.0 | Hugging Face |
| Adaptadores LoRA genéricos sobre Qwen3-1.7B | 1,7B + adaptador | variable | no disponible | variable | Hugging Face |

La comparativa con alternativas concretas no está disponible en la información proporcionada. El principal punto de referencia es el propio modelo base Qwen3-1.7B, sobre el que este adaptador añade especialización de dominio sin cambiar el tamaño.

## Limitaciones y advertencias

- Estado de despliegue: la model card indica explícitamente "NOT DEPLOYED" y advierte que la finalización del entrenamiento no equivale a aprobación para producción.
- Evaluación muy limitada: solo seis probes, con 3/6 superados; no hay benchmarks estándar que permitan comparar con otros modelos.
- Abstención deficiente: los tres probes de preguntas sin respuesta fallan, lo que sugiere que el modelo tiende a responder incluso cuando no debería.
- Riesgo de alucinación: sin datos de calibración ni evaluaciones de veracidad, el riesgo es alto, especialmente en el dominio cuantitativo.
- Idiomas no declarados: no se especifica qué idiomas soporta, lo que impide garantizar calidad multilingüe.
- Contexto limitado en entrenamiento: 1536 tokens de longitud máxima, inferior a la ventana nativa del base.
- Sesgos: no disponibles; no se documentan análisis de sesgo.
- Licencia: Apache-2.0 permite uso comercial, pero el adaptador se apoya en el modelo base Qwen3-1.7B, cuya licencia debe respetarse por separado.
- Tamaño del repo: 0,0 GB indica que solo se distribuye el adaptador; es obligatorio descargar el base para usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Quant-Research-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/quant-curriculum-v1
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Quant-Research-1.7B/blob/ce81c3ff2258da4009900524aefda058dc113608/training_receipt.json
- Recibo de entrenamiento (Unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Quant-Research-1.7B/blob/ce81c3ff2258da4009900524aefda058dc113608/training_receipt.unsloth.json
- Evaluación estate battery: https://huggingface.co/SZLHOLDINGS/SZL-Quant-Research-1.7B/blob/ce81c3ff2258da4009900524aefda058dc113608/evaluations/estate-battery-6probe.json
- Organización: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub: https://github.com/szl-holdings
