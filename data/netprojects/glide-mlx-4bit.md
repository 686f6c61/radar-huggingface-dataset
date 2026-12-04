# netprojects/GLiDE-mlx-4bit

## Resumen

GLiDE 27B es un modelo de decisión desarrollado por Fastino, construido sobre Qwen3.8-27B (Apache-2.0) y publicado en su versión original en bf16. A diferencia de un modelo conversacional, GLiDE no genera texto: recibe un estado (texto, JSON o imágenes) y una o varias preguntas tipadas, y devuelve una distribución de probabilidad sobre cada opción de respuesta en un único paso hacia delante por pregunta. Esto lo convierte en una pieza adecuada para sistemas que necesitan calibración explícita y decisiones auditables, como clasificación, enrutamiento o evaluación de alternativas.

La ficha que nos ocupa, `netprojects/GLiDE-mlx-4bit`, es una conversión a 4 bits en formato MLX (cuantización afín, tamaño de grupo 64) realizada por NetProjects (Internet Projects Ltd) para Apple Silicon, con 15,3 GB de pesos. Está pensada para ejecutarse en Macs con memoria unificada amplia mediante `glide-mlx`, el servidor específico que reproduce el comportamiento del modelo original: capas de atención completa no causal, capas Gated DeltaNet con recurrencia y un readout de 255 vías separado.

Su relevancia actual radica en dos factores: por un lado, la familia Qwen3.5/3.8 de la que deriva ofrece una arquitectura híbrida con atención completa combinada con capas de estado recurrente; por otro, GLiDE introduce un paradigma de inferencia distinto al chat, con preguntas tipadas (`choice`, `noul`, `score`) y probabilidades calibradas. La versión MLX 4 bits conserva el 95 % de coincidencia en la respuesta principal respecto al código PyTorch de referencia y ejecuta cada ítem de JevBench en unos 0,44 s de mediana en un MacBook Pro M5 Max.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.8-27B: 16 capas de atención completa no causal y 48 capas Gated DeltaNet, con midloop en las capas 24–35 y 36–47 |
| Parámetros totales | 26.085.330.160 (26,1 B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (prompts de hasta ~4K tokens usados en las pruebas) |
| Tipos de cuantización | 4 bits MLX afín, tamaño de grupo 64 (existe también una build de 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Fastino Community License (requiere mostrar "Built with Fastino GLiDE"; uso comercial en producción con ingresos anuales > 10 M USD requiere acuerdo con Fastino) |
| Formato de pesos | safetensors (MLX), más `readout.safetensors` separado |
| Modelo base | fastino/GLiDE-27B (revisión 4d32743, 5 de noviembre de 2026) |
| Pipeline | image-text-to-text |
| Tamaño del repo | 30,7 GB (pesos cuantizados: 15,3 GB) |

## Arquitectura y entrenamiento

GLiDE 27B hereda la arquitectura de Qwen3.8-27B: un transformer híbrido con 64 capas, de las cuales 16 son de atención completa y 48 son capas Gated DeltaNet con recurrencia. La conversión MLX mantiene el comportamiento no causal de las capas de atención completa (`noncausal_full_attention`), de modo que el modelo lee todo el prompt en ambas direcciones, mientras las capas DeltaNet conservan su estado recurrente. Además, reproduce el midloop del original: las capas 24–35 y 36–47 se ejecutan dos veces y se mezclan en float32.

La salida no se genera token a token. El estado oculto del último token pasa por un readout de 255 vías (mantenido en su precisión original) y se aplica softmax sobre las opciones de cada pregunta con la temperatura definida en `decision_config.json`. El encoder de visión también se conserva en su precisión original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Respuesta a preguntas tipadas: `choice` (elección entre opciones), `noul` (sí/no) y `score` (puntuación), devolviendo una probabilidad por opción.
- Procesamiento de estados multimodales: acepta texto, JSON e imágenes como entrada.
- Lectura bidireccional del prompt gracias a las capas de atención completa no causal.
- Calibración explícita: las probabilidades están pensadas para ser interpretables y comparables, no solo para elegir la opción más probable.
- Razonamiento multi-paso a nivel de sistema: el modelo no genera cadenas de pensamiento; el bucle de decisión lo orquesta el cliente con múltiples llamadas.
- Soporte de tool calling / function calling: no disponible como capacidad del modelo; la integración se hace vía la API `POST /v1/systemone`.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales: midloop, readout de 255 vías, compatibilidad con LM Studio y `mlx-vlm`.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un estado con el texto del ticket y un conjunto de categorías, el modelo devuelve la probabilidad de cada categoría en una sola pasada, lo que permite umbrales de confianza y derivación a humano cuando la probabilidad máxima es baja.
- Clasificación de documentos con criterios auditables: usando preguntas `noul` y `score`, se puede etiquetar documentación legal o financiera y conservar la probabilidad asociada a cada decisión para auditoría.
- Evaluación de respuestas de un LLM generativo: GLiDE puede actuar como juez calibrado respondiendo preguntas `score` sobre la calidad de una respuesta, con la ventaja de que la salida es una distribución y no texto libre.
- Moderación de contenido con umbrales: preguntas `noul` sobre categorías de riesgo permiten construir un filtro con umbrales explícitos y coste de inferencia bajo (0,44 s por ítem en M5 Max).
- Análisis de imágenes en pipelines de inspección: al aceptar imágenes junto con el estado, puede responder preguntas de sí/no o de elección sobre contenido visual, por ejemplo en verificación de documentos o control de calidad.
- Decisión sobre alternativas en agentes: en un agente multi-paso, GLiDE puede elegir entre herramientas o acciones candidatas devolviendo la probabilidad de cada una, lo que facilita la exploración y el registro de la incertidumbre.
- Selección de configuración en sistemas de recomendación: con un estado JSON de features, el modelo puntúa cada opción y permite ordenar candidatos con probabilidades calibradas.

## Benchmarks y rendimiento

Resultados publicados en la model card (MacBook Pro M5 Max, 128 GB, 7 de noviembre de 2026):

| Prueba | Resultado |
|---|---|
| Coincidencia con el código PyTorch de Fastino (bf16) en la respuesta principal | 194 / 204 preguntas; diferencia media de probabilidad 0,014 |
| Preguntas sí/no y score idénticas al original | 132 / 132 |
| JevBench público (v1.2.1, `--adapter typesafe`, 231 ítems) | 216 / 231 (fácil 48/48, estándar 72/72, difícil 96/111) |
| Tiempo por ítem de JevBench (prompts de hasta ~4K tokens) | 0,44 s de mediana |

Las discrepancias respecto al código de referencia se concentran en preguntas `choice` con muchas opciones donde las dos primeras del original tenían un margen de 0,25 o menos (la mayoría por debajo de 0,1). El conjunto de comparación incluye 72 peticiones con 204 preguntas, estados de texto y JSON de 30 a 1.500 palabras, 12 peticiones con imagen y los tres tipos de pregunta.

## Requisitos de hardware

- VRAM/memoria unificada: 15,3 GB de pesos en 4 bits; el repo completo ocupa 30,7 GB, por lo que se recomienda al menos 32 GB de memoria unificada y preferiblemente 64 GB para trabajar con prompts largos e imágenes.
- GPU recomendadas: Apple Silicon (M1 Pro/Max o superior); las pruebas se hicieron en un MacBook Pro M5 Max con 128 GB. No hay soporte para CUDA en esta conversión.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 32 GB o más; no está pensado para GPUs NVIDIA de consumo.
- Opciones de despliegue: `glide-mlx` (servidor `POST /v1/systemone`), `mlx-lm`, `mlx-vlm`, LM Studio. No usar `mlx_lm.server` ni llamadas genéricas a `mlx_vlm.generate`, porque no reproducen el readout ni la atención no causal.
- Latencia y throughput: 0,44 s de mediana por ítem de JevBench con prompts de hasta ~4K tokens en M5 Max 128 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/GLiDE-mlx-4bit | 26,1 B | no disponible | Modelo de decisión calibrado, multimodal | Fastino Community License | MLX, Apple Silicon |
| netprojects/GLiDE-27B-MLX-8bit | 26,1 B | no disponible | Igual, cuantización 8 bits | Fastino Community License | MLX, Apple Silicon |
| fastino/GLiDE-27B | 26,1 B | no disponible | Modelo original en bf16 (PyTorch) | Fastino Community License | PyTorch |
| Qwen3.8-27B | 27 B aprox. | no disponible | Modelo generativo base | Apache-2.0 | Múltiples formatos |

La comparación con modelos generativos de tamaño similar no es directa: GLiDE no produce texto y su evaluación se realiza con JevBench, no con MMLU o HumanEval. Para tareas de clasificación y decisión calibrada, la alternativa natural es el propio GLiDE en 8 bits o en bf16, que ofrecen mayor fidelidad al original a costa de más memoria.

## Limitaciones y advertencias

- No es un modelo de chat: no genera texto ni mantiene conversaciones; intentar usarlo como tal produce resultados incorrectos.
- Requiere el servidor `glide-mlx`; snippets genéricos de MLX no reproducen el readout de 255 vías ni la atención no causal.
- La cuantización a 4 bits introduce desviaciones en preguntas `choice` con opciones cercanas (margen superior ≤ 0,25), con diferencia media de probabilidad de 0,014 respecto al original.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos; al no generar texto, el riesgo de alucinación se traslada a la calibración de las probabilidades.
- La licencia Fastino Community exige mostrar "Built with Fastino GLiDE" en uso comercial y un acuerdo separado con Fastino para entidades con ingresos anuales superiores a 10 M USD en producción.
- Esta conversión es una obra derivada distribuida bajo los mismos términos que el original; incluye `LICENSE`, `NOTICE` y `licenses/Qwen3.8-27B-LICENSE`.
- NetProjects no está afiliado a Fastino; los problemas de la conversión deben reportarse al autor de la misma, no a Fastino.
- La longitud de contexto no está documentada; las pruebas se limitan a prompts de hasta ~4K tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/GLiDE-mlx-4bit
- Modelo base: https://huggingface.co/fastino/GLiDE-27B
- Build de 8 bits: https://huggingface.co/netprojects/GLiDE-27B-MLX-8bit
- Servidor glide-mlx: https://github.com/internet-projects/glide-mlx
- NetProjects: https://netprojects.com
- Colección de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Todos los modelos de NetProjects: https://huggingface.co/netprojects
