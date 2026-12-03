# sho0501/Lumine2-EN-W4A16

## Resumen

Lumine2-EN-W4A16 es una cuantización de 4 bits del modelo LumineResearch/Lumine2-EN, publicada por el usuario sho0501. Se trata de un checkpoint W4A16 (pesos INT4 simétricos, activaciones en BF16, `group_size=128`) generado mediante GPTQ con el preset `ultra-light`, pensado para ejecutarse en GPUs NVIDIA SM80 o superiores (A100, RTX 30, L4, RTX 40). El modelo base pertenece a la familia Qwen3.5 según las etiquetas del repositorio, con 10.670.223.088 parámetros totales y un tamaño de repo de 15,1 GB.

El interés de esta ficha reside en que ofrece el modelo base en un formato cuantizado que reduce el peso del checkpoint a 6,1114 GB, lo que lo hace desplegable en GPUs de consumo con suficiente VRAM. La cuantización protege en BF16 el cabezal MTP (multi-token prediction), las capas LayerNorm/RMSNorm y los parámetros pequeños del bloque GDN (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), mientras que el codificador de visión, `lm_head` y `embed_tokens` se cuantizan a W8A16.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las de dicha licencia. No obstante, la información pública disponible sobre el modelo base y sobre esta cuantización es muy limitada: no se detallan idiomas soportados, pipeline, benchmarks ni composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tags del repo); incluye bloque GDN y cabezal MTP |
| Parametros totales | 10.670.223.088 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (INT4 simétrico, BF16 en activaciones, `group_size=128`); ViT, `lm_head` y `embed_tokens` en W8A16 |
| Idiomas soportados | no disponible (el sufijo EN sugiere orientación al inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5, según las etiquetas del repositorio. La model card menciona componentes concretos: un codificador de visión (ViT), un cabezal MTP (multi-token prediction) para decodificación especulativa, y un bloque GDN con parámetros `in_proj_a`, `in_proj_b`, `conv1d`, `A_log` y `dt_bias`, lo que sugiere un mecanismo de atención lineal o híbrida tipo Gated DeltaNet. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización se realizó con GPTQ en modo W4A16 simétrico con `group_size=128`, calibrada con 128 muestras de trayectorias de acciones de juego de Lumine 2, con un máximo de 1024 tokens por muestra. Se cuantizaron 200 capas lineales del cuerpo del LLM. El checkpoint resultante ocupa 6,1114 GB. La herramienta de cuantización y servicio es sho0501/Lumine2-sm80-4bit, y el formato de pesos es compressed-tensors con kernels Marlin.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen3.5.
- Procesamiento de visión: el checkpoint incluye un codificador ViT cuantizado a W8A16, lo que indica capacidades multimodales de entrada de imagen.
- Decodificación especulativa mediante cabezal MTP preservado en BF16.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la información disponible.
- Capacidades multilingües: no disponibles; el sufijo EN sugiere orientación al inglés.
- No se documenta modo thinking ni otras capacidades especiales.

## Casos de uso

- Despliegue en GPUs de consumo: al ocupar 6,1114 GB en W4A16, el modelo cabe en GPUs con 8-12 GB de VRAM, lo que permite ejecutar un modelo de 10,7 mil millones de parámetros en hardware asequible.
- Inferencia multimodal en el borde: el codificador ViT en W8A16 permite procesar imágenes en entornos con VRAM limitada, por ejemplo en estaciones de trabajo con RTX 3060 o superiores.
- Servicio de alto rendimiento con Marlin: los kernels Marlin y el formato compressed-tensors permiten integrar el modelo en servidores de inferencia con GPUs A100 o L4 para cargas concurrentes.
- Prototipado de agentes sobre trayectorias de juego: la calibración con trayectorias de acciones de Lumine 2 sugiere buen comportamiento en tareas de decisión secuencial y entornos simulados.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de un modelo Qwen3.5 de 10,7B al pasar de BF16 a W4A16 en tareas de visión y lenguaje.
- Investigación en decodificación especulativa: el cabezal MTP preservado en BF16 permite estudiar el impacto de la cuantización en la aceptación de tokens draft.
- Fine-tuning con QLoRA: el checkpoint cuantizado en formato compressed-tensors puede servir de base para adaptación con cuantización de 4 bits en GPUs de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,1 GB solo para pesos; con overhead de activaciones y caché KV, se recomienda un mínimo de 8 GB y 12 GB para contextos largos.
- GPUs recomendadas: A100, L4, RTX 3090, RTX 4090 (SM80 o superior, requisito explícito de la model card).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 3070/3080, RTX 4060 Ti 16 GB, RTX 4070/4080/4090.
- Opciones de despliegue: kernels Marlin y formato compressed-tensors mediante la herramienta sho0501/Lumine2-sm80-4bit; compatibilidad con vLLM, TGI o llama.cpp no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-EN-W4A16 | 10,67B | no disponible | W4A16 GPTQ, group_size 128 | Apache 2.0 | Hugging Face |
| LumineResearch/Lumine2-EN | 10,67B (estimado) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.5 (modelos de la familia) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización W4A16 introduce degradación respecto al modelo en BF16; no se han publicado métricas de dicha degradación.
- El modelo base está orientado al inglés (sufijo EN); el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas de mitigación.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto: la longitud de contexto del modelo base no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original.
- El repositorio tiene muy poca tracción (29 descargas, 1 like), lo que limita la validación comunitaria.
- El requisito de GPU SM80 o superior excluye GPUs más antiguas (V100, T4) para los kernels Marlin.
- La calibración con trayectorias de juego puede sesgar el comportamiento hacia ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sho0501/Lumine2-EN-W4A16
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Herramienta de cuantización y servicio: https://github.com/sho0501/Lumine2-sm80-4bit
