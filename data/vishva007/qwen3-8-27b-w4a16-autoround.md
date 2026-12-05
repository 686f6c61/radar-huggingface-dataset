# Vishva007/Qwen3.8-27B-W4A16-AutoRound

## Resumen

Qwen3.8-27B-W4A16-AutoRound es una versión cuantizada del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario Vishva007. Se trata de una cuantización de solo pesos (W4A16: pesos en enteros de 4 bits, activaciones en 16 bits) generada con el algoritmo AutoRound de Intel, que aplica búsqueda de escala y redondeo por capas para minimizar la degradación de precisión respecto al modelo original en BF16.

El objetivo de esta ficha es reducir los requisitos de memoria del modelo base: según la model card, el modelo original en BF16 necesita unos 54 GB de VRAM, mientras que esta versión cuantizada se mueve en el rango de 16 a 18 GB, lo que permite ejecutarlo en una única GPU de consumo como una RTX 3090, RTX 4090 o A5000 de 24 GB. Es relevante para quienes quieren desplegar un VLM de gran tamaño en hardware asequible sin renunciar por completo a la precisión del modelo original.

La model card declara la familia `qwen3_5` y el pipeline `image-text-to-text`, lo que sitúa al modelo base como un transformer multimodal con torre de visión. No obstante, la información disponible sobre el modelo base es muy limitada: no se detallan la longitud de contexto, los idiomas soportados ni los datos de entrenamiento. El dato de parámetros totales en safetensors (3.029.765.360) es notablemente inferior a los 27B que sugiere el nombre, lo que apunta a una discrepancia entre el etiquetado del repositorio y el contenido real de los pesos que conviene verificar antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia `qwen3_5`), con torre de visión y capas de Multi-Token Prediction (MTP) |
| Parámetros totales | 3.029.765.360 según safetensors (el nombre del repo indica 27B; discrepancia no aclarada) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `--max-model-len 4096`) |
| Tipos de cuantización | W4A16 (pesos INT4, activaciones BF16), grupo 64, simétrico; torre de visión y capas MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con AutoRound y GPTQ) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia `qwen3_5`, con una torre de visión separada y capas de Multi-Token Prediction (MTP). La cuantización se ha aplicado exclusivamente a los módulos de texto: la torre de visión se ha mantenido en BF16 (`quant_nontext_module: False`) para preservar la precisión en razonamiento visual y OCR, y las capas `mtp` y `mtp.fc` también se conservan en `bfloat16` nativo.

El proceso de cuantización emplea AutoRound de Intel con ajuste por capas: 512 muestras de calibración, 600 iteraciones de tuning, grupo de 64 (más fino que el estándar de 128, lo que mejora la fidelidad de reconstrucción) y cuantización simétrica. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`).
- Razonamiento visual y OCR, reforzados por mantener la torre de visión en BF16.
- Multi-Token Prediction (MTP) para decodificación más rápida, con las capas correspondientes preservadas en BF16.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un VLM en una sola GPU de consumo: con 16-18 GB de VRAM estimados, el modelo cabe en una RTX 3090, RTX 4090 o A5000 de 24 GB, lo que permite montar un asistente multimodal local sin infraestructura de centro de datos.
- Procesamiento de documentos con OCR: la torre de visión en BF16 conserva la precisión de reconocimiento de texto en imágenes, útil para digitalizar facturas, formularios o capturas de pantalla.
- Atención al cliente multimodal: permite gestionar conversaciones multi-turno en las que el usuario adjunta imágenes (capturas de error, fotos de producto) y el modelo responde en texto.
- Servicio de inferencia de alto rendimiento con vLLM: el comando de la model card (`vllm serve ... --quantization auto-round --dtype bfloat16 --gpu-memory-utilization 0.90`) está pensado para servir varias peticiones concurrentes en producción.
- Prototipado e investigación en entornos con presupuesto limitado: al reducir el requisito de VRAM de ~54 GB a ~16-18 GB, permite experimentar con un VLM grande en una estación de trabajo con una sola GPU.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia para medir la pérdida de precisión de AutoRound W4A16 grupo 64 frente al modelo base en BF16, especialmente en tareas de visión.
- Fine-tuning ligero o adaptación posterior: al estar en formato safetensors compatible con AutoRound y GPTQ, puede cargarse en frameworks que soporten cuantización de 4 bits para tareas de ajuste con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente aporta estimaciones de memoria y una afirmación cualitativa sobre la velocidad: reducción del cuello de botella de ancho de banda de memoria, lo que se traduce en mayor velocidad de decodificación por token. No se incluyen cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16-18 GB con W4A16 grupo 64 (frente a ~54 GB del modelo base en BF16, según la model card).
- GPU recomendadas: RTX 3090, RTX 4090 o A5000 de 24 GB para una sola tarjeta; A100 o A6000 de 80 GB si se quiere margen para contextos largos o mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB. No se garantiza en tarjetas de 16 GB o menos.
- Opciones de despliegue: vLLM con `--quantization auto-round` (o `--quantization gptq` si el backend lo requiere), con `--dtype bfloat16` y `--gpu-memory-utilization 0.90`. El repositorio también incluye plantillas de despliegue en RunPod con imágenes Docker para CUDA 12.6, 13.0, 13.2 y 13.4 sobre PyTorch 2.12 a 2.15.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-W4A16-AutoRound (este) | 3.029.765.360 según safetensors (nombre indica 27B) | no disponible | W4A16, grupo 64, AutoRound | Apache 2.0 | Hugging Face, 341 descargas |
| Qwen/Qwen3.8-27B (base) | 27B (según nombre) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (VLM cuantizados de tamaño similar) en la documentación proporcionada, por lo que no es posible establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- Discrepancia de parámetros: el campo de safetensors indica 3.029.765.360 parámetros, muy lejos de los 27B del nombre del repositorio. Es imprescindible verificar el contenido real de los pesos antes de asumir capacidades o requisitos de memoria.
- La model card está incompleta (corta el texto en "Base arc"), por lo que falta información sobre el modelo base, el proceso de calibración y posibles limitaciones conocidas.
- Al ser una cuantización de 4 bits, existe una pérdida de precisión respecto al modelo en BF16, especialmente en tareas sensibles a valores extremos; no se han publicado métricas que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos generativos, sin datos específicos sobre su magnitud en esta versión.
- Idiomas soportados y comportamiento multilingüe no documentados; no se recomienda asumir buen rendimiento en castellano sin evaluarlo.
- Longitud de contexto no documentada; el ejemplo de vLLM limita a 4096 tokens, lo que sugiere que el despliegue por defecto no explota ventanas largas.
- El repositorio incluye enlaces de afiliado a RunPod y plantillas de terceros; conviene tratarlos como contenido promocional y no como parte de la documentación técnica del modelo.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base cuyas condiciones no se detallan en la información disponible, se recomienda revisar la licencia del modelo original antes de desplegarlo en producción.
- Solo 341 descargas y 3 likes: el modelo tiene muy poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Vishva007/Qwen3.8-27B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Algoritmo AutoRound (Intel): https://github.com/intel/auto-round
- RunPod (enlace de afiliado incluido en la model card): https://runpod.io?ref=iabrlp7z
