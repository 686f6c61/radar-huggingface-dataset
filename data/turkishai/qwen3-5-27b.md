# turkishai/Qwen3.5-27B

## Resumen

Qwen3.5-27B es un modelo de lenguaje causal multimodal de 27 781 427 952 parámetros (27,8 B) desarrollado por el equipo Qwen (Alibaba) y redistribuido en el repositorio `turkishai/Qwen3.5-27B` como copia con los pesos originales intactos, acompañada de ejemplos y documentación en turco. El modelo acepta texto e imágenes como entrada y genera texto, por lo que su pipeline es `image-text-to-text`. Combina una arquitectura híbrida de Gated Delta Networks (atención lineal) con sparse Mixture-of-Experts y un encoder de visión entrenado con fusión temprana de tokens multimodales.

La relevancia de esta versión radica en que unifica visión y lenguaje en un único modelo fundacional con paridad declarada frente a Qwen3 en razonamiento, código, agentes y comprensión visual, superando según la model card a los Qwen3-VL en esos mismos benchmarks. El repositorio pesa 55,6 GB en safetensors, se distribuye bajo licencia Apache 2.0 y es compatible con Transformers, vLLM, SGLang y KTransformers. La model card declara soporte para 201 idiomas y dialectos, aunque los metadatos del Hub no listan idiomas.

Esta ficha se basa únicamente en la información disponible en el Hub y en la model card; los datos no publicados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con encoder de visión; híbrida Gated DeltaNet + Gated Attention con FFN y sparse Mixture-of-Experts |
| Parametros totales | 27 781 427 952 (27,8 B) según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | 201 idiomas y dialectos según la model card; los metadatos del Hub no los listan |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

Detalles estructurales adicionales declarados en la model card: dimensión oculta 5120, embedding de tokens 248 320 (con padding), 64 capas con layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), 48 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128, 24 cabezas de atención para Q y 4 para KV con dimensión de cabeza 256, RoPE de dimensión 64, FFN con dimensión intermedia 17 408, salida LM de 248 320 (con padding) y MTP entrenado con multi-steps.

## Arquitectura y entrenamiento

El modelo es un transformer causal multimodal con encoder de visión integrado mediante fusión temprana de tokens multimodales. El bloque de lenguaje alterna capas de Gated DeltaNet (atención lineal con estado recurrente, 48 cabezas para V y 16 para QK, dimensión de cabeza 128) con capas de Gated Attention clásica (24 cabezas de query, 4 de key/value, dimensión de cabeza 256, RoPE de 64 dimensiones). El patrón repetido 16 veces es tres bloques Gated DeltaNet → FFN seguidos de un bloque Gated Attention → FFN, lo que da 64 capas en total. El FFN emplea una dimensión intermedia de 17 408 y la model card describe el conjunto como sparse Mixture-of-Experts, aunque no desglosa el número de expertos ni los parámetros activos por token. El modelo incorpora además predicción multi-token (MTP) entrenada con multi-steps.

El entrenamiento cubre pre-entrenamiento y post-entrenamiento. La model card menciona escalado de reinforcement learning sobre entornos con millones de agentes y distribuciones de tareas progresivamente más complejas, así como una infraestructura asíncrona de RL para orquestación de agentes a gran escala. No se especifican el número de tokens de pre-entrenamiento, la composición del dataset, ni si se aplicaron RLHF o DPO de forma explícita, por lo que esos datos quedan como no disponibles. La infraestructura declarada alcanza cerca del 100 % de eficiencia de entrenamiento multimodal respecto al entrenamiento solo de texto.

## Capacidades

- Generación de texto conversacional multi-turno con formato de chat (`conversational`).
- Comprensión de imágenes y documentos: entrada `image-text-to-text`, útil para lectura de recibos, facturas y documentos con distintos diseños.
- Razonamiento, código, matemáticas y agentes, con paridad declarada frente a Qwen3 y mejora frente a Qwen3-VL según la model card.
- Capacidades de agente y razonamiento multi-paso, reforzadas mediante RL escalado en entornos multi-agente.
- Cobertura multilingüe amplia: 201 idiomas y dialectos según la model card.
- Predicción multi-token (MTP) entrenada con multi-steps, orientada a decodificación especulativa y mayor throughput.
- Compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers; el tag `endpoints_compatible` indica compatibilidad con los endpoints gestionados del Hub.
- Modo thinking: no se menciona en la información disponible; si la implementación original expone etiquetas think, no se detalla aquí.

## Casos de uso

- Extracción de campos en documentos: el modelo lee una imagen de recibo o factura y asocia cada importe a su etiqueta (total, efectivo entregado, cambio). La model card incluye un ejemplo con un recibo de 28 TL + 45 TL = 73 TL, pago de 100 TL y cambio de 27 TL, validado contra el dataset `moganai/turkish-synthetic-documents`.
- Automatización de contabilidad y gastos: procesar lotes de imágenes de tickets para poblar un sistema de gestión de gastos, pidiendo al modelo que devuelva importes y partidas en JSON estructurado.
- Atención al cliente multimodal: el usuario adjunta una captura o foto de un problema (producto dañado, error de facturación) y el modelo responde en el idioma del cliente aprovechando los 201 idiomas declarados.
- Generación y revisión de código en pipelines de CI/CD: el modelo puede analizar diagramas o capturas de errores junto con el código y proponer parches, integrándose vía vLLM o SGLang con API compatible con OpenAI.
- Agentes autónomos multi-paso: tareas que combinan lectura de documentos, consulta de herramientas y razonamiento encadenado, aprovechando el entrenamiento con RL en entornos de agentes.
- Accesibilidad y digitalización: convertir imágenes de documentos en texto estructurado para lectores de pantalla o sistemas de archivo, con soporte de distintos diseños de plantilla.
- Análisis de interfaces y QA visual: revisar capturas de aplicaciones para detectar discrepancias de texto o maquetación en pruebas automatizadas.

## Benchmarks y rendimiento

La model card incluye una figura de resultados (`qwen3.5_middle_size_score.png`) pero no publica tablas numéricas en el texto disponible. Por tanto:

No se han publicado resultados de benchmarks numéricos en la información disponible. La única afirmación cualitativa es que Qwen3.5 alcanza paridad con Qwen3 en razonamiento, código, agentes y comprensión visual, y supera a los modelos Qwen3-VL en esos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia de tamaño, el repositorio ocupa 55,6 GB en safetensors, lo que corresponde a pesos de 27,8 B en precisión de 16 bits (aproximadamente 55,6 GB solo de pesos). En FP8 o INT8 el peso rondaría la mitad y en cuantizaciones de 4 bits alrededor de 14-16 GB, pero no se publican cuantizaciones oficiales.
- GPU recomendadas: no disponible. Por volumen de pesos, se requeriría hardware de centro de datos con al menos 80 GB de VRAM para BF16 sin cuantizar; el fabricante no indica modelos concretos.
- Cabe en GPU de consumo: no disponible como dato oficial; con cuantización de 4 bits sería plausible en GPUs de 24 GB, pero no hay cuantizaciones publicadas en este repositorio.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers, según la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La arquitectura híbrida (Gated DeltaNet + sparse MoE + MTP) está orientada a alto throughput y baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B (esta copia) | 27,8 B | no disponible | texto + imagen | Apache 2.0 | Hugging Face (repo `turkishai/Qwen3.5-27B`) |
| Qwen3.5-27B (original) | 27 B | no disponible | texto + imagen | Apache 2.0 | Hugging Face (`Qwen/Qwen3.5-27B`) |
| Qwen3.6-27B | no disponible | no disponible | no disponible | no disponible | referenciado como `new_version` en la model card |
| Qwen3-VL | no disponible | no disponible | texto + imagen | no disponible | familia Qwen3-VL citada en la model card |

La comparativa cuantitativa con Qwen3-VL y Qwen3.6-27B no está disponible en la información proporcionada; la model card solo indica que Qwen3.5 supera a Qwen3-VL en razonamiento, código, agentes y comprensión visual.

## Limitaciones y advertencias

- Esta copia es una redistribución: el autor `turkishai` conserva los pesos de `Qwen/Qwen3.5-27B` pero añade ejemplos y textos en turco. Para citas y trazabilidad debe usarse el repositorio original.
- No se publican datos de benchmarks numéricos ni de evaluación de sesgos; no es posible verificar empíricamente las afirmaciones de rendimiento.
- Riesgo de alucinación: como todo LLM de 27 B, puede inventar importes o campos en tareas de OCR documental; la propia model card propone comprobar manualmente los totales.
- Longitud de contexto no documentada en esta ficha: no se puede planificar el uso en conversaciones o documentos largos sin consultar la configuración original.
- Idiomas: la model card declara 201 idiomas, pero no se detalla la calidad por idioma ni si el turco está específicamente optimizado en esta copia.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar el enlace de licencia original (`Qwen/Qwen3.5-27B/blob/main/LICENSE`).
- El repositorio no incluye cuantizaciones GGUF ni AWQ, lo que limita su despliegue directo en hardware de consumo sin conversión propia.
- La versión `Qwen3.6-27B` se referencia como sucesora en la model card; conviene evaluar si esta versión sigue siendo la recomendada para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/Qwen3.5-27B
- Repositorio original: https://huggingface.co/Qwen/Qwen3.5-27B
- Licencia original: https://huggingface.co/Qwen/Qwen3.5-27B/blob/main/LICENSE
- Árbol de la revisión original citada: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Dataset de documentos sintéticos turcos: https://huggingface.co/datasets/moganai/turkish-synthetic-documents
- Tarjeta de prueba del autor: https://turkishai-blog.static.hf.space/kartlar/qwen3-5-27b.html
- Artículo relacionado sobre OCR de documentos: https://turkishai-blog.static.hf.space/posts/belge-ocr-sablon.html
- Página de modelos del autor: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
