# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF es una distribucion en formato GGUF del modelo destilado por Reaperdoesntrun (Convergent Intelligence LLC, Research Division) a partir de Qwen/Qwen3-0.6B como alumno y Qwen/Qwen3-30B-A3B-Thinking-2507 como profesor. El objetivo declarado es comprimir aproximadamente 50 veces (unas 75 veces con Q4_K_M) un profesor MoE de 30B en un modelo de 0,6B que quepa en dispositivos de borde, moviles e incluso wearables, manteniendo capacidad de razonamiento STEM y nociones juridicas basicas.

El modelo parte de la arquitectura Qwen3-0.6B (transformer denso, 751.632.384 parametros segun safetensors) y se entrena en dos etapas: una destilacion de trazas de razonamiento (chain-of-thought) del profesor Thinking sobre 6.122 muestras STEM, seguida de un SFT juridico con el dataset Alignment-Lab-AI/Lawyer-Instruct a learning rate conservador. Esta version concreta es solo la cuantizacion GGUF, pensada para llama.cpp, Ollama y LM Studio.

Es relevante porque ejemplifica una tendencia practica: llevar razonamiento tipo "thinking" a entornos sin GPU, con licencia Apache 2.0 y pesos que caben en menos de 1 GB. La contrapartida, reconocida por el propio autor, es un techo de capacidad duro: 0,6B parametros no sostienen derivaciones largas ni matices juridicos finos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3-0.6B) |
| Parametros totales | 751.632.384 (0,75B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean n_ctx=1024) |
| Tipos de cuantizacion | F16 (~1,3 GB), Q8_0 (~700 MB), Q5_K_M (~500 MB), Q4_K_M (~400 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo fuente esta en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B: un transformer denso decoder-only de 0,75B parametros. Sobre esa base se aplica un pipeline de dos etapas documentado por el autor. La primera es destilacion de conocimiento desde Qwen3-30B-A3B-Thinking-2507, un MoE de 30B en modo Thinking, sobre 6.122 muestras de chain-of-thought STEM. El entrenamiento combina cross-entropy ponderada por demostracion (peso 2,5x decreciente a 1,5x sobre tokens de derivacion) con divergencia KL a temperatura 2.0, aprovechando que el profesor Thinking genera trazas extendidas con distribuciones de mayor entropia.

La segunda etapa es un SFT supervisado sobre Alignment-Lab-AI/Lawyer-Instruct con learning rate 5e-6, deliberadamente bajo para anadir razonamiento juridico sin sobrescribir el sustrato STEM. El autor menciona marcos matematicos propios ("Discrepancy Calculus", "Topological Knowledge Distillation", operador de discrepancia y descomposicion BV) documentados en la model card del modelo fuente, sin detallar hiperparametros en esta ficha GGUF. No se documentan tecnicas de decodificacion especulativa ni atencion lineal; la cuantizacion no altera la arquitectura.

## Capacidades

- Generacion de texto conversacional e instruccional en ingles, con dos formatos de prompt diferenciados (derivacion STEM y `### Instruction:` / `### Response:`).
- Razonamiento tipo chain-of-thought heredado del profesor Thinking, orientado a matematicas, fisica y disciplinas STEM.
- Resolucion de problemas con derivacion explicita ("show a rigorous derivation"), aunque con degradacion mas alla de ~8 pasos segun el autor.
- Razonamiento juridico basico: conceptos generales como promissory estoppel, diferencias entre felony y misdemeanor.
- Despliegue en borde: inferencia en CPU via llama.cpp, Ollama, LM Studio y runtimes compatibles GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline `text-generation`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito con tokens de control.

## Casos de uso

- Asistente educativo offline en movil o tableta: el modelo corre en Q4_K_M (~400 MB) dentro de una app local y resuelve dudas de matematicas y fisica mostrando pasos, sin conexion ni coste de API.
- Tutor de derivaciones cortas en entornos STEM: con el formato de prompt de derivacion, sirve para problemas de hasta ~8 pasos donde el estudiante necesita ver el razonamiento, no solo la respuesta.
- Filtro o preprocesador en pipelines de razonamiento: por su bajo coste, puede clasificar o esbozar soluciones antes de escalar a un modelo mayor, reduciendo llamadas al modelo grande.
- Primer nivel de triaje juridico en herramientas internas: responde definiciones y conceptos generales (por ejemplo, que es promissory estoppel) para orientar al usuario antes de derivar a un profesional, con la advertencia explicita de que no sustituye asesoramiento legal.
- Demostraciones y prototipos en wearables o IoT: con Q4_K_M y contexto de 1024 tokens, encaja en dispositivos con poca memoria y permite validar experiencias de voz/texto sin infraestructura.
- Evaluacion de tecnicas de destilacion: sirve como caso de estudio reproducible para investigadores que quieran medir cuanto razonamiento STEM sobrevive a una compresion 50x desde un profesor MoE de 30B.
- Generacion de documentacion tecnica breve y explicaciones paso a paso en ingles dentro de herramientas de desarrollo locales (plugins de IDE, CLI), donde la latencia en CPU es aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, GSM8K, HumanEval ni comparaciones cuantitativas con otros modelos; solo afirma cualitativamente la compresion (50x parametros, ~75x con Q4_K_M) y advierte de la degradacion en pruebas multi-paso.

## Requisitos de hardware

- VRAM/RAM estimada: F16 ~1,3 GB; Q8_0 ~700 MB; Q5_K_M ~500 MB; Q4_K_M ~400 MB. Al ejecutarse en CPU via llama.cpp, la memoria requerida es aproximadamente el tamano del fichero mas el contexto (n_ctx configurable; los ejemplos usan 1024).
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) puede ejecutarlo con holgura, pero el caso de uso declarado es CPU y borde.
- Cabe en GPU consumer: si, en practicamente todas, incluida VRAM integrada y movil. El autor lo presenta como apto para smartwatch e IoT con Q4_K_M.
- Opciones de despliegue: llama.cpp (CLI y binding Python `llama_cpp`), Ollama (mediante Modelfile), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo ni latencias por hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF | 0,75B | no disponible | Apache 2.0 | GGUF | Destilado de un profesor MoE 30B Thinking + SFT juridico; solo ingles |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en esta ficha | Apache 2.0 | safetensors | Modelo original sin destilacion ni SFT; referencia de partida |
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF (mismo autor) | 1,7B | no disponible | Apache 2.0 | GGUF | Variante mayor de la misma serie, mas capacidad a costa de tamano |
| Qwen3-0.6B-STEM-Proof-Distilled-Thinking (mismo autor) | 0,6B | no disponible | Apache 2.0 | safetensors | Solo etapa 1, sin capa juridica |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Techo de capacidad duro: 0,6B parametros implica errores que modelos mayores evitan; el autor lo reconoce explicitamente.
- Derivaciones multi-paso mas alla de ~8 pasos se degradan.
- El razonamiento juridico cubre conceptos generales pero carece de matiz; no sustituye asesoramiento legal profesional.
- Riesgo de alucinacion en hechos, citas y pasos intermedios de demostraciones; el autor recomienda verificar siempre las salidas criticas.
- Solo soporta ingles; no se documenta multilingue.
- Longitud de contexto no especificada; los ejemplos usan 1024 tokens, lo que limita conversaciones largas y documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de garantias hace recomendable una evaluacion propia antes de produccion.
- La model card incluye afirmaciones matematicas propias ("Discrepancy Calculus", "Topological Knowledge Distillation") sin validacion externa en la informacion disponible; tratarlas como descripcion del autor, no como resultado verificado.
- El repositorio tiene 0 likes y 4.257 descargas; es un proyecto de investigacion pequeno, sin ecosistema de soporte amplio.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Modelo fuente (precision completa): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Variante solo STEM (etapa 1): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking
- Variante 1.7B GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset juridico: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Perfil del autor: https://huggingface.co/reaperdoesntknow
