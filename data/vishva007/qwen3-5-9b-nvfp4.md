# Vishva007/Qwen3.5-9B-NVFP4

## Resumen

Vishva007/Qwen3.5-9B-NVFP4 es una versión cuantizada del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario Vishva007 (la model card la atribuye a OpenTensorLab). Se trata de una cuantización NVFP4 en esquema W4A16 (pesos a 4 bits, activaciones a 16 bits) generada con AutoRound, el método de cuantización basado en descenso de gradiente por signo de Intel, y exportada mediante compressed-tensors en formato llm_compressor. El objetivo es reducir la huella de memoria del modelo base manteniendo una fidelidad numérica alta, algo crítico en modelos multimodales donde la torre visual y las capas de atención lineal son sensibles a la cuantización agresiva.

El modelo base Qwen3.5-9B es un transformer multimodal de tipo image-text-to-text con capacidades de razonamiento, conversación y tool calling, con un total real de 7.090.363.888 parámetros según los safetensors del repositorio. La cuantización preserva en bfloat16 la torre visual (módulo `visual`/`quant_nontext_module`), el `lm_head`, las capas `linear_attn`, y las capas MTP (`mtp`, `mtp.fc`), de modo que la decodificación especulativa por Multi-Token Prediction y el razonamiento visual no sufren regresión.

La relevancia de esta ficha radica en que combina tres tendencias actuales: cuantización de precisión ultra-baja (FP4 micro-escalado con group size 16), preservación selectiva de módulos críticos en BF16, y soporte nativo de decodificación especulativa MTP en vLLM. El resultado es un checkpoint de 38,9 GB en el repositorio que aspira a servir en GPUs con soporte de FP4 (arquitecturas Blackwell) con un coste de memoria notablemente inferior al del modelo original en BF16.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención lineal y capas MTP; esquema de cuantización NVFP4 W4A16 |
| Parametros totales | 7.090.363.888 (según safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k configurado en el ejemplo de servicio vLLM; longitud nativa del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16), group size 16, simétrico; AutoRound con 1200 iteraciones, 512 muestras de calibración, batch 8, secuencia 4096; módulos críticos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors / llm_compressor) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un modelo entrenado desde cero. La arquitectura subyacente es la del Qwen3.5-9B: un transformer multimodal con torre visual, atención lineal en determinadas capas y cabezas de Multi-Token Prediction (MTP) para decodificación especulativa. La model card no detalla la composición del dataset de preentrenamiento ni si hubo RLHF/DPO en el modelo base; esa información corresponde a la ficha oficial de Qwen/Qwen3.5-9B y no se reproduce aquí.

La innovación técnica de esta ficha es el pipeline de cuantización. AutoRound aplica descenso de gradiente por signo para ajustar los parámetros de redondeo, lo que según el autor está diseñado para retener precisión en producción. El esquema NVFP4 usa micro-escalado con group size 16 y simetría, cuantizando solo pesos (W4) mientras las activaciones permanecen en 16 bits (A16). Se preservan explícitamente en bfloat16 el `lm_head`, las capas `linear_attn`, `mtp` y `mtp.fc`, y toda la torre visual, con el fin de evitar regresiones en decodificación especulativa, mecanismos de atención y OCR. La calibración se realizó con 512 muestras de 4096 tokens y torch compile deshabilitado.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo thinking (la model card menciona `enable_thinking` como parámetro de plantilla de chat).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de hasta 50 imágenes por prompt en la configuración de vLLM indicada.
- OCR y razonamiento visual, preservados al mantener la torre visual en BF16.
- Tool calling / function calling, con parser `qwen3_coder` en vLLM y `--enable-auto-tool-choice`.
- Decodificación especulativa mediante Multi-Token Prediction (MTP), con pesos draft nativos preservados.
- Capacidades multilingües: no disponible (los idiomas no se listan en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: implícito por tool calling y modo thinking, sin detalles adicionales en la model card.

## Casos de uso

- Asistente multimodal de atención al cliente: el modelo puede procesar capturas de pantalla o fotos de producto junto con texto en conversaciones multi-turno, aprovechando la ventana de 32k tokens configurada y el modo thinking desactivable para respuestas de baja latencia.
- Extracción de datos de documentos e imágenes (OCR + razonamiento): la torre visual en BF16 y el límite de 50 imágenes por prompt permiten procesar lotes de facturas, formularios o tickets en un solo paso y devolver JSON estructurado vía tool calling.
- Agente de código en pipelines CI/CD: con `--enable-auto-tool-choice` y el parser `qwen3_coder`, el modelo puede invocar herramientas de build, test y despliegue dentro de un bucle agéntico, con MTP para acelerar el throughput en fases de razonamiento largo.
- Servicio de inferencia de alto rendimiento en vLLM: la combinación de NVFP4 (W4A16), KV cache en FP8, prefix caching y chunked prefill permite servir el modelo con `--max-num-seqs 128` y `--max-num-batched-tokens 18k`, adecuado para APIs internas con concurrencia moderada.
- Razonamiento matemático y analítico con modo thinking: útil en asistentes de análisis financiero o científico donde se requiere cadena de razonamiento explícita y luego una respuesta concisa.
- Despliegue en GPUs Blackwell con presupuesto de VRAM ajustado: al reducir los pesos a FP4, el checkpoint de 38,9 GB en repositorio (que incluye pesos en varios formatos) permite cargar el modelo en GPUs de 24-48 GB con soporte nativo de FP4, liberando memoria para KV cache y contexto largo.
- Prototipado de agentes multimodales en RunPod: la model card incluye plantillas de despliegue con PyTorch 2.13-2.15 y CUDA 12.6-13.4, lo que facilita entornos reproducibles para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia, 7,09 mil millones de parámetros en W4A16 implican aproximadamente 3,5-4 GB para pesos en FP4, más overhead de escalas, activaciones en BF16, torre visual en BF16 y KV cache. El repositorio ocupa 38,9 GB porque incluye múltiples artefactos y pesos sin cuantizar de módulos preservados.
- GPU recomendadas: GPUs con soporte nativo de FP4 (arquitecturas Blackwell, p. ej. B200) para aprovechar el esquema NVFP4; en GPUs sin FP4 el backend puede emular o degradar el rendimiento.
- Cabe en GPU consumer: no confirmado. La VRAM de pesos es reducida, pero la torre visual en BF16 y el KV cache para 32k tokens condicionan el requisito real; no se dispone de cifras verificadas.
- Opciones de despliegue: vLLM es el backend documentado (con `--trust-remote-code`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--enable-chunked-prefill`, MTP especulativo y soporte multimodal). No se mencionan llama.cpp, Ollama ni TGI; la compatibilidad con ellos no está confirmada.
- Latencia y throughput: no disponible. La model card indica que MTP acelera el throughput y permite ajustar `num_speculative_tokens` entre 1 y 3, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vishva007/Qwen3.5-9B-NVFP4 | 7,09 B | 32k (config. vLLM) | NVFP4 W4A16 | apache-2.0 | Hugging Face, 127 descargas |
| Qwen/Qwen3.5-9B (base) | 9 B (nominal) | no disponible | BF16 nativo | apache-2.0 | Hugging Face (oficial) |
| Otras cuantizaciones del mismo base (GPTQ, AWQ, GGUF) | ~7-9 B | depende del backend | 4-8 bits | apache-2.0 | no disponible en la información |

La comparación cuantitativa de rendimiento frente al modelo base u otras cuantizaciones no está disponible: la model card no publica evaluaciones comparativas. La diferencia principal frente al base es el formato NVFP4 con módulos críticos preservados en BF16, orientado a GPUs Blackwell.

## Limitaciones y advertencias

- Es una cuantización de un modelo de terceros: los sesgos y riesgos de alucinación heredan del Qwen3.5-9B original, y la model card no documenta evaluaciones de seguridad ni de sesgo.
- La cuantización FP4 puede introducir degradación en tareas sensibles a precisión numérica; el autor solo garantiza preservación en torre visual, `lm_head`, `linear_attn` y MTP, no en el resto de capas.
- El rendimiento óptimo depende de hardware con soporte FP4; en GPUs sin soporte nativo el esquema puede no ser eficiente o no estar soportado por el backend.
- La longitud de contexto de 32k es una configuración de ejemplo en vLLM, no necesariamente el máximo nativo del modelo base; conviene verificar en la ficha oficial.
- No se listan idiomas soportados, por lo que el rendimiento multilingüe no está verificado para esta cuantización.
- El repositorio ocupa 38,9 GB, muy por encima de lo que sugieren los pesos cuantizados, debido a artefactos y módulos preservados; hay que planificar el almacenamiento en consecuencia.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen3.5-9B por si añaden condiciones adicionales.
- La model card incluye enlaces de afiliado a RunPod; no afectan al modelo, pero conviene tenerlo en cuenta al seguir las instrucciones de despliegue.
- Solo 127 descargas y 1 like en el momento de la consulta: es un checkpoint con poca validación comunitaria, lo que aumenta el riesgo de problemas no documentados en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Vishva007/Qwen3.5-9B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- AutoRound (Intel): https://github.com/intel/auto-round
- RunPod (enlace de afiliado incluido en la model card): https://runpod.io?ref=iabrlp7z
