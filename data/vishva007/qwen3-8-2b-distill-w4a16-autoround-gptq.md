# Vishva007/Qwen3.8-2B-Distill-W4A16-AutoRound-GPTQ

## Resumen

Qwen3.8-2B-Distill-W4A16-AutoRound-GPTQ es una versión cuantizada a 4 bits del modelo empero-ai/Qwen3.8-2B-Distill, publicada por el usuario Vishva007 en Hugging Face. Se trata de un modelo derivado de la familia Qwen (tag `qwen3_5` en el repositorio) con 2.213.241.664 parámetros totales y capacidad multimodal, ya que su pipeline declarado es `image-text-to-text`. La cuantización se ha realizado con el algoritmo AutoRound de Intel en esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) y se distribuye en formato GPTQ compatible con motores de inferencia como vLLM.

El interés principal de esta ficha es práctico: reduce los requisitos de memoria de aproximadamente 8-10 GB en BF16 a unos 2,5-3,5 GB, lo que permite ejecutar un modelo de razonamiento y visión en GPUs de consumo de 4-6 GB, portátiles y dispositivos de borde. La model card indica que se preservan tanto los bloques de razonamiento (etiquetas think) como las capacidades multimodales, manteniendo la torre de visión en BF16.

La licencia es Apache 2.0 y el repositorio ocupa 12,5 GB, aunque el conjunto de pesos cuantizados en sí es mucho menor; el tamaño del repo probablemente incluye artefactos adicionales. La información publicada sobre el modelo base es escasa, por lo que varios datos técnicos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen; tag `qwen3_5` |
| Parámetros totales | 2.213.241.664 (2,21 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue con vLLM usa `--max-model-len 8192` |
| Tipos de cuantización | W4A16 (4 bits pesos, 16 bits activaciones), group size 32, simétrica; GPTQ/AutoRound |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ, compatible con compressed-tensors y vLLM) |

## Arquitectura y entrenamiento

El modelo base es empero-ai/Qwen3.8-2B-Distill, una destilación de 2,21 mil millones de parámetros perteneciente a la familia Qwen. Los tags del repositorio indican arquitectura `qwen3_5`, pipeline multimodal `image-text-to-text` y presencia de módulos de predicción multi-token (`mtp`, `mtp.fc`), que la cuantización mantiene en bfloat16 nativo. La model card menciona también una torre de visión (`quant_nontext_module: False`), conservada en BF16 para preservar la precisión en razonamiento visual y OCR. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de este repositorio es la cuantización con Intel AutoRound: calibración con 512 muestras, longitud de secuencia 4096 e 1000 iteraciones de ajuste, con group size 32 y simetría. El objetivo declarado es preservar los trazados de razonamiento (etiquetas think) y las capacidades multimodales tras la compresión. Se ofrecen tres variantes del mismo trabajo: AutoRound, AutoGPTQ y LLM-Compressor/Compressed-Tensors.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento (etiquetas think).
- Procesamiento de imagen y texto (`image-text-to-text`), con torre de visión en BF16 para OCR y razonamiento visual.
- Razonamiento multi-paso orientado a tareas de cadena de pensamiento.
- Predicción multi-token (módulos `mtp`), que puede habilitar decodificación especulativa según el motor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en portátil o mini-PC: con 2,5-3,5 GB de VRAM en W4A16, el modelo puede ejecutarse en GPUs de 4-6 GB y ofrecer respuestas multi-turno con razonamiento visible.
- OCR y extracción de datos de documentos: la torre de visión en BF16 permite transcribir y estructurar texto de imágenes o capturas sin degradar la precisión por la cuantización.
- Razonamiento asistido en entornos con recursos limitados: útil para prototipos de resolución de problemas matemáticos o lógicos donde el coste de un modelo mayor no está justificado.
- Despliegue de alto rendimiento con vLLM: el formato GPTQ y el ejemplo de la model card con `--gpu-memory-utilization 0.90` permiten servir varias instancias en una sola GPU.
- Evaluación de técnicas de cuantización: sirve como caso de estudio de AutoRound con group size 32 frente a otras variantes (AutoGPTQ, LLM-Compressor) publicadas por el mismo autor.
- Aplicaciones de borde y demostraciones educativas: su reducido consumo permite integrarlo en notebooks, Raspberry Pi con acelerador o entornos de laboratorio docente.
- Preprocesado multimodal en pipelines: clasificación y descripción de imágenes antes de pasarlas a un modelo mayor, reduciendo coste de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta estimaciones de memoria: aproximadamente 8-10 GB de VRAM en BF16 frente a 2,5-3,5 GB en W4A16 con group size 32, y una mejora cualitativa de throughput por menor presión de ancho de banda de memoria. No se ofrecen cifras de latencia ni tokens por segundo.

## Requisitos de hardware

- VRAM estimada: 2,5-3,5 GB en W4A16 (según la model card); 8-10 GB en BF16 para contexto completo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para la versión cuantizada; A100/H100 para servir con vLLM a gran escala.
- Cabe en GPU de consumo: sí, según el autor, en tarjetas de 4 GB y 6 GB, portátiles y dispositivos de borde.
- Opciones de despliegue: vLLM (ejemplo oficial con `--dtype bfloat16 --max-model-len 8192`), y por los formatos publicados, AutoGPTQ y LLM-Compressor/Compressed-Tensors. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; solo se afirma una aceleración de la generación de tokens durante cadenas de razonamiento largas por reducción de ancho de banda.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-2B-Distill-W4A16-AutoRound-GPTQ (este) | 2,21 B | no disponible (ejemplo a 8192) | W4A16 GPTQ/AutoRound | Apache 2.0 | Hugging Face, 80 descargas |
| empero-ai/Qwen3.8-2B-Distill (base) | 2,21 B | no disponible | BF16 | no disponible | Hugging Face |
| OpenTensorLab/Qwen3.8-2B-Distill-W4A16-AutoRound | 2,21 B | no disponible | W4A16 AutoRound | no disponible | Hugging Face |
| OpenTensorLab/Qwen3.8-2B-Distill-W4A16-AutoRound-LLM-Compressor | 2,21 B | no disponible | W4A16 Compressed-Tensors | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otros autores de tamaño similar.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar tareas sensibles a la precisión numérica; el autor solo garantiza la preservación de razonamiento y visión mediante calibración, sin benchmarks que lo respalden.
- Riesgo de alucinación inherente a modelos de 2 B de parámetros; no apto para producción crítica sin validación humana.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento adecuado en castellano.
- Tool calling y comportamiento agéntico no documentados.
- El repositorio ocupa 12,5 GB, muy superior al tamaño esperado de los pesos cuantizados; conviene revisar los archivos antes de descargar.
- La model card incluye enlaces de afiliado a RunPod y plantillas de terceros; no forman parte del modelo y deben tratarse con cautela.
- Aunque la licencia es Apache 2.0, el modelo base no documenta su licencia en la información disponible; verificar antes de uso comercial.
- Fecha de creación del repositorio (2026-08-31) y del modelo base no verificables de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/Qwen3.8-2B-Distill-W4A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill
- Variante AutoRound: https://huggingface.co/OpenTensorLab/Qwen3.8-2B-Distill-W4A16-AutoRound
- Variante AutoGPTQ: https://huggingface.co/OpenTensorLab/Qwen3.8-2B-Distill-W4A16-AutoRound-GPTQ
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/Qwen3.8-2B-Distill-W4A16-AutoRound-LLM-Compressor
- Algoritmo Intel AutoRound: https://github.com/intel/auto-round
- RunPod (enlace de afiliado presente en la model card): https://runpod.io?ref=iabrlp7z
