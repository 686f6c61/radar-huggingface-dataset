# Valen-Team/Valen-Decision-1.5-4B-ONNX

## Resumen

Valen-Decision-1.5-4B-ONNX es la exportación a ONNX Runtime de Valen-Decision-1.5-4B, un modelo de decisión multimodal desarrollado por Valen-Team que parte del modelo base Qwen/Qwen3.5-4B. Su propósito no es la generación libre de texto, sino la extracción de decisiones estructuradas: clasificar mensajes de cliente, comprobar si una imagen cumple unos requisitos, identificar acciones en vídeos y localizar objetos mediante preguntas de tipo bbox, choice, score y predicate.

La relevancia de esta versión concreta es de despliegue: elimina la dependencia de PyTorch y Transformers y permite ejecutar inferencia sobre ONNX Runtime mediante los SDK oficiales de Python y JavaScript, con tres variantes de precisión (fp32, q8-mlp y cuda-fp16) que cubren desde CPU sin GPU hasta aceleración CUDA en NVIDIA.

El repositorio ocupa 48,9 GB e incluye los grafos de backbone, embedding, visión, decisión y grounding, junto con un manifiesto `valen_onnx.json` con los SHA256 de cada fichero. La descarga efectiva depende de la variante seleccionada: entre 9,87 GB (cuda-fp16) y 18,28 GB (fp32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen/Qwen3.5-4B, con grafos ONNX separados de backbone, embedding, visión, decisión y grounding |
| Parametros totales | 4B (según nomenclatura del modelo; desglose exacto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 (18,28 GB), q8-mlp (8-bit weight-only en capas MLP, 11,77 GB), cuda-fp16 (FP16 en backbone y embedding, FP32 en visión y cabezas, 9,87 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos bajo `onnx/`, manifiesto `valen_onnx.json` con SHA256) |

## Arquitectura y entrenamiento

Valen-Decision-1.5-4B se construye sobre Qwen3.5-4B y se especializa en decisiones estructuradas en lugar de generación abierta: las consultas se formulan como preguntas tipadas (predicate, choice, score, bbox) y el modelo devuelve probabilidades, selecciones o coordenadas normalizadas 0–1 junto con una confianza. La exportación ONNX descompone el modelo en grafos independientes (backbone, embedding, visión, decisión y grounding) para permitir ejecución selectiva en CPU o GPU.

El modelo está asociado al paper arXiv:2612.19976 y a etiquetas de "shared-state" y "structured-output". La model card indica que los datos de entrenamiento de Valen-Decision-1.5 no son públicos, por lo que no hay información disponible sobre número de tokens, composición del dataset, ni sobre el uso de RLHF o DPO. El repositorio publica código de entrenamiento en GitHub, lo que permite ajustar el modelo con datos propios.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas predicate y choice con salida de probabilidad.
- Verificación de imágenes frente a requisitos declarados en las instrucciones de la pregunta.
- Identificación de acciones en vídeo a partir de fotogramas.
- Localización de objetos con preguntas bbox: devuelve `bbox` [x1, y1, x2, y2], `point` [x, y] y `confidence`, todo normalizado en 0–1.
- Preguntas de tipo score además de predicate, choice y bbox, resueltas en la misma petición.
- Salida estructurada y tipada (image-text-to-typed-output), pensada para integrarse en pipelines no generativos.
- Inferencia local sin PyTorch ni Transformers, vía ONNX Runtime y los SDK de Python (valen-sdk) y JavaScript (@valen-team/sdk).
- Caché local de las variantes descargadas por el SDK y opciones de uso offline.
- Agentes y tool calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito o thinking mode: no disponible en la información proporcionada.
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Enrutado de tickets de soporte: el modelo evalúa cada mensaje entrante con preguntas predicate ("¿solicita cambio de dirección?") y devuelve probabilidades que alimentan reglas de asignación automática, tal como ilustra el ejemplo de la model card con "change_address".
- Filtrado de imágenes de producto en catálogo: se formula una pregunta con instrucciones sobre los requisitos visuales y el modelo puntúa cada imagen, descartando las que no cumplen; el Cookbook de product-image screening documenta el flujo completo.
- Etiquetado y recuperación de vídeo: se envían fotogramas como entrada y preguntas sobre acciones presentes, lo que permite indexar clips sin un pipeline de visión dedicado.
- Automatización de revisiones visuales: combinando preguntas bbox y score en una sola petición se localiza el objeto (mug azul, por ejemplo) y se puntúa su idoneidad, útil en control de calidad.
- Despliegue en entornos sin GPU: la variante q8-mlp reduce la descarga a 11,77 GB y mantiene una concordancia de decisión del 100 % frente al modelo nativo FP32 en CPU, con un MAE de probabilidad de 0,00054.
- Inferencia en servidor NVIDIA: la variante cuda-fp16 (9,87 GB) se ejecuta con `CUDAExecutionProvider` y mantiene 100 % de concordancia de decisión, MAE 3,8e-05 y error máximo de caja de 0,0002.
- Integración en backend JavaScript o Node.js: el SDK npm permite ejecutar las mismas preguntas tipadas en servicios web sin añadir Python al stack.
- Evaluación sin infraestructura: el modelo se ofrece también mediante API gratuita y Space de playground (tamaños 0,8B, 2B y 4B) para prototipar antes de desplegar localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta una validación de equivalencia entre las variantes ONNX y el modelo nativo en FP32 sobre CPU, extraída de `validation.json`:

| Variante | Dispositivo | Peticiones evaluadas | Resultado |
|---|---|---|---|
| fp32 | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00 %; MAE de probabilidad 1,2e-05, máximo 0,00016 |
| q8-mlp | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00 %; MAE de probabilidad 0,00054, máximo 0,0076 |
| cuda-fp16 | NVIDIA GPU, CUDA | Peticiones de texto, imagen y bbox, 44 números | Concordancia de decisión 100,00 %; MAE de probabilidad 3,8e-05, máximo 0,00023; error máximo de caja 0,0002 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; como referencia de almacenamiento, la variante cuda-fp16 pesa 9,87 GB, q8-mlp 11,77 GB y fp32 18,28 GB, incluyendo el grafo de visión.
- CPU: las variantes fp32 y q8-mlp están pensadas para ejecución en CPU con ONNX Runtime; se recomienda RAM suficiente para cargar entre 11,77 y 18,28 GB de pesos más el estado de ejecución.
- GPU NVIDIA: la variante cuda-fp16 requiere el extra CUDA del SDK en un entorno separado y se ejecuta con `CUDAExecutionProvider` (la model card sugiere `use_tf32: "0"`).
- GPU concretas recomendadas (A100, H100, RTX 4090, etc.): no disponibles en la información proporcionada.
- Despliegue: ONNX Runtime mediante `valen-sdk` (Python) o `@valen-team/sdk` (JavaScript/Node.js); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta la concordancia y el error numérico frente al modelo nativo.
- Requisitos de software citados: `valen-sdk[onnx]==0.5.1`, `valen-sdk[cuda]==0.5.1`, `@valen-team/sdk@0.4.0`, `onnxruntime-node@1.30.0`, `@huggingface/tokenizers@0.2.0`, `@huggingface/jinja@0.5.10`, `@huggingface/transformers@4.3.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-4B-ONNX | 4B | No disponible | Decisiones estructuradas multimodal (texto, imagen, vídeo) en ONNX | Apache-2.0 | Hugging Face, SDK Python/JS, API y Space |
| Valen-Decision-1.5-4B (nativo) | 4B | No disponible | Misma tarea, ejecución con PyTorch/Transformers | Apache-2.0 | Hugging Face |
| Valen-Decision-1.5 (0,8B y 2B) | 0,8B y 2B | No disponible | Misma tarea en tamaños menores | No disponible en la información proporcionada | API gratuita y Space |
| Qwen/Qwen3.5-4B | 4B | No disponible | Modelo base multimodal de propósito general | No disponible en la información proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en salida estructurada y decisiones tipadas; no debe emplearse como generador de texto libre.
- Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, por lo que no es posible auditar la composición del dataset ni los sesgos asociados.
- No se documentan idiomas soportados; no hay garantía de comportamiento fuera del idioma o idiomas de entrenamiento.
- No se indica la longitud de contexto, lo que impide planificar entradas largas con seguridad.
- La concordancia del 100 % con el modelo nativo se ha medido sobre un conjunto reducido (13 recetas del Cookbook, 215 números en CPU; 44 números en GPU), no sobre benchmarks públicos.
- Las variantes q8-mlp y cuda-fp16 introducen error numérico respecto a fp32 (MAE de hasta 0,00054 en q8-mlp), relevante si se usan umbrales de probabilidad muy ajustados.
- El repo completo ocupa 48,9 GB; conviene usar el SDK para descargar solo la variante necesaria y evitar descargas completas.
- La etiqueta `custom-code` y el requisito de cargar grafos ONNX específicos implican que no basta con el pipeline estándar de Transformers.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen/Qwen3.5-4B, cuya licencia no figura en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Paper: https://arxiv.org/abs/2612.19976
- Paper en Hugging Face: https://huggingface.co/papers/2612.19976
- API gratuita y demo web: https://valen-team.github.io/
- Space de playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- SDK Python: https://github.com/valen-team/valen-sdk-python
- SDK JavaScript: https://github.com/valen-team/valen-sdk-js
- Guía ONNX: https://valen-team.github.io/docs/valen/onnx/
- Preguntas bbox: https://valen-team.github.io/docs/valen/onnx/#bbox-questions
- Cookbook: https://valen-team.github.io/cookbook/
- Cookbook, API básica: https://valen-team.github.io/cookbook/api-quickstart/
- Cookbook, inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Cookbook, enrutado de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Cookbook, cribado de imágenes de producto: https://valen-team.github.io/cookbook/product-screening/
