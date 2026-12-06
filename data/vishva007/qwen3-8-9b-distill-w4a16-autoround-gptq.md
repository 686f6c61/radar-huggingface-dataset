# Vishva007/Qwen3.8-9B-Distill-W4A16-AutoRound-GPTQ

## Resumen

Qwen3.8-9B-Distill-W4A16-AutoRound-GPTQ es una versión cuantizada a 4 bits del modelo empero-ai/Qwen3.8-9B-Distill, publicada por el usuario Vishva007. Se trata de un artefacto de compresión, no de un modelo entrenado desde cero: aplica el algoritmo AutoRound de Intel sobre los pesos del modelo base para reducir el espacio en memoria y el ancho de banda necesario durante la inferencia, manteniendo las activaciones en 16 bits (esquema W4A16).

El modelo base es un destilado de la familia Qwen3.8 con capacidades multimodales (pipeline image-text-to-text) y trazas de razonamiento, según los tags y la model card. La relevancia de esta ficha está en la cuantización: el autor declara que el modelo cuantizado ocupa aproximadamente 2,5-3,5 GB de VRAM frente a los 8-10 GB del original en BF16, lo que lo sitúa al alcance de GPUs de consumo de 4-6 GB.

Conviene señalar una discrepancia importante entre el nombre comercial ("9B") y el recuento real de parámetros del repositorio (2.491.309.296, es decir, unos 2,5 mil millones). El tamaño del repo es de 10 GB, coherente con pesos de 4 bits más la torre de visión en BF16 y los módulos especiales sin cuantizar. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con soporte de razonamiento y predicción multi-token (MTP); familia qwen3_5 según tags |
| Parametros totales | 2.491.309.296 (dato real de safetensors); el nombre del modelo indica "9B", discrepancia no aclarada por el autor |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de despliegue usa --max-model-len 8192 |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), grupo 32, simétrico, AutoRound; torre de visión y módulos MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors / GPTQ (AutoGPTQ); existen variantes AutoRound y LLM-Compressor |

## Arquitectura y entrenamiento

Este repositorio no contiene entrenamiento propio: es una cuantización post-entrenamiento del modelo empero-ai/Qwen3.8-9B-Distill. El proceso emplea Intel AutoRound, que ajusta los pesos redondeados mediante optimización de reconstrucción por capas. Los hiperparámetros declarados son: 512 muestras de calibración, longitud de secuencia 4096, 1000 iteraciones de ajuste, grupo de 32 y cuantización simétrica. La torre de visión se mantiene en BF16 (quant_nontext_module desactivado) para preservar OCR y razonamiento visual, y los módulos de predicción multi-token (mtp, mtp.fc) también quedan en bfloat16 nativo.

La arquitectura subyacente es un transformer multimodal con capacidad de razonamiento (bloques de etiquetas think) y predicción multi-token, según los tags y la model card. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no se detallan aquí.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso mediante trazas de razonamiento (etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión conservada en BF16 para tareas de OCR y comprensión visual.
- Destilación orientada a preservar trazas de razonamiento, según la model card.
- Predicción multi-token (MTP), con módulos específicos mantenidos en BF16.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: sí, según la referencia a bloques de razonamiento en la model card.

## Casos de uso

- Despliegue en GPUs de consumo: con 2,5-3,5 GB de VRAM estimados, el modelo puede ejecutarse en tarjetas de 4-6 GB, lo que permite prototipar asistentes multimodales en portátiles y equipos de gama media.
- Razonamiento con cadena de pensamiento en entornos con memoria limitada: la cuantización reduce la presión sobre el ancho de banda de memoria, lo que acelera la generación en razonamientos largos (etiquetas think) según el autor.
- OCR y extracción de información de documentos: la torre de visión en BF16 conserva precisión visual, adecuada para digitalizar facturas, formularios o capturas.
- Asistente conversacional multimodal local: atención al cliente o asistencia interna con entrada de imagen y texto, desplegado mediante vLLM con max-model-len 8192.
- Servicio de alto rendimiento con vLLM: el formato GPTQ/compressed-tensors permite servir el modelo con dtype bfloat16 y uso de GPU del 90 %, orientado a cargas concurrentes moderadas.
- Investigación en cuantización: sirve como caso de estudio para comparar AutoRound frente a otras técnicas (GPTQ estándar, AWQ) sobre un modelo destilado con razonamiento y visión.
- Evaluación de destilados: útil para medir cuánto del rendimiento del modelo base se conserva tras cuantizar a 4 bits, especialmente en tareas de razonamiento y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo aporta estimaciones de VRAM (8-10 GB en BF16 frente a 2,5-3,5 GB en W4A16) y una afirmación cualitativa de mejora de throughput por menor presión de ancho de banda, sin cifras de tokens por segundo ni puntuaciones en MMLU, HumanEval, GSM8K u otras.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,5-3,5 GB según el autor para W4A16 con grupo 32; el modelo original en BF16 requiere 8-10 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo cuantizado; para servicio con vLLM se recomienda una GPU de datacenter (A100, H100, L40S) por el uso de memoria y concurrencia.
- GPU de consumo: cabe en tarjetas de 4-6 GB según el autor; también en portátiles y dispositivos edge.
- Opciones de despliegue: vLLM (ejemplo oficial con --dtype bfloat16, --max-model-len 8192, --gpu-memory-utilization 0.90); formatos AutoGPTQ y compressed-tensors/LLM-Compressor. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se aportan cifras concretas; solo se indica que la cuantización reduce la presión de ancho de banda y acelera la generación en cadenas de razonamiento largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vishva007/Qwen3.8-9B-Distill-W4A16-AutoRound-GPTQ | 2,49 B (real) | no disponible (ejemplo a 8192) | W4A16 AutoRound/GPTQ | Apache 2.0 | Hugging Face, 101 descargas |
| empero-ai/Qwen3.8-9B-Distill (base) | no disponible | no disponible | BF16 | no disponible | Hugging Face |
| OpenTensorLab/Qwen3.8-9B-Distill-W4A16-AutoRound | no disponible | no disponible | W4A16 AutoRound | no disponible | Hugging Face |
| OpenTensorLab/Qwen3.8-9B-Distill-W4A16-AutoRound-LLM-Compressor | no disponible | no disponible | W4A16 compressed-tensors | no disponible | Hugging Face |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría; la comparación se limita a formato y disponibilidad.

## Limitaciones y advertencias

- Discrepancia de tamaño: el nombre indica "9B" pero el recuento real de safetensors es de 2,49 mil millones de parámetros; conviene verificar antes de planificar recursos.
- Repositorio de terceros: el autor (Vishva007) no es el desarrollador del modelo base; la model card incluye enlaces de afiliado a RunPod, lo que reduce la neutralidad de la documentación.
- Sin benchmarks: no hay evidencia publicada de la degradación de calidad tras la cuantización, ni en razonamiento ni en visión.
- Idiomas no declarados: no se puede garantizar un comportamiento multilingüe correcto.
- Contexto no especificado: el único dato es el ejemplo de despliegue a 8192 tokens; no se confirma la ventana máxima real.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado en esta ficha; la cuantización a 4 bits puede aumentar la degradación en tareas de razonamiento largo.
- Licencia Apache 2.0 declarada, pero la del modelo base (empero-ai/Qwen3.8-9B-Distill) no se detalla en la información disponible; conviene verificarla antes de uso comercial.
- La torre de visión y los módulos MTP en BF16 elevan el consumo de memoria por encima de lo que sugeriría un modelo de 2,5 B puramente textual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/Qwen3.8-9B-Distill-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Variante AutoRound: https://huggingface.co/OpenTensorLab/Qwen3.8-9B-Distill-W4A16-AutoRound
- Variante AutoGPTQ: https://huggingface.co/OpenTensorLab/Qwen3.8-9B-Distill-W4A16-AutoRound-GPTQ
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/Qwen3.8-9B-Distill-W4A16-AutoRound-LLM-Compressor
- Algoritmo AutoRound (Intel): https://github.com/intel/auto-round
