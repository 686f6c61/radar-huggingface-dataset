# parthkl/qwen-3.5-2b-finetune-mini

## Resumen

`parthkl/qwen-3.5-2b-finetune-mini` es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen3.5-2B`, publicado por el usuario parthkl en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, con 2.274.069.824 parametros (aproximadamente 2,27 mil millones) y pesos en formato FP16 (16 bits), lo que explica que el repositorio ocupe 4,6 GB.

El modelo conserva la arquitectura y el pipeline del Qwen3.5-2B original: generacion de texto e interpretacion de imagenes en un unico modelo. El ajuste se realizo con la libreria Unsloth y TRL de Hugging Face, segun indica la propia model card, lo que permite entrenamientos mas rapidos y con menor consumo de memoria.

Es relevante como ejemplo de modelo pequeno (2B) multimodal, ejecutable en GPUs de consumo, y con licencia Apache 2.0, lo que facilita su uso comercial. No obstante, la informacion publicada es muy limitada: no se documenta el dataset de ajuste, los benchmarks ni las capacidades concretas resultantes del fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 2.274.069.824 (aprox. 2,27B) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; pesos publicados en FP16 (16 bits) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | unsloth/Qwen3.5-2B |
| Tamano del repositorio | 4,6 GB |

## Arquitectura y entrenamiento

El modelo se basa en `unsloth/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con capacidad multimodal (entrada de imagen y texto, salida de texto). No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, mecanismo de atencion o integracion del codificador visual, ya que la model card no los especifica.

El entrenamiento del ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, segun la model card. No se indica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas como RLHF, DPO o SFT puro. Tampoco se documenta si el fine-tuning fue completo o mediante LoRA/QLoRA, aunque el resultado se publica en FP16. El unico dato tecnico de proceso es que el entrenamiento fue "2x mas rapido" con Unsloth, sin cifras absolutas.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Procesamiento de imagenes y texto combinados (pipeline `image-text-to-text`).
- Compatible con Transformers y con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de inferencia mediante text-generation-inference (TGI).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Descripcion de imagenes en ingles: el modelo recibe una imagen y genera texto descriptivo; adecuado para prototipos de accesibilidad o etiquetado automatico en entornos de recursos limitados.
- Clasificacion y extraccion de informacion de imagenes: uso como base para tareas de VQA (visual question answering) sencillas o extraccion de texto de capturas, siempre que se valide el rendimiento tras el fine-tuning.
- Chat multimodal en local: despliegue en una GPU de consumo para asistentes conversacionales que acepten imagenes, gracias a sus 2,27B de parametros y pesos FP16.
- Prototipado rapido con Transformers: integracion directa en pipelines de Hugging Face para experimentacion en investigacion, al estar en formato safetensors y con la libreria estandar.
- Servicio de inferencia via TGI: despliegue en infraestructura Hugging Face o propia con text-generation-inference para servir peticiones image-text-to-text.
- Base para nuevos fine-tunings: al ser un modelo pequeno y con licencia Apache 2.0, sirve como punto de partida para ajustes especificos de dominio en ingles.
- Evaluacion comparativa de tecnicas de ajuste: util como referencia para estudiar el efecto de Unsloth/TRL frente al modelo base en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 4,5-5,5 GB solo para pesos (2,27B x 2 bytes), mas memoria para el codificador visual y el KV cache; en la practica, se recomienda al menos 8 GB de VRAM.
- En cuantizacion de 8 bits: alrededor de 2,3-3 GB de pesos; en 4 bits, aproximadamente 1,2-1,5 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 4060, RTX 4070 o superiores; para produccion, A10G, L4, A100 o H100 segun carga.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8-12 GB de VRAM en FP16 y en tarjetas con 6-8 GB si se cuantiza.
- Opciones de despliegue: Transformers, text-generation-inference (TGI), endpoints de Hugging Face; llama.cpp/Ollama no estan confirmados para este modelo multimodal concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parthkl/qwen-3.5-2b-finetune-mini | 2,27B | No disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-2B (base) | ~2B | No disponible | Si | No disponible en esta ficha | Hugging Face |
| Modelos 2B multimodales de la familia Qwen (p. ej. Qwen2-VL-2B) | ~2B | No disponible | Si | Apache 2.0 en versiones abiertas | Hugging Face |

La comparativa se limita a la familia Qwen por falta de datos verificados de otros modelos en la informacion proporcionada. El modelo se diferencia del base principalmente por el ajuste fino realizado con Unsloth/TRL, cuyos efectos no estan documentados con metricas.

## Limitaciones y advertencias

- No se documenta el dataset de fine-tuning, por lo que se desconocen sesgos introducidos y el dominio especifico del ajuste.
- Riesgo de alucinacion: inherente a modelos de 2B; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas: solo ingles segun los metadatos; no se garantiza soporte de castellano.
- Longitud de contexto: no disponible; no debe asumirse una ventana larga.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Qwen3.5-2B` y de la familia Qwen3.5.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de su calidad.
- La model card es generica (plantilla de Unsloth) y no describe capacidades reales tras el ajuste.
- Para produccion se recomienda validar el modelo frente al base en las tareas objetivo antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/parthkl/qwen-3.5-2b-finetune-mini
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
