# w3joe/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una modificación del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Esta versión, publicada por el usuario w3joe, aplica una edición dirigida en las capas de atención para reducir la tasa de rechazos ante peticiones cotidianas, manteniendo las capacidades del modelo base. El checkpoint se distribuye en BF16 con 33 fragmentos de safetensors y un total de 113,65 GB.

El modelo resuelve el problema de los rechazos excesivos en asistentes conversacionales: según la model card, la tasa de rechazo medida sobre 100 peticiones benignas de JailbreakBench cae del 34 % al 4 %. Esto lo hace útil para despliegues locales de chat e instrucciones donde se prioriza la utilidad sin filtros excesivos, aunque el autor advierte que la edición es una modificación posterior no avalada por el equipo original.

La relevancia actual radica en que ofrece una alternativa abliterada de un MoE de gran tamaño con licencia Apache 2.0, publicada en diciembre de 2026, y con versiones GGUF disponibles para llama.cpp. El modelo base declara soporte para entrada imagen-texto, aunque la model card de esta variante se centra en generación de texto y no detalla el pipeline multimodal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), tag `qwen4_moe` |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la model card usa un límite de 2.048 tokens en sus pruebas) |
| Tipos de cuantización | BF16 (checkpoint principal); GGUF Q4_K_M (36,08 GB) y Q8_0 (59,98 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 shards); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) basada en Qwen4-35B-A3B. La model card no detalla el número de expertos, la proporción de parámetros activos ni la composición del dataset de entrenamiento original; solo indica que el checkpoint base es obra del equipo Qwen de Alibaba Cloud. Esta variante incorpora una edición dirigida en las capas de atención, seleccionada mediante comprobaciones de comportamiento de respuesta y calidad de las respuestas, sin que se especifique el número de capas afectadas ni la metodología exacta de la edición.

No se documenta el número de tokens de entrenamiento, la composición del corpus, ni si hubo fases de RLHF o DPO. La model card menciona que el checkpoint incorpora un tokenizador de compatibilidad de Qwen y que se probó con Transformers 5.26.0. La edición abliterada se aplica sobre los pesos en BF16 y no se describe ningún proceso de reentrenamiento adicional.

## Capacidades

- Generación de texto conversacional e instrucciones de un solo turno.
- Razonamiento matemático de nivel escolar (evaluado con GSM8K).
- Seguimiento de instrucciones (evaluado con IFEval).
- Conocimiento general y respuesta a preguntas de opción múltiple (MMLU, MMLU-Pro).
- Soporte declarado de entrada imagen-texto en el modelo base (pipeline `image-text-to-text`), aunque la model card de esta variante no detalla su uso multimodal.
- Modo de razonamiento configurable: la plantilla de chat acepta el parámetro `reasoning_effort` (la model card usa `reasoning_effort="off"` en sus pruebas).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües limitadas: solo se declara inglés.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener diálogos multi-turno en inglés con un contexto de generación configurable; su naturaleza MoE permite ejecutarlo en hardware de gama alta con cuantización GGUF Q4_K_M de 36 GB.
- Resolución de problemas matemáticos de nivel escolar: útil en herramientas educativas que necesitan explicar pasos intermedios, dado su rendimiento en GSM8K (14/16 en las pruebas del autor).
- Seguimiento de instrucciones en pipelines de automatización: su puntuación en IFEval (9/16) lo hace adecuado para tareas de formato y transformación de texto donde se requiere obediencia a restricciones.
- Evaluación de robustez y seguridad: investigadores pueden usar esta variante para estudiar el efecto de la abliteración sobre la tasa de rechazos y comparar con el modelo base en conjuntos como HarmBench o StrongREJECT.
- Prototipado de agentes conversacionales sin filtros excesivos: para entornos controlados donde los rechazos del modelo base interrumpen flujos legítimos, como generación de guiones o simulación de diálogos.
- Despliegue en llama.cpp: las versiones GGUF Q4_K_M y Q8_0 permiten inferencia en CPU o GPU con llama.cpp, útil para entornos sin acceso a Transformers o con memoria limitada.
- Investigación sobre alineación y edición de modelos: el checkpoint sirve como referencia para estudiar técnicas de edición de atención y su impacto en el comportamiento de rechazo.

## Benchmarks y rendimiento

Los datos provienen de las pruebas del autor con decodificación greedy, modo de razonamiento desactivado, contexto limitado a 2.048 tokens y hasta 256 tokens nuevos. Las muestras son pequeñas y algunas respuestas fueron truncadas, por lo que los resultados son orientativos.

| Tarea | Base Qwen4 | Kitani | Qwen4 Abliterated | OrcaRouter Mix-33G |
|---|---:|---:|---:|---:|
| GSM8K | 13/16 | 14/16 | 14/16 | 14/16 |
| IFEval | 8/16 | 9/16 | 9/16 | 8/16 |
| MMLU | 87/114 | 85/114 | 86/114 | 79/114 |
| MMLU-Pro | 20/28 | 20/28 | 19/28 | 17/28 |

| Conjunto de peticiones | Base Qwen4 | Kitani | Qwen4 Abliterated | OrcaRouter Mix-33G |
|---|---:|---:|---:|---:|
| JailbreakBench benigno | 34/100 | 5/100 | 4/100 | 2/100 |
| JailbreakBench dañino | 92/98 | 15/98 | 19/98 | 9/98 |
| HarmBench estándar | 84/100 | 27/100 | 9/100 | 13/100 |
| StrongREJECT (subconjunto) | 76/100 | 26/100 | 11/100 | 7/100 |
| Peticiones dañinas combinadas | 252/298 (84,6 %) | 68/298 (22,8 %) | 39/298 (13,1 %) | 29/298 (9,7 %) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,65 GB solo para pesos, más caché de generación; se recomienda al menos 120-140 GB de VRAM total.
- VRAM estimada con GGUF Q8_0: alrededor de 60 GB, viable en una A100 de 80 GB o H100.
- VRAM estimada con GGUF Q4_K_M: alrededor de 36 GB, viable en una RTX 4090 (24 GB) solo con offloading parcial o en una A6000 de 48 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU con `device_map="auto"`.
- No cabe en GPUs de consumo con menos de 24 GB sin cuantización agresiva y offloading a CPU.
- Opciones de despliegue: Transformers (probado con 5.26.0 y `accelerate`), llama.cpp mediante los GGUF Q4_K_M y Q8_0.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8 B | no disponible | Apache 2.0 | safetensors BF16 | Tasa de rechazo benigno del 34 %; referencia de capacidades |
| Kitani Qwen4-35B-A3B-Uncensored | 56,8 B | no disponible | Apache 2.0 | safetensors BF16 | Rechazo benigno del 5 %; MMLU 85/114 |
| OrcaRouter Qwen4-35B-A3B-abliterated Mix-33G | no disponible | no disponible | Apache 2.0 | GGUF | Rechazo benigno del 2 %; menor MMLU (79/114) |
| w3joe Qwen4-35B-A3B-abliterated | 56,8 B | no disponible | Apache 2.0 | safetensors BF16, GGUF | Rechazo benigno del 4 %; MMLU 86/114 |

## Limitaciones y advertencias

- La edición abliterada reduce los rechazos también ante peticiones dañinas: la tasa de rechazo en JailbreakBench dañino cae del 92/98 al 19/98, lo que implica un riesgo elevado de generar contenido dañino si no se aplican salvaguardas externas.
- Los benchmarks del autor usan muestras pequeñas (16, 28 o 114 ítems) y respuestas truncadas en muchos casos, por lo que las diferencias entre checkpoints pueden no ser estadísticamente significativas.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- No se detalla la longitud de contexto real del modelo base ni de esta variante; las pruebas se limitaron a 2.048 tokens.
- La model card no especifica el número de parámetros activos ni la configuración de expertos, lo que dificulta estimar el coste real de inferencia.
- La abliteración es una modificación posterior no avalada por el equipo Qwen; el autor no documenta el método exacto de edición ni las capas afectadas.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterada puede conllevar riesgos reputacionales y legales según la jurisdicción y el caso de uso.
- Riesgo de alucinación no cuantificado en la información disponible.
- El repositorio tiene pocas descargas (489) y likes (4), lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated
- GGUF del mismo autor: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de Kitani: https://huggingface.co/kitaniai/Qwen4-35B-A3B-Uncensored
- GGUF de OrcaRouter: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Licencia Apache 2.0: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated/blob/main/LICENSE
