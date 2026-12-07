# Vishva007/Qwen3.8-9B-Distill-W4A16-AutoRound

## Resumen

Qwen3.8-9B-Distill-W4A16-AutoRound es una versión cuantizada del modelo empero-ai/Qwen3.8-9B-Distill, publicada por el usuario Vishva007. Se trata de una destilación de la familia Qwen3.5 (etiqueta de arquitectura `qwen3_5`) que conserva capacidades multimodales de tipo image-text-to-text y trazas de razonamiento. La cuantización se ha realizado con el algoritmo AutoRound de Intel en esquema W4A16, es decir, pesos de 4 bits con activaciones de 16 bits, lo que reduce de forma drástica los requisitos de memoria frente al modelo original en BF16.

El interés de esta ficha radica en que permite ejecutar un modelo de razonamiento y visión en hardware de consumo muy modesto. Según la model card, el modelo original en BF16 requiere entre 8 y 10 GB de VRAM para inferencia con contexto completo, mientras que esta versión cuantizada se mueve en el rango de 2,5 a 3,5 GB, lo que la hace viable en GPU de 4 o 6 GB, portátiles y dispositivos de borde.

Un dato importante que conviene señalar es la discrepancia entre el nombre comercial ("9B") y el recuento real de parámetros almacenados en los safetensors del repositorio: 2.491.309.296 parámetros. El repositorio ocupa 10,0 GB y la licencia declarada es Apache 2.0. El modelo se publicó en septiembre de 2026 y se actualizó en diciembre del mismo año.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta `qwen3_5`), con torre de visión y módulo de predicción multi-token (MTP) |
| Parametros totales | 2.491.309.296 (según safetensors); el nombre comercial indica "9B", dato no confirmado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 8192` |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), grupo 32, simétrico; torre de visión y módulos MTP en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (variantes AutoRound, AutoGPTQ y LLM-Compressor/Compressed-Tensors) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la etiqueta `qwen3_5` y de la presencia de una torre de visión y de un módulo de predicción multi-token (`mtp`, `mtp.fc`). El pipeline declarado es image-text-to-text, lo que confirma que el modelo procesa entradas de imagen y texto. El modelo base es una destilación (empero-ai/Qwen3.8-9B-Distill), pero no se especifican en la información disponible los datos de destilación, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica documentada está en el proceso de cuantización. Se aplicó AutoRound con tamaño de grupo 32, simetría activada, 512 muestras de calibración, longitud de secuencia 4096 e 1000 iteraciones de ajuste, una configuración orientada a preservar la fidelidad de reconstrucción. De forma deliberada, la torre de visión se mantuvo en BF16 (`quant_nontext_module: False`) para no degradar el razonamiento visual ni la precisión de OCR, y los módulos de predicción multi-token también se conservaron en bfloat16. La cuantización busca preservar los bloques de razonamiento (etiquetas think) y las capacidades multimodales del modelo original.

## Capacidades

- Generación de texto conversacional y continuaciones multi-turno.
- Razonamiento explícito mediante bloques de etiquetas think, preservados expresamente durante la cuantización.
- Procesamiento de imagen y texto (image-text-to-text), con torre de visión en BF16 para mantener precisión visual y OCR.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Capacidades de destilación orientadas a razonamiento, según las etiquetas del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo de razonamiento es compatible con flujos multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de razonamiento en portátil: gracias a su huella de 2,5 a 3,5 GB en W4A16, puede ejecutarse en GPU de 4 o 6 GB y ofrecer cadenas de razonamiento largas sin depender de la nube, útil para entornos con requisitos de privacidad.
- Procesamiento de documentos con OCR y razonamiento: la torre de visión en BF16 permite extraer texto de imágenes y facturas y, a continuación, razonar sobre los datos extraídos en una sola pasada.
- Atención al cliente multimodal: admite conversaciones multi-turno con imágenes adjuntas (capturas de pantalla, fotos de producto) y mantiene contexto dentro de la ventana configurada (el ejemplo oficial usa 8192 tokens).
- Prototipado e investigación en destilación: sirve como referencia para estudiar cómo afecta la cuantización W4A16 con grupo 32 a las trazas de razonamiento y a la calidad multimodal frente al modelo base en BF16.
- Despliegue en dispositivos de borde: la model card lo sitúa como apto para edge devices y portátiles, lo que habilita asistentes locales en hardware sin GPU dedicada de gran tamaño.
- Servicio de alta concurrencia con vLLM: el formato LLM-Compressor/Compressed-Tensors está pensado para `vllm serve` con `--dtype bfloat16` y `--gpu-memory-utilization 0.90`, lo que permite servir muchas peticiones por GPU al reducir el peso de los pesos en memoria.
- Evaluación comparativa de formatos de cuantización: al existir variantes AutoRound, AutoGPTQ y LLM-Compressor del mismo modelo, es útil para medir latencia y fidelidad entre backends.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta estimaciones de memoria: aproximadamente 8-10 GB de VRAM para el modelo original en BF16 y 2,5-3,5 GB para esta versión W4A16 con grupo 32, además de una mejora cualitativa de throughput por menor presión de ancho de banda de memoria.

## Requisitos de hardware

- VRAM estimada: 2,5-3,5 GB para inferencia en W4A16 (dato de la model card); 8-10 GB para el modelo base en BF16.
- GPU de consumo: cabe en tarjetas de 4 y 6 GB según el autor; también en portátiles y dispositivos de borde.
- GPU de datacenter: no se especifican modelos concretos (A100, H100); el ejemplo oficial de vLLM no fija GPU.
- Despliegue: vLLM con el build LLM-Compressor/Compressed-Tensors (`vllm serve ... --dtype bfloat16 --max-model-len 8192 --gpu-memory-utilization 0.90`); también hay builds para AutoRound y AutoGPTQ. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se aportan cifras concretas; solo se indica que la cuantización reduce la presión de ancho de banda y acelera la generación durante cadenas de razonamiento largas.
- Entorno: la model card ofrece plantillas de RunPod con PyTorch 2.12 a 2.15 y CUDA 12.6 a 13.4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-9B-Distill-W4A16-AutoRound (este) | 2.491.309.296 según safetensors | no disponible (ejemplo a 8192) | W4A16, grupo 32 | Apache 2.0 | Multimodal, torre de visión en BF16, MTP |
| empero-ai/Qwen3.8-9B-Distill (base) | no disponible | no disponible | BF16 | no disponible | Modelo original sin cuantizar; 8-10 GB de VRAM |
| Variante AutoGPTQ del mismo modelo | 2.491.309.296 (presumiblemente) | no disponible | W4A16 GPTQ | Apache 2.0 | Mismo modelo en formato AutoGPTQ |
| Variante LLM-Compressor del mismo modelo | 2.491.309.296 (presumiblemente) | no disponible | W4A16 Compressed-Tensors | Apache 2.0 | Formato recomendado para vLLM |

No se dispone de información sobre modelos de terceros comparables de la misma categoría y tamaño en la documentación proporcionada.

## Limitaciones y advertencias

- Discrepancia de nomenclatura: el nombre indica "9B" pero los safetensors declaran 2.491.309.296 parámetros; conviene verificar el recuento real antes de dimensionar el despliegue.
- La model card no documenta idiomas soportados, sesgos conocidos ni tasas de alucinación; no hay evaluación independiente publicada.
- La cuantización a 4 bits puede degradar tareas sensibles a precisión numérica; el autor solo garantiza la preservación de la torre de visión y los módulos MTP en BF16.
- La longitud de contexto real no está confirmada; el ejemplo de despliegue limita a 8192 tokens, por lo que no debe asumirse una ventana mayor.
- El repositorio tiene un volumen de descargas muy bajo (65) y un solo like, lo que implica escasa validación comunitaria.
- Aunque la licencia es Apache 2.0, debe revisarse la licencia del modelo base (empero-ai/Qwen3.8-9B-Distill), que no se detalla en la información disponible.
- La model card incluye enlaces de afiliado a RunPod; no constituyen una validación técnica del modelo.
- No se documentan soportes de tool calling ni de agentes; no deben asumirse en producción sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/Qwen3.8-9B-Distill-W4A16-AutoRound
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Variante AutoRound: https://huggingface.co/OpenTensorLab/Qwen3.8-9B-Distill-W4A16-AutoRound
- Variante AutoGPTQ: https://huggingface.co/OpenTensorLab/Qwen3.8-9B-Distill-W4A16-AutoRound-GPTQ
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/Qwen3.8-9B-Distill-W4A16-AutoRound-LLM-Compressor
- Repositorio de Intel AutoRound: https://github.com/intel/auto-round
- RunPod (enlace de afiliado presente en la model card): https://runpod.io?ref=iabrlp7z
