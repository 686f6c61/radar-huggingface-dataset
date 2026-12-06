# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF es la version cuantizada en formato GGUF de un modelo de 0,6B parametros desarrollado por Reaperdoesntrun / Convergent Intelligence LLC (Research Division), obtenido mediante destilacion de conocimiento desde Qwen3-30B-A3B-Thinking-2507 hacia la base Qwen3-0.6B de Alibaba. El objetivo declarado es comprimir un profesor MoE de 30B en un estudiante denso de 0,6B (una reduccion de aproximadamente 50x en parametros, y cerca de 75x con cuantizacion Q4_K_M) manteniendo capacidades de razonamiento STEM y matematicas, para su despliegue en dispositivos de borde, moviles e incluso wearables.

El modelo se construye en dos etapas: primero una destilacion sobre 6.122 muestras de chain-of-thought de tipo STEM, y despues un ajuste supervisado (SFT) sobre el dataset Lawyer-Instruct para anadir razonamiento juridico. Esta version concreta solo aporta los pesos cuantizados en GGUF (F16, Q8_0, Q5_K_M y Q4_K_M), pensados para llama.cpp y runtimes compatibles como Ollama o LM Studio.

Es relevante ahora porque ejemplifica una tendencia practica: destilar modelos grandes con trazas de razonamiento extendido hacia estudiantes minusculos que caben en menos de 500 MB, habilitando inferencia local sin GPU dedicada. La licencia Apache 2.0 facilita su integracion comercial, aunque las limitaciones de capacidad de un 0,6B son reales y el autor las reconoce explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-0.6B), destilado de un profesor MoE Qwen3-30B-A3B-Thinking-2507 |
| Parametros totales | 751.632.384 (aproximadamente 0,75B) |
| Parametros activos | No aplica (el estudiante es denso; el profesor era MoE) |
| Longitud de contexto | No disponible (el ejemplo de codigo usa n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El estudiante es un transformer denso basado en Qwen3-0.6B. El entrenamiento se realizo en dos etapas. La primera consistio en destilacion de conocimiento desde Qwen3-30B-A3B-Thinking-2507 sobre 6.122 muestras de chain-of-thought STEM. Segun la model card, el profesor en variante Thinking produce trazas de razonamiento extendidas con distribuciones de mayor entropia, lo que transfiere una estructura de deliberacion mas rica al estudiante. La funcion de perdida combina entropia cruzada ponderada por prueba (proof-weighted cross-entropy, con peso 2,5x que decae a 1,5x sobre los tokens de derivacion) y divergencia KL a temperatura T=2,0.

La segunda etapa aplica SFT sobre el dataset Alignment-Lab-AI/Lawyer-Instruct con una tasa de aprendizaje conservadora de 5e-6, con el fin de anadir razonamiento juridico sobre el esqueleto STEM sin sobrescribirlo. La model card menciona fundamentos matematicos propios del autor (Discrepancy Calculus, Topological Knowledge Distillation) que supuestamente guian el pipeline, pero no se aportan detalles verificables ni publicaciones revisadas por pares. Esta version GGUF no reentrena nada: solo cuantiza los pesos del modelo fuente, y el autor afirma que las "fronteras estructurales" detectadas durante el entrenamiento quedan codificadas en los pesos y no dependen de la precision.

## Capacidades

- Generacion de texto conversacional e instruccional en ingles.
- Razonamiento matematico y demostraciones de tipo STEM con trazas de chain-of-thought (derivaciones paso a paso).
- Razonamiento fisico y cientifico basico heredado de la destilacion STEM.
- Razonamiento juridico general (conceptos como promissory estoppel, diferencias entre felony y misdemeanor), anadido en la etapa SFT.
- Seguimiento de instrucciones mediante dos formatos de prompt: derivacion STEM y formato Instruction/Response.
- Modo "thinking" implicito: el modelo fue destilado desde un profesor Thinking y produce trazas de razonamiento extendidas, aunque la model card no documenta etiquetas think explicitas en esta variante.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; el autor advierte que las pruebas de mas de aproximadamente 8 pasos degradan.
- Capacidades multilingues: limitadas al ingles.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Inferencia en dispositivos de borde y wearables: con Q4_K_M (aproximadamente 400 MB) el modelo cabe en relojes inteligentes o IoT con llama.cpp, permitiendo asistentes de razonamiento basico sin conectividad.
- Aplicaciones moviles offline: con Q5_K_M (aproximadamente 500 MB) se puede empaquetar en apps iOS/Android via llama.cpp u Ollama para responder consultas matematicas o cientificas sin enviar datos a la nube.
- Tutoria educativa de matematicas y fisica: el modelo genera derivaciones paso a paso, adecuado para explicar problemas de bachillerato o primeros cursos universitarios donde la profundidad no exceda unas pocas lineas de razonamiento.
- Asistencia juridica preliminar de bajo riesgo: gracias al SFT sobre Lawyer-Instruct, puede explicar conceptos legales generales (contratos, agravantes, diferencias entre figuras delictivas) en herramientas de divulgacion, siempre con verificacion humana.
- Prototipado rapido y pruebas de concepto: al ser un GGUF de menos de 1,3 GB en F16, sirve para validar pipelines de razonamiento destilado antes de escalar al modelo de 1,7B o al fuente en precision completa.
- Filtrado y clasificacion de razonamiento en pipelines de datos: puede generar cadenas de pensamiento cortas para etiquetar problemas STEM en corpus de entrenamiento o para aumentar datos sinteticos en entornos con recursos limitados.
- Educacion en entornos con hardware restringido: aulas o laboratorios sin GPU pueden ejecutar el modelo en CPU con llama.cpp para demostraciones de inferencia local y cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,3 GB en F16, unos 700 MB en Q8_0, unos 500 MB en Q5_K_M y unos 400 MB en Q4_K_M (mas overhead de contexto).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer moderna (RTX 3060 en adelante) acelera la inferencia, aunque el modelo esta pensado para CPU y movil.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 2 GB de VRAM, e incluso en iGPU y SoC moviles.
- Opciones de despliegue: llama.cpp (CLI y binding de Python llama-cpp-python), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el ejemplo de la model card usa n_ctx=1024 y max_tokens=512, lo que sugiere contextos cortos en despliegues de borde.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF (este) | 0,75B | No disponible | Destilacion STEM + SFT juridico, GGUF para borde | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (base) | 0,6B | No disponible en la informacion | Modelo generalista original de Alibaba | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-STEM-Proof-Distilled-Thinking | 0,6B | No disponible | Solo etapa 1, esqueleto STEM puro | Apache 2.0 (segun repositorio del autor) | Hugging Face |
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | 1,7B | No disponible | Variante mayor del mismo pipeline, GGUF | Apache 2.0 (segun repositorio del autor) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad restringida por el tamano: el propio autor advierte que 0,6B es una restriccion dura y que el modelo cometera errores que modelos mayores evitan.
- Degradacion en razonamiento largo: las demostraciones de mas de aproximadamente 8 pasos pierden calidad.
- Razonamiento juridico superficial: cubre conceptos generales pero carece de matices; no sustituye asesoramiento legal profesional.
- Riesgo de alucinacion: elevado en un modelo tan pequeno, especialmente en matematicas avanzadas y derecho; requiere verificacion de salidas criticas.
- Solo ingles: no hay soporte documentado de otros idiomas, lo que limita su uso en castellano.
- Contexto limitado: no se documenta la ventana nativa; los ejemplos usan 1024 tokens, insuficiente para documentos largos.
- Fundamentos matematicos no verificados: las referencias a "Discrepancy Calculus" y "Topological Knowledge Distillation" no cuentan con publicaciones revisadas por pares en la informacion disponible.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines agenticos complejos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y recomienda no usar el modelo como sustituto de verificacion formal de pruebas, asesoramiento legal licenciado o analisis profesional.
- Datos de benchmarks ausentes: no es posible evaluar su calidad de forma cuantitativa a partir de la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Modelo fuente en precision completa: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Variante solo STEM (etapa 1): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking
- Variante 1.7B GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor Qwen3-30B-A3B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset Lawyer-Instruct: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Sitio de Convergent Intelligence LLC: https://convergentintel.com
