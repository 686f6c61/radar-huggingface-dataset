# Xylolabs/omnivla-original-Tensix-Components

## Resumen

OmniVLA original para Tenstorrent Tensix es un paquete de pesos de inferencia derivado de NHirose/omnivla-original, una política de navegación robótica multimodal. Lo publica Xylolabs como un conjunto de componentes (`components-bf16/`) preparados para ejecutarse sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole), no como un checkpoint monolítico listo para usar con `transformers`.

El paquete incluye la extracción de características penúltimas de DINOv2 y SigLIP, las entradas de parches, las proyecciones multimodal y de pose, el módulo de embedding, 32 bloques bidireccionales de prefijo de lenguaje, la normalización final y la cabeza de regresión de acciones. Los pesos están en BF16 y FP32 en formato safetensors, con un tamaño de repositorio de 15,0 GB.

Su relevancia es acotada pero específica: permite evaluar y desplegar la política de navegación OmniVLA en hardware Tenstorrent, un nicho poco cubierto por los formatos habituales (GGUF, vLLM, etc.). No es un modelo de propósito general: es un componente de un sistema de robótica y requiere la arquitectura, tokenizador, procesador de imagen y mapeo de nombres de componente originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de navegación multimodal basada en transformer con 32 bloques bidireccionales de prefijo de lenguaje, respaldada por extractores de características DINOv2 y SigLIP, proyecciones multimodal/pose y cabeza de regresión de acciones |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y FP32 (pesos en `components-bf16/`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `omnivla-mit-llama2-apache2` (MIT de OmniVLA + acuerdo comunitario Llama 2 + Apache 2.0 del backbone) |
| Formato de pesos | safetensors (BF16/FP32), cargados con PyTorch |
| Tamano del repositorio | 15,0 GB |
| Modelo base | NHirose/omnivla-original |
| Pipeline | robotics |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |

## Arquitectura y entrenamiento

El paquete reproduce los componentes de inferencia de la política de navegación OmniVLA original: extracción de características penúltimas con DINOv2 y SigLIP, entradas de parches, proyecciones multimodal y de pose, embedding, 32 bloques bidireccionales de prefijo de lenguaje, normalización final y cabeza de regresión de acciones. La atención del prefijo es bidireccional, un detalle que la model card exige preservar al integrar el modelo, junto con el recorte original de tokens de acción.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal. El paquete es una preparación de pesos para NPUs Tenstorrent, no un reentrenamiento: la relación con el modelo base es `quantized` según los metadatos.

## Capacidades

- Navegación robótica multimodal: procesa entradas visuales (DINOv2/SigLIP) y de pose para producir acciones mediante una cabeza de regresión.
- Extracción de características visuales penúltimas con DINOv2 y SigLIP.
- Procesamiento de prefijos de lenguaje con 32 bloques bidireccionales.
- Regresión de acciones (action regression head) para control de navegación.
- Carga por componentes individuales mediante `load_components.py` y `iter_component`, lo que permite transmitir un componente cada vez.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés según los metadatos.
- Modo de razonamiento (thinking): no disponible.
- Visión: sí, como parte del pipeline de percepción (DINOv2/SigLIP).
- Audio: no disponible.

## Casos de uso

- Navegación autónoma en robots móviles: el modelo actúa como política de navegación que combina percepción visual y pose para emitir acciones, adecuado porque integra extractores visuales y cabeza de regresión en un único grafo de componentes.
- Despliegue en hardware Tenstorrent: evaluación de políticas de robótica sobre NPUs Wormhole o Blackhole, aprovechando que los pesos están preparados en BF16/FP32 para Tensix.
- Investigación en visión-lenguaje-acción (VLA): reproducción de resultados de OmniVLA con los componentes oficiales de inferencia, útil para comparar variantes de percepción o de prefijo de lenguaje.
- Integración en pipelines de robótica con PyTorch: carga selectiva de componentes (`iter_component`) para inspeccionar o sustituir partes del grafo (por ejemplo, la cabeza de acciones) sin cargar los 15 GB completos.
- Benchmarking de cuantización en NPUs: comparar BF16 frente a FP32 en los componentes de extracción visual y en los bloques de lenguaje para medir impacto en la precisión de las acciones.
- Prototipado de sistemas de navegación indoor: usar el prefijo de lenguaje bidireccional y las proyecciones multimodal/pose como base para tareas de seguimiento de instrucciones en entornos controlados.
- Validación de licencias en productos comerciales: el paquete incluye los textos completos de MIT, Llama 2 y Apache 2.0 con un mapeo de alcances (`LICENSE`) y atribución obligatoria en `NOTICE`, lo que facilita la auditoría legal antes de integrar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 15,0 GB en BF16/FP32, por lo que se requiere memoria equivalente o superior si se carga completo.
- GPU recomendadas: no aplica directamente; el objetivo son NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Compatibilidad con GPU consumer: no documentada. El paquete está pensado para Tensix, aunque los pesos son safetensors cargables con PyTorch.
- Opciones de despliegue: carga con PyTorch y safetensors mediante `load_components.py`; guía de ejecución en el Model Zoo de Xylolabs y `tenstorrent/tt-metal`.
- Latencia y throughput estimados: no disponibles.
- Requisitos adicionales: arquitectura original, tokenizador, procesador de imagen y mapeo de nombres de componente; preservar atención bidireccional del prefijo y el recorte original de tokens de acción.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-original-Tensix-Components | Componentes de política VLA para Tensix | No disponible | No disponible | omnivla-mit-llama2-apache2 | Hugging Face, 15,0 GB, 22 descargas |
| NHirose/omnivla-original | Política VLA original | No disponible | No disponible | MIT + Llama 2 + Apache 2.0 (heredada) | Hugging Face |
| Meta Llama 2 7B | LLM base heredado | 7B | No disponible en esta ficha | Llama 2 Community License | Hugging Face |
| DINOv2 with registers large | Extractor visual | No disponible en esta ficha | No aplica | Apache 2.0 (según la model card) | Hugging Face |
| SigLIP so400m patch14 224 | Extractor visual | No disponible en esta ficha | No aplica | No disponible en esta ficha | Hugging Face (timm) |

La comparativa directa con otras políticas VLA (por ejemplo, RT-2 o OpenVLA) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: es un paquete de componentes de una política de navegación robótica; no genera texto libre ni responde instrucciones conversacionales.
- Requiere la arquitectura original, el tokenizador, el procesador de imagen y el mapeo de nombres de componente; no funciona como checkpoint autónomo con `transformers`.
- Es obligatorio preservar la atención bidireccional del prefijo y el recorte original de tokens de acción; alterarlos invalida la inferencia.
- Licencia compuesta: MIT de OmniVLA, acuerdo comunitario Llama 2 con política de uso aceptable y Apache 2.0 del backbone. El uso comercial está sujeto a los términos de Llama 2 y a la atribución obligatoria en `NOTICE`.
- El loader (`load_components.py`) usa Apache 2.0 (`CODE_LICENSE`), distinto de la licencia de los pesos.
- Solo inglés según los metadatos; no hay soporte multilingüe documentado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información disponible; al ser una política de acciones, el riesgo relevante es de errores de control, no de texto.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio tiene 22 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- La model card menciona `Xylolabs/omnivla-original-Tenstorrent-Tensix` en el comando de descarga, mientras que el ID del repositorio es `Xylolabs/omnivla-original-Tensix-Components`; verificar el nombre antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/omnivla-original-Tensix-Components
- Modelo base: https://huggingface.co/NHirose/omnivla-original
- Proyecto OmniVLA: https://github.com/NHirose/OmniVLA
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/omnivla-original-tenstorrent-tensix/
- tenstorrent/tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Llama 2 7B: https://huggingface.co/meta-llama/Llama-2-7b-hf
- DINOv2 with registers large: https://huggingface.co/facebook/dinov2-with-registers-large
- SigLIP so400m patch14 224: https://huggingface.co/timm/vit_so400m_patch14_siglip_224.webli
