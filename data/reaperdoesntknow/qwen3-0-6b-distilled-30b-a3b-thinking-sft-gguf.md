# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF es la version cuantizada en formato GGUF del modelo del mismo nombre desarrollado por reaperdoesntknow (Convergent Intelligence LLC, division de investigacion). Se trata de un estudiante Qwen3-0.6B destilado a partir del profesor Qwen3-30B-A3B-Thinking-2507 en una primera etapa centrada en cadenas de razonamiento STEM y, en una segunda etapa, ajustado con SFT sobre datos legales. El resultado es un modelo de 751.632.384 parametros que comprime aproximadamente 50x el tamano del profesor y que, en Q4_K_M, se reduce a unos 400 MB, lo que permite ejecutarlo en dispositivos de borde, moviles e incluso relojes inteligentes.

Su relevancia actual reside en la combinacion de tres factores: el formato GGUF lo hace compatible con llama.cpp, Ollama y LM Studio sin infraestructura GPU dedicada; la destilacion de trazas de razonamiento largas (etiquetas think y chain-of-thought) transfiere parte de la capacidad deliberativa del profesor; y la licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas. El repo acumula 9278 descargas desde su creacion en marzo de 2026.

La ficha describe la variante GGUF; el modelo fuente en precision completa y la metodologia detallada se documentan en el repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (variante Qwen3); el modelo fuente no detalla si emplea atencion lineal, pero la familia Qwen3 es transformer denso en el tramo 0.6B |
| Parametros totales | 751.632.384 (segun metadatos del Hub) |
| Parametros activos | no disponible (el modelo es denso, no MoE; el profesor si es MoE 30B-A3B) |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso fijan n_ctx=1024 |
| Tipos de cuantizacion | F16 (~1,3 GB), Q8_0 (~700 MB), Q5_K_M (~500 MB), Q4_K_M (~400 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se construye en dos etapas. La primera es una destilacion de conocimiento desde Qwen3-30B-A3B-Thinking-2507 hacia Qwen3-0.6B sobre 6122 muestras de cadenas de razonamiento STEM. La senal de entrenamiento combina entropia cruzada ponderada por prueba (factor 2.5x que decae a 1.5x en los tokens de derivacion) con divergencia KL a temperatura T=2.0 sobre las distribuciones del profesor. El profesor en su variante Thinking genera trazas de razonamiento extendidas con distribuciones de mayor entropia, lo que segun la model card transfiere una estructura de deliberacion mas rica al estudiante.

La segunda etapa aplica SFT sobre el dataset Alignment-Lab-AI/Lawyer-Instruct con una tasa de aprendizaje conservadora de 5e-6, con el objetivo de anadir razonamiento legal sobre la base STEM sin sobrescribirla. La model card menciona tambien un marco propio de "Discrepancy Calculus" y "Topological Knowledge Distillation" con un operador de discrepancia Df(x) y descomposicion BV, que el autor afirma integrado en los pesos y preservado tras la cuantizacion; no se aportan detalles formales verificables mas alla de la propia model card. No se especifica numero total de tokens de entrenamiento ni otros detalles de composicion del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto instruccional en ingles, con soporte de conversaciones de un turno segun pipeline_tag `conversational`.
- Razonamiento matematico y fisico con trazas de derivacion (chain-of-thought y etiquetas think heredadas del profesor Thinking).
- Razonamiento juridico general tras la etapa de SFT (conceptos como promissory estoppel, diferencia entre felony y misdemeanor).
- Prompting dual: formato de derivacion STEM ("Solve the following problem carefully...") y formato de instruccion ("### Instruction: ... ### Response:").
- Despliegue en llama.cpp, Ollama y LM Studio sin dependencias adicionales.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito controlable mas alla del heredado del formato de entrenamiento.

## Casos de uso

- Calculo y resolucion de problemas STEM en dispositivos sin GPU: por ejemplo, asistente offline en un portatil modesto con Q5_K_M (~500 MB) resolviendo derivadas, integrales o problemas de fisica basica; cabe en RAM y solo depende de llama.cpp.
- FAQ legal de primera linea en aplicaciones cotidianas: con el formato "### Instruction:" el modelo responde a preguntas conceptuales sobre terminologia y diferencias basicas de derecho en ingles; util como capa de triaje antes de derivar a especialista.
- Automatizacion en moviles y wearables: la variante Q4_K_M (~400 MB) permite embeber el modelo en apps moviles o relojes inteligentes con llama.cpp para asistencia offline en ingles.
- Generacion de explicaciones paso a paso para herramientas educativas: el formato de derivacion STEM permite producir explicaciones con trazas que pueden mostrarse al estudiante; apropiado cuando no se requiere rigor formal extremo.
- Prototipado rapido con LM Studio: descarga directa del GGUF y uso en escritorio con interfaz grafica para validar pipelines antes de sustituir por un modelo mayor.
- Razonamiento como fallback en sistemas IoT/edge: escenarios de baja conectividad donde se necesita un modelo que razona lo suficiente para tareas acotadas (unidades, formulas, clasificaciones simples) sin servidor externo.
- Pruebas comparativas academicas: uso del modelo como linea base pequena en estudios de destilacion y cuantizacion, por su tamano reducido y la disponibilidad de variantes F16 y Q8_0 lado a lado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica cuantitativa del modelo; solo se afirma la compresion de 50x en parametros y ~75x con Q4_K_M respecto al profesor Qwen3-30B-A3B-Thinking-2507.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 400 MB (Q4_K_M) y 1,3 GB (F16) de peso en memoria mas la cache KV; con n_ctx=1024 la sobrecarga es minima.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM sirve incluso en F16; en la practica el modelo es CPU-friendly y no requiere GPU dedicada.
- Consumer GPU: cabe holgadamente en cualquier GPU consumer actual (RTX 3060, RTX 4090, integradas de portatiles) y tambien en CPU pura, Raspberry Pi con glorietas modernas y dispositivos Android/iOS mediante llama.cpp.
- Opciones de despliegue: llama.cpp (CLI y binding Python llama_cpp), Ollama (creando Modelfile con FROM del GGUF), LM Studio. No hay pesos safetensors ni soporte documentado para vLLM o TGI.
- Latencia y throughput: no disponible; no se han publicado mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF (este) | 751M | no disponible | sin benchmarks | Apache 2.0 | GGUF en Hub |
| Qwen/Qwen3-0.6B (base original) | ~600M (referencia, datos exactos a consultar) | no disponible en esta informacion | sin datos en esta ficha | Apache 2.0 | safetensors y GGUF oficiales |
| Qwen3-0.6B-STEM-Proof-Distilled-Thinking (autor) | ~0.6B | no disponible | sin benchmarks | Apache 2.0 | solo etapa STEM |
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF (autor) | ~1.7B (variante mayor) | no disponible | sin benchmarks | Apache 2.0 | GGUF en Hub |

Los tres modelos del mismo autor comparten pipeline de destilacion pero difieren en tamano (0.6B frente a 1.7B) y en si incluyen o no la etapa SFT legal. La comparacion cuantitativa de rendimiento no es posible con la informacion disponible.

## Limitaciones y advertencias

- Capacidad intrinseca de 0.6B: la propia model card advierte de errores que modelos mayores evitan; las derivaciones de mas de ~8 pasos degradan.
- Razonamiento legal superficial: cubre conceptos generales pero carece de matiz; no sustituye asesoramiento legal profesional.
- Solo ingles: no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion: al ser un modelo pequeno con entrenamiento en SFT especifico, puede inventar referencias o pasos; no se recomienda en dominios de alta responsabilidad sin verificacion.
- No sustituye verificadores formales de pruebas ni analisis profesionales.
- Restricciones de licencia: Apache 2.0 sin clausulas adicionales documentadas, uso comercial permitido con atribucion y aviso de licencia; no hay informacion sobre datos de entrenamiento que pudieran imponer restricciones adicionales.
- Python params: el binding de llama_cpp usado en los ejemplos pasa el argumento `n_layout` inexistente; el parametro correcto es `n_ctx` segun llama-cpp-python, conviene revisar los ejemplos antes de copiarlos.
- Longitud de contexto no documentada: los ejemplos fijan 1024 tokens; no hay informacion sobre si el modelo soporta ventanas mayores en produccion.
- Procedencia experimental: es un modelo de investigacion de un desarrollador individual; conviene auditoria propia antes de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Modelo fuente (precision completa): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Variante solo etapa STEM: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking
- Variante 1.7B GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Perfil del autor: https://huggingface.co/reaperdoesntknow
