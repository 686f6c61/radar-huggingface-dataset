# vectolith/ash-prime

## Resumen
ASH Prime es un ajuste fino de Qwen/Qwen3-8B desarrollado por vectolith. Se distribuye como pesos fusionados en bf16 (5 shards) junto al adaptador LoRA original, y su objetivo es dotar al modelo base de una voz conversacional directa y orientada a la evidencia: responder primero y razonar después. Se trata de un derivado de 8.000 millones de parámetros con arquitectura transformer de Qwen3, sobre la revisión b968826 (Instruct-2507) del modelo base, con ventana de contexto heredada de Qwen3-8B.

El ajuste se realizó con un LoRA de rango 16 sobre siete módulos de proyección, entrenado con 1.700 registros de un corpus de destilación propio durante 3 épocas (1.275 pasos, secuencia de 1.024 tokens) en una única GPU T4. La relevancia práctica es acotada: se trata de un modelo experimental de un autor individual, con 141 descargas, cuya evaluación se limita a una rúbrica interna de 30 ítems (20/30), sin benchmarks públicos. Interesa como caso de estudio de personalización conductual vía LoRA de bajo coste sobre Qwen3.

La licencia Apache 2.0 (heredada del base) permite uso comercial sin restricciones relevantes. La identidad del modelo responde como "Ash Prime" y el corpus de entrenamiento, el adaptador y el código están publicados por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; base Qwen3-8B, revisión b968826, Instruct-2507) |
| Parametros totales | 8.000 millones (heredados de Qwen3-8B) |
| Parametros activos | No aplica (denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | bf16 en el repo principal; GGUF Q4_K_M disponible en vectolith/ash-prime-GGUF |
| Idiomas soportados | Ingles (etiqueta oficial); otros idiomas no declarados formalmente |
| Licencia | Apache 2.0 (Copyright 2026 vectolith; base Copyright Alibaba Group Holding Limited) |
| Formato de pesos | safetensors (5 shards fusionados en bf16); adaptador PEFT separado (adapter_model.safetensors, 174.655.536 bytes) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-8B (revisión b968826, rama Instruct-2507), un transformer denso de 8.000 millones de parámetros. Sobre él se aplica un adaptador LoRA de rango 16, alpha 32, dropout 0,05 y siete módulos de proyección, entrenado en precisión fp16 sobre una GPU T4 durante 28.644 segundos. El ajuste cubre 1.700 registros durante 3 épocas, 1.275 pasos, longitud de secuencia 1.024 y learning rate 1e-4. Los pesos finales se fusionan (merge) al estilo PEFT y se publican en bf16, manteniendo además el adaptador como artefacto independiente.

El corpus proviene del conjunto vectolith/distillation-lab (subconjunto ash-prime/corpus), con un profesor de la propia organización vectolith. No se documenta el uso de RLHF, DPO ni otras etapas de alineamiento adicionales. La innovación es conductual más que arquitectónica: el adaptador fuerza un estilo de respuesta en el que la respuesta precede al razonamiento, se limita la inclusión de advertencias (una como máximo) y se prohíbe inventar cifras, con identidad fijada como "Ash Prime".

## Capacidades
- Generación de texto conversacional en inglés con estilo directo orientado a la evidencia.
- Respuesta primero y razonamiento después, con como máximo una salvedad explícita.
- Disciplina de no fabricar números, según la especificación de entrenamiento del autor.
- Capacidad de razonamiento, código y matemáticas heredada de Qwen3-8B, aunque no verificada en ASH Prime con benchmarks públicos.
- Identidad fija de asistente ("Ash Prime"), útil para despliegues con personaje definido.
- Compatibilidad con Text Generation Inference y endpoints compatibles, señalada en las etiquetas del repositorio.
- Uso del adaptador LoRA original para reentrenar o aplicar ajustes adicionales.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponibles o no documentadas en la información proporcionada para este ajuste.

## Casos de uso
- Asistentes conversacionales con tono controlado: el LoRA fija un estilo directo y una sola advertencia máxima, adecuado para chatbots técnicos donde se quiere reducir el texto evasivo. La ventana de contexto heredada de Qwen3-8B permite multi-turno razonable.
- Soporte técnico interno: al penalizarse la invención de cifras, encaja en flujos de consulta documental donde las respuestas sin evidencia deben evitarse; se desplegaría con vLLM o TGI y prompts de plantilla Qwen3.
- Generación de código asistida: la base Qwen3-8B tiene capacidad de código; ASH Prime puede integrarse en editores o pipelines CI/CD mediante la librería transformers para autocompletado y explicación de errores.
- Evaluación docente sobre ajustes finos: el autor publica corpus, adaptador, scripts y rúbrica (20/30 sobre 30 ítems), lo que lo hace adecuado como caso reproducido en una GPU T4 para estudiar LoRA de rango 16 sobre Qwen3.
- Despliegue local con Ollama: el GGUF Q4_K_M publicado permite ejecutar el modelo en equipos de gama alta doméstica con una sola orden.
- Prototipado de personajes o asistentes con identidad fija: la respuesta de identidad "Ash Prime" facilita demostraciones y comparativas de personalización por ajuste fino.
- Traducción o atención en castellano: no recomendado, ya que el modelo solo declara inglés y no hay evaluación multilingüe.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información proporcionada. El único dato de evaluación es la rúbrica interna del autor: 20/30 en un conjunto de 30 ítems (archivo eval/v2-grades.json). No hay datos de MMLU, HumanEval, GSM8K ni comparativas públicas.

## Requisitos de hardware
- VRAM estimada en bf16: aproximadamente 16 GB de pesos (8.000 millones de parámetros), con espacio adicional para el contexto KV; se recomienda GPU con 24 GB o más para secuencias largas.
- VRAM estimada en GGUF Q4_K_M: del orden de 5 a 6 GB de pesos, con margen para contexto; no hay datos oficiales de consumo en la información disponible.
- GPU recomendadas: A100, H100 o L40S para producción en bf16; RTX 4090 o RTX A6000 para desarrollo local en bf16; RTX 3090, RTX 4080 o superiores para la cuantización Q4_K_M.
- Cabe en GPU de consumo con cuantización Q4_K_M en GPUs con 8-12 GB de VRAM o más; en bf16 exige GPUs de 24 GB como mínimo.
- Opciones de despliegue: transformers, Text Generation Inference (etiqueta text-generation-inference en el repo), endpoints compatibles, Ollama vía hf.co/vectolith/ash-prime-GGUF:Q4_K_M y formatos GGUF con llama.cpp.
- Latencia y throughput estimados: no disponibles. Como referencia de entrenamiento, el autor indica 28.644 segundos en una T4 para 1.275 pasos, dato que no informa de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASH Prime (vectolith) | 8.000 M | No disponible (heredada de Qwen3-8B) | 20/30 en rúbrica interna de 30 ítems | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen/Qwen3-8B | 8.000 M | No disponible en la informacion proporcionada | Modelo base de referencia; sin datos comparativos en esta ficha | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Modelos derivados de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa posible es con el base Qwen/Qwen3-8B, del que ASH Prime hereda arquitectura y licencia; no hay datos de mejora o degradación medibles más allá de la rúbrica interna.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan datos de composición del corpus ni análisis de sesgo; el modelo solo declara inglés.
- Riesgo de alucinación: el autor afirma entrenar para evitar cifras inventadas, pero no hay evaluación cuantitativa de alucinación; todo ajuste conductual presenta riesgo en dominios no cubiertos por el corpus de 1.700 registros.
- Validación limitada: la evaluación se reduce a 20/30 en 30 ítems autorreportados, sin benchmarks públicos ni comparativas reproducidas por terceros.
- Idiomas: la etiqueta oficial es únicamente inglés; el uso en castellano no está evaluado y puede degradar considerablemente el rendimiento.
- Utilización en producción: el ajuste podría degradar capacidades generales del base (código, matemáticas, razonamiento) al haberse entrenado solo con 1.700 registros y en fp16 sobre una T4; no hay pruebas que lo descarten.
- Formato y tamaño: el repo ocupa 81,9 GB, en parte por incluir pesos fusionados en 5 shards más el adaptador; conviene usar el GGUF para despliegues ligeros.
- Licencia: Apache 2.0 permite uso comercial, pero conviene conservar el NOTICE del base de Alibaba Group Holding Limited; existe restricción de mantener el aviso de copyright, no de uso.
- Cauce de desarrollo: un solo autor, 141 descargas y 1 like; madurez e soporte muy limitados.
- Etiquetas think: el modelo base Qwen3 admite plantillas con etiquetas think, pero en la información proporcionada no se documenta cómo las gestiona el LoRA; verificar con apply_chat_template antes de producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/vectolith/ash-prime
- Versión GGUF: https://huggingface.co/vectolith/ash-prime-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/vectolith/distillation-lab
- Código en GitHub: https://github.com/vectolith/ash-prime
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
