# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT es un modelo de lenguaje causal de 0,6 mil millones de parámetros (751.632.384 pesos reales en safetensors) desarrollado por el usuario reaperdoesntknow bajo la división de investigación de Convergent Intelligence LLC. Se construye sobre Qwen/Qwen3-0.6B mediante un pipeline de dos etapas: primero destilación de conocimiento desde el profesor Qwen3-30B-A3B-Thinking-2507 (MoE con 30B totales y ~3B activos) sobre 6.122 muestras de cadena de pensamiento STEM, y después un ajuste supervisado sobre el dataset legal Alignment-Lab-AI/Lawyer-Instruct.

La tesis del autor es que el orden de entrenamiento importa: enseñar primero al modelo a razonar mediante destilación desde un profesor con trazas de deliberación extendida y luego enseñarle sobre qué razonar con datos legales. El resultado es un modelo compacto que cabe en menos de 500 MB cuantizado y puede ejecutarse en un teléfono, orientado a nichos de razonamiento matemático, físico, de ingeniería y legal.

Es relevante por su ratio de compresión de 50x respecto al profesor y por su enfoque de destilación con pérdida ponderada por prueba, que prioriza los tokens de derivación sobre los de formato de respuesta. La ventana de contexto de entrenamiento es de solo 1024 tokens, lo que limita su uso en producción a tareas cortas y bien delimitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 751.632.384 (0,6B nominales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (el autor menciona "under 500MB quantized" sin especificar formatos) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 de su base: transformer causal con Rotary Position Embeddings (RoPE) y Grouped Query Attention (GQA). La etapa 1 aplica destilación de conocimiento desde Qwen3-30B-A3B-Thinking-2507 sobre 6.122 muestras CoT de 12 dominios STEM (física 2.254, álgebra lineal 667, ecuaciones diferenciales 636, electromagnetismo 580, matemáticas 576, ingeniería 574, mecánica clásica 343, mecánica teórica 307, cálculo avanzado 268, física moderna 177, fisiología 114, biología molecular 71), con split 95/5 y semilla 42 (5.815 muestras de entrenamiento). La función de pérdida combina Proof-Weighted Cross-Entropy al 55% (peso 2,5x sobre tokens de derivación, decayendo a 1,5x) y KL Divergence de destilación al 45% con temperatura T=2,0 escalada por T². Hiperparámetros: 1 época, batch efectivo 8, learning rate 1,5e-5 a 1e-6 con schedule coseno, precisión bf16.

La etapa 2 realiza SFT sobre Alignment-Lab-AI/Lawyer-Instruct con TRL SFTTrainer: 1 época, batch efectivo 8, learning rate 5e-6 (inferior para preservar el backbone), gradient checkpointing activado y bf16. El autor justifica el orden argumentando que el razonamiento legal es estructuralmente isomorfo al matemático (identificación de premisas, encadenamiento lógico, manejo de excepciones), de modo que el modelo transfiere estructura de derivación en lugar de aprender plantillas legales desde cero. El formato de entrenamiento de la etapa 1 usa las secciones "Problem:", "Proof:" y "Final Answer:", y el de la etapa 2 usa "### Instruction:" y "### Response:".

## Capacidades

- Generación de texto causal en inglés con formato instructivo y formato de derivación STEM.
- Razonamiento matemático con trazas de cadena de pensamiento: cálculo avanzado, álgebra lineal, ecuaciones diferenciales.
- Razonamiento físico: mecánica clásica, mecánica teórica, electromagnetismo, física moderna.
- Razonamiento de ingeniería y fundamentos de biología (fisiología, biología molecular).
- Análisis y respuesta a instrucciones legales básicas (diferencias entre delitos graves y leves, argumentación estructurada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible como capacidad verificada; el modelo produce cadenas de razonamiento internas pero no se documenta orquestación de agentes.
- Capacidades multilingües: limitadas al inglés según la model card; no se documenta soporte de castellano.
- Modo thinking explícito con etiquetas think: el profesor sí las usa, pero la model card del estudiante no documenta un modo thinking separado ni tokens de control específicos.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Tutoría de matemáticas a nivel universitario: el modelo puede resolver problemas de cálculo avanzado y álgebra lineal mostrando la derivación paso a paso, aprovechando el formato "Problem / Proof / Final Answer" con el que fue entrenado y su ventana de 1024 tokens suficiente para enunciados y desarrollos de extensión media.
- Asistencia en física para estudiantes de grado: resolución de problemas de mecánica clásica y electromagnetismo con razonamiento explícito, adecuado para entornos educativos donde se requiere ver el procedimiento y no solo el resultado.
- Primer filtro de consultas legales: clasificación y explicación de conceptos jurídicos básicos (tipos de delitos, estructura de argumentos) en herramientas de triaje para despachos, dado el SFT sobre Lawyer-Instruct.
- Generación de explicaciones técnicas en documentación STEM: redacción de derivaciones y explicaciones de conceptos de ingeniería o biología para manuales y materiales formativos, con la ventaja de ejecutarse en hardware muy limitado.
- Inferencia en el borde (edge) y dispositivos móviles: al ocupar menos de 500 MB cuantizado, puede desplegarse en teléfonos o dispositivos embebidos para asistentes offline de resolución de problemas, sin depender de conectividad.
- Prototipado rápido de pipelines de razonamiento: servir como modelo de referencia barato para validar prompts y formatos de cadena de pensamiento antes de escalar a modelos mayores, gracias a su bajo coste de inferencia y licencia Apache 2.0.
- Evaluación de técnicas de destilación: útil como caso de estudio reproducible para investigadores que analizan transferencia de estructura de razonamiento desde profesores MoE grandes a estudiantes pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,5 GB para los pesos (751M parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,8 GB; en 4 bits, en torno a 0,4-0,5 GB, coherente con la afirmación del autor de "under 500MB quantized".
- GPU recomendadas: cualquier GPU consumer moderna con al menos 2 GB de VRAM en bf16 (GTX 1650, RTX 3050, RTX 4060); en cuantización 4 bits cabe en GPUs integradas y en móviles de gama alta.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas de los últimos años, y en cuantización 4 bits en hardware integrado.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag presente), endpoints compatibles; llama.cpp, Ollama y vLLM son viables por arquitectura Qwen3, aunque no se documentan explícitamente para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT | 0,6B | 1024 | Apache 2.0 | Destilación STEM + SFT legal | Hugging Face |
| Qwen/Qwen3-0.6B | 0,6B | mayor que 1024 (no especificado aquí) | Apache 2.0 | Base generalista | Hugging Face |
| Qwen/Qwen3-30B-A3B-Thinking-2507 | 30B totales, ~3B activos | no disponible | Apache 2.0 | MoE con razonamiento extendido (profesor) | Hugging Face |
| Alignment-Lab-AI/Lawyer-Instruct | no disponible (dataset) | no aplica | no disponible | Dataset legal de instrucciones | Hugging Face |

La comparación directa con otros estudiantes destilados de 0,6B no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto de solo 1024 tokens: insuficiente para documentos largos, conversaciones multi-turno extensas o contratos legales completos.
- Entrenamiento exclusivamente en inglés: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación elevado en dominios especializados: con 0,6B de parámetros y datasets reducidos (por ejemplo, 71 muestras de biología molecular), la cobertura es limitada y el modelo puede inventar derivaciones o citas legales.
- El SFT legal se realizó sobre un único dataset (Lawyer-Instruct) con una época; no hay evidencia de robustez en jurisprudencia real ni en jurisdicciones distintas de la estadounidense.
- Sesgos: no documentados por el autor; al derivar de Qwen3 y de datasets CoT y legales, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad recae en el integrador.
- La model card no documenta evaluaciones cuantitativas, por lo que no hay base empírica publicada para afirmar mejoras frente a la base Qwen3-0.6B.
- El uso de etiquetas think no está documentado para este checkpoint; no debe asumirse un modo de razonamiento controlable.
- No apto como sustituto de asesoramiento legal profesional: las respuestas legales deben tratarse como orientativas y verificarse por expertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Autor de los datasets STEM: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
