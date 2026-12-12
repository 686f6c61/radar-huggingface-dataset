# Xylolabs/CLIP-ViT-B-32-Text-Tenstorrent-Tensix-Components

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino una redistribución parcial de los pesos del codificador de texto de `openai/clip-vit-base-patch32`, reempaquetados por Xylolabs para su ejecución sobre NPUs de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El artefacto incluye únicamente los doce bloques transformer del text encoder, junto con los operandos de embedding, posición, normalización, proyección y selector, en formatos FP32 y BF16. El codificador visual y la escala de logits imagen-texto quedan explícitamente excluidos.

La relevancia del paquete es de infraestructura más que de modelado: permite cargar los pesos de CLIP ViT-B/32 en hardware Tensix mediante un loader de componentes en streaming (`load_components.py`), evitando tener que materializar el modelo completo en memoria. Está pensado para pipelines de clasificación zero-shot de imágenes donde el codificador visual se ejecuta en otro backend y solo se necesita el lado textual para generar embeddings de etiquetas.

Al tratarse de una derivación directa de CLIP ViT-B/32, hereda las capacidades y limitaciones del modelo original de OpenAI: alineamiento imagen-texto en inglés, contexto de 77 tokens y licencia MIT. No aporta mejoras de precisión ni nuevos datos de entrenamiento; su valor está en el formato preparado para Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (codificador de texto de CLIP ViT-B/32, 12 bloques) |
| Parametros totales | No disponible en la informacion proporcionada (solo se redistribuye el text encoder; el repo pesa 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 77 tokens (heredado de CLIP ViT-B/32; no se explicita en la model card) |
| Tipos de cuantizacion | FP32 y BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (modelo original); loader Apache 2.0 |
| Formato de pesos | Safetensors (FP32/BF16), cargables con PyTorch |
| Hardware objetivo | NPUs Tenstorrent Tensix (Wormhole, Blackhole) |
| Componentes incluidos | Text encoder completo (12 bloques + embedding, posicion, norm, proyeccion, selector) |
| Componentes excluidos | Codificador visual y escala de logits imagen-texto |
| Tamano del repo | 0,3 GB (carpeta `text-encoder-fp32/`: 0,26 GB) |

## Arquitectura y entrenamiento

El artefacto corresponde al codificador de texto de CLIP ViT-B/32, un transformer de 12 bloques con atención multi-cabeza estándar y proyección final a un espacio latente compartido con el codificador visual. Los pesos se han reempaquetado como operandos individuales por bloque (embedding, posición, normalización, proyección y selector), lo que permite cargarlos de forma selectiva y en streaming sobre Tensix. No hay entrenamiento adicional ni fine-tuning: la model card indica que es una preparación de los pesos originales de OpenAI para NPUs Tensix.

No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, número de tokens, ni técnicas de alineación (CLIP se entrenó con pares imagen-texto mediante contrastive learning, pero esta ficha no dispone de esos datos en la fuente). La innovación técnica del paquete es el loader en streaming (`load_components.py`), que permite iterar bloque a bloque sin cargar todo el modelo, algo útil en dispositivos con memoria limitada.

## Capacidades

- Generación de embeddings de texto para alineamiento con imágenes (zero-shot image classification).
- Clasificación zero-shot de imágenes cuando se combina con un codificador visual compatible (no incluido aquí).
- Extracción de representaciones textuales en inglés para tareas de retrieval imagen-texto.
- Carga por bloques mediante streaming, apta para hardware Tensix con memoria restringida.
- Soporte de FP32 y BF16 según el operando.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del alineamiento texto-imagen.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Clasificación zero-shot en pipelines híbridos: usar este text encoder para generar embeddings de las etiquetas candidatas y un codificador visual separado para las imágenes, comparando similitudes en el espacio latente de CLIP.
- Despliegue en NPUs Tenstorrent: integrar el paquete en un runtime Tensix (Wormhole/Blackhole) para ejecutar la parte textual de CLIP sin depender de GPUs.
- Búsqueda semántica imagen-texto: indexar descripciones o etiquetas en inglés y recuperar imágenes mediante similitud coseno en el espacio CLIP.
- Filtrado y moderación de contenido: generar embeddings de categorías predefinidas y clasificar imágenes por proximidad, aprovechando el bajo coste del text encoder.
- Prototipado en hardware de borde: el streaming por bloques permite ejecutar el encoder en dispositivos con memoria limitada, cargando solo los operandos necesarios.
- Investigación en eficiencia de inferencia: servir como base para estudiar el rendimiento de CLIP sobre Tensix frente a GPU, comparando latencia y throughput del text encoder.
- Integración en sistemas robóticos o de percepción (referencia a OmniVLA en la model card): usar los embeddings textuales como condicionamiento en pipelines de visión-lenguaje-acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el text encoder ocupa 0,26 GB en FP32/BF16, por lo que cabe holgadamente en cualquier dispositivo moderno.
- GPU recomendadas: no aplica como objetivo principal; el paquete está preparado para NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Cabe en GPU consumer: sí, cualquier GPU con al menos 1 GB de memoria libre puede cargar el text encoder en FP32.
- Opciones de despliegue: PyTorch + safetensors con el loader propio (`load_components.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs CLIP-ViT-B-32 Text Tensix Components | No disponible (solo text encoder, 0,26 GB) | 77 tokens | MIT | Hugging Face, preparado para Tensix |
| openai/clip-vit-base-patch32 | ~151M (completo, vision+text) | 77 tokens | MIT | Hugging Face, PyTorch |
| openai/clip-vit-large-patch14 | ~428M (completo) | 77 tokens | MIT | Hugging Face, PyTorch |
| SigLIP base (google/siglip-base-patch16-224) | ~203M | 64 tokens | Apache 2.0 | Hugging Face, PyTorch |

La comparativa se limita a la familia CLIP y alternativas de alineamiento imagen-texto; no se dispone de datos de rendimiento comparativo para este paquete concreto.

## Limitaciones y advertencias

- Solo incluye el codificador de texto: no es utilizable por sí solo para clasificación de imágenes sin un codificador visual compatible y la escala de logits.
- Idioma limitado al inglés; el rendimiento en otros idiomas no está garantizado.
- Contexto de 77 tokens, insuficiente para descripciones largas o documentos extensos.
- Hereda los sesgos del dataset original de CLIP (pares imagen-texto de internet), no documentados en esta fuente.
- Riesgo de alucinación y de asociaciones erróneas en el espacio latente, especialmente en conceptos poco representados.
- La licencia MIT aplica al modelo original; el loader usa Apache 2.0 y se retiene un aviso MIT de la integración OmniVLA. Verificar `NOTICE` y `OMNIVLA_MIT_LICENSE` antes de uso comercial.
- Dependencia de hardware Tensix para el caso de uso previsto; en GPU funciona como un text encoder CLIP estándar, sin ventajas específicas.
- Fecha de creación del repositorio (2026-11-14) y actualización (2026-12-08) posteriores a la fecha actual de referencia; verificar integridad y procedencia de los pesos antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/CLIP-ViT-B-32-Text-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/openai/clip-vit-base-patch32
- Repositorio OpenAI CLIP: https://github.com/openai/CLIP
- Integración OmniVLA: https://github.com/NHirose/OmniVLA
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Loader de componentes: https://huggingface.co/Xylolabs/CLIP-ViT-B-32-Tenstorrent-Tensix/blob/main/text-encoder-fp32/load_components.py
- Repositorio Tensix BFP GPTQ (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
