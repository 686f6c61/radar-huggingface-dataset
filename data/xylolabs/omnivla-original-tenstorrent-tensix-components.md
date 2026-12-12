# Xylolabs/omnivla-original-Tenstorrent-Tensix-Components

## Resumen

OmniVLA es un modelo de política de navegación robótica (vision-language-action) desarrollado originalmente por NHirose. Esta ficha concreta, publicada por Xylolabs, no es un modelo nuevo, sino un archivo de pesos de inferencia del OmniVLA original reempaquetado y preparado para su despliegue en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El paquete contiene únicamente los componentes necesarios para la política de navegación, excluyendo cabezas de lenguaje y visión no utilizadas, bloques de visión finales, la cabeza de distancia y el adaptador LoRA separado.

El modelo resuelve el problema de la navegación visual autónoma: a partir de entradas de imagen y pose, predice acciones de movimiento. Combina un backbone de visión (DINOv2 y SigLIP) para extracción de características con un tronco de lenguaje bidireccional de 32 bloques y una cabeza de regresión de acciones. El repositorio ocupa 15 GB en formatos BF16 y FP32.

Su relevancia radica en ser una adaptación de hardware específica: permite ejecutar la política OmniVLA sobre NPUs de Tenstorrent en lugar de GPU, un paso hacia el despliegue de modelos de robótica en silicio no dependiente de CUDA. La licencia es compuesta (MIT de OmniVLA, acuerdo comunitario Llama 2 y Apache 2.0 del backbone).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (DINOv2 + SigLIP + tronco de lenguaje bidireccional de 32 bloques + cabeza de regresión de acciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (solo pesos de inferencia) |
| Idiomas soportados | en (inglés) |
| Licencia | omnivla-mit-llama2-apache2 (MIT + Llama 2 + Apache 2.0) |
| Formato de pesos | safetensors (BF16/FP32), componentes separados |
| Tamano del repositorio | 15.0 GB |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Modelo base | NHirose/omnivla-original |

## Arquitectura y entrenamiento

El paquete contiene la política de inferencia del OmniVLA original. La arquitectura combina dos extractores de características visuales de penúltima capa (DINOv2 y SigLIP), proyecciones multimodales y de pose, una capa de embedding, 32 bloques de prefijo de lenguaje con atención bidireccional, una normalización final y una cabeza de regresión de acciones. No se incluyen las cabezas de lenguaje y visión no utilizadas, los bloques de visión finales, la cabeza de distancia ni el adaptador LoRA, que forman parte del modelo original pero no de esta política de navegación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta ficha. La model card indica que la integración requiere la arquitectura original, el tokenizer, el procesador de imágenes y el mapeo de nombres de componentes, y advierte de que debe preservarse la atención de prefijo bidireccional y el recorte original de tokens de acción. El paquete incluye un cargador de componentes por streaming (`load_components.py`) bajo Apache 2.0.

## Capacidades

- Predicción de acciones de navegación robótica a partir de entradas visuales y de pose.
- Extracción de características visuales mediante DINOv2 y SigLIP.
- Regresión de acciones mediante cabeza dedicada.
- Procesamiento multimodal imagen + pose.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Carga por streaming de componentes individuales para despliegue por etapas.
- No incluye generación de texto libre, tool calling, agentes ni capacidades conversacionales (las cabezas de lenguaje están excluidas).

## Casos de uso

- Navegación autónoma de robots móviles: la política predice acciones de movimiento a partir de imágenes y pose, adecuada para plataformas que operan sobre NPUs Tenstorrent en lugar de GPU.
- Despliegue en hardware no CUDA: permite ejecutar la política OmniVLA en aceleradores Tensix Wormhole o Blackhole, útil en entornos con restricciones de suministro de GPU.
- Investigación en robótica con hardware alternativo: sirve para comparar el rendimiento de la política sobre NPU frente a GPU manteniendo los mismos pesos.
- Integración en pipelines de robótica embebida: el cargador por streaming permite cargar solo los componentes necesarios (por ejemplo, `llm_00`) para reducir el uso de memoria.
- Reproducción de experimentos OmniVLA: al conservar la arquitectura y el mapeo de componentes, permite reproducir resultados del modelo original en infraestructura Tensix.
- Evaluación de portabilidad de modelos VLA: útil para estudiar el esfuerzo de adaptación de un modelo vision-language-action a un backend de hardware distinto.
- Prototipado de navegación en laboratorio: con 15 GB de pesos en BF16, se puede desplegar en estaciones con NPU Tensix para pruebas de política antes de pasar a robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- VRAM/RAM estimada: el repositorio completo ocupa 15.01 GB en BF16/FP32; el cargador por streaming permite cargar componentes individuales para reducir el uso de memoria.
- GPU: no aplica como objetivo principal; el paquete está preparado para Tensix, aunque los pesos en safetensors son legibles desde PyTorch.
- ¿Cabe en GPU consumer? No disponible; el tamaño de 15 GB en BF16 supera la VRAM de muchas GPU consumer, pero al cargar por componentes podría ser viable en GPUs de 24 GB o más.
- Opciones de despliegue: cargador propio `load_components.py` (streaming de componentes), PyTorch + safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVLA (Tensix, esta ficha) | no disponible | no disponible | Tenstorrent Tensix | MIT + Llama 2 + Apache 2.0 | Hugging Face (Xylolabs) |
| NHirose/omnivla-original | no disponible | no disponible | GPU (PyTorch) | MIT + Llama 2 + Apache 2.0 | Hugging Face |
| Otros modelos VLA de navegación | no disponible | no disponible | GPU | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre esta adaptación y el modelo original ni con otras políticas VLA de navegación.

## Limitaciones y advertencias

- No es un modelo de propósito general: las cabezas de lenguaje y visión están excluidas, por lo que no genera texto ni mantiene conversaciones.
- Requiere la arquitectura original, el tokenizer, el procesador de imágenes y el mapeo de nombres de componentes para funcionar; no es autónomo.
- Debe preservarse la atención de prefijo bidireccional y el recorte original de tokens de acción; un mal uso altera las predicciones.
- Licencia compuesta: MIT de OmniVLA, acuerdo comunitario y política de uso aceptable de Llama 2, y Apache 2.0 del backbone. El uso comercial está sujeto a las restricciones de Llama 2.
- Solo soporta inglés en las etiquetas de idioma declaradas.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser una política de navegación, los errores se manifiestan como acciones incorrectas, no como texto.
- Repositorio con 0 descargas y 0 likes; madurez y validación en producción no confirmadas.
- El paquete fue renombrado el 2026-11-27 y los archivos se movieron a `components-bf16/`; verificar rutas en integraciones antiguas.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/NHirose/omnivla-original
- Proyecto OmniVLA: https://github.com/NHirose/OmniVLA
- Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
- DINOv2: https://huggingface.co/facebook/dinov2-with-registers-large
- SigLIP: https://huggingface.co/timm/vit_so400m_patch14_siglip_224.webli
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Cargador de componentes: https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix/blob/main/components-bf16/load_components.py
- Licencia: https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix/blob/main/LICENSE
