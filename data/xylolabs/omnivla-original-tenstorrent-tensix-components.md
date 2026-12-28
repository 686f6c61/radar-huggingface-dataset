# Xylolabs/omnivla-original-Tenstorrent-Tensix-Components

## Resumen

OmniVLA Original para Tenstorrent Tensix es una redistribución de los pesos de inferencia de la política de navegación robótica OmniVLA, originalmente publicada por NHirose, preparada por Xylolabs para su ejecución en NPUs Tensix de Tenstorrent (Wormhole y Blackhole). El paquete no contiene el modelo completo en un único checkpoint, sino un conjunto de componentes en BF16/FP32 organizados en la carpeta `components-bf16/` que cubren la extracción de características visuales, la proyección multimodal, 32 bloques de prefijo de lenguaje bidireccional y la cabeza de regresión de acciones.

El modelo resuelve el problema de la navegación visual y lingüística en robótica: dado un objetivo expresado en lenguaje natural y observaciones visuales, produce comandos de acción para un robot móvil. La relevancia de esta release es la portabilidad a hardware de Tenstorrent, una alternativa a GPU que está ganando tracción en despliegues de robótica en el borde. El repositorio ocupa 15,0 GB y está etiquetado como `robotics` en el pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: extractor visual DINOv2/SigLIP + 32 bloques transformer con atención bidireccional de prefijo + cabeza de regresión de acciones (backbone heredado de Llama 2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (carpeta `components-bf16/`); el modelo base tiene relación `quantized` respecto a NHirose/omnivla-original |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `omnivla-mit-llama2-apache2` (MIT de OmniVLA + Llama 2 Community License + Apache 2.0 del backbone) |
| Formato de pesos | Safetensors en BF16/FP32, con loader `load_components.py` (Apache 2.0) |

## Arquitectura y entrenamiento

La arquitectura es una política de navegación visual-lenguaje que combina extractores de características visuales DINOv2 y SigLIP (extracción de características de la penúltima capa), proyecciones multimodales y de pose, un embedding, 32 bloques de lenguaje con atención bidireccional de prefijo, una normalización final y una cabeza de regresión de acciones. El backbone de lenguaje deriva de Llama 2, aunque la release no documenta el número exacto de parámetros ni la longitud de contexto nativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La model card advierte de que la integración requiere preservar la atención bidireccional de prefijo y el recorte original de tokens de acción, lo que indica que estos dos elementos son críticos para reproducir el comportamiento de la política. El paquete está orientado a inferencia en Tenstorrent Tensix mediante `tenstorrent/tt-metal`.

## Capacidades

- Navegación robótica guiada por lenguaje natural: genera comandos de acción a partir de observaciones visuales y un objetivo textual.
- Extracción de características visuales con DINOv2 y SigLIP en la penúltima capa.
- Procesamiento multimodal con proyección de pose y entrada de parches visuales.
- Política de acciones con cabeza de regresión específica para robótica.
- Atención bidireccional de prefijo en 32 bloques de lenguaje.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante `tt-metal`.
- Carga por streaming de componentes individuales en PyTorch con safetensors.
- Soporte de tool calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponibles como capacidades documentadas; el modelo está especializado en navegación.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Navegación autónoma en interiores: el modelo recibe una instrucción en inglés y observaciones de cámara y genera comandos de acción para desplazar el robot hasta el objetivo; es adecuado porque está entrenado específicamente como política de navegación visual-lenguaje.
- Robots de reparto en almacén: integrado en un bucle de control que consulta la cámara y la instrucción de destino, el modelo produce la acción por paso; la ejecución en Tensix permite despliegue en el borde sin GPU NVIDIA.
- Investigación en navegación con lenguaje natural: sirve como referencia reproducible para comparar políticas VLA (vision-language-action) en plataformas Tenstorrent.
- Evaluación de portabilidad de modelos VLA a NPUs: el paquete permite medir el coste de ejecutar una política multimodal en Wormhole o Blackhole frente a GPU.
- Prototipado de asistentes robóticos con instrucciones verbales traducidas al inglés: el modelo toma el objetivo textual y la escena visual para planificar movimientos.
- Benchmark de integración con `tt-metal`: útil para equipos que desarrollan kernels para Tensix y necesitan una carga multimodal realista de 15 GB en BF16/FP32.
- Validación de pipelines de componentes: el loader `load_components.py` permite iterar componente a componente (`llm_00`, etc.) para depurar la integración sin cargar todo el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 15,0 GB en BF16/FP32 entre todos los componentes.
- GPU recomendadas: no disponibles en la información proporcionada; el destino principal son NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `tenstorrent/tt-metal` para NPUs Tensix; carga en PyTorch con safetensors mediante `load_components.py`; el modelo zoo de Xylolabs documenta el run guide.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-original-Tenstorrent-Tensix | no disponible | no disponible | Navegación robótica VLA | omnivla-mit-llama2-apache2 | Hugging Face, 15,0 GB |
| NHirose/omnivla-original | no disponible | no disponible | Navegación robótica VLA | MIT (con términos Llama 2/Apache 2.0 heredados) | Hugging Face |
| Llama 2 7B (backbone heredado) | 7B | no disponible | Lenguaje general | Llama 2 Community License | Hugging Face |
| DINOv2 with registers large | no disponible | no disponible | Visión | Apache 2.0 | Hugging Face |
| SigLIP SO400M | no disponible | no disponible | Visión-lenguaje | Apache 2.0 | Hugging Face |

La comparativa directa con otras políticas VLA (por ejemplo, RT-2 o OpenVLA) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; las instrucciones en otros idiomas no están cubiertas.
- La licencia es compuesta (`omnivla-mit-llama2-apache2`): incluye la Llama 2 Community License y su política de uso aceptable, con la atribución obligatoria de Llama 2 en `NOTICE`. El uso comercial debe revisarse contra esos términos.
- El paquete no es un checkpoint autocontenido: requiere la arquitectura original, el tokenizer, el procesador de imágenes y el mapeo de nombres de componentes de NHirose/omnivla-original.
- Es obligatorio preservar la atención bidireccional de prefijo y el recorte de tokens de acción originales; alterarlos degrada la política.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al tratarse de una política de acciones, los errores se manifiestan como comandos de navegación incorrectos.
- No se han publicado benchmarks ni métricas de latencia, lo que dificulta la evaluación previa al despliegue.
- El repositorio tiene 41 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NHirose/omnivla-original
- Proyecto OmniVLA: https://github.com/NHirose/OmniVLA
- Tenstorrent tt-metal: https://github.com/tenstorrent/tt-metal
- Run guide en Model Zoo: https://modelzoo.xylolabs.com/m/omnivla-original-tenstorrent-tensix/
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Llama 2 7B: https://huggingface.co/meta-llama/Llama-2-7b-hf
- DINOv2 with registers large: https://huggingface.co/facebook/dinov2-with-registers-large
- SigLIP SO400M: https://huggingface.co/timm/vit_so400m_patch14_siglip_224.webli
