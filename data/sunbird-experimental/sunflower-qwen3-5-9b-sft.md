# Sunbird-experimental/sunflower-qwen3.5-9b-sft

## Resumen

Sunflower-qwen3.5-9b-sft es un modelo multimodal de tipo image-text-to-text desarrollado por Sunbird-experimental. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base Sunbird-experimental/sunflower-qwen3.5-9b-base, que a su vez parte de la familia Qwen 3.5. Con 9.409.813.744 paramentos totales (aproximadamente 9,4 mil millones), el modelo est diseado para tareas conversacionales que combinan entrada de texto e imagen.

El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso est restringido (gated) y requiere aceptar las condiciones en Hugging Face. Est etiquetado exclusivamente para ingls (en) y su pipeline principal es image-text-to-text, lo que lo situa en la categora de modelos vision-language de tamao medio.

Su relevancia radica en ser una variante experimental de la arquitectura Qwen 3.5 adaptada mediante SFT con las librerías Unsloth y TRL, lo que lo hace interesante para investigadores que quieran evaluar el impacto del ajuste supervisado en un modelo base multimodal de ~9B parmetros. No obstante, la ausencia de descargas, likes y benchmarks publicados en la informacin disponible limita su validacin prctica.

## Especificaciones tcnicas

| Parmetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen 3.5 |
| Parmetros totales | 9.409.813.744 (~9,4B) |
| Parmetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacin | No disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Ingls (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librera transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de la familia Qwen 3.5, un transformer multimodal diseado para procesar conjuntamente texto e imagen (pipeline image-text-to-text). El ncleo del modelo deriva del checkpoint base Sunbird-experimental/sunflower-qwen3.5-9b-base, sobre el que se aplic un ajuste fino supervisado (SFT) utilizando las librerías Unsloth y TRL, segn los tags del repositorio.

No se dispone de informacin sobre el nmero de tokens de entrenamiento, la composicin del dataset de SFT, ni si se aplicaron tcnicas adicionales como RLHF o DPO. Tampoco se documentan innovaciones tcnicas especficas (atencin lineal, decodificacin especulativa u otras) ms all de lo que aporta la arquitectura base Qwen 3.5. El tamao del repositorio (129,9 GB) sugiere la presencia de mltiples checkpoints o artefactos de entrenamiento adems de los pesos finales.

## Capacidades

- Generacin de texto conversacional multi-turno.
- Comprensin de imgenes en combinacin con texto (image-text-to-text).
- Razonamiento y respuesta a instrucciones derivadas del ajuste SFT.
- Soporte de tool calling / function calling: no disponible en la informacin proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacin proporcionada.
- Capacidades multilinges: limitadas al ingls segn los metadatos.
- Modo thinking, visin o audio especial: no disponible en la informacin proporcionada (se desconoce si el modelo base Qwen 3.5 incorpora etiquetas think y si se preservan tras el SFT).

## Casos de uso

- Descripcin automtica de imgenes en ingls: el modelo puede recibir una imagen y generar descripciones textuales detalladas, til para catalogacin de contenido visual o accesibilidad.
- Asistente conversacional con entrada visual: integrado en un chatbot que reciba capturas de pantalla o fotos del usuario y responda en ingls con contexto multi-turno.
- Extraccin de informacin de documentos escaneados: procesamiento de imgenes de facturas, formularios o recibos para devolver datos estructurados en texto.
- Investigacin sobre SFT multimodal: comparacin del comportamiento del modelo frente a su base para estudiar el efecto del ajuste supervisado en tareas vision-language.
- Prototipado de aplicaciones image-text-to-text: gracias a su compatibilidad con text-generation-inference y transformers, puede desplegarse rpidamente en entornos de prueba.
- Evaluacin acadmica de modelos de ~9B: uso como referencia en estudios comparativos de modelos multimodales de tamao medio con licencia permisiva.
- Generacin de texto asistida por imagen en ingls: redaccin de pies de foto, resmenes visuales o respuestas contextualizadas a partir de contenido grfico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacin disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisin completa (FP16/BF16): aproximadamente 19-20 GB solo para pesos, ms overhead de activaciones y KV cache; se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantizacin de 8 bits: alrededor de 10-11 GB.
- VRAM estimada en cuantizacin de 4 bits: alrededor de 5-6 GB (si se generan pesos GGUF/AWQ, no documentados oficialmente).
- GPU recomendadas: A100 40GB/80GB, H100 para despliegue en produccin; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantizacin 8 bits.
- Cabe en GPU de consumo: s, en RTX 4090 con FP16 y en GPUs de 12-16 GB con cuantizacin, siempre que se disponga de versiones cuantizadas (no publicadas en el repo).
- Opciones de despliegue: transformers, text-generation-inference (segn tags), potencialmente vLLM y llama.cpp si se convierten los pesos; no se documentan integraciones con Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parmetros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| Sunflower-qwen3.5-9b-sft | ~9,4B | No disponible | Image-text-to-text | Apache 2.0 | Gated |
| Qwen2.5-VL-7B (referencia de familia) | ~7B | No disponible en esta ficha | Image-text-to-text | Apache 2.0 | Abierto |
| Llama 3.2 11B Vision | ~11B | No disponible en esta ficha | Image-text-to-text | Llama 3.2 Community | Abierto con condiciones |
| Pixtral 12B | ~12B | No disponible en esta ficha | Image-text-to-text | Apache 2.0 | Abierto |

Nota: los datos de contexto y rendimiento de los modelos comparables no se han verificado en la informacin proporcionada; se incluyen como referencia de categora.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- Solo ingls: no se garantiza calidad en otros idiomas, incluido el castellano.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni frente a alternativas.
- Riesgo de alucinacin: inherente a los modelos generativos, agravado por la falta de documentacin sobre el dataset de SFT.
- Sesgos desconocidos: no se documenta la composicin del dataset de entrenamiento, por lo que no pueden evaluarse sesgos de gnero, raza o cultura.
- Contexto no documentado: se desconoce la longitud mxima de contexto, lo que dificulta planificar casos de uso con entradas largas.
- Modelo experimental: el prefijo "experimental" en el nombre y la ausencia de descargas sugieren que no est validado para produccin.
- Cuantizaciones no disponibles: no se ofrecen versiones GGUF, AWQ o GPTQ, lo que complica el despliegue en hardware limitado.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen 3.5 no imponga restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Sunbird-experimental/sunflower-qwen3.5-9b-sft
- Modelo base: https://huggingface.co/Sunbird-experimental/sunflower-qwen3.5-9b-base
- Repositorio Unsloth: no disponible en la informacin proporcionada
- Repositorio TRL: no disponible en la informacin proporcionada
- Paper o blog oficial: no disponible en la informacin proporcionada
- Demos: no disponible en la informacin proporcionada
