# Valen-Team/Valen-Decision-1.5-4B-ONNX

## Resumen

Valen-Decision-1.5-4B-ONNX es la exportación a formato ONNX Runtime del modelo Valen-Decision-1.5-4B, desarrollado por Valen-Team. Se trata de un modelo especializado en toma de decisiones estructuradas: clasifica mensajes de clientes, verifica si imágenes cumplen requisitos y localiza objetos o acciones en vídeo, devolviendo salidas tipadas (predicados booleanos con probabilidad, elecciones múltiples, puntuaciones y cajas delimitadoras) en lugar de texto libre. Está construido sobre el modelo base Qwen/Qwen3.5-4B.

La relevancia de esta ficha concreta reside en su empaquetado ONNX: permite ejecutar inferencia sin PyTorch ni Transformers, únicamente con ONNX Runtime, lo que facilita el despliegue en entornos de producción ligeros, CPU o GPU NVIDIA mediante el proveedor CUDA. El repositorio ocupa 48,9 GB e incluye grafos separados para backbone, embedding, visión, decisión y grounding.

El modelo incorpora innovaciones arquitectónicas respecto al transformer estándar, como atención bidireccional por bloques y una cabeza de grounding para cajas delimitadoras, que permiten resolver preguntas de predicado, elección, puntuación y bbox en un único forward pass. La licencia es Apache 2.0 y el modelo base es Qwen3.5-4B, con aproximadamente 4 mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B con atención bidireccional por bloques, cabeza de decisión y cabeza de grounding bbox; exportado a grafos ONNX Runtime |
| Parametros totales | Aproximadamente 4B (modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, q8-mlp (MLP con pesos de 8 bits, resto FP32), cuda-fp16 (backbone y embedding en FP16, visión y cabezas en FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos backbone, embedding, vision, decision y grounding bajo `onnx/`, con SHA256 en `valen_onnx.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y añade dos modificaciones principales: atención bidireccional por bloques y una cabeza de grounding para cajas delimitadoras. La atención bidireccional por bloques permite que las representaciones de decisión integren información en ambas direcciones dentro de bloques, algo relevante para tareas de clasificación y verificación donde el contexto completo importa. La cabeza de grounding produce coordenadas `[x1, y1, x2, y2]`, un punto `[x, y]` y una confianza normalizada entre 0 y 1 para preguntas de tipo bbox.

El modelo se distribuye como exportación ONNX con cinco grafos (backbone, embedding, vision, decision y grounding) y tres variantes de precisión: `fp32` (18,28 GB), `q8-mlp` (11,77 GB) y `cuda-fp16` (9,87 GB). La inferencia se ejecuta sobre ONNX Runtime sin necesidad de PyTorch ni Transformers, a través de los SDK de Python y JavaScript de Valen. Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, y no se especifica en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El código de entrenamiento sí está publicado en el repositorio de GitHub de Valen-Team.

## Capacidades

- Clasificación de mensajes de clientes mediante preguntas de tipo predicado, que devuelven una probabilidad booleana.
- Verificación de imágenes contra requisitos definidos por el usuario, con salidas estructuradas.
- Identificación de acciones en vídeo a partir de fotogramas.
- Preguntas de elección múltiple (choice) y de puntuación (score) resueltas en el mismo forward pass que las de predicado y bbox.
- Localización de objetos en imágenes mediante preguntas bbox, con caja delimitadora, punto y confianza normalizados.
- Salida tipada y estructurada (image-text-to-typed-output), no texto libre.
- Soporte de estado compartido (shared-state) entre preguntas de una misma petición.
- Capacidades multimodales de imagen y texto; el pipeline declarado es image-text-to-text.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del mensaje y responde a predicados como "¿solicita cambio de dirección?" con una probabilidad, permitiendo dirigir el ticket al equipo adecuado; el Cookbook oficial incluye un tutorial específico de ticket routing.
- Verificación de imágenes de producto: se comprueba si una imagen cumple requisitos (fondo, presencia de elementos, encuadre) mediante preguntas de predicado y bbox, integrándose en pipelines de moderación de catálogo.
- Etiquetado de vídeo: se analizan fotogramas para identificar acciones y localizar objetos, con un tutorial de video tagging en el Cookbook.
- Detección de intención en atención al cliente: preguntas de elección y puntuación permiten clasificar la intención y medir su confianza en una sola pasada.
- Grounding visual para automatización documental: localizar campos o elementos concretos en imágenes escaneadas mediante preguntas bbox con coordenadas normalizadas.
- Despliegue en CPU sin GPU: la variante `q8-mlp` (11,77 GB) permite ejecutar el modelo en servidores sin GPU usando ONNX Runtime, útil para entornos con restricciones de hardware.
- Servicio de inferencia en GPU NVIDIA: la variante `cuda-fp16` (9,87 GB) se ejecuta mediante `CUDAExecutionProvider`, adecuada para servicios de clasificación multimodal de baja latencia.

## Benchmarks y rendimiento

Los datos disponibles comparan cada variante ONNX con el modelo nativo Valen-Decision-1.5-4B ejecutado en FP32 sobre CPU, según `validation.json`:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| `fp32` | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00%; MAE de probabilidad 1,2e-05, máximo 0,00016 |
| `q8-mlp` | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00%; MAE de probabilidad 0,00054, máximo 0,0076 |
| `cuda-fp16` | NVIDIA H200, CUDA | Peticiones de texto, imagen y bbox, 44 números | Concordancia de decisión 100,00%; MAE de probabilidad 3,8e-05, máximo 0,00023; caja máximo 0,0002 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante `cuda-fp16` requiere aproximadamente 9,87 GB de descarga y se ejecuta en GPU NVIDIA; `fp32` (18,28 GB) y `q8-mlp` (11,77 GB) están pensadas para CPU.
- GPU recomendadas: NVIDIA H200 validada en la comparativa; cualquier GPU NVIDIA compatible con `CUDAExecutionProvider` de ONNX Runtime debería poder ejecutar la variante `cuda-fp16` si dispone de memoria suficiente.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo en la información disponible; por tamaño de la variante `cuda-fp16` (9,87 GB) cabría en GPUs con al menos 12 GB de VRAM, pero no se documenta explícitamente.
- Opciones de despliegue: ONNX Runtime mediante el SDK de Python (`valen-sdk[onnx]` o `valen-sdk[cuda]`, versión 0.5.1) o el SDK de JavaScript (`@valen-team/sdk` 0.4.0 con `onnxruntime-node` 1.30.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Valen-Decision-1.5-4B-ONNX | ~4B | No disponible | ONNX | Apache 2.0 | Decisión estructurada multimodal con grounding bbox |
| Valen-Decision-1.5-4B (nativo) | ~4B | No disponible | PyTorch/Transformers | Apache 2.0 | Misma funcionalidad, referencia de validación |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Safetensors/Transformers | No disponible en esta ficha | Modelo generativo generalista del que deriva |

No se dispone de datos de benchmarks comparativos con otras alternativas de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que dificulta evaluar sesgos y cobertura.
- No se documentan los idiomas soportados; el uso multilingüe no está garantizado.
- La longitud de contexto no está especificada, lo que limita la planificación de cargas con entradas largas.
- Riesgo de alucinación inherente a los modelos derivados de LLM, aunque la salida estructurada (probabilidades y cajas) reduce el texto libre.
- Las validaciones publicadas se basan en un conjunto reducido (13 recetas, 215 números en CPU; 44 números en GPU), por lo que la robustez en producción no está exhaustivamente demostrada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-4B, no detallada en esta información.
- El repositorio ocupa 48,9 GB; el SDK descarga solo la variante seleccionada y reutiliza caché, pero el almacenamiento inicial debe planificarse.
- No se documenta soporte de tool calling ni de agentes multi-paso; el modelo está orientado a decisión estructurada, no a generación abierta.
- La compatibilidad con GPU de consumo no está confirmada oficialmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- API gratuita y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- SDK Python: https://github.com/valen-team/valen-sdk-python
- SDK JavaScript: https://github.com/valen-team/valen-sdk-js
- Guía ONNX: https://valen-team.github.io/docs/valen/onnx/
- Cookbook: https://valen-team.github.io/cookbook/
- Tutorial de enrutamiento de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Tutorial de verificación de imágenes de producto: https://valen-team.github.io/cookbook/product-screening/
- Tutorial de etiquetado de vídeo: https://valen-team.github.io/cookbook/video-tagging/
