# Vishva007/Qwen3.8-4B-Distill-W4A16-AutoRound

## Resumen

Qwen3.8-4B-Distill-W4A16-AutoRound es una versión cuantizada a 4 bits del modelo empero-ai/Qwen3.8-4B-Distill, publicada por el usuario Vishva007. Se trata de un artefacto de cuantización, no de un modelo entrenado desde cero: aplica el algoritmo Intel AutoRound sobre el checkpoint original para reducir el peso de los pesos de 16 a 4 bits manteniendo las activaciones en 16 bits (esquema W4A16). El objetivo es hacer desplegable un modelo con capacidades de razonamiento y multimodalidad en hardware de consumo muy modesto.

La relevancia de esta ficha está en su perfil de despliegue: según la model card, el modelo original en BF16 requiere entre 8 y 10 GB de VRAM, mientras que esta versión cuantizada baja a 2,5-3,5 GB, lo que lo sitúa al alcance de GPUs de 4 y 6 GB, portátiles y dispositivos de borde. Es, por tanto, una pieza pensada para inferencia local de bajo coste más que para competición en benchmarks de precisión.

Conviene advertir de una discrepancia importante en los metadatos: el nombre del repositorio sugiere 4B de parámetros, pero el recuento real de safetensors indica 1.541.787.136 parámetros (aproximadamente 1,54 mil millones). Esta ficha recoge el dato real y señala la inconsistencia en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, tag `qwen3_5`), con torre de visión y módulo de predicción multi-token (MTP) |
| Parametros totales | 1.541.787.136 (según safetensors); el nombre del repo indica 4B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de despliegue usa `--max-model-len 8192` |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), grupo 32, simétrico; torre de visión y módulos MTP en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors / AutoRound); existen variantes AutoGPTQ y LLM-Compressor en repositorios separados |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen3.5 y es de tipo multimodal: el pipeline declarado es `image-text-to-text`, e incorpora una torre de visión que el proceso de cuantización deja deliberadamente en BF16 (`quant_nontext_module: False`) para preservar la precisión en razonamiento visual y OCR. También incluye módulos de predicción multi-token (`mtp`, `mtp.fc`), igualmente mantenidos en bfloat16 nativo, lo que sugiere soporte de decodificación especulativa o generación multi-token en el modelo base.

Sobre el entrenamiento no hay información en la model card: no se detallan tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El tag `distillation` y el nombre del checkpoint base indican que el modelo original se obtuvo por destilación, presumiblemente de un modelo mayor de la familia Qwen, pero no se aportan detalles del proceso. Lo que sí está documentado es el procedimiento de cuantización: AutoRound de Intel con 512 muestras de calibración, longitud de secuencia 4096, 1000 iteraciones de ajuste y grupo simétrico de tamaño 32, una configuración orientada a preservar los trazos de razonamiento (bloques con etiquetas think) y las capacidades multimodales.

## Capacidades

- Generación de texto conversacional y razonamiento explícito, con soporte de bloques de pensamiento mediante etiquetas think.
- Comprensión de imágenes y texto combinados (image-text-to-text), incluyendo lectura de documentos y OCR según la model card.
- Razonamiento visual preservado gracias a mantener la torre de visión en BF16.
- Generación multi-token mediante los módulos MTP conservados en precisión nativa.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada, aunque el modo de razonamiento con etiquetas think es compatible con flujos de varios pasos.

## Casos de uso

- Inferencia local en portátiles y equipos de gama baja: con 2,5-3,5 GB de VRAM estimados, el modelo cabe en GPUs de 4 y 6 GB, lo que permite ejecutar un asistente conversacional con razonamiento en hardware que no puede alojar el checkpoint BF16 de 8-10 GB.
- Procesamiento de documentos escaneados en el borde: la torre de visión en BF16 y el pipeline image-text-to-text permiten extraer texto y estructura de facturas, formularios o capturas sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Asistentes de razonamiento paso a paso en dispositivos: los bloques con etiquetas think permiten obtener cadenas de razonamiento auditables en tareas de análisis, clasificación compleja o resolución de problemas, con un coste de memoria reducido.
- Despliegue de alto rendimiento con vLLM: la model card documenta el arranque con `vllm serve`, `--dtype bfloat16` y `--gpu-memory-utilization 0.90`, lo que permite servir varias instancias o usuarios concurrentes en una sola GPU de gama media.
- Prototipado e investigación en cuantización: al publicarse en tres formatos (AutoRound, AutoGPTQ y LLM-Compressor), sirve como banco de pruebas para comparar la degradación de precisión entre backends sobre un mismo checkpoint.
- Aplicaciones de visión en robótica ligera o IoT: el reducido consumo de VRAM y la aceleración de generación por menor presión de ancho de banda lo hacen apto para módulos de percepción y descripción de escenas en dispositivos con recursos limitados.
- Evaluación comparativa de modos de pensamiento: útil para medir cómo afecta la cuantización W4A16 a la calidad de las cadenas de razonamiento frente al modelo base en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta estimaciones de memoria y una afirmación cualitativa sobre throughput (menor presión de ancho de banda y generación más rápida durante cadenas de razonamiento largas), sin cifras de tokens por segundo ni resultados de MMLU, HumanEval, GSM8K o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: 2,5-3,5 GB con W4A16 grupo 32, según la model card; el modelo original en BF16 requiere 8-10 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo cuantizado; para servir con vLLM y contexto de 8192 tokens conviene una GPU de 8 GB o superior (RTX 3060/4060, L4, A10) para absorber caché KV y overhead del runtime.
- Cabe en GPU de consumo: sí, en tarjetas de 4 y 6 GB (por ejemplo, GTX 1650, RTX 3050 portátil), así como en portátiles y dispositivos de borde, según el autor.
- Opciones de despliegue: vLLM con el build AutoRound (comando documentado en la model card); AutoGPTQ para backends GPTQ; LLM-Compressor/compressed-tensors para ese ecosistema. No se mencionan explícitamente llama.cpp, Ollama ni TGI, y al no publicarse GGUF no debe asumirse compatibilidad directa.
- Latencia y throughput: no se aportan cifras concretas; solo se indica una mejora cualitativa de velocidad de generación por la reducción de ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-4B-Distill-W4A16-AutoRound (esta ficha) | 1,54 B reales (nombre indica 4B) | No disponible (ejemplo a 8192) | W4A16, grupo 32, AutoRound | Apache 2.0 | Hugging Face, 86 descargas |
| empero-ai/Qwen3.8-4B-Distill (modelo base) | No disponible | No disponible | BF16 | No disponible en esta información | Hugging Face |
| Variante AutoGPTQ del mismo checkpoint | Idénticos | Idénticos | W4A16 vía GPTQ | Apache 2.0 | Hugging Face (OpenTensorLab) |
| Variante LLM-Compressor del mismo checkpoint | Idénticos | Idénticos | W4A16 vía compressed-tensors | Apache 2.0 | Hugging Face (OpenTensorLab) |

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación cuantitativa con alternativas de otros autores de la misma categoría.

## Limitaciones y advertencias

- Discrepancia de tamaño: el nombre del repositorio indica 4B de parámetros, pero el recuento real de safetensors es de 1.541.787.136; conviene verificar el checkpoint antes de dimensionar infraestructura.
- Es un artefacto de cuantización: hereda todos los sesgos y limitaciones del modelo base empero-ai/Qwen3.8-4B-Distill, sobre el que no se aporta información de entrenamiento ni de evaluación.
- Riesgo de alucinación: no hay evaluación publicada de fidelidad factual; en un modelo destilado y cuantizado a 4 bits el riesgo puede ser mayor que en el original en BF16.
- Degradación por cuantización: aunque se usa grupo 32 y 1000 iteraciones para preservar los trazos de razonamiento, no se documenta la pérdida de precisión frente al BF16 con métricas.
- Idiomas: no se especifica la cobertura lingüística; el rendimiento en castellano no está verificado.
- Contexto: la longitud máxima no está declarada; el valor de 8192 del ejemplo de vLLM es una elección de despliegue, no una especificación confirmada.
- Compatibilidad de formatos: no se publica GGUF, por lo que no debe asumirse funcionamiento en llama.cpp u Ollama sin conversión previa.
- Licencia: Apache 2.0 permite uso comercial, pero debe comprobarse que el modelo base mantiene la misma licencia y que se cumplen sus condiciones de atribución.
- Advertencia sobre el repositorio: la model card incluye enlaces de afiliado a RunPod y plantillas de terceros; no constituyen parte técnica del modelo y deben tratarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vishva007/Qwen3.8-4B-Distill-W4A16-AutoRound
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-4B-Distill
- Variante AutoRound (OpenTensorLab): https://huggingface.co/OpenTensorLab/Qwen3.8-4B-Distill-W4A16-AutoRound
- Variante AutoGPTQ: https://huggingface.co/OpenTensorLab/Qwen3.8-4B-Distill-W4A16-AutoRound-GPTQ
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/Qwen3.8-4B-Distill-W4A16-AutoRound-LLM-Compressor
- Repositorio de Intel AutoRound: https://github.com/intel/auto-round
