# Xylolabs/omnivla-original-Tensix-Components

## Resumen

OmniVLA es una política de navegación robótica multimodal desarrollada originalmente por NHirose (proyecto OmniVLA). El modelo combina un backbone de visión (DINOv2 y SigLIP) con un transformer de lenguaje bidireccional para producir acciones de navegación a partir de instrucciones en lenguaje natural e imágenes. Esta ficha concreta corresponde a la publicación de Xylolabs, que redistribuye los pesos de inferencia de la política de navegación preparados para su ejecución en NPUs Tenstorrent Tensix (Wormhole y Blackhole).

El repositorio no contiene el modelo completo, sino únicamente los componentes necesarios para la inferencia de la política de navegación: extracción de características penúltimas de DINOv2/SigLIP, proyecciones multimodales y de pose, embedding, 32 bloques de prefijo de lenguaje bidireccional, normalización final y cabeza de regresión de acciones. Se han excluido las cabezas de lenguaje y visión no utilizadas, los bloques finales de visión, la cabeza de distancia y el adaptador LoRA separado.

Es relevante porque ofrece un artefacto listo para desplegar en hardware Tenstorrent, un formato poco habitual en robótica de navegación, y porque documenta explícitamente qué partes del modelo original se conservan y cuáles se descartan. El tamaño del repositorio es de 15,0 GB en BF16/FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de navegación multimodal: backbone de visión (DINOv2 + SigLIP) + transformer de lenguaje bidireccional con cabeza de regresión de acciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (pesos en `components-bf16/`) |
| Idiomas soportados | en (inglés) |
| Licencia | other (omnivla-mit-llama2-apache2: MIT de OmniVLA + acuerdo comunitario Llama 2 + Apache 2.0 del backbone) |
| Formato de pesos | safetensors (BF16/FP32), con loader en Python (`load_components.py`) |

## Arquitectura y entrenamiento

La arquitectura es una política de navegación que fusiona dos extractores de características visuales (DINOv2 y SigLIP) con un transformer de lenguaje de 32 bloques de prefijo con atención bidireccional. La salida se obtiene mediante una cabeza de regresión de acciones que produce comandos de navegación. El modelo original incorpora además una cabeza de distancia y un adaptador LoRA, ambos excluidos en esta redistribución por no ser necesarios para la inferencia de la política.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que la integración requiere preservar la atención bidireccional de prefijo y el recorte original de tokens de acción, lo que sugiere que estos detalles son críticos para reproducir el comportamiento del modelo. El backbone hereda términos de Llama 2, DINOv2 y SigLIP, según la atribución incluida en `NOTICE`.

## Capacidades

- Navegación robótica guiada por instrucciones en lenguaje natural e imágenes.
- Extracción de características visuales mediante DINOv2 y SigLIP (características penúltimas).
- Proyección multimodal y de pose para integrar información espacial.
- Regresión de acciones de navegación a partir de representaciones multimodales.
- Procesamiento de prefijos de lenguaje con atención bidireccional (32 bloques).
- Inferencia orientada a NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- No se documentan capacidades de tool calling, agentes, matemáticas, código ni visión general más allá del pipeline de navegación.

## Casos de uso

- Navegación de robots móviles en interiores: el modelo recibe instrucciones en lenguaje natural e imágenes y produce acciones de navegación, adecuado para robots de servicio que deben desplazarse a destinos descritos verbalmente.
- Despliegue en hardware Tenstorrent: los pesos en BF16 están preparados para NPUs Wormhole y Blackhole, lo que permite ejecutar la política en aceleradores de bajo consumo energético.
- Investigación en políticas visión-lenguaje-acción: sirve como referencia reproducible para comparar arquitecturas de navegación multimodal.
- Integración en simuladores de robótica: el loader por componentes permite cargar selectivamente bloques para experimentar con variantes de la política.
- Prototipado de sistemas de asistencia a la movilidad: combinación de instrucciones verbales e imágenes para generar trayectorias en entornos controlados.
- Evaluación de pipelines de inferencia en NPU: útil para medir latencia y throughput de componentes multimodales en Tensix frente a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 15,0 GB en BF16/FP32, por lo que se requiere al menos esa cantidad de memoria en el acelerador para cargar todos los componentes.
- GPU recomendadas: no especificadas; el destino principal son NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 15 GB podría caber en GPUs con 24 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: PyTorch con safetensors y el loader `load_components.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OmniVLA (original, NHirose) | no disponible | no disponible | MIT + Llama 2 + Apache 2.0 | Hugging Face |
| Esta redistribución (Xylolabs) | no disponible | no disponible | other (omnivla-mit-llama2-apache2) | Hugging Face, componentes de inferencia |
| Alternativas de navegación VLA | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables con especificaciones verificables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo componentes de inferencia de la política de navegación; no es un modelo completo y requiere la arquitectura, tokenizer y procesador de imágenes originales.
- Se han excluido cabezas de lenguaje/visión no utilizadas, bloques finales de visión, la cabeza de distancia y el adaptador LoRA, lo que limita su uso a la tarea de navegación.
- Solo soporta inglés.
- Licencia compuesta (MIT + Llama 2 + Apache 2.0) con obligaciones de atribución; es necesario revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- No hay benchmarks publicados que permitan validar el rendimiento en producción.
- La integración debe preservar la atención bidireccional de prefijo y el recorte de tokens de acción; alterarlos puede degradar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-original-Tensix-Components
- Modelo base: https://huggingface.co/NHirose/omnivla-original
- Proyecto OmniVLA: https://github.com/NHirose/OmniVLA
- Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
- DINOv2: https://huggingface.co/facebook/dinov2-with-registers-large
- SigLIP: https://huggingface.co/timm/vit_so400m_patch14_siglip_224.webli
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Loader de componentes: https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix/blob/main/components-bf16/load_components.py
