# TDisokay/day21-qwen3-0.6b-logix-lora

## Resumen

El modelo `TDisokay/day21-qwen3-0.6b-logix-lora` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `Qwen/Qwen3-0.6B`, desarrollado por el autor TDisokay (Nguyễn Triều Dương) en el contexto de un laboratorio académico denominado "Lab 21". El adaptador está especializado en la generación de llamadas a herramientas (tool calling) sobre un conjunto de datos sintético llamado LogiX-VN, perteneciente a una empresa ficticia. El modelo base Qwen3-0.6B es un transformer denso de 0,6 mil millones de parámetros con licencia Apache-2.0, y este adaptador se distribuye también bajo licencia Apache-2.0.

La relevancia de esta ficha es limitada: se trata de un experimento de laboratorio con un alcance muy restringido (1040 filas de entrenamiento, un único seed, sin conjunto de test independiente) y con un idioma declarado exclusivamente vietnamita (`vi`). No obstante, resulta interesante como ejemplo de adaptación eficiente de un modelo pequeño mediante LoRA para una tarea concreta de tool calling, con resultados medidos que muestran una mejora sustancial frente al modelo base en el contrato entrenado (pass^3 de 0,35 a 0,95).

El adaptador se publica en formato PEFT/safetensors y también como archivos GGUF fusionados, lo que facilita su despliegue en entornos con llama.cpp. El tamaño total del repositorio es de 2,3 GB, y los pesos del adaptador suman 596.049.920 parámetros (coincidiendo prácticamente con el modelo base completo, lo que sugiere que el adaptador se ha fusionado o exportado de forma que incluye los pesos completos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), adaptador LoRA sobre Qwen3-0.6B |
| Parametros totales | 596.049.920 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen3-0.6B soporta contexto largo, pero no se detalla aquí) |
| Tipos de cuantizacion | GGUF: f16, Q8_0, Q4_K_M; adaptador LoRA en safetensors |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) y GGUF (fusionado) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-0.6B, un transformer denso de 0,6 mil millones de parámetros. El entrenamiento se realizó únicamente sobre el contrato de llamada a herramientas (tool calling) con 1040 filas del dataset sintético LogiX-VN, separando por task ID para evitar que el conjunto de desarrollo entrara en entrenamiento. La configuración LoRA es: r=16, alpha=32, dropout=0,05, aplicación all-linear, learning rate 2e-4, una época, seed=21 y batch efectivo de 8. Los detalles de configuración y pérdida se encuentran en `train_meta.json`.

No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las 1040 filas del contrato de tool calling. No se menciona el uso de RLHF o DPO; se trata de un SFT (supervised fine-tuning) con LoRA. La innovación técnica destacable es la evaluación con pass^3 (tres intentos por tarea con temperature=0,7) y la exportación a GGUF mediante llama.cpp b12977, con la plantilla de chat embebida en el GGUF y la recomendación de usar `enable_thinking=false` en inferencia.

## Capacidades

- Generación de texto conversacional y de tipo text-generation.
- Llamada a herramientas (tool calling) especializada en el contrato LogiX-VN, con un pass^3 de 0,95 en el conjunto de desarrollo medido.
- Generación de SQL como contrato no entrenado, con pass^3 de 0,40 (frente a 0,15 del modelo base).
- Soporte de modo "thinking" del modelo base Qwen3, aunque la model card recomienda desactivarlo (`enable_thinking=false`) para el uso previsto.
- Capacidades multilingües limitadas al vietnamita según la etiqueta de idioma declarada.
- No se documentan capacidades de visión, audio ni agentes multi-paso más allá del tool calling.

## Casos de uso

- Automatización de atención al cliente en vietnamita: el adaptador puede gestionar conversaciones multi-turno y decidir cuándo invocar una herramienta (por ejemplo, consultar un pedido) gracias a su entrenamiento específico en tool calling sobre el dominio LogiX-VN.
- Enrutamiento de consultas a APIs internas: el modelo puede generar llamadas estructuradas a funciones en un pipeline de backend, con una tasa de acierto medida del 95% en el conjunto de desarrollo.
- Generación de consultas SQL en asistentes de análisis de datos: aunque no fue entrenado para ello, alcanza un pass^3 de 0,40, suficiente para prototipos y entornos de baja criticidad.
- Despliegue en entornos con recursos limitados: al ser un modelo de 0,6B con cuantización Q4_K_M (396,7 MB), puede ejecutarse en CPU o GPU de gama baja para tareas de clasificación y llamada a herramientas.
- Prototipado rápido de agentes conversacionales: sirve como base para experimentar con tool calling en vietnamita antes de escalar a modelos mayores.
- Evaluación académica de técnicas LoRA: el repositorio incluye métricas reproducibles (pass^3, tokens/solved) útiles para comparar configuraciones de adaptación.

## Benchmarks y rendimiento

Los datos provienen de la model card y se midieron sobre los primeros 20 task de desarrollo por contrato, con k=3 y temperature=0,7.

| Modelo | Prompt tool | pass^3 tool | tokens/solved | pass^3 SQL |
|---|---|---|---|---|
| Base (mejor) | few-shot | 0,35 | 11080 | 0,15 |
| Adaptador | zero-shot | 0,95 | 3102 | 0,40 |

Resultados de los GGUF fusionados sobre las mismas 20 tareas de tool calling, k=3:

| Formato | MB | pass^3 |
|---|---|---|
| adapted (HF, antes de exportar) | — | 0,95 |
| n21-f16.gguf | 1198,2 | 0,95 |
| n21-Q8_0.gguf | 639,4 | 0,95 |
| n21-Q4_K_M.gguf | 396,7 | 0,90 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M (396,7 MB de pesos) y aproximadamente 1,2 GB en f16 (1198,2 MB), más overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer sin problema, incluso en iGPU y dispositivos de borde.
- Opciones de despliegue: llama.cpp (versión b12977 o superior, usada para generar los GGUF), Ollama, y PEFT/Transformers para el adaptador en safetensors. No se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| day21-qwen3-0.6b-logix-lora | 0,6B | no disponible | pass^3 0,95 (dev, dominio LogiX) | Apache-2.0 | Hugging Face |
| Qwen3-0.6B (base) | 0,6B | no disponible | pass^3 0,35 (dev, few-shot) | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K (según model card pública) | no disponible | Apache-2.0 | Hugging Face |

La comparación con Qwen2.5-0.5B-Instruct se ofrece solo como referencia de tamaño y licencia; no se dispone de métricas de tool calling comparables en la información proporcionada. No se han publicado comparativas con otros adaptadores LoRA equivalentes.

## Limitaciones y advertencias

- El entrenamiento y la evaluación se limitan a un único seed y a un conjunto de desarrollo pequeño (20 tareas por contrato); no existe conjunto de test independiente.
- El modelo está pensado para el entorno sintético LogiX y no ha sido validado para operación real.
- La cuantización Q4_K_M reduce el pass^3 de 0,95 a 0,90 en la medición realizada; se requiere más experimentación para evaluar la estabilidad.
- El idioma declarado es únicamente vietnamita; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en la generación de llamadas a herramientas fuera del dominio entrenado y en la generación de SQL (pass^3 de 0,40).
- La licencia Apache-2.0 permite uso comercial, pero el dataset LogiX-VN es sintético y de una empresa ficticia; conviene revisar la procedencia de los datos antes de un uso productivo.
- No se documentan sesgos específicos, pero al derivar de Qwen3-0.6B hereda los sesgos del modelo base.
- La model card indica que la asistencia de Codex se usó para redactar documentación y operaciones; el autor asume la responsabilidad de la verificación.

## Enlaces

- Hugging Face: https://huggingface.co/TDisokay/day21-qwen3-0.6b-logix-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio llama.cpp (usado para exportar GGUF, versión b12977): https://github.com/ggml-org/llama.cpp
- PEFT (librería del adaptador): https://github.com/huggingface/peft
