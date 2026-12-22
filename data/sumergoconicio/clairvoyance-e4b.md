# sumergoconicio/Clairvoyance-e4b

## Resumen

Clairvoyance-e4b es un modelo multimodal (texto, visión y audio) publicado por el usuario sumergoconicio (Naveen Srivatsav, Glyphs & Graphs) y construido como un fork literal de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, a su vez derivado de google/gemma-4-E4B-it. El modelo mantiene congelados y sin modificar los pesos del modelo base y añade adaptadores LoRA desmontables de "drift cero" que permiten activar capacidades específicas (decisiones multimodales calibradas, OCR con bounding boxes) sobre un único checkpoint compartido.

La propuesta técnica es relevante porque combina una arquitectura omnimodal de tamaño contenido (etiquetada como E4B, orientada a edge) con un ecosistema de artefactos de despliegue muy completo: safetensors BF16, GGUF (F16, Q8_0, UD-Q4_K_XL), ONNX Runtime, MLX para Apple Silicon y adaptadores PEFT/GGUF/ONNX/MLX. Además incluye un drafter de decodificación especulativa DFlash de 360M parámetros para acelerar la inferencia. El repositorio ocupa 100 GB y declara 3.237 descargas.

El modelo está orientado a asistentes conversacionales, uso de herramientas, OCR, grounding y decisiones multimodales calibradas desde un único modelo base, con la garantía de recuperar el comportamiento exacto del modelo original al desactivar los adaptadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, visión, audio) basada en Gemma 4 E4B / NVIDIA Nemotron-3.5-Bolt; etiquetada como E4B (edge) |
| Parametros totales | No disponible con verificación; el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors), F16, Q8_0, UD-Q4_K_XL (GGUF); fp16 y q8 (ONNX); f16 y 8bit/8.98 bpw (MLX) |
| Idiomas soportados | 34 idiomas: en, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | OpenMDW 1.1 (pesos base y drafter); adaptadores LoRA propios bajo CC-BY-4.0 |
| Formato de pesos | Safetensors (BF16), GGUF, ONNX, MLX, adaptadores PEFT |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E4B, con capacidad de entrada omnimodal nativa: texto, visión y audio. Los pesos base son un fork literal de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (commit 45cdd367), que a su vez fue post-entrenado sobre google/gemma-4-E4B-it. Los datasets declarados para el entrenamiento del modelo base son nvidia/nemotron-pre-training-datasets y nvidia/nemotron-post-training-v3; no se detallan el número de tokens ni la composición exacta del dataset en la información disponible.

La innovación principal del proyecto Clairvoyance es el uso de adaptadores LoRA desmontables con "drift cero": los pesos base permanecen 100% congelados y bit-idénticos al upstream, y los LoRA se pueden activar o desactivar para restaurar el comportamiento original bit a bit (drift 0.0 con hooks LoRA de rango 0 nativos). Los adaptadores se distribuyen en cuatro formatos (PEFT, GGUF, ONNX Runtime y MLX). Se incluye además un drafter de decodificación especulativa DFlash de 360M parámetros (gguf/dflash-Clairvoyance-e4b-Q8_0.gguf, 381 MB), basado en DFlash: Block Diffusion for Flash Speculative Decoding (arXiv:2602.06036) y derivado de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash.

## Capacidades

- Generación de texto conversacional y razonamiento multimodal (texto, imagen y audio).
- Comprensión de imágenes: OCR con layout y bounding boxes normalizados 0..1000, tablas, HTML y modos de texto plano (LoRA ocr-bbox; requiere 1120 tokens de visión dinámicos/máximos).
- Decisiones multimodales calibradas mediante LoRA typed-decisions: elección (choice), "noul", puntuación (score), triaje de mensajes y estimación de dificultad/confianza.
- Soporte de tool calling y function calling (mencionado como caso de uso del proyecto Clairvoyance).
- Capacidad de agentes y razonamiento multi-paso (mencionado entre los casos de uso).
- Capacidades multilingües en 34 idiomas.
- Decodificación especulativa mediante drafter DFlash de 360M parámetros.
- Capacidades de grounding (mencionado explícitamente en la descripción del proyecto).
- Restauración bit-exacta del comportamiento original al desactivar los adaptadores LoRA.

## Casos de uso

- Asistente conversacional multimodal: un único checkpoint atiende conversaciones de texto, imagen y audio, con contexto multi-turno (la longitud exacta de contexto no está disponible en la información).
- OCR estructurado en producción: el LoRA ocr-bbox convierte documentos e imágenes en Markdown con bounding boxes normalizados, tablas y HTML, útil para pipelines de extracción documental.
- Triaje y clasificación de mensajes: el LoRA typed-decisions permite clasificar mensajes y estimar dificultad o confianza de forma calibrada, adecuado para enrutamiento en sistemas de atención al cliente.
- Agentes con uso de herramientas: el soporte de tool calling y razonamiento multi-paso permite integrar el modelo en flujos de automatización con llamadas a funciones.
- Despliegue en edge y Apple Silicon: las variantes GGUF (UD-Q4_K_XL de 4,8 GB), ONNX y MLX (8bit de 8,4 GB) permiten ejecutar el modelo en hardware con recursos limitados, incluidos equipos con GPU Metal.
- Aceleración de inferencia con decodificación especulativa: el drafter DFlash de 360M parámetros complementa el modelo para reducir latencia en cargas de generación.
- Evaluación de decisiones multimodales calibradas: el LoRA typed-decisions ofrece puntuaciones (score) y estimación de confianza útiles para sistemas que necesitan decidir cuándo escalar a un humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí reporta métricas de paridad numérica entre formatos: similitud coseno de 0.9991 a 0.99997 en el vocabulario completo (262.144 tokens) de las variantes ONNX frente a PyTorch BF16, drift 0.0 con LoRA desactivado, y coincidencia de logits de opción entre MLX f16 y 8bit con LoRA v3 dentro de 0.18.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaños de artefacto publicados): BF16 safetensors 16,0 GB; GGUF F16 15,0 GB; GGUF Q8_0 7,5 GB; GGUF UD-Q4_K_XL 4,8 GB; MLX f16 15,0 GB; MLX 8bit 8,4 GB (8,98 bpw).
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Las variantes cuantizadas (Q8_0, UD-Q4_K_XL, MLX 8bit) están pensadas para hardware con menos memoria, incluidas GPUs de consumo y Apple Silicon.
- Cabe en GPU de consumo: sí, en las variantes cuantizadas (UD-Q4_K_XL de 4,8 GB y MLX 8bit de 8,4 GB); la variante BF16 (16 GB) requiere más memoria.
- Opciones de despliegue: llama.cpp / alpaca.cpp (GGUF con proyectores multimodales y decodificación especulativa DFlash), ONNX Runtime, MLX en Apple Silicon, y PyTorch con transformers y PEFT.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clairvoyance-e4b | No disponible (E4B, sin verificar) | No disponible | OpenMDW 1.1 (base) + CC-BY-4.0 (LoRA) | Hugging Face, múltiples formatos |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | No disponible | No disponible | OpenMDW 1.1 | Hugging Face |
| google/gemma-4-E4B-it | No disponible (E4B) | No disponible | Apache-2.0 | Hugging Face |

Clairvoyance-e4b se diferencia de su base NVIDIA por añadir adaptadores LoRA desmontables y artefactos de despliegue adicionales (ONNX, MLX, drafter DFlash), manteniendo los pesos idénticos al upstream.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo a partir del tamaño de los pesos ni de la etiqueta E4B.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.
- La longitud de contexto no está documentada en la información disponible.
- El OCR con ocr-bbox requiere usar 1120 tokens de visión dinámicos/máximos; no hacerlo puede degradar el resultado.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero son riesgos propios de modelos generativos multimodales.
- Restricciones de licencia: los pesos base y el drafter están bajo OpenMDW 1.1, que debe revisarse para uso comercial; los LoRA propios están bajo CC-BY-4.0 y exigen atribución (retener NOTICE y avisos de NVIDIA y Google Gemma).
- Los adaptadores LoRA son específicos de tarea; su activación incorrecta o su combinación no documentada puede alterar el comportamiento esperado.
- El proyecto declara 0 likes y 3.237 descargas; es un proyecto reciente (creado en diciembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumergoconicio/Clairvoyance-e4b
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Modelo Gemma 4 E4B: https://huggingface.co/google/gemma-4-E4B-it
- Drafter DFlash NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB-DFlash
- GGUF de Unsloth: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Paper DFlash: https://huggingface.co/papers/2602.06036
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Web del autor: https://glyphsandgraphs.com/works
