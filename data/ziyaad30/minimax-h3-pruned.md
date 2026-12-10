# Ziyaad30/MiniMax-H3-Pruned

## Resumen

MiniMax-H3-Pruned es una variante podada del modelo generativo multimodal MiniMax-H3 de MiniMaxAI, publicada por el usuario Ziyaad30 en Hugging Face. Se trata de una adaptación en formato diffusers en la que las proyecciones de entrada AdaLN de los bloques DiT se han reducido a su rango alcanzable, eliminando 13.030 millones de parámetros (el 39,3 % del checkpoint original) sin cambios visibles en la salida. El resultado son dos particiones DiT de 20.110 millones de parámetros cada una, frente a los 33.140 millones del modelo liberado, con un ahorro de 52 GB en el repositorio.

El modelo resuelve un problema práctico de despliegue: MiniMax-H3 original ocupa 133 GB en bfloat16 y requiere infraestructura de gama alta para cargarse. Esta poda reduce el peso de las particiones transformer y transformer_ref de 66,28 GB a 40,24 GB cada una, y trunca además el codificador de texto Qwen3-VL a sus primeras 51 capas de decodificador (52,48 GB frente a 66,71 GB), manteniendo las representaciones de embedding bit a bit idénticas a las del condicionador original.

La relevancia actual radica en que demuestra una técnica de compresión numéricamente justificada: la aproximación introducida por el plegado (1,715e-3 frente a la evaluación exacta en float64) es aproximadamente 250 veces menor que un paso de redondeo en bfloat16 (3,9e-3), lo que hace que el modelo podado quede más cerca del resultado exacto que el modelo liberado en las 51 proyecciones medidas. Es, por tanto, un caso de estudio de poda estructural segura para modelos de difusión de vídeo y audio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) multimodal con proyecciones AdaLN podadas a rango 8, más condicionador Qwen3-VL truncado |
| Parámetros totales | 20.111.462.920 por partición DiT (transformer y transformer_ref) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 en el condicionador; cuantización del condicionador planificada como variante separada, no disponible aún |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un transformer de difusión (DiT) para generación conjunta de vídeo y audio, condicionado por un codificador de texto multimodal Qwen3-VL. La innovación de esta variante no está en el entrenamiento, sino en la compresión post-hoc: cada uno de los 50 bloques del DiT contiene una proyección `adaln_proj.linear` de 2688 a 96768 dimensiones, y `norm_out.linear` añade una más. Las 51 proyecciones leen el mismo vector `silu(time_embedder(t))`, que depende únicamente del escalar de timestep, por lo que el conjunto de valores que pueden tomar vive en una curva unidimensional dentro de R^2688.

El autor ajusta un subespacio afín de 8 dimensiones que cubre esa curva con un error RMS relativo de 1,45e-5, y pliega las proyecciones sobre él mediante la identidad `W @ x + b` con `x = mean + c @ basis`, que se convierte en `(W @ basis.T) @ c + (b + W @ mean)`. El MLP de timestep se sustituye por una tabla de 1025 entradas de coordenadas `c(t)` con interpolación lineal, y cada proyección AdaLN pasa a aceptar una entrada de 8 dimensiones en lugar de 2688. El condicionador se trunca en la capa 50 del decodificador de Qwen3-VL porque MiniMax-H3 condiciona sobre `hidden_states[50]` sin normalizar; las capas 51-63 y la cabeza del modelo de lenguaje no pueden alcanzar el condicionamiento y se eliminan. No se dispone de información sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación conjunta de vídeo y audio a partir de texto, imagen o referencia (text-to-audio-video, image-to-audio-video, reference-to-audio-video).
- Generación multimodal imagen-texto-a-vídeo.
- Compatibilidad con LoRA: carga nativamente LoRA entrenados sobre el modelo podado y proyecta LoRA entrenados sobre el modelo liberado.
- Condicionamiento multimodal mediante el codificador Qwen3-VL truncado, con presentaciones solo de texto y con visión.
- No se dispone de información sobre tool calling, function calling, razonamiento multi-paso ni modo thinking en la documentación disponible.

## Casos de uso

- Generación de vídeo publicitario a partir de texto: el modelo produce clips de 960x544 y 124 fotogramas en 10 pasos de difusión, adecuado para prototipado rápido de anuncios con audio sincronizado.
- Doblaje y sonorización automática: la variante text-to-audio-video permite generar vídeo con pista de audio en una sola pasada, útil para crear contenido formativo o divulgativo sin pipeline separado de TTS.
- Animación de imágenes fijas para redes sociales: image-to-video convierte fotografías o ilustraciones en clips animados, aprovechando el condicionamiento visual del codificador Qwen3-VL truncado.
- Iteración con LoRA sobre estilos de marca: al cargar LoRA entrenados sobre el modelo liberado mediante proyección, un estudio puede reutilizar adaptadores existentes sin reentrenar sobre la variante podada.
- Despliegue en infraestructura con VRAM limitada: la reducción de 52 GB permite cargar las particiones DiT en nodos con menos memoria que los 133 GB del repositorio original, manteniendo fidelidad numérica verificada.
- Investigación en compresión de modelos generativos: el repositorio documenta métricas de fidelidad (residual de subespacio, comparación contra float64, divergencia de latentes con control de FlashAttention-3) que sirven como referencia metodológica para podas estructurales.
- Generación de referencia a audio-vídeo para previsualización de guiones: el modo reference-to-audio-video permite partir de material de referencia y obtener una versión generada con audio, útil en preproducción audiovisual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica métricas de fidelidad numérica de la poda:

| Métrica | transformer | transformer_ref |
|---|---|---|
| Residual del subespacio de rango 8 (sin redondeo de almacenamiento) | 1,51e-5 | 1,29e-5 |
| Podado frente a float64 exacto, peor de 51 módulos | 1,715e-3 | 1,715e-3 |
| Liberado frente a float64 exacto, peor de 51 módulos | 1,751e-3 | 1,758e-3 |
| Módulos donde el podado está más cerca del exacto que el liberado | 51/51 | 51/51 |
| Podado frente a liberado, peor de 51 módulos | 1,35e-3 | 1,41e-3 |

| Latentes de vídeo (t2va, 10 pasos, 960x544, 124 fotogramas, semilla 42) | Coseno | L2 relativa | Máx. abs. |
|---|---|---|---|
| Liberado (FA3) vs liberado (nativo), control con los mismos pesos | 0,99248 | 0,1227 | 7,66 |
| Liberado (FA3) vs podado (FA3), el plegado | 0,99128 | 0,1321 | 8,59 |
| Liberado (nativo) vs podado (FA3) | 0,99274 | 0,1205 | 7,71 |

| Latentes de audio | Coseno | L2 relativa | Máx. abs. |
|---|---|---|---|
| Liberado (FA3) vs liberado (nativo), control | 0,99964 | 0,0292 | 0,255 |
| Liberado (FA3) vs podado (FA3), el plegado | 0,99911 | 0,0437 | 0,358 |
| Liberado (nativo) vs podado (FA3) | 0,99972 | 0,0236 | 0,157 |

La desviación típica de los latentes de vídeo es 2,146331 en el liberado frente a 2,146338 en el podado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 133 GB en bfloat16; las dos particiones DiT podadas suman 80,48 GB y el condicionador truncado 52,48 GB. La carga completa requiere previsiblemente más de 130 GB de memoria de GPU o descarga por etapas.
- GPU recomendadas: no se especifican en la información disponible; por el volumen de pesos, se requiere hardware de clase A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: no, con los datos disponibles; ninguna GPU de consumo actual dispone de la VRAM necesaria para el conjunto completo en bfloat16.
- Opciones de despliegue: diffusers con `ComponentsManager` y `ModularPipeline`, según el ejemplo de uso de la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor documenta una configuración de referencia de 10 pasos, resolución 960x544 y 124 fotogramas, sin tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros DiT por partición | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-H3-Pruned (este) | 20,11 B | no disponible | minimax-h3-community-license-agreement | Hugging Face, diffusers |
| MiniMaxAI/MiniMax-H3 (original) | 33,14 B | no disponible | minimax-h3-community-license-agreement | Hugging Face, diffusers |
| multimodalart/MiniMax-H3-Pruned (clon de origen) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de generación conjunta de vídeo y audio en la documentación proporcionada.

## Limitaciones y advertencias

- La poda no es bit a bit: redondear los pesos plegados a bfloat16 produce bits distintos a los del modelo liberado, aunque la aproximación introducida es unas 250 veces menor que un paso de redondeo.
- El condicionador truncado solo es válido si se usa `hidden_states[50]` como entrada de condicionamiento; modificaciones del pipeline que requieran capas posteriores no funcionarán.
- El repositorio no duplica los VAE, schedulers, tokenizer ni processor: `modular_model_index.json` los apunta a MiniMaxAI/MiniMax-H3, por lo que la carga depende de la disponibilidad de ese repositorio.
- La licencia minimax-h3-community-license-agreement es de tipo "other" y no se detallan en la información disponible las restricciones para uso comercial; debe consultarse el enlace de licencia antes de desplegar en producción.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos del modelo.
- El modelo tiene 10 descargas y 1 like en el momento de la consulta, por lo que la validación por parte de la comunidad es muy limitada.
- La cuantización del condicionador está planificada pero no disponible, pendiente de medición de calidad.
- El autor advierte que una trayectoria de difusión de 10 pasos amplifica cualquier perturbación de nivel bfloat16; los números de divergencia deben interpretarse en relación con el control de FlashAttention-3, no como valores absolutos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ziyaad30/MiniMax-H3-Pruned
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Repositorio de origen del clon: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
