# nuvalab/FastH3-Inference-and-ComfyUI

## Resumen

NuvaLab × FastH3 es un repositorio de inferencia optimizada y nodos de ComfyUI para los modelos de generación de vídeo abiertos MiniMax H3 y FastH3, desarrollado por NuvaLab (equipo con ingenieros procedentes de Meta/Facebook AI Infra, OpenAI, Cursor, ByteDance y Anyscale). No es un modelo de pesos nuevo, sino un paquete de infraestructura que ofrece inferencia acelerada entre 5 y 10 veces sobre la familia MiniMax H3 / FastH3, junto con nodos V3 personalizados para ComfyUI, una API REST y un servidor MCP para agentes.

El repositorio actúa como punto de entrada para ejecutar modelos de vídeo de precisión completa (BF16) sin degradación de calidad, ya sea en local mediante ComfyUI o en remoto a través de la plataforma alojada de NuvaLab, que declara más de 15.000 GPUs equivalentes a RTX 5090 programables. Los checkpoints oficiales se descargan desde los repositorios upstream de FastVideo y MiniMax, manteniendo los recuentos de descargas y checksums canónicos.

Es relevante ahora porque la generación de vídeo abierta con audio sincronizado (T2V, I2V, Ref2V) exige infraestructura de inferencia costosa, y este paquete reduce la barrera de acceso tanto para usuarios de ComfyUI sin GPU local como para desarrolladores que integran agentes mediante MCP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generación de vídeo MiniMax H3; detalles internos no especificados) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16, INT8 ConvRot, NVFP4 QAD, FP8 (según checkpoint upstream) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoints upstream en repositorios FastVideo/MiniMax) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo MiniMax H3 ni de las variantes FastH3. Lo que sí se detalla es la variante Trim, que emplea un modelo podado a 42 bloques y 8 pasos de inferencia, disponible en cuantizaciones NVFP4, FP8, INT8 y BF16. Las variantes Omni añaden audio sincronizado y soporte Ref2VA (referencia a vídeo y audio), mientras que FastH3 V2 ofrece 8 pasos en BF16 e INT8 ConvRot para ComfyUI.

No se especifican datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación técnica destacable del repositorio es la optimización de inferencia co-desarrollada por NuvaLab, que promete aceleraciones de 5 a 10 veces manteniendo precisión completa BF16, junto con nodos asíncronos de ComfyUI que incluyen almacenamiento BYOK sin fugas y protección de facturación con cancelación al interrumpir.

## Capacidades

- Generación de vídeo texto a vídeo (T2V), imagen a vídeo (I2V) y referencia a vídeo (Ref2V).
- Generación de audio nativo sincronizado con el vídeo en las variantes Omni.
- Referencia multimodal dinámica mediante sockets en los nodos de ComfyUI.
- Nodos asíncronos `MiniMax H3 Video (Nuva)` y `MiniMax H3 Turbo Video (Nuva)`.
- Ejecución remota sin GPU local a través de la plataforma NuvaLab.
- API REST para integración programática (modalidad en tiempo real y batch).
- Servidor MCP y plugins para agentes e IDE (Claude, ChatGPT, Codex, Cursor, OpenClaw).
- Inferencia acelerada 5–10× sobre la familia H3.

## Casos de uso

- Generación de vídeo publicitario sin hardware local: un equipo de marketing instala `comfyui-nuva` y lanza T2V o I2V desde ComfyUI sin GPU propia, delegando el cómputo en la API alojada de NuvaLab.
- Vídeo con audio sincronizado para redes sociales: la variante Omni (FastH3-Omni-Comfy) genera audio y vídeo sincronizados en BF16 o INT8, adecuada para piezas cortas de contenido.
- Integración en pipelines de agentes: mediante el servidor MCP y los plugins de Nuva-Lab/nuva-plugins, un agente puede solicitar generación de vídeo como herramienta desde Claude, Cursor o Codex.
- Procesamiento por lotes a escala: la API batch con un 50 % de descuento permite renderizar grandes volúmenes de clips de forma asíncrona con protección de facturación.
- Prototipado rápido en ComfyUI: los nodos V3 con cancelación al interrumpir permiten iterar sobre prompts y referencias sin incurrir en costes por trabajos abortados.
- Despliegue en Blackwell o Ada/Hopper: los checkpoints NVFP4 QAD (RTX 50-series / PRO 6000) y FP8 (Ada/Hopper) permiten ejecución local en hardware de gama alta con precisión reducida controlada.
- Evaluación de modelos abiertos de vídeo: los checkpoints Trim de 42 bloques y 8 pasos ofrecen una variante ligera para comparativas de calidad frente a BF16 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento declarado es la aceleración de inferencia de 5–10× sobre MiniMax H3 / FastH3, sin cifras absolutas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del checkpoint y la cuantización; BF16 completo requiere más memoria que INT8, FP8 o NVFP4).
- GPU recomendadas: RTX 50-series / PRO 6000 para NVFP4 QAD; Ada / Hopper para FP8; RTX 5090 como referencia de la flota alojada de NuvaLab.
- Cabe en GPU de consumo: sí, en RTX 50-series con NVFP4 QAD; el resto de combinaciones no está confirmado.
- Opciones de despliegue: ComfyUI (nodos V3 `comfyui-nuva`), API REST de NuvaLab, servidor MCP para agentes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; solo la aceleración relativa de 5–10×.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NuvaLab × FastH3 (este repo) | Infraestructura de inferencia + nodos ComfyUI | no disponible | no disponible | MIT | Hugging Face + API alojada |
| MiniMax-H3 (base) | Modelo fundacional de vídeo | no disponible | no disponible | no disponible | Hugging Face (MiniMaxAI) |
| FastH3 V2 / Omni / Trim | Checkpoints optimizados de vídeo | no disponible | no disponible | no disponible | Hugging Face (FastVideo) |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Este repositorio no contiene pesos de modelo, sino infraestructura de inferencia y nodos; los pesos deben descargarse de los repositorios upstream de FastVideo y MiniMax.
- No se especifican sesgos conocidos ni riesgos de alucinación del modelo subyacente.
- No se detallan limitaciones de idioma ni de longitud de contexto.
- La licencia MIT aplica a este repositorio; las licencias de los checkpoints upstream (MiniMax-H3, FastH3) no se indican y deben verificarse antes de uso comercial.
- El uso de la API alojada implica costes (con descuentos del 30 % en tiempo real y 50 % en batch) y dependencia de un proveedor externo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto reciente sin validación comunitaria todavía.
- No hay benchmarks publicados que respalden las afirmaciones de aceleración 5–10× ni de calidad "lossless".

## Enlaces

- Hugging Face: https://huggingface.co/nuvalab/FastH3-Inference-and-ComfyUI
- Plataforma y claves API: https://platform.nuvalab.ai/dashboard/keys
- Web de NuvaLab: https://nuvalab.ai
- Nodos ComfyUI: https://github.com/Nuva-Lab/ComfyUI-Nuva
- Plugins MCP para agentes: https://github.com/Nuva-Lab/nuva-plugins
- Pirate Face: https://pirateface.co/nuvalab
- Checkpoint FastH3 V2 ComfyUI: https://huggingface.co/FastVideo/FastVideo-FastH3-Comfy
- Checkpoint FastH3 Omni ComfyUI: https://huggingface.co/FastVideo/FastH3-Omni-Comfy
- Checkpoint FastH3 Trim ComfyUI: https://huggingface.co/FastVideo/FastVideo-FastH3-Trim-Comfy
- Checkpoint FastH3 Omni NVFP4 QAD: https://huggingface.co/FastVideo/FastH3-Omni-NVFP4-QAD-Comfy
- Checkpoint FastH3 Omni FP8: https://huggingface.co/FastVideo/FastH3-Omni-FP8-Comfy
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
