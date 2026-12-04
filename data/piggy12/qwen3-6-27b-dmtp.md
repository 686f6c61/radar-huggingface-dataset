# Piggy12/Qwen3.6-27B-DMTP

## Resumen

Qwen3.6-27B-DMTP es un modelo borrador (draft model) para decodificación especulativa sobre el modelo objetivo Qwen/Qwen3.6-27B, desarrollado por el usuario Piggy12 y publicado bajo licencia Apache 2.0. No es un modelo generativo completo: implementa la técnica DMTP (Dual-anchor MTP + DFlash2), que combina la predicción nativa del primer token del módulo MTP del modelo base con el borrador paralelo por bloques de DFlash2. Su propósito es acelerar la inferencia del modelo de 27B proponiendo varios tokens candidatos por ronda de verificación, que el modelo objetivo valida después.

El repositorio contiene únicamente los pesos del borrador (1.166.809.600 parámetros, 2,3 GB en BF16), no el modelo de 27B ni su módulo MTP nativo ni la cabeza de lenguaje compartida, que deben aportarse por separado. La arquitectura del borrador consta de cinco capas con tamaño oculto 5120 e intermedio 6144, y consume características del modelo objetivo extraídas de las capas 0, 15, 30, 45 y 60.

Es relevante porque aborda el cuello de botella de latencia en despliegues de modelos grandes: según la evaluación del autor, DMTP eleva la longitud aceptada por verificación frente a un DFlash2 equivalente en tareas de código, matemáticas, agente, SWE y horizonte largo, sin entrenamiento específico en datos de agentes. El modelo fue creado el 16 de noviembre de 2026 y actualizado el 30 de noviembre de 2026, con 446 descargas y 5 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificación especulativa (DMTP: MTP nativo + DFlash2 paralelo), 5 capas, hidden size 5120, intermediate size 6144 |
| Parametros totales | 1.166.809.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como propiedad del borrador; la evaluación usa límite de contexto de 262.144 tokens sobre el modelo objetivo |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), PyTorch |

## Arquitectura y entrenamiento

El borrador sigue un esquema de dos anclas. Primero, el módulo MTP nativo del modelo objetivo propone el primer token candidato T1. Después, DFlash2 recibe la secuencia `[A, T1, MASK, MASK, MASK, MASK, MASK, MASK]`, donde A es el último token emitido, y propone T2 a T7. La representación MTP que predijo T1 se normaliza y pasa por una red residual de rango 256 cuya salida se suma únicamente al embedding de entrada de T1: `E(T1) <- E(T1) + W_up SiLU(W_down RMS(h_MTP))`. El embedding de A, los seis embeddings MASK y la ruta original de características de contexto del objetivo permanecen inalterados. La proyección residual de salida se inicializó a cero al comienzo del entrenamiento.

El borrador incorpora módulos de convolución DFlash2 y un selector de candidatos de rango 256 con top-k 16, y toma características del objetivo de las capas 0, 15, 30, 45 y 60. Se entrenó sobre el dataset Huang2020/qwen3.6-27B-reasoning-regen con longitud máxima de secuencia de 3072, batch global de 128, tres épocas y paso final 41.209. Durante el entrenamiento, el modelo objetivo y el MTP nativo permanecieron congelados; T1 usa el token de referencia en entrenamiento y la propuesta del MTP en inferencia. Los pesos se publican en BF16.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen3.6-27B; no genera texto de forma autónoma.
- Propuesta de hasta siete tokens por ronda de verificación (T1 vía MTP nativo, T2-T7 vía DFlash2).
- Aceptación de borradores en tareas de código, matemáticas, conversación (MT-Bench), agentes, SWE y horizonte largo, según la evaluación del autor.
- Integración con SGLang mediante el algoritmo DFLASH y el backend de atención FA3.
- Soporte de token-level rejection sampling con siete propuestas por ronda.
- No soporta tool calling, function calling ni razonamiento multi-paso por sí mismo: esas capacidades residen en el modelo objetivo Qwen3.6-27B.
- Capacidades multilingües: no disponibles (dependen del modelo objetivo y de la cabeza compartida).

## Casos de uso

- Aceleración de inferencia de Qwen3.6-27B en producción: el borrador propone tokens que el objetivo verifica, reduciendo el número de pasos de decodificación necesarios para generar la misma salida; adecuado cuando la latencia es crítica y se dispone de GPUs con FA3.
- Servicio de chat de alto rendimiento: con MT-Bench mostrando una longitud aceptada por verificación de 4,1826 frente a 4,0044 de DFlash2, el borrador mejora el throughput en conversaciones multi-turno.
- Asistentes de código en IDE o CI/CD: en tareas de código la longitud aceptada sube a 4,6022 (frente a 3,9621 de DFlash2), lo que reduce el tiempo hasta la primera respuesta completa en autocompletado y generación de parches.
- Razonamiento matemático en producción: con 4,8871 de longitud aceptada en Math frente a 4,2909, es adecuado para pipelines que resuelven problemas paso a paso con el modelo objetivo.
- Cargas de trabajo agénticas y SWE: aunque el borrador no se entrenó con datos específicos de agentes, mejora la aceptación en Agent (4,6871 frente a 3,8197) y SWE (3,9427 frente a 2,9273), lo que lo hace útil en orquestadores de agentes que ejecutan muchas llamadas al modelo.
- Tareas de horizonte largo: con 4,3310 frente a 3,1929 en long-horizon, resulta apropiado para generación de documentos extensos o análisis con contexto muy largo, dentro del límite de 262.144 tokens usado en la evaluación.
- Despliegue con SGLang en clústeres TP4/TP8: el quick start del autor muestra configuración con `--tp-size 8`, `--speculative-algorithm DFLASH` y `--speculative-num-draft-tokens 8`, pensada para servir hasta 32 peticiones concurrentes.

## Benchmarks y rendimiento

Los datos publicados miden longitud aceptada por verificación (mayor es mejor), agregada sobre rondas de verificación, con rechazo por muestreo a nivel de token y siete propuestas por ronda. Configuración: TP4, concurrencia hasta 32, contexto de 262.144 tokens, hasta 28.000 tokens de salida, temperatura 1, top-p 1, top-k del objetivo sin restricción y CUDA Graphs de decodificación; 64 entradas fijas por tarea.

| Tarea | DFlash2 (long. aceptada/verificación) | DMTP dual-anchor (long. aceptada/verificación) |
|---|---|---|
| Code | 3,9621 | 4,6022 |
| Math | 4,2909 | 4,8871 |
| MT-Bench | 4,0044 | 4,1826 |
| Agent | 3,8197 | 4,6871 |
| SWE | 2,9273 | 3,9427 |
| Long-horizon | 3,1929 | 4,3310 |

No se han publicado resultados de benchmarks de precisión de tareas (MMLU, HumanEval, GSM8K) en la información disponible; el autor indica explícitamente que estas métricas miden aceptación del borrador, no precisión de resolución de tareas.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 2,3 GB en BF16 (1.166.809.600 parámetros); hay que sumar la VRAM del modelo objetivo Qwen3.6-27B, su módulo MTP nativo y la cabeza de lenguaje compartida.
- GPU recomendadas: la evaluación se realizó con TP4 y el quick start usa TP8; se requieren GPUs compatibles con FA3 (típicamente A100, H100 o superiores) para el backend de atención indicado.
- No cabe en GPU de consumo de forma aislada como sistema completo, ya que el objetivo de 27B en BF16 supera la VRAM de una RTX 4090; el borrador por sí solo sí cabría, pero no es funcional sin el objetivo.
- Opciones de despliegue: SGLang (rama `main` de sglang-dmtp) con `--speculative-algorithm DFLASH`; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; la mejora relativa se refleja en la longitud aceptada por verificación de la tabla anterior. La configuración de ejemplo limita `--context-length 3072` y `--max-total-tokens 65536`, con `--max-running-requests 32`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-DMTP | 1.166.809.600 (borrador) | no disponible (evaluado a 262.144 en el objetivo) | Borrador especulativo DMTP | Apache 2.0 | Hugging Face, 446 descargas |
| DFlash2 (baseline del autor) | no disponible | no disponible | Borrador especulativo paralelo | no disponible | no disponible como repo independiente en la información consultada |
| Qwen/Qwen3.6-27B | 27B (según nombre) | no disponible | Modelo objetivo generativo | no disponible en la información consultada | Hugging Face (modelo base) |

La comparación directa con otros borradores especulativos de la comunidad (por ejemplo, variantes EAGLE o Medusa) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Qwen/Qwen3.6-27B, su módulo MTP nativo y la cabeza de lenguaje compartida; el repositorio solo contiene pesos del borrador.
- La model card marca `inference: false`; el uso requiere la rama `main` de sglang-dmtp y dependencias FA3 compatibles, no un pipeline estándar de transformers.
- Las métricas publicadas miden aceptación de borradores, no precisión de las respuestas; no deben interpretarse como calidad del modelo objetivo.
- No se han publicado datos sobre sesgos, alucinación o comportamiento multilingüe del borrador; estos riesgos dependen del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo Qwen3.6-27B puede tener condiciones propias que deben verificarse por separado.
- El entrenamiento usó un único dataset (Huang2020/qwen3.6-27B-reasoning-regen) con longitud máxima de 3072; el comportamiento fuera de esa distribución no está caracterizado.
- El quick start del autor usa TP8 y desactiva radix cache, overlap schedule y warmup del servidor; son ajustes específicos que condicionan el rendimiento en producción.
- No hay información sobre cuantizaciones (GGUF, AWQ, GPTQ) ni sobre soporte en otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Piggy12/Qwen3.6-27B-DMTP
- Paper (arXiv:2611.37561): https://arxiv.org/abs/2611.37561
- HF Paper: https://huggingface.co/papers/2611.37561
- Blog del método: https://sylvan820.github.io/D-MTP/
- GitHub (sglang-dmtp): https://github.com/Sylvan820/sglang-dmtp/tree/main
- PR de SGLang: https://github.com/sgl-project/sglang/pull/50270
- Dataset de entrenamiento: https://huggingface.co/datasets/Huang2020/qwen3.6-27B-reasoning-regen
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
