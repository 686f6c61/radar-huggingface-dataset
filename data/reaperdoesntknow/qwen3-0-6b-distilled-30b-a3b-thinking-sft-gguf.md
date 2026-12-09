# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF es la versión cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT, un modelo de 751.632.384 parámetros (aproximadamente 0,6B) construido sobre Qwen/Qwen3-0.6B y destilado a partir de Qwen/Qwen3-30B-A3B-Thinking-2507. Lo desarrolla Reaperdoesntrun / Convergent Intelligence LLC (Research Division) y está pensado para despliegue local, móvil y en dispositivos de borde mediante llama.cpp y runtimes compatibles.

El modelo resuelve el problema de llevar razonamiento tipo thinking a hardware con recursos muy limitados: comprime un profesor de 30B parámetros (MoE con 3B activos) en un estudiante de 0,6B, lo que supone una compresión de 50x en parámetros y de aproximadamente 75x con la cuantización Q4_K_M. El pipeline es de dos etapas: primero destilación de trazas de razonamiento STEM y después un SFT sobre un dataset legal.

Es relevante por su enfoque agresivo de compresión y por publicarse bajo licencia Apache 2.0 con cuantizaciones que van desde F16 (~1,3 GB) hasta Q4_K_M (~400 MB), lo que permite ejecutarlo en teléfonos, IoT o incluso relojes inteligentes. La longitud de contexto no está documentada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B); detalles especificos no disponibles |
| Parametros totales | 751.632.384 |
| Parametros activos | No aplica (el modelo desplegado es denso; el profesor era MoE con 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (~1,3 GB), Q8_0 (~700 MB), Q5_K_M (~500 MB), Q4_K_M (~400 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer decoder-only denso de aproximadamente 0,6B parámetros. Sobre él se aplica un pipeline de destilación en dos etapas. La primera etapa consiste en destilación de conocimiento desde Qwen3-30B-A3B-Thinking-2507 (profesor MoE de 30B totales y 3B activos) sobre 6.122 muestras de chain-of-thought de ámbito STEM. El profesor en variante Thinking genera trazas de razonamiento extendidas con distribuciones de mayor entropía, lo que transfiere al estudiante una estructura de deliberación más rica. La función de pérdida combina cross-entropy ponderada por prueba (2,5x a 1,5x sobre tokens de derivación) con divergencia KL a temperatura 2.0.

La segunda etapa es un SFT sobre el dataset Alignment-Lab-AI/Lawyer-Instruct con un learning rate conservador de 5e-6, con el objetivo de añadir razonamiento legal sobre la base STEM sin sobrescribirla. La model card menciona fundamentos matemáticos propios del autor (Discrepancy Calculus, Topological Knowledge Distillation, operador de discrepancia Df(x) y descomposición BV), pero no se aportan detalles verificables ni referencias externas sobre dichos formalismos. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las 6.122 muestras STEM y el dataset legal.

## Capacidades

- Generación de texto conversacional e instruccional en inglés.
- Razonamiento STEM con trazas de tipo chain-of-thought, orientado a derivaciones matemáticas y físicas.
- Razonamiento legal básico sobre conceptos generales (por ejemplo, diferencias entre delitos graves y leves, doctrinas como el promissory estoppel).
- Soporte de dos formatos de prompt diferenciados: derivación STEM y instruction-following con etiquetas `### Instruction:` / `### Response:`.
- Ejecución en llama.cpp, Ollama, LM Studio y runtimes compatibles con GGUF.
- Capacidad de despliegue en dispositivos de borde y móviles por su reducido tamaño.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito con etiquetas think en esta variante GGUF.

## Casos de uso

- Tutoría STEM en dispositivos sin conexión: el modelo puede resolver problemas de matemáticas y física mostrando derivaciones paso a paso, adecuado para apps educativas en móviles o tablets sin acceso a la nube.
- Asistente legal de primera línea en aplicaciones móviles: responde preguntas sobre conceptos jurídicos generales (por ejemplo, diferencias entre felony y misdemeanor) como orientación preliminar, no como asesoramiento profesional.
- Verificación rápida de razonamientos en pipelines de borde: integrado en un dispositivo IoT o en un reloj inteligente para comprobaciones ligeras de lógica o aritmética en tiempo real.
- Prototipado de asistentes conversacionales en local: con Q4_K_M (~400 MB) se puede desplegar en un portátil modesto o en un teléfono para iterar sobre prompts y flujos conversacionales antes de escalar a modelos mayores.
- Filtrado y clasificación de consultas técnicas: por su capacidad de seguir instrucciones y razonar brevemente, puede usarse como primer escalón en un sistema en cascada que derive consultas complejas a modelos mayores.
- Docencia y demostraciones de destilación: sirve como ejemplo reproducible de compresión 50x de un profesor MoE a un estudiante denso, útil en cursos o talleres sobre knowledge distillation.
- Asistencia en entornos con requisitos de privacidad: al ejecutarse completamente en local, permite procesar consultas sensibles sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en F16, 700 MB en Q8_0, 500 MB en Q5_K_M y 400 MB en Q4_K_M (más overhead de contexto).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, así como en GPUs integradas y en Apple Silicon. No requiere A100 ni H100.
- Cabe en GPU consumer y en hardware de borde: teléfonos, Raspberry Pi de gama alta, dispositivos IoT y, según el autor, incluso relojes inteligentes con Q4_K_M.
- Opciones de despliegue: llama.cpp (CLI y bindings de Python vía llama-cpp-python), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF (este) | 0,75B | no disponible | Apache 2.0 | GGUF en HF | Destilado de profesor 30B-A3B Thinking, SFT legal |
| Qwen/Qwen3-0.6B | 0,6B | no disponible en esta ficha | Apache 2.0 | safetensors y GGUF en HF | Modelo base original, sin destilación ni SFT legal |
| reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | ~1,7B | no disponible | Apache 2.0 (según repo) | GGUF en HF | Variante mayor del mismo autor, más capacidad a cambio de más recursos |
| reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking | 0,6B | no disponible | Apache 2.0 (según repo) | HF | Solo etapa 1, sin SFT legal |

## Limitaciones y advertencias

- La capacidad de 0,6B es una restricción dura: el propio autor advierte que el modelo comete errores que modelos mayores evitan y que prioriza desplegabilidad sobre profundidad.
- Las pruebas multi-paso de más de aproximadamente 8 pasos se degradan según la model card.
- El razonamiento legal cubre conceptos generales pero carece de matiz; no sustituye a asesoramiento jurídico profesional.
- Riesgo de alucinación inherente a modelos pequeños; el autor recomienda verificar siempre las salidas críticas.
- Solo soporta inglés; no se documenta multilingüismo.
- No es sustituto de verificación formal de pruebas ni de análisis profesional.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones del modelo base Qwen3-0.6B y del dataset legal empleado en el SFT.
- Los fundamentos matemáticos propios citados en la model card (Discrepancy Calculus, Topological Knowledge Distillation) no cuentan con referencias externas verificables en la información disponible.
- La longitud de contexto no está documentada; los ejemplos de la model card usan n_ctx=1024, lo que sugiere ventanas reducidas en la práctica.
- El repositorio tiene 0 likes y una fecha de creación futura (2026-03-22), lo que conviene tener en cuenta al evaluar su madurez y adopción.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Modelo fuente en precisión completa: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Variante solo etapa 1 (STEM): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking
- Variante 1.7B GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Perfil del autor: https://huggingface.co/reaperdoesntknow
