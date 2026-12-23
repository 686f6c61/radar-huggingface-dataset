# Valen-Team/Valen-Decision-1.5-9B-ONNX

## Resumen
Valen-Decision-1.5-9B-ONNX es la exportación a ONNX Runtime del modelo Valen-Decision-1.5-9B, desarrollado por Valen-Team. Se trata de un modelo derivado de Qwen/Qwen3.5-9B especializado en toma de decisiones estructurada: clasificación de mensajes de cliente, verificación de requisitos en imágenes e identificación de acciones en vídeo, devolviendo salidas tipadas (predicados, elecciones, puntuaciones y cajas delimitadoras) en lugar de texto libre.

El repositorio contiene únicamente los grafos ONNX (backbone, embedding, visión, decisión y grounding) con sus hashes SHA256, y se ejecuta mediante los SDK oficiales de Python y JavaScript sobre ONNX Runtime, sin necesidad de PyTorch ni Transformers. Está pensado para despliegue en producción con requisitos de reproducibilidad y control de precisión.

Con 9B parámetros, licencia Apache 2.0 y variantes fp32, q8-mlp y cuda-fp16, es relevante ahora porque ofrece una alternativa determinista y verificable (100 % de acuerdo de decisión frente al modelo nativo en la validación publicada) para pipelines de decisión multimodal, con soporte de preguntas tipo predicate, choice, score y bbox.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen/Qwen3.5-9B (transformer multimodal texto-imagen), exportada a grafos ONNX (backbone, embedding, vision, decision, grounding) |
| Parametros totales | 9B (según nombre del modelo y base Qwen3.5-9B); desglose exacto no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (variant fp32), 8-bit weight-only en capas MLP (variant q8-mlp), FP16 en backbone y embedding (variant cuda-fp16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos separados en `onnx/`, con SHA256 en `valen_onnx.json`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B y se especializa en toma de decisiones estructurada mediante preguntas tipadas: predicate (sí/no con probabilidad), choice (selección entre opciones), score (puntuación) y bbox (localización de objetos en imagen con caja, punto y confianza normalizados 0-1). La exportación ONNX separa el grafo en backbone, embedding, visión, decisión y grounding, lo que permite ejecutar cada componente con ONNX Runtime y seleccionar el proveedor de ejecución (CPU o CUDAExecutionProvider).

No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica que los datos de entrenamiento de Valen-Decision-1.5 no son públicos, aunque sí libera el código de entrenamiento en GitHub para fine-tuning sobre datos propios. La innovación destacable es la salida tipada y el grounding integrado (bbox) en la misma petición que las preguntas de decisión.

## Capacidades
- Clasificación de mensajes de cliente mediante preguntas predicate con probabilidad asociada.
- Verificación de requisitos en imágenes (por ejemplo, cribado de imágenes de producto).
- Identificación de acciones en vídeo a partir de fotogramas.
- Preguntas de tipo choice y score, además de predicate.
- Localización en imagen (bbox) con caja, punto y confianza normalizados 0-1.
- Salida estructurada y tipada en lugar de texto libre.
- Soporte multimodal texto-imagen (pipeline image-text-to-text).
- Ejecución local vía SDK de Python o JavaScript sobre ONNX Runtime, sin PyTorch ni Transformers.
- API gratuita y demo web para los tamaños 0.8B, 2B y 4B (no para el 9B en la información disponible).

## Casos de uso
- Enrutado de tickets de soporte: el modelo responde preguntas predicate como "¿el cliente solicita cambio de dirección?" con una probabilidad, lo que permite clasificar y enrutar tickets de forma automática y auditable.
- Cribado de imágenes de producto: mediante preguntas predicate y bbox se comprueba si una imagen cumple los requisitos (fondo, objeto, encuadre) y se localiza el elemento relevante.
- Etiquetado de vídeo: a partir de fotogramas se identifican acciones concretas, útil para indexación y moderación de contenido.
- Extracción de intención en conversaciones: las preguntas choice y score permiten asignar categorías y puntuaciones de forma estructurada para alimentar sistemas downstream.
- Grounding visual en aplicaciones de inspección: las preguntas bbox devuelven caja y punto normalizados, adecuadas para pipelines de visión que necesitan localizar objetos descritos en lenguaje natural.
- Despliegue en entornos sin PyTorch: la exportación ONNX con variantes q8-mlp y cuda-fp16 facilita la integración en servicios CPU o GPU con ONNX Runtime y cacheo de variantes por el SDK.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una validación de equivalencia entre las variantes ONNX y el modelo nativo en FP32 sobre CPU:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| fp32 | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Acuerdo de decisión 100,00 %; MAE de probabilidad 1,1e-06, máx. 1,9e-05 |
| q8-mlp | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Acuerdo de decisión 100,00 %; MAE de probabilidad 0,00054, máx. 0,013 |
| cuda-fp16 | NVIDIA H200, CUDA | Peticiones de texto, imagen y bbox, 44 números | Acuerdo de decisión 100,00 %; MAE de probabilidad 0,00023, máx. 0,00098; caja máx. 0,0002 |

## Requisitos de hardware
- Tamaño del repositorio: 91,2 GB en total; cada variante descarga solo sus ficheros.
- Variante fp32: 33,71 GB de descarga, pensada para CPU por defecto.
- Variante q8-mlp: 19,81 GB de descarga, para CPU con menor huella (MLP en 8 bits, atención, embedding, visión y cabezas en FP32).
- Variante cuda-fp16: 17,83 GB de descarga, para GPU NVIDIA mediante CUDAExecutionProvider (backbone y embedding en FP16; visión y cabezas en FP32).
- GPU recomendadas: la validación se realizó en NVIDIA H200; no se especifican otras GPU recomendadas.
- No se indica que quepa en GPU de consumo; los tamaños de descarga (17,8-33,7 GB) sugieren que no es apto para GPU de consumo con VRAM limitada.
- Opciones de despliegue: ONNX Runtime a través de los SDK oficiales de Python (`valen-sdk[onnx]` o `valen-sdk[cuda]`) y JavaScript/Node.js (`@valen-team/sdk` con `onnxruntime-node`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de modelos comparables directos en la información proporcionada. Como referencia estructural, el modelo se basa en Qwen/Qwen3.5-9B (9B parámetros, licencia no indicada en la información disponible) y comparte familia con las variantes Valen-Decision-1.5 de 0.8B, 2B y 4B, disponibles en la API y demo web. La comparación cuantitativa con alternativas de la misma categoría (modelos de decisión multimodal) no está disponible.

## Limitaciones y advertencias
- Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, lo que dificulta evaluar sesgos y cobertura.
- No se especifican los idiomas soportados; no hay garantía de rendimiento multilingüe.
- La longitud de contexto no está documentada.
- Riesgo de alucinación en las salidas estructuradas no cuantificado en la información disponible.
- La validación publicada se limita a 13 recetas del Cookbook (215 números) y 44 números en GPU; es una muestra reducida.
- El repositorio es grande (91,2 GB); el despliegue requiere gestionar la descarga y el cacheo de variantes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene condiciones propias que deben verificarse.
- El modelo está especializado en decisión estructurada; no está pensado como modelo generativo de texto libre.

## Enlaces
- Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Paper: https://arxiv.org/abs/2612.19976
- HF Daily Paper: https://huggingface.co/papers/2612.19976
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- SDK Python: https://github.com/valen-team/valen-sdk-python
- SDK JavaScript: https://github.com/valen-team/valen-sdk-js
- Guía ONNX: https://valen-team.github.io/docs/valen/onnx/
- Cookbook: https://valen-team.github.io/cookbook/
- Receta de enrutado de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Receta de cribado de producto: https://valen-team.github.io/cookbook/product-screening/
