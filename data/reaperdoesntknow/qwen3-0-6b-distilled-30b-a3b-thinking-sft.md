# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT es un modelo de lenguaje causal de 0,6B parámetros publicado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC: Research Division. Se construye por destilación de conocimiento desde Qwen3-30B-A3B-Thinking-2507 (un MoE con 30B parámetros totales y ~3B activos) hacia Qwen3-0.6B, seguida de un ajuste fino supervisado (SFT) sobre datos de instrucciones legales. El objetivo declarado es entrenar una capacidad de razonamiento estructurado (tipo cadena de pensamiento) en un modelo de bolsillo con una ratio de compresión de 50x.

El problema que aborda es el de obtener razonamiento paso a paso y dominio de dominio STEM/legal en menos de 1,5 GB de peso en repositorio, apto para inferencia en GPU de consumo y en dispositivos con cuantización bajo 500 MB. La tesis del autor es que el profesor variante Thinking transfiere una estructura de razonamiento más rica que el profesor Instruct, porque produce distribuciones softmax de mayor entropía y explora más caminos alternativos en la derivación.

La relevancia actual es doble: por un lado, demuestra una técnica de destilación con pérdida ponderada por la prueba (Proof-Weighted Cross-Entropy) combinada con divergencia KL clásica; por otro, reclama ejecución en móvil thanks a la cuantización, aunque con contexto de entrenamiento limitado a 1024 tokens y soporte únicamente en inglés. Es un modelo de nicho, con 2481 descargas y 2 likes, no un modelo de producción de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal LM (RoPE, GQA) |
| Parametros totales | 751.632.384 (~0,6B), segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (datos de entrenamiento; no se especifica la ventana nativa ampliada) |
| Tipos de cuantizacion | no disponible oficialmente; el README afirma "under 500MB quantized" sin detallar metodo (posiblemente GGUF/4-bit, no confirmado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |
| Modelo base | Qwen/Qwen3-0.6B |
| Modelo profesor | Qwen/Qwen3-30B-A3B-Thinking-2507 |
| Ratio de compresion declarada | 50x |
| Datos de la etapa 1 | 6.122 muestras CoT STEM en 12 dominios |
| Datos de la etapa 2 | Alignment-Lab-AI/Lawyer-Instruct |
| Desarrollador | reaperdoesntknow / Convergent Intelligence LLC: Research Division |
| Tamano del repo | 1,5 GB |
| Creado / actualizado | 2026-03-22 / 2026-12-27 |
| Pipeline | text-generation |
| Etiquetas de peaje | transformers, text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 de 0,6B parámetros, un transformer causal con RoPE y atención con consultas agrupadas (GQA), según la propia model card. El entrenamiento se estructura en dos fases secuenciales.

La fase 1 es una destilación de conocimiento desde Qwen3-30B-A3B-Thinking-2507 (MoE, 30B totales, ~3B activos). El conjunto de datos son 6.122 muestras de cadena de pensamiento STEM repartidas en 12 dominios: Física (2.254), Álgebra Lineal (667), Ecuaciones Diferenciales (636), Electromagnetismo (580), Matemáticas (576), Ingeniería (574), Mecánica Clásica (343), Mecánica Teórica (307), Cálculo Avanzado (268), Física Moderna (177), Fisiología (114) y Biología Molecular (71), con semilla 42 y partición 95/5 train/eval. La pérdida se compone de un 55% de Cross-Entropy ponderada por la prueba (peso 2,5x sobre tokens de derivación, decayendo a 1,5x) y un 45% de divergencia KL de destilación con T=2,0 escalada por T². El formato de entrenamiento es explícito con "Problem:", "Proof:" y "Final Answer:". Hiperparámetros: 1 época, 5.815 muestras, batch efectivo 8, LR 1,5e-5 a 1e-6 con decaimiento coseno, precisión bf16.

La fase 2 aplica SFT con el SFTTrainer de TRL sobre Alignment-Lab-AI/Lawyer-Instruct, con formato Instruction/Response. Hiperparámetros: 1 época, batch efectivo 8, LR 5e-6 (inferior a la etapa 1 para preservar el backbone), gradient checkpointing activado y bf16. La motivación declarada es que el razonamiento legal es estructuralmente isomorfo al razonamiento matemático (identificación de premisas, encadenamiento lógico, manejo de excepciones, argumentación hacia una conclusión). No se documenta uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en inglés con formato conversational e instructivo (### Instruction / ### Response).
- Razonamiento tipo cadena de pensamiento con trazas de derivación explícitas, entrenado para la variante Thinking; no se emplea en la práctica la etiqueta think literal en la descripción del autor.
- Dominio STEM: matemáticas (cálculo avanzado, álgebra lineal, ecuaciones diferenciales), física (mecánica, electromagnetismo, física moderna), ingeniería, fisiología y biología molecular a nivel de problemas de libro o problemas de asignatura.
- Dominio legal: instrucciones legales genéricas procedentes de Lawyer-Instruct (conceptos como diferencia entre felony y misdemeanor en el ejemplo de la model card).
- Asistencia conversacional de dominio acotado.
- No se documenta soporte de tool calling / function calling, ni de agentes multi-paso, ni multimodalidad (visión o audio), ni thinking mode interactivo con etiquetas de razonamiento explícitas.
- Multilingüe: no; solo inglés según el campo language y los datos disponibles.

## Casos de uso

- Asistencia en problemas matemáticos de nivel universitario: el modelo se puede usar como tutor offline en cálculo avanzado, álgebra lineal y ecuaciones diferenciales, generando derivaciones paso a paso, gracias a que la pérdida ponderada por la prueba privilegia la derivación sobre el formato de respuesta.
- Tutoría de física en entornos educativos sin conexión: tras cuantización a menos de 500 MB, se puede empaquetar en una aplicación móvil o de escritorio para explicar mecánica clásica, electromagnetismo o física moderna a estudiantes de bachillerato o grados STEM.
- Prototipo de asistente jurídico básico en inglés: con la fase SFT legal, el modelo puede responder preguntas descriptivas sobre conceptos legales (p. ej. diferencia entre felony y misdemeanor) en un MVP de clasificación de consultas o formación interna, sin sustituir asesoramiento profesional.
- Generación de explicaciones didácticas para plataformas de contenido: producir notas de solución y derivaciones reproducibles para foros de preguntas y respuestas o documentación de asignaturas, con formato de salida consistente (Problem/Proof/Final Answer).
- Evaluación rápida de técnicas de destilación: como baseline de investigación, permite reproducir el pipeline (KL con T=2,0 + CE ponderada) en un modelo de 0,6B, útil para estudios comparativos de transferencia de razonamiento con profesores Thinking vs Instruct.
- Despliegue experimental en edge/TGI: el modelo es compatible con text-generation-inference y endpoints_compatible, por lo que se puede servir en un contenedor pequeño para demos internas o pruebas de integración con clientes OpenAI-compatibles.
- Filtrado o generación de razonamiento CoT para conjuntos de datos sintéticos: en un pipeline de curación de datos, el modelo puede proponer trazas CoT de libros de texto, a revisar posteriormente para eliminar errores de un modelo de 0,6B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 el peso ocupa aproximadamente 1,5 GB (751M parámetros x 2 bytes), por lo que se necesitan en torno a 2-3 GB de VRAM contando KV cache y activaciones para contexto de 1024 tokens.
- En cuantización de 4 bits (no confirmada), el README afirma "under 500MB", por lo que se puede ejecutar en GPUs integradas o en CPU modernas con llama.cpp-like runtimes, aunque el formato GGUF no está publicado en el repo de pesos (solo safetensors).
- GPUs recomendadas: RTX 3060 (12 GB), RTX 4060, RTX 4090, A100 o H100 tienen capacidad sobrada; cabe en cualquier GPU consumer con más de 3 GB de VRAM, y en Apple Silicon con Metal.
- Opción edge: la model card declara "runs on a phone"; plausible en móvil de gama alta con runtime cuantizado, aunque no se aporta evidencia de latencia ni de soporte oficial.
- Opciones de despliegue: transformers (documentado), text-generation-inference (etiqueta), endpoints_compatible (agrupación de tags), y presumiblemente vLLM/Ollama/llama.cpp tras conversión (no documentado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT (este) | 751M | 1024 tokens de entrenamiento | Apache 2.0 | Hugging Face, 2481 descargas, 2 likes | Destilado de un MoE Thinking + SFT legal; solo inglés |
| Qwen/Qwen3-0.6B (base oficial) | 0,6B | nativo Qwen3-0.6B (no confirmado en esta información) | Apache 2.0 | Hub oficial | Modelo base sin la acción de destilación ni SFT legal del autor |
| Qwen/Qwen3-30B-A3B-Thinking-2507 | 30B totales, ~3B activos | no disponible en esta ficha | Apache 2.0 (según familia Qwen3, no confirmado) | Hub oficial | Es el profesor; 50x más grande; no utilizable en edge |
| Otros modelos Qwen3-0.6B ajustados por la comunidad (p. ej. fusiones o SFT) | ~0,6B | variable | variable | Hub | Comparable en tamaño y licencia; rendimiento no disponible para comparar |

## Limitaciones y advertencias

- Tamaño muy reducido (0,6B): alta probabilidad de alucinación en problemas largos, en derivaciones con varios pasos y en preguntas fuera del dominio STEM/legal entrenado.
- Contexto de entrenamiento de solo 1024 tokens: conversaciones multi-turno largas o documentos extensos (contratos, exámenes, papers) excederán la ventana; aunque Qwen3-0.6B base suele soportar más, este ajuste no lo ha sido entrenado para ello.
- Solo inglés: no está entrenado para castellano ni otros idiomas; los usuarios hispanohablantes deben esperar degradación fuerte.
- Fase SFT legal basada en un dataset comunitario (Alignment-Lab-AI/Lawyer-Instruct): el alcance no está auditado y puede contener sesgos o afirmaciones jurídicas incorrectas o atadas a una jurisdicción concreta (probablemente EE. UU.). No usar como asesoramiento legal.
- El pipeline de destilación se realizó con el profesor Thinking-2507 y un dataset CoT concreto de 0xZee; se desconocen posibles memorizaciones de esos datos y su procedencia.
- Cuantización en <500 MB no verificada en repositorio: no hay ficheros GGUF/MLX en el repo listado; el autor cita la cifra sin aportar artefactos.
- Sin benchmarks publicados; el ratio 50x de compresión es una relación de parámetros, no una métrica de calidad.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir la ausencia de garantías y validar el modelo en su dominio antes de producción.
- La model card advierte que la etapa 2 usa un LR más bajo (5e-6) para no dañar el backbone, indicando que el SFT legal es ligero y no convierte al modelo en un sistema jurídico entrenado a fondo.
- Reputación baja en el Hub (2 likes, 2481 descargas, autor individual): no hay revisión por pares ni informe técnico adicional más allá del README.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Autora/creadora de datasets CoT (0xZee): https://huggingface.co/0xZee
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Organización declarada: https://convergentintel.com
- Repositorio adicional, paper o demo: no disponible en la información proporcionada.
