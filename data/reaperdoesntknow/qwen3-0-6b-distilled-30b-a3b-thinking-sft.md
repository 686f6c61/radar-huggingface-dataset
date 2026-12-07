# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT es un modelo de lenguaje causal de 0,6 mil millones de parámetros desarrollado por Reaperdoesntrun (Convergent Intelligence LLC, Research Division) a partir de Qwen/Qwen3-0.6B. El modelo se construye en dos etapas: primero una destilación de conocimiento desde Qwen3-30B-A3B-Thinking-2507 para transferir estructura de razonamiento STEM, y después un ajuste supervisado (SFT) sobre datos de instrucciones legales. El objetivo declarado es conseguir capacidades de razonamiento estructurado en un tamaño apto para dispositivos de borde, con una compresión aproximada de 50x respecto al profesor.

La tesis del autor es que el orden de entrenamiento importa: enseñar primero cómo razonar (destilación desde un profesor con trazas de pensamiento extendidas) y después sobre qué razonar (SFT legal). Sostiene que las trazas de deliberación del profesor Thinking transfieren más estructura de razonamiento que las de un profesor Instruct, algo crítico cuando el estudiante dispone de solo 0,6B de parámetros.

El modelo es relevante por su enfoque de destilación con pérdida ponderada por prueba (proof-weighted cross-entropy) combinada con divergencia KL a temperatura 2.0, y por su orientación a despliegue en hardware muy limitado. La longitud de contexto de entrenamiento es de solo 1024 tokens, lo que acota mucho sus aplicaciones reales. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 751.632.384 (~0,6B) |
| Parametros activos | no aplica (modelo denso; el profesor MoE sí es MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (el autor menciona menos de 500 MB cuantizado, sin especificar formatos) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 densa de 0,6B parámetros, con atención causal, embeddings rotatorios (RoPE) y atención con query grouping (GQA). Sobre esa base se aplica una destilación de conocimiento desde Qwen3-30B-A3B-Thinking-2507, un modelo Mixture-of-Experts con 30B parámetros totales y aproximadamente 3B activos por token, en su variante Thinking con trazas de razonamiento extendidas. La etapa 1 usa 6.122 muestras de chain-of-thought STEM en 12 dominios (física 2.254, álgebra lineal 667, ecuaciones diferenciales 636, electromagnetismo 580, matemáticas 576, ingeniería 574, mecánica clásica 343, mecánica teórica 307, cálculo avanzado 268, física moderna 177, fisiología 114 y biología molecular 71), con semilla de barajado 42 y partición 95/5 entrenamiento/evaluación.

La función de pérdida de la etapa 1 combina dos términos: cross-entropy ponderada por prueba al 55% (peso 2,5x sobre tokens de derivación, decayendo a 1,5x) y divergencia KL de destilación al 45% con temperatura 2.0 escalada por T². Los hiperparámetros son 1 época, 5.815 muestras de entrenamiento, batch efectivo de 8, learning rate de 1,5e-5 a 1e-6 con decaimiento coseno y precisión bf16. La etapa 2 aplica SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct, con 1 época, batch efectivo de 8, learning rate de 5e-6 (inferior para preservar el backbone), gradient checkpointing activado y precisión bf16. El formato de la etapa 1 es "Solve the following problem carefully and show a rigorous derivation" con secciones Problem, Proof y Final Answer; el de la etapa 2 usa las etiquetas "### Instruction:" y "### Response:".

## Capacidades

- Generación de texto causal en inglés con formato conversacional e instrucciones.
- Razonamiento STEM con derivaciones paso a paso en matemáticas, física, cálculo, álgebra lineal, ecuaciones diferenciales, electromagnetismo e ingeniería.
- Razonamiento de tipo chain-of-thought heredado del profesor Thinking, con trazas de derivación estructuradas.
- Respuesta a instrucciones de dominio legal (diferencia entre delitos graves y leves, análisis de premisas y encadenamiento lógico).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible.
- Capacidades multilingües: limitadas al inglés declarado.
- Capacidades especiales (visión, audio, modo thinking explícito con etiquetas): no disponible; las etiquetas think no se documentan en la model card.

## Casos de uso

- Tutoría de matemáticas y física en dispositivos de borde: el modelo cabe cuantizado en menos de 500 MB y puede ejecutarse en un teléfono para resolver derivaciones paso a paso de cálculo, álgebra lineal o mecánica clásica, aunque limitado a contextos de 1024 tokens.
- Asistencia en resolución de problemas de ingeniería: dado un enunciado breve, genera una derivación rigurosa con secciones Problem, Proof y Final Answer, útil como borrador para revisión humana en entornos docentes.
- Primer filtro de consultas legales: con el formato Instruction/Response puede responder preguntas básicas sobre categorías jurídicas y estructura argumentativa, siempre con revisión por un profesional.
- Generación de explicaciones educativas breves: para plataformas de aprendizaje que necesitan respuestas concisas y estructuradas en inglés sobre conceptos STEM, con bajo coste de inferencia.
- Prototipado rápido en local: investigadores que quieran experimentar con destilación y SFT sin GPU dedicada pueden desplegarlo en CPU o en GPU de consumo para validar pipelines.
- Evaluación de técnicas de destilación: sirve como caso de estudio reproducible de destilación desde un profesor MoE Thinking a un estudiante denso de 0,6B, con hiperparámetros y pérdidas documentados.
- Asistente de estudio offline: integrable en aplicaciones móviles o de escritorio sin conexión para resolver ejercicios acotados de física y matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas; solo menciona una partición de evaluación 95/5 sin reportar resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 1,5 GB de pesos más overhead de activaciones; en cuantización de 8 bits, en torno a 0,8 GB; en 4 bits, alrededor de 0,4-0,5 GB (el autor afirma menos de 500 MB cuantizado).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bf16 (GTX 1650, RTX 3050 en adelante); A100 y H100 no son necesarias y estarían sobredimensionadas.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y prácticamente cualquier GPU moderna; también en CPU y en dispositivos móviles según el autor.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag presente), endpoints compatibles; llama.cpp, Ollama y vLLM no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT | ~0,6B | 1024 tokens (entrenamiento) | Apache 2.0 | Destilado de Qwen3-30B-A3B-Thinking-2507 + SFT legal |
| Qwen/Qwen3-0.6B (base) | ~0,6B | no disponible en esta ficha | Apache 2.0 | Modelo base sin destilación ni SFT específico |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (profesor) | 30B totales, ~3B activos | no disponible en esta ficha | no disponible en esta ficha | MoE Thinking, profesor de la destilación |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Contexto de entrenamiento de solo 1024 tokens: inadecuado para documentos largos, conversaciones multi-turno extensas o análisis jurídicos con mucho texto.
- Idioma limitado al inglés: no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Riesgo de alucinación elevado por el tamaño reducido (0,6B) y por el dominio legal, donde los errores pueden tener consecuencias graves; requiere revisión humana obligatoria.
- El SFT legal se basa en un único dataset (Lawyer-Instruct) con 1 época, lo que puede producir sobreajuste a ese estilo y escasa generalización.
- Sesgos conocidos: no documentados en la model card; no disponible.
- El modelo hereda los sesgos y limitaciones de Qwen3-0.6B y del profesor Thinking, sin evaluación de seguridad reportada.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías ni evaluaciones de robustez publicadas.
- No se documentan capacidades de tool calling, agentes ni modo thinking explícito, por lo que no debe asumirse su disponibilidad en producción.
- El autor menciona ejecución en teléfono, pero no se aportan mediciones de latencia ni de consumo energético.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Autor de los datasets STEM: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
