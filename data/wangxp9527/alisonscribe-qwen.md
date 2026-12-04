# wangxp9527/alisonscribe-qwen

## Resumen

AlisonScribe Qwen es una redistribucion en formato MLX de los modelos Qwen3.5 de Alibaba, publicada por el usuario wangxp9527 como parte de la aplicacion AlisonScribe. No se trata de un fine-tuning propio, sino de una conversion a 4 bits para Apple Silicon de los checkpoints oficiales Qwen3.5-4B y Qwen3.5-9B, con la torre de vision eliminada para dejar unicamente el modelo de texto. El repositorio empaqueta dos variantes (`v1/4b` de 2,40 GB y `v1/9b` de 5,07 GB) pensadas para ejecutarse en local mediante mlx-swift-lm.

El objetivo es habilitar tareas de resumen, actas de reunion y generacion de capitulos directamente en dispositivos Apple, sin enviar datos a la nube. Al derivar de Qwen3.5, hereda la arquitectura y el entrenamiento del modelo original, pero pierde cualquier capacidad multimodal al haberse eliminado los tensores `vision_tower.*`. La licencia Apache 2.0 se mantiene identica a la de los modelos base.

La relevancia de esta ficha es limitada: el repositorio no aporta mejoras de entrenamiento, benchmarks propios ni documentacion tecnica adicional. Su interes practico reside en ofrecer pesos ya cuantizados y listos para inferencia on-device en macOS, con la garantia de que los tensores de texto se copian byte a byte desde los checkpoints de mlx-community.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5); no se detalla en la model card |
| Parametros totales | 4B (variante `v1/4b`) y 9B (variante `v1/9b`) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una redistribucion, no un entrenamiento nuevo. Los tensores de texto se copian byte a byte desde `mlx-community/Qwen3.5-4B-MLX-4bit` (revision `32f3e8ecf65426fc3306969496342d504bfa13f3`) y `mlx-community/Qwen3.5-9B-MLX-4bit` (revision `938d8919941c6e7efd3c7150eff7fe9d12afa631`), que a su vez derivan de los checkpoints oficiales Qwen3.5. La unica modificacion es la eliminacion de los tensores `vision_tower.*` y de los ficheros `preprocessor_config.json` y `video_preprocessor_config.json`, usados solo para imagen y video.

Segun la model card, el `config.json` permanece inalterado y, con el cargador `MLXLLM` de mlx-swift-lm, la salida es identica a la del checkpoint completo. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que corresponden al modelo base y no se reproducen aqui. Tampoco se describe ninguna innovacion tecnica propia mas alla de la conversion a 4 bits y el recorte multimodal.

## Capacidades

- Generacion de texto en local sobre Apple Silicon mediante mlx-swift-lm.
- Resumen de documentos y transcripciones (caso de uso declarado por la app AlisonScribe).
- Generacion de actas de reunion y capitulos a partir de contenido textual.
- Inferencia completamente offline: no se sube nada a la nube segun la model card.
- Capacidades heredadas del modelo base Qwen3.5 (razonamiento, codigo, matematicas, tool calling) no verificadas en esta redistribucion.
- Sin vision ni audio: la torre de vision fue eliminada explicitamente.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de actas de reunion en local: la variante 4B (2,40 GB) permite procesar transcripciones en un Mac sin conexion, manteniendo los datos dentro del dispositivo.
- Generacion de capitulos para podcasts o videos: la variante 9B (5,07 GB) ofrece mayor capacidad para segmentar y titular contenido largo, ejecutandose via mlx-swift-lm.
- Procesamiento de notas personales en macOS: integracion en aplicaciones nativas Swift que carguen el modelo con `MLXLLM` y generen resumenes bajo demanda.
- Resumen de documentacion tecnica offline: util en entornos con restricciones de privacidad donde no se permite enviar texto a APIs externas.
- Prototipado rapido de asistentes de escritura en Apple Silicon: los pesos ya cuantizados a 4 bits reducen el tiempo de puesta en marcha frente a convertir manualmente el checkpoint oficial.
- Pipeline de resumen por lotes en un Mac Studio: la variante 9B puede procesar colas de documentos de forma desatendida sin coste de API.
- Evaluacion comparativa de Qwen3.5 en hardware Apple: sirve como referencia para medir latencia y calidad del modelo base en formato MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 2,40 GB para la variante 4B y 5,07 GB para la 9B, segun el tamano de los ficheros del repositorio (mas overhead de ejecucion).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-swift-lm.
- Cabe en GPU de consumo Apple con al menos 8 GB de memoria unificada para la variante 4B; se recomienda 16 GB o mas para la 9B.
- No esta pensado para GPU NVIDIA: el formato es MLX, no GGUF ni safetensors estandar de PyTorch.
- Opciones de despliegue: mlx-swift-lm (libreria declarada); otras herramientas como llama.cpp, Ollama, vLLM o TGI no son compatibles directamente con este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlisonScribe Qwen 4B/9B | 4B y 9B | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face (0 descargas) |
| mlx-community/Qwen3.5-4B-MLX-4bit | 4B | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face (origen) |
| mlx-community/Qwen3.5-9B-MLX-4bit | 9B | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face (origen) |
| Qwen/Qwen3.5-4B (oficial) | 4B | No disponible | safetensors | Apache 2.0 | Hugging Face (incluye vision) |

La diferencia principal frente a los checkpoints de mlx-community es la eliminacion de la torre de vision y de los preprocesadores de imagen y video, lo que reduce el tamano y simplifica el despliegue en aplicaciones solo de texto. Frente al modelo oficial Qwen3.5, esta version pierde capacidades multimodales.

## Limitaciones y advertencias

- Es una redistribucion, no un modelo entrenado: no aporta mejoras de calidad sobre Qwen3.5.
- Sin vision ni audio: los tensores de la torre de vision fueron eliminados; no puede procesar imagenes ni video.
- Sin datos de benchmarks ni evaluacion propia: el rendimiento real depende del modelo base y de la cuantizacion a 4 bits, con posible perdida de precision frente a pesos completos.
- Solo compatible con el ecosistema MLX y Apple Silicon; no se puede cargar en vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Idiomas soportados no documentados en esta ficha; se desconoce si se mantiene el multilingue del modelo original.
- Riesgo de alucinacion inherente al modelo base, no evaluado en esta redistribucion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad ni mantenimiento demostrado.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3.5 y citar adecuadamente a Alibaba Cloud.

## Enlaces

- Hugging Face: https://huggingface.co/wangxp9527/alisonscribe-qwen
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Origen MLX 4-bit 4B: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
- Origen MLX 4-bit 9B: https://huggingface.co/mlx-community/Qwen3.5-9B-MLX-4bit
- Libreria de inferencia: https://github.com/ml-explore/mlx-swift-lm
