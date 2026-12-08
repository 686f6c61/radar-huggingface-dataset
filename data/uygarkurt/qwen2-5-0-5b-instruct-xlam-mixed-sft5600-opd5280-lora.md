# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd5280-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd5280-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador se ha entrenado específicamente para tool calling estructurado y para la abstención cuando las herramientas ofrecidas no son relevantes para la consulta del usuario. El entrenamiento se realizó con la herramienta Post-Training Lab del propio autor y con el dataset uygarkurt/xlam-tool-calling-mixed.

El proceso de entrenamiento combina dos fases: primero un ajuste supervisado fino (SFT) de 5.600 actualizaciones y después una destilación on-policy (OPD) de 5.280 actualizaciones adicionales, en la que un profesor congelado (Qwen2.5-3B-Instruct) guía al estudiante mediante sus probabilidades por token sobre las respuestas generadas por el propio estudiante. Todo el entrenamiento se completó en 2,8 horas en una GPU de consumo, lo que convierte este adaptador en un caso de estudio sobre especialización eficiente de modelos pequeños.

El modelo es relevante porque aborda un problema práctico del despliegue de agentes: un modelo de 0,5B parámetros que aprende a emitir llamadas a herramientas en formato estructurado y, sobre todo, a no inventar llamadas cuando la herramienta no aplica. El adaptador se distribuye como pesos PEFT sobre el modelo base y está pensado para integrarse en pipelines de transformers con la librería peft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base; el adaptador LoRA añade un número no disponible de parámetros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, según la familia Qwen2.5; la evaluación del adaptador usa un límite de prompt de 640 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantización estándar de transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA/PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con 0,5B parámetros. El adaptador LoRA añade matrices de bajo rango entrenables sobre las capas del modelo base, manteniendo congelados los pesos originales. La model card no detalla el rango, el alpha ni las capas objetivo del adaptador.

El entrenamiento tiene dos etapas sobre el dataset mixto de tool calling uygarkurt/xlam-tool-calling-mixed. La primera etapa es un SFT de 5.600 actualizaciones (0,9 horas). La segunda es una destilación on-policy de 5.280 actualizaciones (1,9 horas) en la que el estudiante genera respuestas y aprende de las probabilidades por token de un profesor congelado, Qwen2.5-3B-Instruct. El total de entrenamiento fue de 2,8 horas, sin contar carga de modelo, preparación de datos ni evaluación externa. La innovación técnica destacable es la combinación SFT + OPD sobre un modelo de 0,5B en una GPU de consumo, con evaluación específica de relevancia e irrelevancia de herramientas.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emisión de llamadas a funciones en formato estructurado, con una precisión exacta de tool call del 68,93% en el split de test del dataset mixto.
- Abstención ante herramientas irrelevantes: capacidad entrenada explícitamente para no emitir llamadas cuando las herramientas ofrecidas no son pertinentes.
- Razonamiento básico y matemáticas elementales, limitado por el tamaño del modelo base (MMLU 39,34%, MATH-500 18,80%).
- Seguimiento de instrucciones a nivel de prompt (IFEval 32,53% en precisión estricta).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio, agentes multi-paso ni modo thinking.

## Casos de uso

- Enrutamiento de herramientas en asistentes conversacionales: el adaptador decide si la consulta del usuario requiere una herramienta y emite la llamada en formato estructurado, con una tasa de relevancia del 100% en el subconjunto evaluado. Es adecuado por su bajo coste de inferencia y su entrenamiento específico en formato xLAM.
- Filtrado de falsos positivos en pipelines de function calling: la capacidad de abstención permite descartar llamadas innecesarias antes de ejecutar acciones reales, reduciendo efectos secundarios en sistemas de producción.
- Prototipado rápido de agentes en GPU de consumo: al ser un adaptador sobre un modelo de 0,5B, se puede desplegar en portátiles o GPUs modestas para validar flujos de tool calling antes de escalar a modelos mayores.
- Generación de datos sintéticos de tool calling: el modelo puede producir ejemplos de llamadas correctas e incorrectas para aumentar datasets de entrenamiento de modelos mayores.
- Evaluación comparativa de técnicas de post-entrenamiento: sirve como referencia reproducible de SFT + OPD con profesor de 3B y estudiante de 0,5B, útil en investigación sobre destilación on-policy.
- Clasificación de intención con salida estructurada: el modelo puede mapear consultas a un conjunto cerrado de funciones y devolver JSON, integrándose en backends ligeros de atención al cliente o automatización interna.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; el split xLAM usa 2.546 ejemplos evaluados y 743 omitidos por el límite de 640 tokens de prompt):

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT starting adapter | SFT 5.600 | 39,42% | 18,00% | 31,24% | 78,99% | 96,86% | 53,04% | 83,33% | 49,46% |
| SFT + OPD (este adaptador) | OPD 5.280 | 39,34% | 18,80% | 32,53% | 68,93% | 87,51% | 57,04% | 100,00% | 8,82% |

La destilación on-policy mejora BFCL Single-turn FC (53,04% a 57,04%) y la relevancia (83,33% a 100,00%), pero degrada la precisión exacta de tool call (78,99% a 68,93%), la precisión de nombre de función (96,86% a 87,51%) y la detección de irrelevancia (49,46% a 8,82%). El autor no publica comparación con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; el adaptador LoRA añade una cantidad no disponible. En 4 bits, el modelo base cabe en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU con llama.cpp u Ollama (previa conversión del adaptador).
- Opciones de despliegue: transformers + peft (ruta nativa del adaptador), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp y Ollama tras fusionar el adaptador con el modelo base.
- Latencia y throughput: no disponibles en la model card. El entrenamiento se completó en 2,8 horas en una GPU de consumo, lo que sugiere una huella de cómputo muy baja, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA) | 0,5B | no disponible (base hasta 32.768) | Entrenado específicamente; BFCL single-turn 57,04% | no disponible | Hugging Face, 44 descargas |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Capacidad general, sin especialización | Apache 2.0 (según familia Qwen2.5) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 | Capacidad general | Apache 2.0 (según familia Qwen2.5) | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni del profesor en la información proporcionada, por lo que la comparación cuantitativa se limita a los resultados del adaptador. La licencia del adaptador no está declarada, lo que impide confirmar su compatibilidad comercial.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial del adaptador; conviene verificar la licencia del modelo base (Apache 2.0 en la familia Qwen2.5) y contactar con el autor.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está evaluado.
- Degradación tras OPD en precisión exacta de tool call (de 78,99% a 68,93%) y en detección de irrelevancia (de 49,46% a 8,82%): la abstención mejora en el subconjunto de relevancia pero empeora en el de irrelevancia, lo que puede provocar llamadas espurias.
- Riesgo de alucinación inherente a un modelo de 0,5B con MMLU del 39,34% y MATH-500 del 18,80%; no es adecuado para tareas de razonamiento complejo.
- La evaluación xLAM omite 743 de 3.289 ejemplos por el límite de 640 tokens de prompt, lo que puede sesgar los resultados hacia consultas cortas.
- Los resultados de BFCL son agregados de subconjuntos seleccionados por el autor, no la métrica oficial completa.
- El adaptador requiere cargarse sobre el modelo base Qwen2.5-0.5B-Instruct; no es un modelo autónomo.
- Sin datos publicados de latencia, throughput ni comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-opd5280-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
