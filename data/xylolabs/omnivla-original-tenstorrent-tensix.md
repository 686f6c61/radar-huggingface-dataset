# Xylolabs/omnivla-original-Tenstorrent-Tensix

## Resumen

OmniVLA es una política de navegación robótica multimodal desarrollada originalmente por NHirose, publicada en el repositorio `NHirose/omnivla-original`. Esta ficha describe la variante `Xylolabs/omnivla-original-Tenstorrent-Tensix`, un reempaquetado de los pesos de inferencia de dicha política preparado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole, Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de una extracción de los componentes estrictamente necesarios para la inferencia de la política de navegación.

El paquete incluye únicamente los pesos de inferencia de la política: extracción de características penúltimas de los backbones DINOv2 y SigLIP, proyecciones de parche y de pose multimodal, embeddings, 32 bloques de prefijo de lenguaje bidireccional, la normalización final y la cabeza de regresión de acciones. Se excluyen las cabezas de lenguaje y visión no utilizadas, los bloques finales de visión, la cabeza de distancia y el adaptador LoRA separado. El resultado es un archivo de 15,01 GB en BF16/FP32 con formato safetensors.

La relevancia de esta variante es de despliegue: permite llevar la política OmniVLA a hardware NPU de Tenstorrent, un objetivo distinto del de la publicación original (orientada a GPU). El modelo base está en inglés y la licencia es una combinación de términos MIT de OmniVLA, el acuerdo comunitario de Llama 2 y Apache 2.0 del backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de navegación multimodal basada en transformer con prefijo de lenguaje bidireccional; backbones DINOv2 y SigLIP para visión; cabeza de regresión de acciones |
| Parametros totales | no disponible (el repo ocupa 15,01 GB en BF16/FP32, sin recuento de parámetros publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (según la model card); no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | omnivla-mit-llama2-apache2 (MIT de OmniVLA + acuerdo comunitario Llama 2 + Apache 2.0 del backbone) |
| Formato de pesos | safetensors (BF16/FP32), empaquetados como componentes con cargador `load_components.py` |

## Arquitectura y entrenamiento

La arquitectura corresponde a la política OmniVLA original: un sistema multimodal que combina dos backbones visuales (DINOv2 con registros, variante large, y SigLIP, variante so400m patch14) para extraer características penúltimas, proyecciones de parche y de pose, embeddings, y una pila de 32 bloques de lenguaje con atención de prefijo bidireccional. La salida se produce mediante una cabeza de regresión de acciones que genera comandos de navegación. Esta variante de Xylolabs preserva la atención de prefijo bidireccional y el recorte de tokens de acción originales, que son requisitos para la integración correcta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. La model card indica que el paquete excluye cabezas de lenguaje y visión no utilizadas, bloques finales de visión, la cabeza de distancia y el adaptador LoRA separado, lo que sugiere que el modelo original incluía esos componentes adicionales. Esta variante no incluye procesos de entrenamiento propios: es un reempaquetado de pesos.

## Capacidades

- Navegación robótica visual: genera acciones de navegación a partir de entradas visuales y de pose.
- Extracción de características visuales multimodales mediante DINOv2 y SigLIP.
- Procesamiento de prefijo de lenguaje con 32 bloques bidireccionales.
- Regresión de acciones para control de robot.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés según la model card.
- Capacidades especiales: integración con NPU Tenstorrent Tensix; no se documentan modos de pensamiento, visión general o audio.

## Casos de uso

- Navegación autónoma en interiores: la política puede generar comandos de movimiento a partir de observaciones visuales y de pose, adecuada para robots móviles que operan en entornos controlados.
- Despliegue en hardware Tenstorrent: el paquete está preparado para NPUs Wormhole y Blackhole, lo que permite ejecutar la política en aceleradores de bajo consumo en lugar de GPU.
- Investigación en robótica con hardware alternativo: útil para grupos que quieran reproducir OmniVLA sobre NPUs Tenstorrent sin depender de CUDA.
- Prototipado de pipelines de percepción-acción: los componentes separados permiten cargar y probar partes del modelo de forma aislada mediante el cargador de streaming.
- Evaluación comparativa de backbones visuales: al incluir DINOv2 y SigLIP, sirve para estudiar la contribución de cada backbone en tareas de navegación.
- Integración en sistemas embebidos de robótica: el tamaño de 15 GB y el formato BF16 lo hacen apto para plataformas con memoria suficiente, aunque no para dispositivos de muy bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete ocupa 15,01 GB en BF16/FP32; se requiere al menos esa cantidad de memoria, más overhead del runtime.
- GPU recomendadas: no se especifican en la información disponible; la variante está orientada a NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- ¿Cabe en GPU de consumo? No se dispone de datos; 15 GB supera la VRAM de muchas GPU de consumo, aunque podría caber en modelos con 16 GB o más según el runtime.
- Opciones de despliegue: carga mediante PyTorch y safetensors con el cargador `load_components.py` incluido; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/omnivla-original-Tenstorrent-Tensix | no disponible | no disponible | MIT + Llama 2 + Apache 2.0 | Hugging Face |
| NHirose/omnivla-original | no disponible | no disponible | MIT (según model card original) | Hugging Face |

No se dispone de información sobre otros modelos comparables de navegación robótica en la información proporcionada.

## Limitaciones y advertencias

- El paquete excluye componentes del modelo original (cabezas de lenguaje y visión no utilizadas, bloques finales de visión, cabeza de distancia y adaptador LoRA); no es un modelo completo autónomo.
- Requiere la arquitectura, tokenizer, procesador de imágenes y mapeo de nombres de componentes originales para funcionar.
- Es imprescindible preservar la atención de prefijo bidireccional y el recorte de tokens de acción al integrarlo; de lo contrario, los resultados serán incorrectos.
- Idioma limitado a inglés según la model card.
- Licencia compuesta: conviven términos MIT, el acuerdo comunitario de Llama 2 (con política de uso aceptable) y Apache 2.0; es necesario revisar el archivo `LICENSE` y `NOTICE` antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; al ser una política de control, los errores se manifiestan como acciones incorrectas, no como texto.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NHirose/omnivla-original
- Proyecto OmniVLA: https://github.com/NHirose/OmniVLA
- Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
- DINOv2: https://huggingface.co/facebook/dinov2-with-registers-large
- SigLIP: https://huggingface.co/timm/vit_so400m_patch14_siglip_224.webli
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Cargador de componentes: https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix/blob/main/components-bf16/load_components.py
- Licencia: https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix/blob/main/LICENSE
