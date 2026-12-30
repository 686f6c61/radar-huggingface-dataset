# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 es una version cuantizada y modificada del modelo multimodal DeepSeek-V4.1-Flash-1214 del laboratorio chino DeepSeek, publicada por el usuario Xylolabs en Hugging Face. La variante combina dos intervenciones: una cuantizacion NVFP4 (formato de 4 bits para GPU Blackwell de NVIDIA, generada con ModelOpt) y una modificacion de tipo "abliterated/uncensored" orientada a eliminar las capas de rechazo alineadas del modelo original.

El modelo base tiene arquitectura de transformer con capacidades de vision-lenguaje (pipeline image-text-to-text) y una ventana de contexto que, segun la nomenclatura del autor, no aparece detallada en la informacion disponible. Su relevancia practica reside en ofrecer una version de 4 bits y sin filtros de contenido para despliegue en infraestructura NVIDIA de ultima generacion, si bien el repositorio ocupa 429 GB y requiere solicitar acceso restringido antes de descargarlo.

Al estar cuantizado en FP4 y modificado con tecnicas de abliteracion, el modelo debe tratarse como experimental: el autor no publica resultados de evaluacion ni de degradacion frente al modelo original, y la licencia MIT declarada en la ficha convive con las condiciones de acceso del modelo base de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 con escalas NVIDIA), FP8, 8-bit (ModelOpt) |
| Idiomas soportados | no disponibles |
| Licencia | MIT (declarada en la ficha del repositorio) |
| Formato de pesos | safetensors (formato propio `deepseek_v41`), cuantizado ModelOpt |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer multimodal de DeepSeek con soporte de imagen y texto. Esta variante de Xylolabs aplica cuantizacion NVFP4 sobre los pesos mediante ModelOpt (NVIDIA), que reduce la precision de los pesos a 4 bits con formatos de escala especificos para Tensor Cores Blackwell. Los metadatos incluyen tambien etiquetas de 8-bit y FP8, lo que sugiere una mezcla de precisiones internas o capas parcialmente cuantizadas en FP8 y FP4.

No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el procedimiento de abliteracion aplicado por Xylolabs, mas alla de las etiquetas "uncensored" y "abliterated". Tampoco hay documentacion sobre innovaciones tecnicas adicionales (attention lineal, decodificacion especulativa, etc.).

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto).
- Razonamiento y generacion de codigo en un modelo de la familia DeepSeek V4.1, aunque no se documentan evaluaciones en esta variante.
- Modo "uncensored/abliterated": el modelo original ha sido modificado para reducir sus rechazos de contenido.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): solo se confirma vision por el pipeline image-text-to-text; el resto no disponible.

## Casos de uso

- Investigacion de seguridad en IA: util para estudiar como responde un modelo abliterated a prompts prohibidos y medir cambios frente al modelo original, algo relevante para laboratorios de alineamiento.
- Evaluacion de cuantizacion NVFP4: permite medir la degradacion de calidad de una cuantizacion a 4 bits sobre un modelo grande de DeepSeek en arquitecturas NVIDIA Blackwell.
- Despliegue multimodal en servidores con GPUs de ultima generacion: el formato FP4 reduce el ancho de banda de memoria respecto a BF16, lo que facilita inferencia de modelos grandes en nodos H100 o B200.
- Prototipado de aplicaciones conversacionales sin filtros editoriales: equipos que necesiten explorar respuestas no restringidas en entornos internos controlados, siempre bajo revision etica y legal.
- Benchmarking interno de robustez: comparar la calidad de un modelo uncensored frente al modelo oficial en tareas de razonamiento para cuantificar el coste de la abliteracion.
- Linea base de investigacion sobre alineamiento y red teaming: medir la eficacia de tecnicas de abliteracion y su impacto en el modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 429 GB, por lo que la inferencia completa requiere multiples GPUs o un nodo con al menos ~450 GB de memoria agregada; no se dispone de desglose por cuantizacion.
- GPUs recomendadas: NVIDIA H100 80 GB, B200 o A100 80 GB para despliegues multi-GPU; el formato NVFP4 esta optimizado para Tensor Cores Blackwell (B100/B200).
- Cabe en GPU consumer: no disponible; el tamano del repositorio y la cuantizacion NVFP4 apuntan a que no cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: vLLM, TGI o TensorRT-LLM para NVFP4; llama.cpp y Ollama no disponibles (el formato no es GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | no disponible | condiciones DeepSeek | Hugging Face |
| Esta variante NVFP4 uncensored | no disponible | no disponible | no disponible | MIT declarada | Hugging Face, acceso restringido |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor no publica datos de evaluacion, por lo que no se puede cuantificar la degradacion de calidad por la cuantizacion FP4 ni por la abliteracion.
- Riesgo elevado de alucinacion y de contenido inapropiado: el modelo esta intencionadamente sin filtros de contenido.
- Sesgos: al ser un modelo abliterated, los sesgos del modelo base pueden acentuarse y no estan documentados.
- Restricciones de licencia: la ficha declara MIT, pero al derivar de `deepseek-ai/DeepSeek-V4.1-Flash-1214` conviene revisar las condiciones de uso del modelo original y del acceso restringido.
- El repositorio requiere solicitar acceso en Hugging Face; su licencia y condiciones de uso de la variante no estan detalladas en el README publico.
- El tamano del repositorio (429 GB) encarece el almacenamiento y la descarga.
- No se documentan idiomas soportados ni contexto, lo que impide planificar despliegues multilingues o de contexto largo.

## Enlaces

- Repositorio principal: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
