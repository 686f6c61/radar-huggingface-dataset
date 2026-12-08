# Vishva007/NuExtract3-W4A16-AutoRound

## Resumen

NuExtract3-W4A16-AutoRound es una versión cuantizada a 4 bits del modelo multimodal NuExtract3 de NuMind, especializado en comprensión de documentos, OCR y extracción estructurada de información a partir de imágenes. La cuantización la ha publicado el usuario Vishva007 (OpenTensorLab) aplicando el algoritmo AutoRound de Intel sobre el modelo base, manteniendo la torre de visión en BF16 para no degradar el parseo visual de documentos.

El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`) y cuenta con 1.541.787.136 parámetros totales en formato safetensors. La versión cuantizada reduce el peso del repositorio a 4,5 GB y el consumo de VRAM en inferencia de aproximadamente 9-11 GB (BF16) a unos 2,8-3,5 GB, lo que permite ejecutarlo en GPUs de consumo de 4 o 6 GB.

Su relevancia práctica reside en que hace viable la extracción estructurada de documentos sobre hardware modesto, con un esquema de cuantización W4A16 (pesos de 4 bits, activaciones de 16 bits, grupo de 32 y simétrico) que preserva los módulos sensibles: la torre de visión y los módulos de predicción multi-token (`mtp`) se mantienen en bfloat16 nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), familia qwen3_5, con torre de visión y módulos de predicción multi-token (mtp) |
| Parametros totales | 1.541.787.136 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor configurado en el ejemplo de servicio con vLLM; no se documenta el máximo nativo del modelo base) |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), grupo de 32, simétrico; torre de visión y módulos mtp en BF16; variantes AutoRound, AutoGPTQ y LLM-Compressor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors); variantes GPTQ y LLM-Compressor |

## Arquitectura y entrenamiento

El modelo es una cuantización del NuExtract3 de NuMind, un VLM orientado a comprensión de documentos y extracción estructurada. La arquitectura del modelo base corresponde a la familia Qwen3.5, con una torre de visión que procesa imágenes de documentos y un tronco lingüístico que genera la salida estructurada (JSON o Markdown). El modelo incorpora módulos de predicción multi-token (`mtp`, `mtp.fc`), que la cuantización mantiene en bfloat16 nativo.

La cuantización se realizó con Intel AutoRound v0.14.2 en esquema W4A16 con grupo de 32 y modo simétrico. El proceso de calibración empleó 512 muestras con longitud de secuencia 4096 y 1000 iteraciones de ajuste. La decisión técnica destacable es el uso de `quant_nontext_module` para excluir la torre de visión de la cuantización, preservando así la precisión en OCR y parseo visual; igualmente se excluyeron los módulos de predicción multi-token. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Extracción estructurada de información desde imágenes de documentos, guiada por una plantilla JSON con tipos declarados (verbatim-string, number, date-time, arrays de objetos).
- OCR y conversión de documentos a Markdown mediante el modo `markdown` del chat template.
- Comprensión de imagen y texto (pipeline image-text-to-text), con soporte de hasta 10 imágenes por prompt en la configuración de vLLM indicada.
- Modo de razonamiento conmutable mediante `enable_thinking` en `chat_template_kwargs` (etiquetas think del modelo base).
- Conversación multi-turno con formato de chat compatible con la API de OpenAI.
- Capacidades multilingües: no documentadas en la información disponible.
- Soporte de tool calling y de agentes: no documentado en la información disponible.

## Casos de uso

- Digitalización de facturas y albaranes: se envía la imagen del documento junto con una plantilla JSON que declare número de factura, fecha, total y líneas de detalle; el modelo devuelve el JSON poblado. La VRAM de 2,8-3,5 GB permite desplegarlo en un servidor modesto o en una GPU de consumo.
- Extracción de datos de contratos y pólizas: con contexto de 16.384 tokens se pueden procesar documentos de varias páginas o lotes de imágenes (hasta 10 por prompt en la configuración de vLLM) manteniendo la coherencia de la plantilla de extracción.
- Conversión de PDFs escaneados a Markdown: usando el modo `markdown` se obtiene texto estructurado apto para indexación en un pipeline RAG, aprovechando que la torre de visión se conserva en BF16 para no perder calidad de OCR.
- Procesamiento por lotes en GPUs de consumo: al caber en 4-6 GB de VRAM, se puede ejecutar en una RTX 3050 o similar para tareas de extracción nocturna sobre repositorios documentales, con el servidor vLLM configurado a `--gpu-memory-utilization 0.90`.
- Validación de formularios y recibos en aplicaciones móviles o de escritorio: la huella de memoria reducida hace posible el despliegue en entornos con GPU integrada o de gama baja, extrayendo campos declarados en la plantilla con temperatura baja (0.2 en el ejemplo del autor) para minimizar variabilidad.
- Automatización de back-office contable: integración vía API compatible con OpenAI (endpoint `/v1/chat/completions`) para que los sistemas existentes envíen imágenes y reciban JSON tipado, sin reescribir los clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,8-3,5 GB con la cuantización W4A16 G32; el modelo base en BF16 requiere unos 9-11 GB según el autor.
- GPU de consumo: cabe en GPUs de 4 GB y 6 GB según la model card; también en RTX 3060, RTX 4060, RTX 4090 y superiores con margen amplio.
- GPU de datacenter: A100, H100 y similares son válidas, aunque sobredimensionadas para un modelo de 1.540 millones de parámetros; resultan útiles para servir muchas peticiones concurrentes.
- Despliegue: vLLM con `--trust-remote-code`, `--limit-mm-per-prompt '{"image": 10, "video": 0}'`, `--chat-template-content-format openai`, `--generation-config vllm`, `--max-model-len 16384`, `--dtype bfloat16` y `--gpu-memory-utilization 0.90`. Existen variantes para AutoGPTQ y LLM-Compressor (nativa de vLLM).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| NuExtract3-W4A16-AutoRound (este) | 1.540 M | 16.384 (config. vLLM) | W4A16, vision en BF16 | apache-2.0 | Extraccion estructurada y OCR, 2,8-3,5 GB VRAM |
| numind/NuExtract3 (base) | 1.540 M | no disponible | BF16 | apache-2.0 | Referencia de calidad; 9-11 GB VRAM |
| OpenTensorLab/NuExtract3-W4A16-AutoRound-GPTQ | 1.540 M | no disponible | GPTQ W4A16 | apache-2.0 | Misma cuantizacion empaquetada para AutoGPTQ |
| OpenTensorLab/NuExtract3-W4A16-AutoRound-LLM-Compressor | 1.540 M | no disponible | compressed-tensors W4A16 | apache-2.0 | Variante nativa para vLLM |

No se dispone de datos de rendimiento comparado con otros modelos de extracción documental en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits puede introducir degradación en la precisión de extracción respecto al modelo base BF16; no se han publicado métricas comparativas que la cuantifiquen.
- La torre de visión y los módulos de predicción multi-token se mantienen en BF16, de modo que el ahorro de VRAM se concentra en el tronco lingüístico.
- No se documentan los idiomas soportados; la calidad en castellano no está garantizada por la información disponible.
- Riesgo de alucinación inherente a los modelos generativos: en extracción estructurada conviene validar los campos contra la imagen y usar temperatura baja.
- La longitud de contexto de 16.384 tokens es la configurada en el ejemplo de vLLM, no necesariamente el máximo nativo del modelo base.
- El repositorio lo publica un tercero (Vishva007/OpenTensorLab), no NuMind; la licencia apache-2.0 se hereda del modelo base, pero conviene verificar los términos del modelo original para uso comercial.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio.
- El modelo está orientado a extracción documental; su uso como modelo conversacional general no está validado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/NuExtract3-W4A16-AutoRound
- Modelo base: https://huggingface.co/numind/NuExtract3
- Variante AutoRound (OpenTensorLab): https://huggingface.co/OpenTensorLab/NuExtract3-W4A16-AutoRound
- Variante AutoGPTQ: https://huggingface.co/OpenTensorLab/NuExtract3-W4A16-AutoRound-GPTQ
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/NuExtract3-W4A16-AutoRound-LLM-Compressor
- Repositorio Intel AutoRound: https://github.com/intel/auto-round
