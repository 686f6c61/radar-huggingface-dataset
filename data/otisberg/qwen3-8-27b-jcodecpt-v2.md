# otisberg/qwen3.8-27B-jcodeCPT-v2

## Resumen

`otisberg/qwen3.8-27B-jcodeCPT-v2` es un checkpoint de modelo de lenguaje de 27.781.427.952 parámetros (aproximadamente 27,8 mil millones) derivado de `unsloth/Qwen3.8-27B` mediante preentrenamiento continuado (continued pretraining, CPT) en documentación y código fuente del lenguaje de programación J. Lo publica el usuario de Hugging Face `otisberg` y está pensado como base de dominio (Stage 1) para un posterior ajuste supervisado (SFT).

El modelo se distribuye en pesos BF16 fusionados (18 shards safetensors, 51,77 GB; repositorio de 55,6 GB) y hereda la licencia Apache 2.0 del modelo base. Su relevancia es acotada pero específica: introduce conocimiento del lenguaje J (JSoftware) en un modelo conversacional multilingüe de propósito general, un nicho con muy poca cobertura en modelos abiertos.

No es un modelo para uso directo en producción: el propio autor recomienda emplear los checkpoints de Stage 2 (`qwen3.8-27B-jcodeSFT-v1` y sus cuantizaciones GGUF) para preguntas y respuestas sobre código J o inferencia local. Este checkpoint está orientado a investigadores y desarrolladores que quieran continuar el entrenamiento o realizar su propio SFT sobre la base especializada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8; detalles de capas y atención no disponibles) |
| Parámetros totales | 27.781.427.952 (~27,8 B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (checkpoint publicado); cuantizaciones GGUF `UD-Q4_K_XL`, `Q8_0` y `Q4_K_M` disponibles en el repo Stage 2 `qwen3.8-27B-jcodeSFT-v1-GGUF` |
| Idiomas soportados | Inglés (`en` según metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (18 shards, 51,77 GB, BF16 fusionado) |
| Pipeline | image-text-to-text (según metadatos del Hub) |
| Librería | transformers |
| Modelo base | unsloth/Qwen3.8-27B |
| Dataset de entrenamiento | otisberg/j_cpt_noarchive (11.570 filas) |

## Arquitectura y entrenamiento

El checkpoint parte de `unsloth/Qwen3.8-27B`, un transformer de la familia Qwen3.8 con capacidades de texto e imagen (el pipeline declarado en el Hub es `image-text-to-text`). Sobre esa base se aplicó preentrenamiento continuado en BF16 (`load_in_4bit=False`) mediante Unsloth y TRL sobre una A100 de 80 GB, y los pesos resultantes se fusionaron a BF16 en 18 shards safetensors.

El dataset `otisberg/j_cpt_noarchive` contiene 11.570 filas que combinan documentación de la wiki de JSoftware (`jwiki_cpt`, 3.108 filas) y repositorios de código fuente en J (`JcodeV3Stack`, 8.462 filas). El entrenamiento completó 706 pasos (2 épocas) con una pérdida final de entrenamiento de 1,1184 y de validación de 1,2914. No se documentan en la información disponible innovaciones técnicas adicionales como decodificación especulativa, atención lineal ni detalles de RLHF/DPO.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas, heredadas del modelo base Qwen3.8-27B.
- Conocimiento especializado del lenguaje de programación J: sintaxis, documentación de JSoftware y patrones de código procedentes de repositorios J.
- Capacidad multimodal de entrada texto-imagen según el pipeline declarado (`image-text-to-text`), aunque no se detalla su alcance.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidad de continuación de texto y completado de código en el dominio J, al ser un checkpoint de CPT sin ajuste instructivo.

## Casos de uso

- Base para SFT en dominio J: el checkpoint está diseñado explícitamente como Stage 1 para entrenar después un modelo instructivo especializado en J; un equipo puede aplicar su propio dataset de pares pregunta-respuesta sobre J para obtener un asistente de código J.
- Investigación en preentrenamiento continuado de nicho: sirve como caso de estudio reproducible de CPT sobre un lenguaje de programación poco representado, con dataset, hiperparámetros y métricas de pérdida publicados.
- Generación y autocompletado de código J en herramientas internas: al haber visto 8.462 filas de repositorios J, puede utilizarse como base para completar expresiones y verbos J en editores o scripts de análisis, siempre que se valide la salida.
- Documentación técnica asistida de J: el modelo ha absorbido la wiki de JSoftware, por lo que puede emplearse para borradores de explicaciones de primitivas y adverbios J antes de pasar por un modelo SFT.
- Punto de partida para destilación o adaptación con LoRA: su formato BF16 en safetensors y su licencia Apache 2.0 facilitan el ajuste fino con PEFT/LoRA sobre GPUs de 80 GB o, con cuantización, sobre hardware menor.
- Evaluación comparativa de transferencia de dominio: permite medir cuánto conocimiento de J se retiene tras CPT frente al modelo base `unsloth/Qwen3.8-27B` en tareas de código y documentación.
- Integración en pipelines de investigación con transformers: al declarar `transformers` y `text-generation-inference` como librerías compatibles, puede cargarse directamente en scripts de evaluación o en TGI para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Las únicas métricas reportadas son de entrenamiento: 706 pasos (2 épocas), pérdida final de entrenamiento 1,1184 y pérdida de validación 1,2914 sobre el dataset `otisberg/j_cpt_noarchive`.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55-60 GB solo para pesos (27,78 B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica requiere una GPU de 80 GB (A100 80 GB, H100 80 GB) o reparto multi-GPU.
- VRAM estimada con cuantización GGUF del Stage 2: `Q4_K_M` en torno a 16-17 GB, `UD-Q4_K_XL` similar, `Q8_0` en torno a 28-30 GB (estimaciones basadas en el tamaño de parámetros; no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 80 GB para el checkpoint BF16; para cuantizaciones GGUF, RTX 4090 (24 GB) con `Q4_K_M` o `Q8_0` según margen, y GPUs de 16 GB solo con cuantizaciones de 4 bits y contexto reducido.
- Cabe en GPU de consumo: sí, en el caso de las cuantizaciones GGUF del Stage 2; el checkpoint BF16 de este repositorio no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama mediante los GGUF del repo Stage 2; vLLM no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| otisberg/qwen3.8-27B-jcodeCPT-v2 | ~27,8 B | No disponible | CPT en lenguaje J (Stage 1) | Apache 2.0 | Hugging Face (136 descargas, 0 likes) |
| unsloth/Qwen3.8-27B | ~27,8 B (base) | No disponible | Modelo base generalista | Apache 2.0 (heredada) | Hugging Face |
| otisberg/qwen3.8-27B-jcodeSFT-v1 | ~27,8 B | No disponible | SFT en lenguaje J (Stage 2, recomendado para uso directo) | Apache 2.0 | Hugging Face |
| otisberg/qwen3.8-27B-jcodeSFT-v1-GGUF | ~27,8 B | No disponible | SFT en J, cuantizado (`UD-Q4_K_XL`, `Q8_0`, `Q4_K_M`) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de Stage 1 (CPT) sin ajuste instructivo: no está optimizado para preguntas y respuestas directas; el autor recomienda usar `qwen3.8-27B-jcodeSFT-v1` para ese fin.
- Riesgo de alucinación en código J: el dataset de CPT es pequeño (11.570 filas) y la pérdida de validación (1,2914) es superior a la de entrenamiento (1,1184), lo que sugiere cierta brecha de generalización.
- Idioma: los metadatos declaran únicamente inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto no especificada: no se puede asumir la ventana del modelo base sin verificar la configuración.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base `unsloth/Qwen3.8-27B`.
- Advertencia de producción: el repositorio tiene 136 descargas y 0 likes, sin validación comunitaria; no se recomienda su despliegue directo en producción sin evaluación propia.
- El pipeline declarado (`image-text-to-text`) no se detalla en la model card, por lo que la capacidad multimodal real de este checkpoint concreto no está confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/otisberg/qwen3.8-27B-jcodeCPT-v2
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B
- Stage 2 SFT: https://huggingface.co/otisberg/qwen3.8-27B-jcodeSFT-v1
- Stage 2 GGUF: https://huggingface.co/otisberg/qwen3.8-27B-jcodeSFT-v1-GGUF
- Dataset de CPT: https://huggingface.co/datasets/otisberg/j_cpt_noarchive
- Documentación del lenguaje J (JSoftware): https://www.jsoftware.com/
