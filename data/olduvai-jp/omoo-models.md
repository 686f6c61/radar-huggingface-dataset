# olduvai-jp/omoo-models

## Resumen

OMOO models es un repositorio de distribución de modelos convertidos para la aplicación iOS OMOO, desarrollada por olduvai-jp. No se trata de un modelo de lenguaje único, sino de una colección de artefactos en formato MLX y Core ML orientados a la inferencia en dispositivo (on-device) en iPhone: un pipeline de generación de imágenes basado en SANA-Sprint 0.6B combinado con un codificador de texto Gemma 2 2B IT cuantizado y un decodificador DC-AE, junto con un modelo auxiliar de visión-lenguaje Qwen3-VL-4B-Instruct en 4 bits para tareas de descripción y referencia de imágenes en japonés e inglés.

El problema que resuelve es el despliegue de generación de imágenes y comprensión visual multimodal directamente en el teléfono, sin depender de servidores externos. Los pesos ya vienen convertidos a formatos de dispositivo (no son cargables directamente desde Diffusers) y se distribuyen mediante JSON con URLs fijadas a un commit, tamaños y sumas SHA-256, con descarga por rangos HTTPS de 8 MiB y reanudación de transferencias.

Es relevante para desarrolladores interesados en pipelines de difusión ultraligeros (SANA-Sprint permite generación en 2 pasos), cuantización agresiva (Q6 para el texto, Q8 para el VAE) y modelos VLM de 4B en 4 bits, todo empaquetado para el runtime MLX de Apple. El repositorio ocupa 16,1 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion SANA-Sprint (transformer de difusion lineal-attention) + codificador de texto Gemma 2 2B IT + decoder DC-AE; modelo auxiliar Qwen3-VL-4B-Instruct (transformer multimodal) |
| Parametros totales | SANA-Sprint 0.6B (modelo de difusion); Gemma 2 2B (texto); Qwen3-VL-4B (auxiliar); total del repo 16,1 GB en pesos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (SANA-Sprint), Q6 (Gemma texto), Q8 (DC-AE), 4 bits (Qwen3-VL auxiliar) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | per-model-license (cada conjunto tiene su propia licencia: CreativeML Open RAIL++-M para el derivado de Animagine XL 4.0, Apache 2.0 para Sana Sprint y DC-AE, Gemma Terms of Use para el codificador de texto, Apache 2.0 para el auxiliar Qwen3-VL) |
| Formato de pesos | MLX, Core ML, safetensors |

## Arquitectura y entrenamiento

El núcleo de generación de imágenes es SANA-Sprint 0.6B en FP16, un transformer de difusión de bajo coste computacional que permite síntesis en 2 pasos con tres relaciones de aspecto compartiendo pesos. Se acompaña de un codificador de texto Gemma 2 2B IT cuantizado a Q6 y de un decodificador DC-AE cuantizado a Q8, ambos derivados de los pesos oficiales de Efficient-Large-Model. La variante LCM fusiona el LoRA de latent-consistency para SDXL (lcm-lora-sdxl) y ofrece generación rápida en 8 pasos con pesos compartidos para formato cuadrado, vertical y horizontal, requiriendo iOS 18 o superior.

El modelo auxiliar es Qwen3-VL-4B-Instruct convertido a 4 bits mediante MLX, pensado para descripción de imágenes y procesamiento de referencias en japonés e inglés. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en los modelos originales, ya que la model card se limita a documentar el proceso de conversión y distribución. La innovación técnica destacable es el empaquetado para dispositivo: conversión a MLX/Core ML, verificación criptográfica de cada archivo y descarga reanudable por rangos.

## Capacidades

- Generación de imágenes a partir de texto en 2 pasos (SANA-Sprint) o 8 pasos (variante LCM).
- Soporte de tres relaciones de aspecto (cuadrada, vertical, horizontal) con pesos compartidos en la variante LCM.
- Codificación de prompts en japonés e inglés mediante Gemma 2 2B IT cuantizado.
- Comprensión visual y descripción de imágenes de referencia con Qwen3-VL-4B-Instruct en 4 bits.
- Procesamiento multimodal auxiliar para tareas de referencia de imagen en la app OMOO.
- Inferencia completamente on-device, sin llamadas a servidores externos.
- Verificación de integridad de pesos mediante SHA-256 y checksums por conjunto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Generación de ilustraciones on-device en aplicaciones iOS: el pipeline SANA-Sprint en 2 pasos permite crear imágenes desde un prompt sin conexión, adecuado para apps de creatividad que requieren privacidad y baja latencia.
- Edición y variación de imágenes de referencia: el modelo auxiliar Qwen3-VL-4B describe la imagen de entrada y el pipeline de difusión genera variaciones, útil en apps de retoque o estilo.
- Creación de avatares y contenido para redes sociales: la variante LCM con tres relaciones de aspecto cubre formatos cuadrados, verticales y horizontales con un solo conjunto de pesos.
- Prototipado rápido de pipelines de difusión ligeros: investigadores pueden evaluar SANA-Sprint 0.6B con cuantización Q6/Q8 en hardware Apple sin montar infraestructura de servidor.
- Aplicaciones de accesibilidad visual: Qwen3-VL-4B en 4 bits puede generar descripciones de imágenes en japonés e inglés directamente en el dispositivo.
- Distribución de modelos en producción móvil: el esquema de JSON con commit fijado, tamaños y SHA-256 sirve como referencia para empaquetar y actualizar pesos de forma verificable en apps iOS.
- Evaluación de cuantización extrema en VLM: el auxiliar de 4B en 4 bits permite medir el equilibrio calidad/VRAM en dispositivos con memoria unificada limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo completo ocupa 16,1 GB; el conjunto SANA (FP16 + Gemma Q6 + DC-AE Q8) es el de mayor peso, mientras que el auxiliar Qwen3-VL-4B en 4 bits ronda los 2-3 GB.
- GPU recomendadas: hardware Apple con Neural Engine y memoria unificada (iPhone con iOS 18 o superior para la variante LCM; se recomienda un dispositivo con al menos 8 GB de memoria unificada para el conjunto SANA completo).
- Cabe en GPU consumer: sí, en equipos Apple Silicon (M1 o superior) mediante MLX; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: runtime MLX y Core ML en iOS; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que los pesos no son cargables desde Diffusers.
- Latencia y throughput: no disponibles; la model card solo indica que el rendimiento depende del dispositivo, la versión de iOS y el estado de preparación del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMOO models (SANA-Sprint 0.6B + Gemma Q6 + DC-AE Q8) | 0.6B difusion + 2B texto | no disponible | MLX, Core ML, safetensors | per-model-license | Hugging Face, 0 descargas |
| SANA-Sprint 0.6B 1024px (Efficient-Large-Model) | 0.6B | no disponible | Diffusers | Apache 2.0 | Hugging Face |
| Animagine XL 4.0 (cagliostrolab) | no disponible | no disponible | Diffusers | CreativeML Open RAIL++-M | Hugging Face |
| Qwen3-VL-4B-Instruct 4bit (mlx-community) | 4B | no disponible | MLX | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Los pesos están convertidos a formatos de dispositivo (MLX/Core ML) y no se pueden cargar directamente desde Diffusers; requieren la app OMOO o un runtime compatible.
- La licencia es per-model-license: cada conjunto tiene condiciones distintas (CreativeML Open RAIL++-M con restricciones de uso, Gemma Terms of Use y Prohibited Use Policy, Apache 2.0). No se debe tratar el paquete SANA como Apache 2.0 en su totalidad.
- El codificador de texto Gemma 2 2B IT está sujeto a las Gemma Terms of Use y su Prohibited Use Policy, que limitan ciertos usos comerciales y de contenido.
- El modelo derivado de Animagine XL 4.0 arrastra las restricciones de CreativeML Open RAIL++-M, incluida la cláusula de uso restringido.
- Idiomas limitados a japonés e inglés; no se documenta soporte para castellano ni otras lenguas.
- Riesgo de alucinación visual y de descripciones inexactas en el auxiliar Qwen3-VL-4B en 4 bits, especialmente con cuantización agresiva.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- El repositorio no registra descargas ni interacciones, lo que dificulta validar su mantenimiento y soporte comunitario.
- La variante LCM requiere iOS 18 o superior; el resto del pipeline depende de la versión de la app y del estado de preparación del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/olduvai-jp/omoo-models
- Modelo base de difusión SANA-Sprint 0.6B 1024px: https://huggingface.co/Efficient-Large-Model/Sana_Sprint_0.6B_1024px_diffusers
- Modelo de imágenes de origen Animagine XL 4.0: https://huggingface.co/cagliostrolab/animagine-xl-4.0
- LoRA de aceleración LCM para SDXL: https://huggingface.co/latent-consistency/lcm-lora-sdxl
- Modelo auxiliar Qwen3-VL-4B-Instruct 4bit: https://huggingface.co/mlx-community/Qwen3-VL-4B-Instruct-4bit
- Licencia del repositorio: https://huggingface.co/olduvai-jp/omoo-models/blob/main/README.md
