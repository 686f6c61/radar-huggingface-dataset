# Xylolabs/omnivla-original-Tenstorrent-Tensix

## Resumen

OmniVLA para Tenstorrent Tensix es una redistribución de los pesos de inferencia de la política de navegación robótica OmniVLA original (NHirose/omnivla-original), empaquetados por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo resuelve la tarea de navegación visual y lingüística en robótica: dado un objetivo expresado en lenguaje natural y la observación visual del entorno, produce una acción de navegación. La relevancia de esta release está en que habilita ejecutar la política en NPUs de Tenstorrent en lugar de GPUs convencionales.

La arquitectura combina extractores de características visuales DINOv2 y SigLIP, proyecciones multimodales y de pose, un embedding, 32 bloques de prefijo lingüístico bidireccional, una capa final de normalización y una cabeza de regresión de acciones. Los pesos se distribuyen en componentes separados en safetensors con precisión BF16/FP32, y el repositorio ocupa 15,0 GB. El idioma de referencia es inglés.

Esta ficha describe la release de Xylolabs basada en el modelo original; no hay benchmarks ni datos de entrenamiento publicados en la información disponible.

## Especificaciones tecnicas

| Parametros | Valor |
|---|---|
| Arquitectura | VLA multimodal: DINOv2/SigLIP para extracción de características visuales, 32 bloques de prefijo lingüístico bidireccional, cabeza de regresión de acciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 en el archivo; cuantización adicional (p. ej. GPTQ/binary float) no documentada en la tarjeta |
| Idiomas soportados | inglés (en) |
| Licencia | omnivla-mit-llama2-apache2 (MIT de OmniVLA + Llama 2 Community License + Apache 2.0 del backbone) |
| Formato de pesos | safetensors, empaquetado en componentes dentro de `components-bf16/` |

## Arquitectura y entrenamiento

La política sigue un esquema de visión-lenguaje-acción (VLA). La entrada visual se procesa mediante DINOv2 y SigLIP (features penúltimas), con parches de entrada y proyecciones multimodales y de pose. Sobre esa representación se aplica un embedding seguido de 32 bloques de prefijo lingüístico bidireccional —herencia del backbone Llama 2—, una capa final de normalización y una cabeza de regresión de acción. El cargador debe preservar la atención bidireccional del prefijo y el recorte de tokens de acción original.

La release no incluye datos sobre el entrenamiento del modelo original: no se indica volumén de tokens, composición del dataset ni si hubo RLHF o DPO. El modelo base es NHirose/omnivla-original y la release de Xylolabs es una relación `quantized`/componente de inferencia, sin reentrenamiento documentado. La integración se hace en PyTorch con safetensors y un script `load_components.py` que permite iterar componentes individuales.

## Capacidades

- Navegación robótica guiada por lenguaje natural en entornos visuales.
- Extracción de características visuales con DINOv2 y SigLIP.
- Fusión multimodal de observación visual, pose y objetivo textual.
- Razonamiento de prefijo bidireccional sobre la instrucción (32 bloques).
- Regresión de acciones (cabeza de acción final) para control de navegación.
- Ejecución preparada para NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Carga por componentes en PyTorch con safetensors.
- No se documentan capacidades de tool calling, agentes generales, visión generativa ni audio.

## Casos de uso

- Navegación de robots móviles en interiores: la política recibe una instrucción en lenguaje natural y la observación visual en tiempo real y devuelve acciones para desplazarse hasta el objetivo, gracias a la combinación DINOv2/SigLIP y la cabeza de regresión de acción.
- Despliegue en NPUs Tenstorrent: útil en plataformas Wormhole o Blackhole donde se busca evitar GPUs comerciales, ejecutando los componentes BF16 con el cargador por componentes.
- Prototipado de investigación en VLA: los 32 bloques de prefijo lingüístico bidireccional permiten estudiar cómo la instrucción condiciona la política y experimentar con ablaciones sobre el prefijo sin reentrenar el backbone visual.
- Integración en pipelines robóticos con instrucciones variables: ideal para tareas donde el operador define el destino por voz o texto y el robot planifica el recorrido visualmente.
- Evaluación de cuantización en hardware especializado: el paquete en BF16/FP32 y la estructura por componentes sirven para medir precisión de la política frente a la versión original en GPU.
- Educación y reproducción de investigación: el repositorio incluye el script de carga y el mapeo de nombres, lo que facilita reproducir inferencias del release original en un entorno controlado.
- Benchmarking de despliegue en Tensix: se puede comparar latencia y throughput de la política entre Wormhole y Blackhole cargando los mismos componentes safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la tarjeta; el paquete pesa 15,01 GB en BF16/FP32 y se recomienda presupuestar al menos ese tamaño más overhead de activaciones.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole) según la documentación de Xylolabs y `tenstorrent/tt-metal`.
- GPU consumer: no hay datos de compatibilidad ni requisitos VRAM documentados; el cargador está en PyTorch, por lo que técnicamente se puede cargar en GPU siempre que quepa en memoria y se disponga del código de arquitectura original.
- Opciones de despliegue: carga directa en PyTorch con safetensors y `load_components.py`; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Es necesario disponer de la arquitectura original, tokenizer, imagen processor y el mapeo de nombres de componentes; sin ellos el archivo no es utilizable de forma autónoma.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-original-Tenstorrent-Tensix | no disponible | no disponible | VLA de navegación en Tensix | omnivla-mit-llama2-apache2 | Hugging Face (41 descargas) |
| NHirose/omnivla-original | no disponible | no disponible | VLA de navegación original | MIT + Llama 2 + Apache 2.0 | Hugging Face (modelo base) |
| Otros modelos VLA de navegación | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje general: está especializado en navegación robótica y no se documentan capacidades de chat, código o razonamiento general.
- Idioma limitado a inglés (`en`).
- Depende de la arquitectura original, tokenizer, imagen processor y mapeo de nombres de componentes; no se ejecuta aisladamente.
- Preserva atención bidireccional del prefijo y recorte de tokens de acción: modificarlos altera el comportamiento.
- Licencia compuesta (OmniVLA MIT + Llama 2 Community License + Apache 2.0 del backbone): el uso comercial debe cumplir la política de uso aceptable de Llama 2 y las atribuciones obligatorias en `NOTICE`.
- El loader (`CODE_LICENSE`) tiene licencia Apache 2.0 separada del modelo.
- Riesgo de alucinación y sesgos: no documentados en la tarjeta; al ser un modelo de regresión de acción, los errores se manifiestan como decisiones de navegación erróneas.
- Proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Sin benchmarks ni mediciones de latencia publicadas, por lo que no se puede garantizar rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NHirose/omnivla-original
- Proyecto OmniVLA: https://github.com/NHirose/OmniVLA
- Guía de Model Zoo: https://modelzoo.xylolabs.com/m/omnivla-original-tenstorrent-tensix/
- tenstorrent/tt-metal: https://github.com/tenstorrent/tt-metal
- Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
- DINOv2: https://huggingface.co/facebook/dinov2-with-registers-large
- SigLIP: https://huggingface.co/timm/vit_so400m_patch14_siglip_224.webli
