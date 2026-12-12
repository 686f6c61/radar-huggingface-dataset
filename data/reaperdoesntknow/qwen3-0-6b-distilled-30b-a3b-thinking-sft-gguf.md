# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF

## Resumen

Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF es la variante cuantizada en formato GGUF de un modelo de lenguaje de pequeno tamano (751.632.384 parametros) obtenido mediante destilacion de conocimiento desde un profesor mucho mayor, Qwen3-30B-A3B-Thinking-2507. El desarrollo corre a cargo de Reaperdoesntrun, division de investigacion de Convergent Intelligence LLC. El objetivo es comprimir la capacidad de razonamiento STEM y legal de un modelo de 30B en un estudiante de 0.6B que quepa en dispositivos de borde, moviles e incluso hardware wearable.

El modelo parte de la base Qwen/Qwen3-0.6B y se construye en dos etapas: primero una destilacion de trazas de razonamiento (chain-of-thought) sobre 6.122 muestras STEM, y despues un ajuste supervisado (SFT) sobre el dataset Alignment-Lab-AI/Lawyer-Instruct para incorporar razonamiento legal. El resultado se distribuye en cuatro cuantizaciones GGUF (F16, Q8_0, Q5_K_M y Q4_K_M) pensadas para llama.cpp, Ollama y LM Studio.

La relevancia actual del modelo reside en su propuesta de compresion extrema: reducir aproximadamente 50 veces el numero de parametros del profesor (hasta 75x con Q4_K_M) manteniendo una estructura de deliberacion util para tareas de matematicas, fisica y derecho basico. Es un modelo de nicho, orientado a despliegues con restricciones severas de memoria, no a competicion en benchmarks generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B), destilado y ajustado con SFT |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE; el profesor si lo era) |
| Longitud de contexto | no disponible (los ejemplos de la model card usan n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo fuente se distribuye en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only heredado de Qwen3-0.6B, sin modificaciones estructurales en la variante GGUF: la cuantizacion solo reduce la precision de los pesos. El entrenamiento se realizo en dos etapas documentadas en la model card. La primera consistio en destilar el modelo Qwen3-30B-A3B-Thinking-2507 sobre 6.122 muestras de chain-of-thought STEM, empleando entropia cruzada ponderada por prueba (2,5x a 1,5x sobre tokens de derivacion) combinada con divergencia KL a temperatura 2.0. La eleccion del profesor en variante Thinking busca transferir trazas de razonamiento extendidas y distribuciones de mayor entropia.

La segunda etapa aplico SFT sobre Alignment-Lab-AI/Lawyer-Instruct con una tasa de aprendizaje conservadora de 5e-6, con el fin de anadir razonamiento legal sin sobrescribir el sustrato STEM. La model card menciona marcos matematicos propios del autor (Discrepancy Calculus, Topological Knowledge Distillation) como base teorica del pipeline, aunque no se aportan detalles verificables en la informacion disponible. No se documentan tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y razonamiento paso a paso con trazas de tipo chain-of-thought (etiquetas think en el modelo fuente).
- Razonamiento matematico y demostraciones formales de corta extension (hasta aproximadamente 8 pasos).
- Razonamiento fisico y problemas STEM de nivel basico y medio.
- Razonamiento legal general: conceptos como promissory estoppel, diferencias entre felony y misdemeanor.
- Soporte de dos formatos de prompt: derivacion STEM ("Solve the following problem carefully...") e instruccion ("### Instruction: ... ### Response:").
- Despliegue en llama.cpp, Ollama, LM Studio y runtimes compatibles con GGUF.
- Capacidad conversacional basica segun los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni multimodalidad.
- Multilingue limitado: solo ingles declarado.

## Casos de uso

- Asistente de estudio offline en movil: el modelo Q4_K_M (~400 MB) puede cargarse en un telefono mediante llama.cpp u Ollama para resolver dudas de matematicas y fisica sin conexion, aprovechando su cadena de razonamiento destilada.
- Tutoria de derivaciones STEM en entornos educativos con hardware limitado: tablets o mini-PC sin GPU dedicada pueden ejecutar el Q5_K_M (~500 MB) para generar explicaciones paso a paso de problemas de nivel secundaria y primeros cursos universitarios.
- Primer filtro de consultas legales en aplicaciones de divulgacion: el SFT sobre Lawyer-Instruct permite responder preguntas conceptuales (que es una felony, que es promissory estoppel) en interfaces de bajo coste, siempre con aviso de que no sustituye asesoramiento profesional.
- Prototipado rapido de pipelines de razonamiento: investigadores pueden validar plantillas de prompt STEM o legales en un modelo de 0.6B antes de escalar a modelos mayores, reduciendo coste de iteracion.
- Despliegue en dispositivos IoT o wearables: la cuantizacion Q4_K_M esta pensada explicitamente para hardware tipo smartwatch, habilitando asistentes locales de muy baja huella de memoria.
- Generacion de borradores de demostraciones en entornos con air-gap: al ser un GGUF ejecutable localmente, encaja en entornos sin red donde se requiere una primera version de una prueba matematica que luego se verifica manualmente.
- Educacion en fisica con ejemplos resueltos: el modelo puede producir explicaciones de fenomenos fisicos basicos con estructura de derivacion, util en plataformas de e-learning con presupuesto de computo minimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en F16, 700 MB en Q8_0, 500 MB en Q5_K_M y 400 MB en Q4_K_M (tamanos de archivo indicados en la model card; el consumo real anade overhead del runtime y de la cache KV).
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; el modelo esta pensado para CPU. Funciona en RTX 4090, RTX 3060 o incluso iGPU sin problema, pero no las aprovecha.
- Cabe en GPU consumer: si, en todas las GPU consumer actuales e incluso en SoCs moviles y wearables.
- Opciones de despliegue: llama.cpp (CLI y binding de Python), Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; los ejemplos de la model card usan n_ctx=1024 y hasta 512 tokens de generacion, lo que sugiere un uso orientado a respuestas cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF (este) | 751.632.384 | no disponible | Destilacion STEM + SFT legal | apache-2.0 | GGUF en HF |
| Qwen/Qwen3-0.6B (base) | ~0,6B | no disponible en esta ficha | Modelo generalista | apache-2.0 | safetensors en HF |
| Qwen3-0.6B-STEM-Proof-Distilled-Thinking (mismo autor) | ~0,6B | no disponible | Solo etapa 1 STEM | no disponible | safetensors en HF |
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF (mismo autor) | ~1,7B | no disponible | Variante mayor del mismo pipeline | no disponible | GGUF en HF |

La comparacion con modelos de otras familias (Llama, Phi, Gemma en el rango sub-1B) no puede completarse con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- Capacidad restringida por el tamano: 0,6B es una restriccion dura; el propio autor advierte que el modelo cometera errores que modelos mayores evitan.
- Las demostraciones multi-paso degradan a partir de aproximadamente 8 pasos.
- El razonamiento legal cubre conceptos generales pero carece de matiz; no sustituye a asesoramiento juridico profesional.
- Riesgo de alucinacion en derivaciones largas y en terminologia legal especifica; se recomienda verificacion manual de salidas criticas.
- Solo ingles declarado; no se garantiza calidad en castellano u otros idiomas.
- Entrenado sobre 6.122 muestras STEM y un dataset legal, un volumen reducido que limita la cobertura de dominios.
- La model card incluye afirmaciones teoricas (Discrepancy Calculus, Topological Knowledge Distillation) sin validacion externa documentada; tratar con cautela.
- Licencia apache-2.0 permite uso comercial, pero las limitaciones tecnicas desaconsejan su uso en produccion sin supervision humana.
- No dispone de soporte documentado de tool calling ni de agentes, lo que limita su integracion en pipelines automatizados complejos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT-GGUF
- Modelo fuente (full precision): https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B-Thinking-SFT
- Variante solo STEM: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking
- Variante 1.7B GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
- Convergent Intelligence LLC: https://convergentintel.com
- Perfil del autor en Hugging Face: https://huggingface.co/reaperdoesntknow
