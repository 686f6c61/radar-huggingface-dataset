# zoeyzhi/DeepSeek-V4.1-Flash-1214-fp16-experts-int2-sym-engram-int4-sym-rescale16-hipep

## Resumen

DeepSeek-V4.1-Flash-1214-fp16-experts-int2-sym-engram-int4-sym-rescale16-hipep es una exportación cuantizada en formato ONNX del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario zoeyzhi. El paquete está pensado para su uso con onnxruntime-genai (OGA) y emplea una combinación agresiva de cuantizaciones: expertos enrutados en INT2 con grupo de 64, proyecciones en INT8 con grupo de 32 y tablas Engram en INT4 con grupo de 32, manteniendo activaciones, logits y cachés KV en FP16.

La variante "symmetric" elimina los puntos cero explícitos en los nodos QMoE y GatherBlockQuantized, descomprimiendo los códigos sin signo mediante `(code - 2) * scale` para INT2 y `(code - 8) * scale` para INT4, con escalas FP16 que pueden ser positivas o negativas. La configuración `genai_config.json` selecciona el proveedor AMDGPU (perfil HIP) para las tres sesiones con el fallback a CPU deshabilitado, lo que la orienta a despliegue en hardware AMD con una build compatible de ORT/OGA.

El repositorio ocupa 274,3 GB y combina un pipeline multimodal de tipo `gemma3` con un procesador propio (`processing_deepseek_v41`). Es relevante para desarrolladores que necesiten ejecutar un modelo de la familia DeepSeek V4.1 en entornos ONNX/HIP con requisitos de memoria reducidos gracias a la cuantización de expertos a 2 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y módulo Engram; pipeline multimodal tipo `gemma3` en OGA |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos enrutados INT2 (grupo 64, simétrico), proyecciones INT8 (grupo 32), tablas Engram INT4 (grupo 32, simétrico); activaciones, logits y KV cache en FP16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime-genai); repo de 274,3 GB |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, de arquitectura MoE con un componente adicional denominado Engram, según se deduce de la nomenclatura de los tensores cuantizados (expertos enrutados, tablas Engram). La exportación mantiene las activaciones, los logits y las cachés KV en FP16, exige estadísticas FP32 en RMSNorm (`stash_type=1`) y aplica un factor de escala residual de 1/16 plegado en los coeficientes post de HC y aplicado en la entrada del decoder y en la contribución de Engram. El enrutamiento usa log scores con `QMoE.normalize_routing_weights=1` y RoPE con tablas FP16 indexadas por posiciones enteras.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta en la model card ninguna innovación de decodificación especulativa: se indica explícitamente que no se incluye modelo draft y que la generación estándar de OGA no consume la salida de diagnóstico `dspark_main_hidden`, que es una salida FP16 escalada y debe ampliarse a FP32 y multiplicarse por 16 para obtener estados ocultos sin escalar.

## Capacidades

- Generación de texto autoregresiva mediante onnxruntime-genai.
- Procesamiento multimodal de imágenes: el pipeline usa el tipo `gemma3` y el procesador empaquetado `processing_deepseek_v41` genera `pixel_values` en FP16; requiere NumPy, Pillow, PyTorch (CPU suficiente) y Transformers además de OGA.
- Razonamiento numérico básico verificable mediante el smoke test incluido (por ejemplo, `17 * 23`).
- Ejecución con proveedor AMDGPU (perfil HIP) y configuración de referencia en CPU (`genai_config.cpu.json`).
- Descarga de expertos a memoria con requisitos de build HIP EP compatible y constantes respaldadas por fichero; es necesario comprobar que la caché de expertos está activa en el sistema destino.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo thinking ni soporte multilingüe explícito.

## Casos de uso

- Inferencia multimodal en hardware AMD: el paquete selecciona el proveedor HIP para las tres sesiones y permite ejecutar un modelo DeepSeek V4.1 con entrada de imagen y texto en GPUs AMD con una build compatible de ORT/OGA, sin fallback a CPU.
- Despliegue con presupuesto de memoria reducido: la cuantización de expertos a INT2 (grupo 64) y de proyecciones a INT8 (grupo 32) reduce el peso en disco y en memoria respecto a una exportación FP16, adecuada para entornos donde el modelo completo no cabe en VRAM.
- Validación de pipelines OGA: el smoke test incluido permite comprobar la ruta de texto (`images = []`) y la ruta multimodal con una imagen local, útil en integración continua para verificar que el tokenizador, el procesador y el grafo ONNX funcionan juntos.
- Servicio de preguntas y respuestas sobre imágenes: con el procesador empaquetado y el tipo `gemma3`, se puede construir un endpoint que reciba una imagen y una pregunta y devuelva una descripción o respuesta textual.
- Evaluación comparativa de cuantizaciones: el autor recomienda medir por separado la creación de sesión, el prefill y el decode, lo que permite comparar esta variante simétrica frente a la variante con puntos cero explícitos en el mismo hardware.
- Investigación sobre cuantización extrema en MoE: la combinación INT2/INT8/INT4 con escalas FP16 con signo y factor residual 1/16 es un caso de estudio para analizar el impacto de la cuantización simétrica sin puntos cero en la calidad de salida.
- Integración en aplicaciones de escritorio o embebidas con ONNX Runtime: al no depender de un framework de servidor, el paquete puede cargarse desde código Python con `onnxruntime_genai` y el procesador local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de ningún otro conjunto de evaluación, ni comparaciones cuantitativas con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 274,3 GB, por lo que el peso en memoria es del orden de cientos de gigabytes salvo que se aplique descarga de expertos a memoria del sistema.
- GPU recomendadas: el paquete está configurado para AMDGPU con perfil HIP; no se especifican modelos concretos de GPU AMD ni de NVIDIA.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio y la configuración HIP sugieren hardware de gama alta o profesional, pero no se confirma en la información proporcionada.
- Descarga de expertos: requiere una build HIP EP compatible y constantes respaldadas por fichero; es necesario verificar que la caché de expertos está activa en el sistema destino.
- Opciones de despliegue: onnxruntime-genai (OGA) con proveedor AMDGPU (perfil HIP) y configuración de referencia en CPU mediante `genai_config.cpu.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor recomienda medir por separado la creación de sesión, el prefill y el decode, y usar el prefill sin chunking por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zoeyzhi/DeepSeek-V4.1-Flash-1214-fp16-experts-int2-sym-engram-int4-sym-rescale16-hipep | no disponible | no disponible | ONNX (OGA) | MIT | Hugging Face, 27 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Variante con puntos cero explícitos del mismo autor | no disponible | no disponible | ONNX (OGA) | MIT | mencionada en la model card |

No se dispone de datos de parámetros, contexto ni rendimiento del modelo base ni de la variante con puntos cero explícitos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No se deben mezclar grafos, ficheros de datos ni el procesador con la exportación anterior; todos los ficheros del repositorio deben mantenerse juntos.
- La configuración por defecto usa AMDGPU (perfil HIP) con el fallback a CPU deshabilitado; sin una build de ORT/OGA con ese proveedor la ejecución fallará.
- El pipeline usa el tipo multimodal `gemma3`, pero no debe utilizarse un procesador de imagen de Gemma; hay que usar el procesador empaquetado `processing_deepseek_v41`.
- La salida de diagnóstico `dspark_main_hidden` está escalada en FP16; consumirla como estados ocultos sin escalar exige ampliarla a FP32 y multiplicarla por 16.
- No se debe aplicar un escalado adicional a las entradas ni a los logits: el factor residual 1/16 ya está plegado en el modelo.
- RMSNorm requiere estadísticas FP32 (`stash_type=1`); no se debe convertir el epsilon a FP16.
- Las máscaras `-inf` deben preservarse en el enrutamiento.
- El rendimiento y la compatibilidad del HIP EP deben validarse en el sistema destino; no hay datos publicados de latencia ni throughput.
- No se incluye modelo draft, por lo que no hay decodificación especulativa disponible en este paquete.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto; la licencia MIT permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en esta exportación.
- La cuantización a INT2 en expertos y a INT4 en tablas Engram puede degradar la calidad respecto al modelo base; no se aportan métricas que cuantifiquen esa pérdida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zoeyzhi/DeepSeek-V4.1-Flash-1214-fp16-experts-int2-sym-engram-int4-sym-rescale16-hipep
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-AI: https://huggingface.co/deepseek-ai
