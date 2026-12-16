# roe-ai/kyb-decision-9b

## Resumen

kyb-decision-9b es un modelo de pesos abiertos de 9B parámetros desarrollado por Roe AI, especializado en responder preguntas de onboarding KYB (know-your-business) sobre empresas. Se trata de un fine-tune con LoRA (rango 16, fusionado en los pesos) del modelo Kingsoft-Office/wps-decision-1 v1.1, que a su vez deriva de vllm-sr/d3-flash y, en última instancia, de Qwen/Qwen3.5-9B. El checkpoint conserva únicamente el modelo de lenguaje (sin encoder de visión) y se guarda como un Qwen3_5ForCausalLM estándar.

El modelo resuelve un problema concreto: en lugar de generar texto libre, responde una pregunta cada vez leyendo un único token (el código de opción A, B, C...) mediante softmax sobre los logits de las opciones en la última posición. Un código de política fijo combina las 18 respuestas (16 binarias y 2 de elección múltiple) en una decisión final de aprobar, revisar o rechazar, junto con una puntuación de riesgo. Está construido específicamente para KYB-Bench, el benchmark de Finic sobre empresas británicas reales que solicitan una cuenta de pagos.

Su relevancia radica en que demuestra que un fine-tune ligero (276 casos etiquetados, ~50 minutos en una H100) sobre un modelo de decisión ya especializado puede mejorar sustancialmente el rendimiento en una tarea de riesgo regulado, pasando de 0,847 PR-AUC en zero-shot a 0,927 PR-AUC en validación cruzada de 5 folds, sin necesidad de generar texto ni de un pipeline de razonamiento complejo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (capas de atención completa + capas Gated DeltaNet lineales); formato de decisión de wps-decision-1 |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el checkpoint se distribuye en bf16, 18 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers, Qwen3_5ForCausalLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B a través de la cadena wps-decision-1 v1.1 → d3-flash → Qwen3.5-9B. Las ocho capas de atención completa leen el bloque de estado en ambas direcciones y el bloque de pregunta ve tanto el estado como a sí mismo en ambas direcciones, mientras que las capas Gated DeltaNet permanecen causales. Esta pauta de atención se reproduce sobre transformers estándar mediante el script `inference.py` incluido en el repositorio. El formato de entrada coloca el expediente del caso en un bloque `<state>`, seguido de la pregunta y sus opciones etiquetadas como A, B, C, etc.; la respuesta es el softmax sobre los logits de los códigos de opción en la última posición, sin generación de texto.

El entrenamiento consistió en un LoRA de rango 16 y alpha 32 sobre todas las capas lineales (43M parámetros entrenables, sin dropout), fusionado posteriormente en los pesos. Los datos provienen del split de validación de KYB-Bench: 276 casos etiquetados (el único dato etiquetado que el benchmark permite para entrenamiento), que generaron 3.483 filas tras contar las repeticiones (una fila por pregunta que la clave de respuestas resuelve para cada caso; las preguntas abiertas se omitieron). Las filas de la pregunta "fake, shell or front company" se repitieron ×4 porque solo 38 casos son empresas reales posteriormente disueltas por la Insolvency Service y esa pregunta era la más débil. La pérdida fue entropía cruzada sobre el código de respuesta en la última posición, con optimizador AdamW, learning rate 1e-4, 50 pasos de warmup seguidos de coseno, 2 épocas, batches de hasta 8.192 tokens y semilla 42. El cómputo total fue de aproximadamente 50 minutos en una H100.

## Capacidades

- Clasificación de decisiones KYB: responde 18 preguntas fijas por caso (16 binarias y 2 de elección múltiple: industria de política con 30 opciones y actividad regulada).
- Formato de decisión sin generación de texto: la respuesta se extrae como softmax sobre los códigos de opción, lo que reduce latencia y elimina riesgo de alucinación textual.
- Integración con política fija: las respuestas se combinan mediante el código de política de KYB-Bench para producir decisión (approve/review/decline) y puntuación P(should not onboard).
- Detección de riesgo: preguntas sobre propietarios ausentes del registro de beneficiarios, directores que coinciden con listas de sanciones, empresas fantasma o de fachada, entre otras.
- Procesamiento de expedientes de caso en formato JSON/JSONL de KYB-Bench, con 18 forward passes por caso.
- Capacidad multilingüe: no disponible (solo inglés).
- Tool calling / function calling: no disponible.
- Modo thinking: no disponible.
- Visión: no (el checkpoint conserva solo el modelo de lenguaje, sin encoder de visión).

## Casos de uso

- Onboarding automatizado de empresas en fintech: el modelo evalúa cada solicitud de cuenta de pagos respondiendo las 18 preguntas de KYB-Bench y devuelve una decisión con puntuación de riesgo, reduciendo la revisión manual a los casos marcados como "review".
- Triaje previo a cumplimiento normativo: en un flujo de KYC/KYB, el modelo actúa como primera capa que descarta solicitudes claramente aprobables o rechazables, dejando solo las ambiguas para analistas humanos.
- Detección de empresas fantasma o de fachada: la ponderación ×4 de la pregunta "fake, shell or front company" hace que el modelo sea especialmente sensible a este patrón, útil en alertas de fraude.
- Verificación de beneficiarios y sanciones: las preguntas sobre propietarios ausentes del registro de beneficiarios y directores que coinciden con listas de sanciones permiten construir alertas automáticas sobre expedientes concretos.
- Integración en pipelines de decisión existentes: al devolver respuestas estructuradas por pregunta, el modelo se puede combinar con la política de KYB-Bench o con políticas propias para adaptar umbrales de aprobación según el apetito de riesgo.
- Evaluación comparativa de proveedores KYB: el modelo sirve como referencia en KYB-Bench para medir el rendimiento de sistemas propios frente a un baseline de pesos abiertos con 0,927 PR-AUC en validación cruzada.
- Investigación en modelos de decisión: al ser un fine-tune ligero sobre wps-decision-1, es un punto de partida reproducible para experimentar con formatos de decisión de un solo token en tareas de riesgo.

## Benchmarks y rendimiento

Resultados en validación de KYB-Bench (5-fold cross-validation, métrica PR-AUC con casos rechazados por la clave como positivos; 244 casos puntuados de 276, 88 malos; intervalos del 95% por 2.000 remuestreos bootstrap):

| Sistema (validación, 5-fold CV) | PR-AUC | Intervalo 95% |
|---|---|---|
| Qwen3.5-9B, zero-shot | 0,593 | 0,484–0,708 |
| wps-decision-1 v1.1, zero-shot, formato propio | 0,847 | 0,785–0,898 |
| Qwen3.5-9B + LoRA | 0,896 | 0,846–0,938 |
| Qwen3.5-9B + LoRA, filas de shutdown ×4 | 0,917 | 0,870–no disponible |
| kyb-decision-9b (checkpoint publicado) | 0,927 | 0,886–0,960 |

Nota: la cifra de 0,927 no ha sido puntuada en el conjunto de test oculto de KYB-Bench. El split piloto (100 casos, 83 puntuados, 36 malos) no se usó para entrenamiento ni para elegir nada y se puntuó una sola vez tras tomar la decisión.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan 18 GB; se necesita al menos ~20 GB de VRAM para cargar el modelo en bf16.
- GPU recomendadas: NVIDIA H100 80 GB (configuración probada por el autor). Cualquier GPU con ≥24 GB de VRAM debería poder cargar los pesos en bf16; no se han publicado pruebas en otras GPU.
- ¿Cabe en GPU consumer? No hay datos publicados; en bf16 no cabe en una RTX 4090 de 24 GB con margen amplio, y no se han publicado cuantizaciones (GGUF, AWQ, etc.).
- Opciones de despliegue: el autor proporciona `inference.py` para transformers estándar; el plugin de vLLM de wps-decision-1 no es compatible con este checkpoint (espera el modelo multimodal). Se sugiere instalar `causal-conv1d` para acelerar las capas de atención lineal, aunque no se ha probado.
- Latencia y throughput: no disponibles. Cada caso requiere 18 forward passes sobre su expediente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PR-AUC (KYB-Bench val, 5-fold CV) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kyb-decision-9b | ~8,95B | No disponible | 0,927 | Apache-2.0 | Hugging Face (roe-ai) |
| Kingsoft-Office/wps-decision-1 v1.1 | No disponible | No disponible | 0,847 (zero-shot) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | ~9B | No disponible | 0,593 (zero-shot) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B + LoRA (receta del autor) | ~9B + 43M | No disponible | 0,896–0,917 | Apache-2.0 | No publicado como checkpoint |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento usó solo 276 casos de empresas británicas; el rendimiento puede degradarse en otras jurisdicciones o tipos de empresa no representados.
- Riesgo de alucinación: bajo en el formato de decisión (no genera texto, solo lee logits de códigos de opción), pero las respuestas pueden ser incorrectas si el expediente está incompleto o fuera de distribución.
- Limitación de idioma: solo inglés; no se ha evaluado en otros idiomas.
- Longitud de contexto: no disponible; el expediente del caso debe caber en la ventana del modelo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base wps-decision-1 y Qwen3.5-9B también son Apache-2.0; el código de política de KYB-Bench es MIT (Copyright 2026 Finic) y debe respetarse su atribución.
- Caveat de producción: la cifra de 0,927 PR-AUC proviene de validación cruzada, no del test oculto de KYB-Bench; el rendimiento real en producción puede diferir.
- El plugin de vLLM de wps-decision-1 no funciona con este checkpoint (es solo texto); es necesario usar `inference.py` o adaptar el pipeline.
- El modelo está diseñado para responder preguntas concretas de KYB-Bench; no es un modelo de propósito general y no debe usarse para tareas fuera de ese dominio sin reentrenamiento.
- La decisión final depende del código de política fijo de KYB-Bench; cambiar umbrales o reglas requiere integrar las respuestas por pregunta con una política propia.

## Enlaces

- Hugging Face: https://huggingface.co/roe-ai/kyb-decision-9b
- Modelo base wps-decision-1: https://huggingface.co/Kingsoft-Office/wps-decision-1
- Modelo intermedio d3-flash: https://huggingface.co/vllm-sr/d3-flash
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- KYB-Bench (GitHub): https://github.com/finic-ai/kyb-bench
- Roe AI: https://roe-ai.com
