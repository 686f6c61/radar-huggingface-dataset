# nokeepai/Qwen4-35B-A3B-Unbound

## Resumen

Qwen4-35B-A3B-Unbound es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por nokeep labs (cuenta nokeepai en Hugging Face). Se trata de una variante "uncensored" que elimina las capas de rechazo del modelo base y corrige dos problemas que el autor atribuye al modelo original: la fuga de caracteres chinos simplificados en respuestas no chinas y los bucles de razonamiento que aparecen en muchas ablaciones rápidas. El modelo conserva la arquitectura del Qwen4 original.

El modelo es un MoE (Mixture of Experts) con 35B parámetros totales y 3B activos por token, aunque el dato real de safetensors indica 56.823.261.843 parámetros totales (56,8B), lo que sugiere que la cifra "35B" del nombre comercial no coincide con el recuento real de pesos. Mantiene visión, contexto nativo de 1M tokens y modo de razonamiento (thinking) conmutables. La licencia es Apache-2.0 y se publica en cuatro formatos: BF16, GGUF, Basalt (NVFP4) y un kit LoRA de reproducibilidad.

Su relevancia es doble: por un lado, sirve como caso de estudio de finetuning quirúrgico sobre un MoE multimodal grande; por otro, su carácter explícitamente sin censura lo convierte en una herramienta de roleplay y escritura creativa, con las advertencias de seguridad que eso conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas Mamba/DeltaNet y vision (qwen4_moe) |
| Parametros totales | 56.823.261.843 (dato real de safetensors); etiquetado comercial como 35B |
| Parametros activos | 3B por token (segun etiqueta A3B del nombre) |
| Longitud de contexto | 1M nativo; configuraciones de despliegue verificadas a 131.072 y 262.144 tokens |
| Tipos de cuantizacion | BF16, GGUF (Q8_0 a IQ2_M), NVFP4 (Basalt), LoRA (repro kit) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, NVFP4 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura qwen4_moe del base: un transformer con mezcla de expertos, capas de estado (Mamba/DeltaNet, con 760M slots de estado segun la model card), visión multimodal y un cabezal de decodificación especulativa MTP (multi-token prediction) en su versión 1207. El contexto nativo alcanza 1M tokens. Incluye también una tabla PLE (n-gram) que vLLM descarga a RAM del host automáticamente.

El entrenamiento consiste en un finetune sobre los pesos BF16 verificados del Qwen4-35B-A3B original. El autor declara haber corregido directamente en los pesos la fuga de caracteres chinos y los bucles de razonamiento, manteniendo intactas las capacidades de razonamiento y código. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO. El kit LoRA de 8,78 GB permite reconstruir los pesos BF16 exactos a partir del modelo base, lo que aporta trazabilidad al proceso.

## Capacidades

- Generación de texto con modo de razonamiento conmutable mediante el parámetro reasoning_effort (valores "off", "low", "high").
- Razonamiento multi-paso y resolución de problemas complejos en modo "high".
- Generación de código y soporte para agentes de programación.
- Capacidades de visión (procesamiento de imágenes, hasta 4 imágenes por prompt en la configuración de vLLM).
- Soporte de tool calling / function calling nativo (parsers qwen4 para tool-call y reasoning en vLLM).
- Capacidades multilingües (inglés, chino y otros idiomas).
- Escritura creativa y roleplay sin capas de rechazo.
- Decodificación especulativa MTP integrada para acelerar la inferencia.
- Contexto largo de hasta 1M tokens para documentos extensos y conversaciones multi-turno prolongadas.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está afinado específicamente para eliminar rechazos en temas creativos y políticos, con ajustes recomendados de temperature 0,6-0,8 y reasoning_effort "low". Adecuado para motores de ficción interactiva donde el modelo base se negaría a seguir la trama.
- Escritura creativa profesional: generación de prosa larga sin los avisos moralizantes del modelo original; la supresión de bucles integrada en los pesos evita repeticiones en textos extensos.
- Agentes de código en producción: con tool calling nativo y modo de razonamiento "high", puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática, con decodificación especulativa MTP que reduce la latencia.
- Análisis de documentos extensos con visión: el contexto de 1M tokens y el soporte de hasta 4 imágenes por prompt permiten procesar informes, contratos o manuales técnicos con figuras en una sola pasada.
- Atención al cliente automatizada multi-turno: la ventana de contexto larga permite mantener historiales de conversación extensos sin truncar; requiere una capa de moderación propia porque el modelo no incluye rechazos.
- Investigación sobre seguridad y alineación: al ser una ablación explícita con kit LoRA de reproducibilidad, sirve para estudiar qué se pierde y qué se gana al eliminar las capas de rechazo en un MoE multimodal.
- Despliegue en GPUs de consumo: la variante GGUF (Q8_0 a IQ2_M) con offload de capas MoE a RAM permite ejecutarlo en GPUs de 16-32 GB mediante llama.cpp, LM Studio u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente aporta métricas de throughput de inferencia en la configuración de producción con vLLM sobre RTX PRO 6000 Blackwell (96 GB VRAM):

| Metrica | Valor |
|---|---|
| Throughput individual | 340-346 tok/s (TTFT 22 ms) |
| Throughput a 8 concurrentes | 171 tok/s por usuario |
| Throughput a 64 concurrentes | ~70 tok/s por usuario (4.200+ tok/s por GPU) |
| Tokens KV por GPU | 5,27M |

## Requisitos de hardware

- BF16: 106 GB de pesos; requiere 96 GB+ de VRAM en una sola GPU o configuración multi-GPU (por ejemplo, 2x 48 GB con tensor parallelism 2).
- GPU recomendadas para BF16: RTX PRO 6000 (96 GB), H200, A100 80 GB en configuraciones multi-GPU.
- GGUF: pensado para GPUs de 16-32 GB; en GPUs de 16-24 GB hay que usar -ncmoe para descargar capas MoE a RAM del sistema. Cabe en RTX 4090, RTX 3090 y similares con cuantizaciones Q4_K_M o inferiores.
- Basalt (NVFP4, 46,18 GB): exclusivo para GPUs NVIDIA Blackwell (sm_120) con 16-32 GB+ de VRAM.
- Opciones de despliegue: vLLM (con parsers qwen4, prefix caching y decodificación especulativa MTP), llama.cpp (llama-server), LM Studio, Ollama, Unsloth Desktop, SGLang y Transformers.
- Nota de configuración: en GPUs de 96 GB hay que pasar --max-num-seqs 256, ya que el valor por defecto de 1024 excede los 760M slots de estado Mamba/DeltaNet del modelo.
- Latencia y throughput: ver tabla de benchmarks (340-346 tok/s individual en configuración de producción Blackwell).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound | 56,8B totales / 3B activos | 1M | Apache-2.0 | Finetune sin censura, visión, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache-2.0 | Modelo original con rechazos y fuga de chino |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo explícitamente sin censura: sigue instrucciones dañinas que el modelo base rechaza y no incorpora ninguna capa de seguridad. No debe exponerse directamente a usuarios finales sin un sistema de moderación propio.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como todo modelo generativo, puede inventar datos, especialmente en modo de razonamiento "high".
- Sesgos conocidos: no documentados en la información disponible; el finetune sobre temas políticos y creativos puede amplificar sesgos del modelo base.
- La cifra de parámetros del nombre comercial (35B) no coincide con el recuento real de safetensors (56,8B); conviene verificar el consumo de memoria antes de planificar el despliegue.
- Limitaciones de idioma: soporte declarado para inglés, chino y multilingüe; el rendimiento en castellano no está verificado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el aviso de seguridad del autor recomienda no desplegarlo sin moderación; la responsabilidad legal del uso recae en el desplegador.
- Configuración delicada: el autor advierte de mantener repetition_penalty en 1.0 (nunca por encima de 1.05) porque la supresión de bucles ya está en los pesos; subirla degrada prosa y código.
- El contexto de 1M tokens requiere configuraciones específicas de vLLM y mucha memoria KV; en la práctica muchos despliegues se limitan a 131K o 262K tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Basalt (NVFP4): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Kit LoRA de reproducibilidad: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del autor: https://nokeep.ai/labs/models/qwen4-unbound/
