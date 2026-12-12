# Younicorn/nsfw-classifier-ONNX

## Resumen

`Younicorn/nsfw-classifier-ONNX` es una redistribución en formato ONNX del clasificador de contenido NSFW publicado originalmente por `onnx-community`. No se trata de un modelo generativo, sino de un clasificador de imágenes basado en arquitectura ViT (Vision Transformer) cuyo propósito es etiquetar imágenes como seguras o no aptas para todo público. El repositorio empaqueta varias precisiones del mismo grafo en una única ubicación, con pesos externos adyacentes en formato `.onnx_data`.

La relevancia de esta ficha es acotada: el autor de la redistribución no aporta información adicional sobre el modelo base, ni sobre el dataset de entrenamiento, ni sobre el proceso de conversión. La model card se limita a describir las precisiones disponibles y a remitir a la licencia del modelo original. Para cualquier evaluación en producción es imprescindible consultar la ficha del modelo base, ya que este repositorio es un espejo de artefactos.

El tamaño total del repositorio es de aproximadamente 0,4 GB, y las precisiones publicadas van desde 87 MB (`q8`) hasta 172 MB (`fp16`). El modelo no soporta generación de texto ni tiene ventana de contexto en el sentido habitual: es un clasificador de una sola pasada sobre imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), según los tags del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q8 (int8 dinámico), q8f16 (pesos 8 bits, cómputo fp16) |
| Idiomas soportados | no disponible (tarea de visión, sin componente textual) |
| Licencia | `other`, con nombre `base-model-licence` y enlace a la licencia del modelo base |
| Formato de pesos | ONNX (`onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible identifica el modelo como un ViT según los tags del repositorio, pero no detalla el número de capas, dimensión oculta, número de cabezas ni resolución de entrada. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO; estos datos corresponden al modelo base `onnx-community/nsfw-classifier-ONNX` y no se reproducen en esta ficha.

La innovación técnica de este repositorio no está en la arquitectura, sino en el empaquetado multi-precisión: se publican cuatro variantes del mismo grafo, cada una dirigida a un backend distinto (GPU/WebGPU para `fp16`, NPU para `int16`, CPU para `q8`, GPU/wasm para `q8f16`). Según la model card, las variantes que perdían calidad fueron eliminadas y no se listan, y los grafos float32 de referencia no se publican.

## Capacidades

- Clasificación binaria o multiclase de imágenes en categorías de contenido NSFW (la model card cita la métrica "moderation nsfw-coco: right %").
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js y WebGPU.
- Despliegue en CPU, GPU y NPU según la precisión elegida.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de visión generativa; la visión se limita a la clasificación.

## Casos de uso

- Moderación de contenido en plataformas de imágenes: el clasificador se integra como paso previo a la publicación para filtrar contenido NSFW, con la variante `q8` ejecutándose en CPU a bajo coste.
- Moderación en el navegador: la variante `q8f16` está pensada para wasm y WebGPU, lo que permite filtrar imágenes en el cliente sin enviarlas al servidor.
- Filtrado previo en pipelines de curación de datasets: se puede aplicar sobre corpus de imágenes para descartar muestras no aptas antes del entrenamiento de otros modelos.
- Moderación en dispositivos con NPU: la variante `int16` (A16W8) está dirigida a aceleradores de inferencia en hardware de borde.
- Servicio de moderación de alto rendimiento en GPU: la variante `fp16` alcanza 148,0 items/s en una RTX 4070 Ti según la model card, adecuada para colas de moderación con volumen alto.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX estándar, se cargan directamente desde ONNX Runtime en entornos sin Python.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad y rendimiento medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones exclusivas de CPU. La métrica de calidad es el porcentaje de acierto en el dataset `nsfw-coco` (mayor es mejor).

| Precision | Tamano | Backend | Calidad (nsfw-coco, right %) | Velocidad (items/s) | VRAM |
|---|---|---|---|---|---|
| fp16 | 172 MB | GPU, WebGPU | 72,50 % | 148,0 | 649 MB |
| int16 | 89 MB | NPU | 72,67 % | no medida | no medida |
| q8 | 87 MB | CPU | 73,50 % | no medida | no medida |
| q8f16 | 92 MB | GPU, wasm | 72,50 % | 141,6 | 539 MB |

No se han publicado resultados de benchmarks comparativos con otros clasificadores NSFW en la información disponible.

## Requisitos de hardware

- VRAM estimada: 649 MB para `fp16` y 539 MB para `q8f16`, según mediciones en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte CUDA para `fp16` y `q8f16`; la model card cita una RTX 4070 Ti como banco de pruebas. `int16` requiere NPU.
- Cabe en GPU de consumo: sí, con menos de 1 GB de VRAM en las variantes medidas.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y wasm; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput: 148,0 items/s para `fp16` y 141,6 items/s para `q8f16` en RTX 4070 Ti. No hay cifras de latencia ni de throughput para `q8` e `int16`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otros clasificadores NSFW, y no se han encontrado datos de benchmarks cruzados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/nsfw-classifier-ONNX | no disponible | no aplica | 72,50–73,50 % en nsfw-coco | other (base-model-licence) | ONNX multi-precisión |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos del clasificador; al tratarse de un modelo de moderación, es esperable que herede los sesgos del dataset de entrenamiento del modelo base, que no se detalla.
- Riesgo de falsos positivos y falsos negativos: el acierto medido en `nsfw-coco` está entre el 72,50 % y el 73,50 %, lo que implica una tasa de error de aproximadamente el 26–27 % en ese dataset.
- La licencia es `other` con nombre `base-model-licence` y remite a la licencia del modelo base; no se especifican aquí las restricciones para uso comercial, por lo que deben consultarse en el repositorio original.
- No hay información sobre idiomas porque la tarea es de visión; no aplica el soporte multilingüe.
- El autor de la redistribución no documenta el proceso de conversión ni garantiza la equivalencia con el modelo base más allá de las métricas de fidelidad citadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-12), lo que indica que no ha sido validado por la comunidad.
- El modelo está marcado como `not-for-all-audiences`, lo que puede limitar su visibilidad y uso en determinados entornos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/nsfw-classifier-ONNX
- Modelo base: https://huggingface.co/onnx-community/nsfw-classifier-ONNX
- Licencia del modelo base: https://huggingface.co/onnx-community/nsfw-classifier-ONNX
