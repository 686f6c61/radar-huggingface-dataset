# Valen-Team/Valen-0.8B-ONNX

## Resumen

Valen-0.8B-ONNX es la variante en formato ONNX de Valen-0.8B, un modelo multimodal (texto, imagen y vídeo) de 0,8 mil millones de parámetros desarrollado por Valen-Team. Su propósito no es la generación libre de texto, sino la toma de decisiones estructurada: devuelve categorías, probabilidades sí/no y puntuaciones para tareas como enrutado de tickets, cribado de imágenes o etiquetado de vídeo. Esta orientación a la salida estructurada lo diferencia de los modelos conversacionales de propósito general.

La versión ONNX está pensada para desplegarse en CPU mediante ONNX Runtime (sin PyTorch ni Transformers) o para incrustarse en aplicaciones Node.js, con procesamiento local y funcionamiento offline una vez descargados los pesos. El repositorio ocupa 10,4 GB e incluye los componentes de visión; el peso FP32 completo declarado es de 3,505 GB y el pico de RSS en CPU para texto se mide en 2,76 GiB, excluyendo visión.

Es relevante ahora porque cubre un nicho poco atendido: modelos pequeños, multimodales y con salida determinista para automatización de flujos, ejecutables sin GPU. La model card indica además que existe una versión más reciente, Valen-Decision-1.5-0.8B-ONNX, lo que conviene tener en cuenta antes de adoptarlo en un proyecto nuevo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal texto-imagen-vídeo; familia valen_qwen) |
| Parámetros totales | 0,8B (aproximadamente 800 millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX q8-mlp (variante cuantizada); F32; los pesos nativos admiten F32 y Q8_0 cualificados; Q4/Q5 de GGUF no superaron los controles de calidad |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con variante WebGPU para navegador); la familia también ofrece GGUF y pesos nativos |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas de la familia `valen_qwen` y del pipeline `image-text-to-text`, que confirma entrada multimodal de imagen y texto con salida de texto. El modelo se presenta como multimodal con soporte de vídeo, aunque la model card advierte que los GGUF precompilados 0.1.0 no compilan soporte directo de vídeo y que las pruebas históricas de vídeo con compilación desde fuente no cualifican el paquete precompilado. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación destacable no está en la arquitectura sino en el formato de interacción: el modelo admite dos formatos de petición, Decisions y SystemOne, orientados a producir salidas estructuradas (categorías, probabilidades y puntuaciones) en lugar de texto libre. La distribución ONNX permite ejecución en CPU con ONNX Runtime sin dependencia de PyTorch o Transformers, y existe una variante WebGPU para aplicaciones de navegador. La model card menciona además controles de calidad por variante de precisión, con solo F32 y Q8_0 recomendados.

## Capacidades

- Toma de decisiones multimodal sobre texto, imagen y vídeo, con salida de categorías, probabilidades sí/no y puntuaciones.
- Salida estructurada mediante los formatos de petición Decisions y SystemOne.
- Procesamiento de imagen para cribado y clasificación.
- Etiquetado y clasificación de vídeo (con las salvedades de la model card sobre el paquete GGUF precompilado).
- Ejecución local offline una vez descargados los pesos, con procesamiento local de las entradas.
- Despliegue en CPU mediante ONNX Runtime y en Node.js mediante el SDK de JavaScript.
- Variante WebGPU para ejecución en navegador (solo 0.8B).
- Soporte de inglés y chino.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket y devuelve la categoría y una puntuación de confianza, lo que permite asignarlo automáticamente a un equipo. La model card incluye un tutorial específico de ticket routing en su Cookbook.
- Cribado de imágenes de producto: se envían imágenes a la API local y el modelo devuelve decisiones de aceptación o rechazo con probabilidad, útil en pipelines de moderación o control de calidad de catálogo.
- Etiquetado de vídeo: clasificación de clips con categorías predefinidas para indexación de archivos o generación de metadatos, siempre que se use una variante con soporte de vídeo cualificado.
- Servicio Python en CPU sin GPU: despliegue de una API interna con ONNX Runtime en hardware convencional, con un pico de RSS de texto de 2,76 GiB para el modelo 0.8B.
- Inferencia incrustada en aplicaciones Node.js: uso del SDK de JavaScript para clasificar entradas dentro de una aplicación web o servicio backend sin infraestructura adicional.
- Aplicaciones de navegador con WebGPU: la variante 0.8B permite ejecutar el modelo en el cliente, procesando las entradas localmente sin enviarlas a un servidor.
- Prototipado rápido sin descarga de pesos: la API HTTP gratuita y la demo web permiten evaluar el comportamiento del modelo antes de comprometerse con el despliegue local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las evaluaciones del modelo nativo Valen-4B para comparar resultados entre tamaños, pero no incluye cifras en esta ficha. Sí se aportan métricas de memoria medidas: pico de RSS en CPU para texto de 2,76 GiB (0.8B), 5,98 GiB (2B) y 14,74 GiB (4B), excluyendo visión.

## Requisitos de hardware

- VRAM: no se especifica requisito de VRAM; el modelo está diseñado para ejecución en CPU sin GPU.
- Memoria RAM: pico de RSS en CPU para texto de 2,76 GiB en el 0.8B; imágenes, vídeo y entradas más largas requieren más memoria.
- GPU recomendadas: no disponibles; la model card menciona despliegue en GPU mediante plugins nativos o Python ONNX CUDA, sin listar modelos concretos.
- GPU de consumo: no se documenta compatibilidad específica con RTX 4090 u otras tarjetas de consumo.
- Despliegue: SDK de Python (`valen-sdk[onnx]` 0.2.0) con ONNX Runtime, SDK de JavaScript para Node.js, variante WebGPU para navegador; para servicios C++ en Linux se ofrece GGUF con el runtime propio de Valen; para GPU, pesos nativos con plugins o SGLang/vLLM según la guía de versiones.
- Latencia y throughput: no se publican cifras medidas; la model card indica explícitamente que no se promete rendimiento no medido.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. La comparación más directa posible es dentro de la propia familia Valen:

| Modelo | Parámetros | Descarga FP32 | Pico RSS CPU (texto) | Licencia |
|---|---|---|---|---|
| Valen-0.8B-ONNX | 0,8B | 3,505 GB | 2,76 GiB | Apache 2.0 |
| Valen-2B-ONNX | 2B | 8,948 GB | 5,98 GiB | Apache 2.0 |
| Valen-4B-ONNX | 4B | 18,253 GB | 14,74 GiB | Apache 2.0 |

Para alternativas de otros desarrolladores con la misma tarea (clasificación multimodal con salida estructurada): no disponible.

## Limitaciones y advertencias

- El modelo está orientado a decisiones estructuradas, no a generación libre de texto conversacional; usarlo como chatbot general no es su propósito declarado.
- Solo soporta inglés y chino; no se documenta soporte de castellano.
- No se especifica la longitud de contexto, lo que dificulta planificar entradas largas.
- Los GGUF Q4 y Q5 no superaron los controles de calidad; solo se recomiendan F32 y Q8_0 en las variantes cualificadas.
- El paquete GGUF precompilado 0.1.0 no compila soporte directo de vídeo; las pruebas de vídeo históricas con compilación desde fuente no cualifican el binario precompilado.
- No se declara soporte en llama.cpp u Ollama oficiales sin modificaciones.
- Existe una versión más reciente (Valen-Decision-1.5-0.8B-ONNX) recomendada por el propio autor, por lo que esta versión puede quedar desactualizada.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al tratarse de un modelo de clasificación, los errores se manifestarán como categorías o probabilidades incorrectas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las notas de licencia de los componentes de visión y de los medios de ejemplo citadas en el Cookbook.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-0.8B-ONNX
- Modelo base: https://huggingface.co/Valen-Team/Valen-0.8B
- Versión más reciente: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B-ONNX
- Variante 2B: https://huggingface.co/Valen-Team/Valen-2B-ONNX
- Variante 4B: https://huggingface.co/Valen-Team/Valen-4B-ONNX
- Evaluaciones del modelo nativo: https://huggingface.co/Valen-Team/Valen-4B#evaluation
- SDK de Python: https://github.com/valen-team/valen-sdk-python
- SDK de JavaScript: https://github.com/valen-team/valen-sdk-js
- Repositorio del proyecto: https://github.com/Valen-Team/Valen
- Demo web y API gratuita: https://valen-team.github.io/
- Cookbook: https://valen-team.github.io/cookbook/
- Guía de selección de versión: https://valen-team.github.io/docs/valen/choosing/
- Validación y rendimiento: https://valen-team.github.io/cookbook/validation/
