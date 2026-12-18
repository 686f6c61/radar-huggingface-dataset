# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF es la version cuantizada en formato GGUF de un modelo de lenguaje de 0,6 mil millones de parametros desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division). Se construye en dos etapas sobre Qwen/Qwen3-0.6B: primero una destilacion de conocimiento desde el profesor Qwen3-30B-A3B-Thinking-2507 sobre 6.122 muestras STEM de chain-of-thought, y despues un ajuste supervisado (SFT) con el dataset Alignment-Lab-AI/Lawyer-Instruct para anadir razonamiento juridico.

El modelo busca comprimir un profesor de 30B (MoE con 3B activos) unas 50 veces en parametros, hasta un estudiante de 0,6B que quepa en dispositivos de borde, moviles o incluso relojes inteligentes. La relevancia actual reside en la tendencia de destilacion de modelos de razonamiento hacia tamanos extremadamente pequenos para despliegue local sin GPU dedicada, manteniendo trazas de deliberacion (etiquetas think) en matematicas, fisica y derecho.

Esta ficha corresponde exclusivamente a la variante GGUF para llama.cpp, con cuatro niveles de cuantizacion (F16, Q8_0, Q5_K_M y Q4_K_M) que van de ~1,3 GB a ~400 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B); no se detalla si es densa o hibrida en la informacion disponible |
| Parametros totales | 751.632.384 (~0,75B segun metadatos del Hub) |
| Parametros activos | No aplica (el estudiante es denso; el profesor Qwen3-30B-A3B-Thinking-2507 es MoE con 3B activos) |
| Longitud de contexto | No disponible (los ejemplos de uso emplean n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline de dos etapas documentado en la model card. La primera etapa consiste en destilacion de conocimiento desde Qwen/Qwen3-30B-A3B-Thinking-2507 hacia Qwen/Qwen3-0.6B usando 6.122 muestras STEM de chain-of-thought. El profesor en variante Thinking genera trazas de razonamiento extendidas con distribuciones de mayor entropia, lo que transfiere estructura deliberativa mas rica al estudiante. La funcion de perdida combina entropia cruzada ponderada por prueba (2,5x a 1,5x en tokens de derivacion) con divergencia KL a temperatura T=2,0. La segunda etapa aplica SFT sobre Alignment-Lab-AI/Lawyer-Instruct con una tasa de aprendizaje conservadora de 5e-6 para superponer razonamiento juridico sin sobrescribir el backbone STEM.

La model card menciona fundamentos matematicos propios (Discrepancy Calculus, Topological Knowledge Distillation, operador de discrepancia Df(x) y descomposicion BV) que supuestamente informan el pipeline de entrenamiento y se conservan tras la cuantizacion. No se proporcionan detalles tecnicos verificables sobre estos metodos ni sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset o si hubo RLHF/DPO. La cuantizacion GGUF se realiza con llama.cpp y preserva los pesos entrenados en precision completa.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento extendido (etiquetas think), heredado del profesor Thinking.
- Razonamiento matematico y fisico con trazas de derivacion paso a paso, orientado a problemas STEM.
- Razonamiento juridico general (conceptos como promissory estoppel, diferencias entre felony y misdemeanor) gracias al SFT con Lawyer-Instruct.
- Chain-of-thought explicito: el modelo puede producir derivaciones rigurosas cuando se le solicita con el formato de prompt STEM.
- Seguimiento de instrucciones mediante formato de prompt tipo Alpaca (### Instruction / ### Response).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: limitado; la propia model card advierte que las pruebas de mas de ~8 pasos degradan.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo thinking; no se menciona vision, audio ni otras modalidades.

## Casos de uso

- Tutoria STEM en dispositivos de borde: el modelo puede resolver problemas de matematicas y fisica mostrando derivaciones paso a paso, ejecutandose en un movil o reloj inteligente con la cuantizacion Q4_K_M (~400 MB) sin conexion a la nube.
- Asistente juridico de primera linea en aplicaciones moviles: gracias al SFT con Lawyer-Instruct, puede explicar conceptos legales generales (por ejemplo, diferencias entre delitos graves y leves) en entornos sin conectividad, siempre con verificacion humana posterior.
- Educacion offline en zonas sin infraestructura: al caber en ~400 MB, permite desplegar un tutor de matematicas y fisica en hardware de bajo coste (Raspberry Pi, moviles antiguos) mediante llama.cpp u Ollama.
- Generacion de explicaciones en pipelines de documentacion tecnica: el modelo puede redactar derivaciones y explicaciones de conceptos cientificos en ingles con el formato de prompt STEM, integrandose en scripts de Python via llama-cpp-python.
- Prototipado rapido de asistentes conversacionales: con la API compatible de endpoints y el formato Instruction/Response, sirve para validar flujos conversacionales antes de escalar a modelos mayores.
- Filtrado y clasificacion de consultas legales o STEM en el borde: el modelo puede preclasificar preguntas y generar respuestas preliminares en un dispositivo local, reduciendo llamadas a modelos en la nube en arquitecturas hibridas.
- Investigacion sobre destilacion de razonamiento: como artefacto reproducible (Apache 2.0) para estudiar la transferencia de trazas de deliberacion de un profesor MoE de 30B a un estudiante denso de 0,6B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,3 GB en F16, ~700 MB en Q8_0, ~500 MB en Q5_K_M y ~400 MB en Q4_K_M (tamanos de fichero; la VRAM real depende del contexto y del runtime).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer reciente (RTX 3060, RTX 4090) es sobrada, y el modelo esta pensado para CPU y dispositivos de borde.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en GPU integradas; la model card lo orienta a moviles, IoT y relojes inteligentes.
- Opciones de despliegue: llama.cpp (CLI y Python via llama-cpp-python), Ollama (creando un Modelfile a partir del GGUF), LM Studio y runtimes compatibles con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF (este) | ~0,75B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT | ~0,75B | No disponible | Sin benchmarks publicados | Apache 2.0 | Pesos completos en Hugging Face |
| Qwen3-0.6B-STEM-Proof-Distilled-Thinking | ~0,6B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (solo etapa 1, STEM) |
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF | ~1,7B | No disponible | Sin benchmarks publicados | No disponible | GGUF en Hugging Face (variante mayor) |

La comparativa se limita a la familia del mismo autor, ya que no hay datos de benchmarks ni de modelos externos equivalentes en la informacion disponible. Frente a la variante de 1,7B del mismo autor, este modelo prioriza el minimo consumo de memoria (~400 MB en Q4_K_M) a costa de capacidad; frente a la variante STEM pura, anade el SFT juridico.

## Limitaciones y advertencias

- Capacidad muy limitada: 0,6B es una restriccion dura de capacidad; el modelo comete errores que modelos mayores evitan.
- Razonamiento multi-paso fragil: las pruebas de mas de ~8 pasos degradan segun la propia model card.
- Razonamiento juridico superficial: cubre conceptos generales pero carece de matiz; no sustituye asesoramiento legal profesional.
- Riesgo de alucinacion: la model card recomienda verificar siempre las salidas criticas; no es sustituto de verificacion formal de pruebas.
- Solo ingles: no hay soporte multilingue declarado.
- Contexto limitado en los ejemplos (n_ctx=1024); la longitud maxima real no esta documentada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de Qwen3-0.6B (Apache 2.0) y del profesor Qwen3-30B-A3B-Thinking-2507, cuyos terminos conviene revisar.
- Metodologia de destilacion poco verificable: los fundamentos matematicos propios (Discrepancy Calculus, Topological Knowledge Distillation) no estan documentados con detalle tecnico en la informacion disponible.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento frente a alternativas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Modelo fuente (precision completa): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Variante solo STEM: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking
- Variante 1.7B GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset de SFT juridico: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Convergent Intelligence LLC: https://convergentintel.com
