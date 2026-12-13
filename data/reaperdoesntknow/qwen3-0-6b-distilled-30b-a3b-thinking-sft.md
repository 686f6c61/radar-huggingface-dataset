# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT es un modelo de lenguaje causal de 0,6 mil millones de parámetros (751.632.384 pesos reales en safetensors) desarrollado por el usuario reaperdoesntknow bajo la división de investigación de Convergent Intelligence LLC. Se construye sobre Qwen/Qwen3-0.6B y aplica un pipeline de dos etapas: primero destilación de conocimiento desde un profesor Qwen3-30B-A3B-Thinking-2507 para transferir estructura de razonamiento STEM, y después un ajuste supervisado (SFT) sobre datos de instrucción legal. La tesis del autor es que enseñar primero *cómo razonar* y luego *sobre qué razonar* transfiere mejor la estructura de deliberación que entrenar directamente la tarea final con un modelo tan pequeño.

El modelo está pensado para despliegue en el borde (edge): el autor afirma que cuantizado ocupa menos de 500 MB y puede ejecutarse en un teléfono. La compresión respecto al profesor es de 50x. El contexto de entrenamiento es corto (1024 tokens), lo que limita su uso en conversaciones largas o documentos extensos, y el único idioma declarado es el inglés.

Es relevante ahora porque ejemplifica una tendencia práctica: usar modelos MoE grandes con trazas de razonamiento extendido como profesores para destilar estructura cognitiva en estudiantes minúsculos, y combinar dominios estructuralmente isomorfos (derivación matemática y argumentación legal) para aprovechar mejor la capacidad limitada del estudiante. La licencia Apache 2.0 facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 751.632.384 (0,6B nominales) |
| Parametros activos | no disponible (el modelo es denso; el profesor era MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; el autor menciona "under 500MB quantized" sin especificar formato |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-0.6B: transformer causal denso con RoPE y atención de consultas agrupadas (GQA). El entrenamiento se organiza en dos etapas. La etapa 1 realiza destilación de conocimiento desde Qwen3-30B-A3B-Thinking-2507, un MoE de 30B totales y ~3B activos por token, usando 6.122 muestras de cadena de pensamiento STEM repartidas en 12 dominios (física 2.254, álgebra lineal 667, ecuaciones diferenciales 636, electromagnetismo 580, matemáticas 576, ingeniería 574, mecánica clásica 343, mecánica teórica 307, cálculo avanzado 268, física moderna 177, fisiología 114 y biología molecular 71), con split 95/5 y semilla 42. La función de pérdida combina cross-entropy ponderada por prueba (55%, con peso 2,5x en tokens de derivación que decae a 1,5x) y divergencia KL de destilación (45%, T=2.0 escalada por T²). Hiperparámetros: 1 época, 5.815 muestras, batch efectivo 8, learning rate 1,5e-5 a 1e-6 con coseno, precisión bf16.

La etapa 2 aplica SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct, con 1 época, batch efectivo 8, learning rate 5e-6 (más bajo para preservar el backbone) y gradient checkpointing en bf16. El autor justifica el orden por la isomorfía estructural entre razonamiento legal y matemático (identificación de premisas, encadenamiento lógico, manejo de excepciones). La innovación destacable es el uso del profesor Thinking en lugar de Instruct: sus distribuciones softmax de mayor entropía, a T=2.0, exponen al estudiante a un paisaje más rico de estrategias de derivación alternativas.

## Capacidades

- Generación de texto causal en inglés con formato de instrucción (`### Instruction:` / `### Response:`).
- Razonamiento STEM con trazas de derivación: matemáticas, física, álgebra lineal, ecuaciones diferenciales, electromagnetismo, mecánica, ingeniería, cálculo avanzado y biología.
- Razonamiento legal básico: distinción de figuras jurídicas, argumentación estructurada y respuesta a instrucciones del dataset Lawyer-Instruct.
- Formato de derivación rigurosa heredado de la etapa 1 (problema, prueba, respuesta final).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible.
- Capacidades multilingües: limitadas al inglés declarado.
- Modo thinking explícito, visión o audio: no disponible.

## Casos de uso

- Tutor de refuerzo STEM en el borde: desplegado cuantizado en un portátil o teléfono, puede resolver problemas de cálculo o mecánica clásica mostrando la derivación paso a paso, útil en entornos sin conectividad.
- Asistente de primera línea para estudiantes de derecho: responde preguntas sobre diferencias entre figuras jurídicas (por ejemplo, felony frente a misdemeanor) con estructura de premisa y conclusión, adecuado para consultas de repaso.
- Filtro y preclasificación de consultas legales: al ser barato de ejecutar, puede etiquetar y enrutar consultas antes de enviarlas a un modelo mayor, reduciendo coste en pipelines de atención.
- Generación de explicaciones didácticas en plataformas educativas: produce derivaciones con formato fijo que se pueden renderizar directamente en interfaces de aprendizaje.
- Prototipado rápido de aplicaciones de razonamiento en hardware consumer: sirve para validar prompts y flujos de derivación antes de escalar a modelos mayores, gracias a su huella de memoria reducida.
- Evaluación de técnicas de destilación: como caso de estudio reproducible de destilación profesor Thinking a estudiante 0,6B, útil en investigación sobre compresión de modelos.
- Asistente offline de resolución de ejercicios de física o ecuaciones diferenciales en dispositivos con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones del split de validación.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 1,5 GB para pesos (751M parámetros × 2 bytes) más overhead de activaciones; el repo ocupa 1,5 GB.
- El autor afirma que cuantizado ocupa menos de 500 MB, lo que permitiría ejecución en CPU y dispositivos móviles; el formato de cuantización no se especifica.
- GPU recomendadas: cualquier GPU consumer moderna sirve; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y en GPUs de portátil con 4 GB o más.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference y endpoints compatibles según los tags; llama.cpp u Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT | 0,6B | 1024 | Apache 2.0 | Destilación STEM + SFT legal |
| Qwen/Qwen3-0.6B (base) | 0,6B | mayor que 1024 según modelo original (no verificado aquí) | Apache 2.0 | Modelo generalista de referencia |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (profesor) | 30B totales, ~3B activos | no disponible | no disponible | MoE con razonamiento extendido |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, contexto de entrenamiento y licencia.

## Limitaciones y advertencias

- Contexto de entrenamiento de solo 1024 tokens: no apto para documentos largos, conversaciones multi-turno extensas ni recuperación aumentada con muchos fragmentos.
- Idioma limitado al inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación elevado en un modelo de 0,6B, especialmente en derecho, donde las citas normativas inventadas son un riesgo serio.
- El ajuste legal se hizo sobre un único dataset (Lawyer-Instruct) con 1 época; la cobertura y calidad del dominio legal no están verificadas.
- Sesgos: no documentados por el autor; al derivarse de Qwen3 y de datasets específicos, hereda los sesgos de ambos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni evaluaciones de seguridad.
- El modelo no debe usarse como asesoramiento legal real sin supervisión humana.
- Los tags mencionan "convergentintel" y "edge", pero no hay documentación sobre latencia real en dispositivos móviles.
- No se especifican formatos de cuantización ni artefactos GGUF publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Autor de los datasets STEM: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
