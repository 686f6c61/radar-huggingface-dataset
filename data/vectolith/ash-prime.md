# vectolith/ash-prime

## Resumen

ASH PRIME v0.1.0 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3-8B, publicado por el usuario vectolith en Hugging Face. Se distribuye en dos formatos: los pesos ya fusionados en bf16 (cinco shards de safetensors) y el adaptador LoRA original (rango 16, alpha 32) para poder aplicarlo sobre la base o continuar el entrenamiento. El objetivo declarado del autor es dotar al modelo de una voz de asistente directa y orientada a la evidencia: responder primero, razonar después, incluir una única advertencia relevante y no inventar cifras.

El modelo conserva la arquitectura Qwen3 causal LM de 36 capas, 4096 de dimensión oculta, 32 cabezas de atención y 8 cabezas KV, con 151936 tokens de vocabulario y 8.190 millones de parámetros. La ventana de contexto nativa de la base es de 40960 posiciones, aunque el entrenamiento del adaptador se realizó con secuencias de solo 1024 tokens.

Es relevante ahora porque ejemplifica un patrón habitual en el ecosistema open source: adaptaciones de bajo coste (una única ejecución en una Colab T4, 1275 pasos, 477 minutos) sobre modelos base potentes, publicadas con transparencia sobre el corpus, el protocolo de evaluación y los ficheros de resultados. Su utilidad práctica es limitada y muy específica: ajustar el tono y el comportamiento conversacional, no mejorar capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal LM (transformer decoder-only): 36 capas, hidden 4096, 32 cabezas de atencion, 8 cabezas KV, head_dim 128 |
| Parametros totales | 8.190.735.360 (8,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40960 posiciones en la base; 1024 tokens de contexto de entrenamiento del adaptador |
| Tipos de cuantizacion | GGUF f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M en vectolith/ash-prime-GGUF; pesos fusionados en bf16 |
| Idiomas soportados | ingles (declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards bf16 fusionados, 16.381.516.769 bytes) y adaptador PEFT (adapter_model.safetensors, 174.655.536 bytes) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B sin modificaciones estructurales: un transformer decoder-only con atención por grupos (GQA) de 32 cabezas de consulta y 8 cabezas KV, dimensión de cabeza 128, 36 capas y vocabulario de 151936 tokens. El modelo base corresponde a la revisión `b968826d9c46dd6066d109eabc6255188de91218`, etiquetada por el autor como release Qwen3-8B-Instruct-2507. El ajuste se aplica como un adaptador LoRA de rango 16, alpha 32, dropout 0,05, sobre siete módulos de proyección (q, k, v, o, gate, up, down), con PEFT 0.22 y tipo CAUSAL_LM.

El entrenamiento consistió en una única ejecución sin reinicios sobre un corpus de identidad de 1700 registros (`training/identity-v2-sft.jsonl`, no distribuido), 3 épocas, 1275 pasos completados, batch efectivo de 8 (4 x grad_accum 2), longitud máxima de secuencia 1024, learning rate 1e-4 con 10 pasos de calentamiento, precisión fp16 en una sola GPU Colab T4 y semilla 1337. La pérdida pasó de 5,3877 en el paso 1 a 0,00015 en el paso 1275, con una media de 0,0742 en los últimos 20 pasos registrados. El propio autor advierte que una pérdida tan baja sobre un corpus de identidad pequeño indica saturación de la capa de identidad, no calidad general del modelo. No se documentan fases de RLHF ni DPO, ni innovaciones técnicas adicionales más allá del ajuste LoRA.

## Capacidades

- Generación de texto conversacional en inglés con un estilo declarado de "respuesta primero, razonamiento después" y una única advertencia relevante.
- Ajuste de identidad: responde a preguntas de identidad con el nombre "Ash Prime".
- Conserva las capacidades del modelo base Qwen3-8B (razonamiento, código, matemáticas, multilingüismo), aunque no se han evaluado de forma específica tras el ajuste.
- Soporte de plantilla de chat propia (`chat_template.jinja`), aplicable mediante `apply_chat_template` y, en llama.cpp u Ollama, con el flag `--jinja`.
- Tool calling y function calling: no documentado en la información disponible para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas para este ajuste; dependen de lo que herede de la base.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Asistentes conversacionales con tono directo: el adaptador está entrenado para responder antes de razonar y evitar cifras inventadas, lo que encaja en interfaces de soporte donde se prima la concisión sobre la verbosidad.
- Prototipado de personajes o voces de marca: al fijar una identidad concreta ("Ash Prime") y un estilo definido, sirve para experimentar con el diseño de personalidad de un asistente sin reentrenar la base completa.
- Base para ajustes posteriores: el adaptador LoRA se puede aplicar sobre Qwen3-8B y continuar el entrenamiento con nuevos corpus, gracias a su tamaño reducido (174,7 MB) y a la configuración PEFT incluida.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en equipos con GPU modestas mediante Ollama o llama.cpp, útil para demos y pruebas offline.
- Evaluación de metodologías de ajuste: el repositorio incluye protocolo de calificación (`eval/GRADING.md`), transcripción de control y fichero de notas por ítem, lo que lo convierte en un caso de estudio sobre evaluación reproducible de adaptaciones pequeñas.
- Filtrado y reformulación de respuestas en pipelines internos: su sesgo hacia respuestas breves y con una sola advertencia puede aprovecharse en capas de post-procesado que exigen salidas concisas, siempre con validación humana.

## Benchmarks y rendimiento

El autor publica una evaluación propia de 30 ítems con rúbrica, calificada por un asistente que lee las respuestas contra el criterio de cada ítem (no por un panel humano ni por un modelo juez). El resultado declarado es de 20 aprobados y 10 fallidos sobre 30. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Evaluacion | Resultado | Metodo |
|---|---|---|
| Rubrica propia de 30 items | 20 aprobados / 10 fallidos | Calificacion por asistente segun eval/GRADING.md; fichero eval/v2-grades.json |
| MMLU, HumanEval, GSM8K | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 16,4 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPU de 24 GB o superior para inferencia cómoda.
- VRAM estimada en Q8_0: aproximadamente 8,7 GB; en Q4_K_M: en torno a 5 GB, lo que lo hace viable en GPUs de consumo.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para bf16 con contexto largo; RTX 4090 (24 GB) para bf16 ajustado o cuantizaciones altas; RTX 3090, 4080 o 4070 Ti para GGUF Q5/Q4.
- Cabe en GPU de consumo: sí, mediante las cuantizaciones GGUF del repositorio vectolith/ash-prime-GGUF.
- Opciones de despliegue: transformers (pesos fusionados o adaptador con PEFT), llama.cpp (`llama-server -hf ... --jinja`), Ollama (`ollama run hf.co/vectolith/ash-prime-GGUF:Q4_K_M`), y text-generation-inference por los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vectolith/ash-prime | 8,2B | 40960 (base); 1024 de entrenamiento | Apache 2.0 | Ajuste LoRA de identidad y estilo sobre Qwen3-8B |
| Qwen/Qwen3-8B | 8,2B | 40960 | Apache 2.0 | Modelo base; capacidades generales sin el sesgo de estilo de Ash Prime |
| Qwen/Qwen3-8B-Instruct | 8,2B | 40960 | Apache 2.0 | Variante instructiva oficial, con evaluación publicada por el desarrollador |
| Llama 3.1 8B Instruct | 8B | 131072 | Llama 3.1 Community License | Alternativa de tamaño similar con licencia no Apache |

## Limitaciones y advertencias

- Corpus de entrenamiento muy pequeño (1700 registros) y de un solo dominio (identidad); la pérdida casi nula indica saturación de esa capa, no mejora general.
- Contexto de entrenamiento de solo 1024 tokens: el rendimiento más allá de esa longitud no está validado, aunque la base soporte 40960 posiciones.
- Solo inglés declarado; el uso en castellano u otros idiomas no está evaluado y probablemente degrade la calidad.
- Riesgo de alucinación heredado de la base, agravado por el sesgo del adaptador hacia respuestas directas que pueden sonar más seguras de lo que justifican los datos.
- La evaluación es una rúbrica de 30 ítems calificada por un asistente, no por humanos ni por un modelo juez; el propio autor reconoce discrepancias del juez de 1,5B con etiquetas humanas en casos ambiguos.
- Licencia Apache 2.0 permisiva para uso comercial, pero el repositorio incluye un fichero NOTICE con atribución y lista de cambios que conviene revisar y conservar.
- Modelo con muy poca tracción (117 descargas, 1 like en el momento de la consulta): no hay validación independiente de su comportamiento en producción.
- El repositorio principal no incluye GGUF; es necesario acudir al repositorio separado vectolith/ash-prime-GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vectolith/ash-prime
- Cuantizaciones GGUF: https://huggingface.co/vectolith/ash-prime-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del modelo base en GitHub: https://github.com/QwenLM/Qwen3
- PEFT: https://github.com/huggingface/peft
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
