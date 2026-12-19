# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT es un modelo de lenguaje causal de 0,6 mil millones de parametros desarrollado por Reaperdoesntrun, de la division de investigacion de Convergent Intelligence LLC. Parte del modelo base Qwen/Qwen3-0.6B y se somete a un pipeline de dos etapas: primero una destilacion de conocimiento (knowledge distillation) desde el profesor Qwen/Qwen3-30B-A3B-Thinking-2507, un MoE de 30B parametros totales y unos 3B activos por token, y despues un ajuste supervisado (SFT) sobre datos de instrucciones legales.

El objetivo declarado es transferir capacidad de razonamiento estructurado a un modelo de 0,6B, con una ratio de compresion de 50x respecto al profesor. El autor sostiene que el profesor en variante Thinking produce trazas de deliberacion extendidas que transfieren mejor la estructura de razonamiento que un profesor Instruct, algo especialmente relevante cuando el estudiante solo dispone de 0,6B parametros. El modelo se distribuye con licencia Apache 2.0 y esta orientado a despliegue en dispositivos con recursos limitados (edge, movil).

La relevancia actual radica en su enfoque de destilacion hibrida (cross-entropy ponderada por prueba mas divergencia KL) y en el uso de dos dominios encadenados: STEM primero y legal despues, bajo la hipotesis de que el razonamiento legal es estructuralmente isomorfo al matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (causal LM, RoPE, GQA) |
| Parametros totales | 751.632.384 (0,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (el autor menciona "under 500MB quantized" sin detallar formatos) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Arquitectura transformer causal tipo Qwen3 con RoPE (rotary positional embeddings) y GQA (grouped-query attention). El modelo se construye en dos etapas secuenciales sobre el checkpoint Qwen/Qwen3-0.6B.

Etapa 1, destilacion de conocimiento para construir el esqueleto de razonamiento STEM. Profesor: Qwen3-30B-A3B-Thinking-2507 (MoE, 30B totales, ~3B activos). Datos: 6.122 muestras de chain-of-thought STEM en 12 dominios (Physics 2.254, Linear Algebra 667, Differential Equations 636, Electromagnetism 580, Mathematics 576, Engineering 574, Classical Mechanics 343, Theoretical Mechanics 307, Advanced Calculus 268, Modern Physics 177, Physiology 114, Molecular Biology 71), con split 95/5 y semilla 42. Funcion de perdida compuesta: Proof-Weighted Cross-Entropy al 55% (peso 2,5x sobre tokens de derivacion, decae a 1,5x) y Knowledge Distillation KL Divergence al 45% con temperatura T=2.0 escalada por T². Hiperparametros: 1 epoca, 5.815 muestras de entrenamiento, batch efectivo 8, learning rate 1,5e-5 a 1e-6 (coseno), precision bf16. Formato de entrenamiento con secciones "Problem", "Proof" y "Final Answer".

Etapa 2, SFT sobre el dataset Alignment-Lab-AI/Lawyer-Instruct con SFTTrainer de TRL. Formato de prompt con bloques "### Instruction:" y "### Response:". Hiperparametros: 1 epoca, batch efectivo 8, learning rate 5e-6 (inferior a la etapa 1 para preservar el backbone), gradient checkpointing activado, precision bf16.

## Capacidades

- Generacion de texto en ingles con formato conversacional e instruccional.
- Razonamiento paso a paso en dominios STEM: fisica, matematicas, algebra lineal, ecuaciones diferenciales, electromagnetismo, mecanica clasica y teorica, calculo avanzado, ingenieria, fisiologia y biologia molecular.
- Derivaciones rigurosas con estructura explicita de problema, prueba y respuesta final.
- Razonamiento legal basado en instrucciones (dataset Lawyer-Instruct).
- Soporte de etiquetas think heredado del modelo base Qwen3 (el autor no detalla su comportamiento tras el fine-tuning).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponibles en la informacion proporcionada.
- Multilingue: no; solo ingles.
- Vision o audio: no disponible.

## Casos de uso

- Tutoria STEM en dispositivo local: el modelo genera derivaciones paso a paso en fisica o matematicas y cabe en menos de 500 MB cuantizado, por lo que puede ejecutarse en un movil o un portatil sin GPU dedicada para apoyo educativo offline.
- Asistente legal de primera linea: el SFT sobre Lawyer-Instruct permite responder preguntas sobre conceptos juridicos basicos (por ejemplo, diferencias entre delito grave y falta) en entornos con requisitos de privacidad, ya que la inferencia ocurre en local.
- Generacion de explicaciones tecnicas en documentacion: puede producir derivaciones y justificaciones matematicas para manuales de ingenieria o notas de laboratorio, aprovechando el formato "Problem / Proof / Final Answer".
- Clasificacion y resumen de problemas de fisica: dado un enunciado, el modelo puede estructurar la resolucion y senalar los pasos clave, util como preprocesador en pipelines de datos cientificos.
- Prototipado rapido de chatbots de dominio: al ser un modelo de 0,6B con licencia Apache 2.0, sirve como linea base para experimentar con destilacion o para validar pipelines de inferencia en edge antes de escalar a modelos mayores.
- Evaluacion de tecnicas de destilacion: investigadores pueden reproducir o comparar el pipeline de dos etapas (Thinking teacher + SFT legal) como referencia en estudios sobre transferencia de razonamiento a modelos pequenos.
- Inferencia en entornos embebidos o sin conectividad: con cuantizacion por debajo de 500 MB, es viable en Raspberry Pi, moviles o navegadores para tareas de generacion de texto acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 1,5 GB de pesos mas overhead de activaciones y cache KV; cuantizado, el autor indica menos de 500 MB.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente en bf16; en cuantizacion, CPU o iGPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag en el Hub), endpoints compatibles; llama.cpp, Ollama o vLLM no estan confirmados en la informacion disponible, aunque el formato safetensors permite conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT | 0,6B | 1024 (entrenamiento) | Apache 2.0 | Destilado de Qwen3-30B-A3B-Thinking-2507, SFT legal |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en esta ficha | Apache 2.0 | Modelo base sin destilacion ni SFT legal |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (profesor) | 30B totales / ~3B activos | no disponible en esta ficha | no disponible en esta ficha | MoE profesor usado en la destilacion |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto de solo 1024 tokens en entrenamiento, insuficiente para conversaciones largas o documentos extensos.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Tamano de 0,6B: alta probabilidad de alucinacion en hechos, citas legales y resultados numericos; requiere verificacion en produccion.
- El SFT legal sobre un dataset de instrucciones puede introducir sesgos propios de ese corpus y del sistema juridico de origen (no especificado).
- La destilacion desde un profesor Thinking puede transferir trazas de razonamiento extensas que consumen contexto rapidamente dentro de los 1024 tokens.
- El autor no publica benchmarks ni evaluaciones independientes; el rendimiento real no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B y el dataset Lawyer-Instruct tienen sus propias condiciones que conviene revisar.
- El modelo no declara soporte de tool calling ni de agentes; no debe asumirse en pipelines que lo requieran.
- El repo ocupa 1,5 GB, lo que sugiere pesos en bf16/fp32; la cuantizacion mencionada por el autor no viene acompanada de artefactos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Autor de datasets STEM: https://huggingface.co/0xZee
- Organizacion: https://convergentintel.com
