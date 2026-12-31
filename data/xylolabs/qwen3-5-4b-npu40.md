# Xylolabs/Qwen3.5-4B-NPU40

## Resumen

Qwen3.5-4B-NPU40 es una compilación del decodificador de texto de Qwen/Qwen3.5-4B (revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) empaquetada en formato `.n40pack` para ejecutarse en una tarjeta NPU PCIe mediante el compilador xylo-npu-compiler de Xylolabs. Lo publica la cuenta Xylolabs en Hugging Face como modelo de generación de texto cuantizado, con tres variantes de precisión (W8A16, W6A16 y W4A16 con GPTQ y transformada de Hadamard) que van de 4,48 a 5,56 GB por archivo.

El modelo base, Qwen3.5-4B, es un modelo causal de 4B parámetros con arquitectura híbrida de Gated DeltaNet y atención con compuerta, ventana de contexto nativa de 262.144 tokens extensible hasta 1.010.000, y entrenamiento multimodal temprano con codificador de visión. La versión NPU40 conserva únicamente el decodificador de texto y está pensada para despliegue en hardware NPU, no en GPU convencional.

Es relevante porque demuestra el empaquetado de un modelo de 4B con contexto muy largo para aceleradores NPU especializados, pero la licencia propietaria de Xylolabs y el hecho de que el repositorio use un formato de contenedor anterior (según la propia model card, npu40-rt solo puede cargarlo tras convertir las copias) limitan su uso inmediato en producción. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Gated Attention con FFN, 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | No aplica (el paquete NPU40 contiene el decodificador de texto denso; no se indica MoE en las especificaciones del decodificador) |
| Longitud de contexto | 262.144 tokens nativa, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | W8A16 (Global8), W6A16 Hadamard+GPTQ (Global8), W4A16 mixed-W8 Hadamard+GPTQ (Global8); formato propietario n40pack |
| Idiomas soportados | en, zh, ko, multilingual (el modelo base declara 201 idiomas y dialectos) |
| Licencia | xylolabs-proprietary-1.0 para los archivos compilados; Apache 2.0 para el modelo base Qwen/Qwen3.5-4B |
| Formato de pesos | `.n40pack` (formato de contenedor propietario para NPU); no safetensors ni GGUF |

Detalles adicionales del decodificador base: dimensión oculta 2560, embedding de tokens 248.320 (padded), 32 capas, Gated DeltaNet con 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128, Gated Attention con 16 cabezas Q y 4 KV con dimensión 256, RoPE de dimensión 64, FFN de dimensión intermedia 9216, LM output de 248.320 ligado al embedding, y MTP entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El decodificador combina Gated DeltaNet, un mecanismo de atención lineal de estado recurrente, con capas de Gated Attention clásica en un patrón de 3 bloques DeltaNet por cada bloque de atención con compuerta, repetido 8 veces hasta completar 32 capas. Esta mezcla busca mayor rendimiento en inferencia de contexto largo con menor coste que una atención densa pura. El modelo base se entrenó con fusión temprana multimodal (texto y visión), con reinforcement learning escalado a entornos de millones de agentes y con MTP (multi-token prediction) entrenado en varios pasos.

No se dispone de datos concretos sobre el número de tokens de entrenamiento, la composición del dataset ni la aplicación de RLHF o DPO en la información proporcionada. La cuantización aplicada en NPU40 usa GPTQ con transformada de Hadamard en las variantes W6A16 y W4A16, y en la variante W4A16 se usa además una mezcla con capas en W8. El proceso de compilación se realiza con xylo-npu-compiler para una tarjeta NPU PCIe.

## Capacidades

- Generación de texto en inglés, chino, coreano y multilingüe (el modelo base declara cobertura de 201 idiomas y dialectos).
- Razonamiento, código, matemáticas y comprensión visual en el modelo base completo; la versión NPU40 contiene solo el decodificador de texto, por lo que la visión no está incluida en este paquete.
- Capacidad de contexto largo: 262.144 tokens nativos y extensión hasta 1.010.000.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para el paquete NPU40.
- Soporte de agentes y razonamiento multi-paso: el modelo base se entrenó con RL en entornos de agentes a gran escala, pero no hay confirmación específica para la versión NPU40.
- Modo thinking: no disponible en la información proporcionada.
- Multimodalidad (audio, visión): no incluida en este paquete; el repo solo contiene el decodificador de texto.

## Casos de uso

- Inferencia en tarjetas NPU PCIe: despliegue del decodificador de Qwen3.5-4B sobre aceleradores NPU mediante el runtime npu40-rt, aprovechando las variantes W4A16 o W6A16 para reducir el consumo de memoria a 4,48–4,52 GB.
- Procesamiento de documentos largos en entornos con NPU: la ventana de 262.144 tokens permite resumir o analizar contratos, informes o transcripciones extensas sin truncar, siempre que el runtime NPU exponga el contexto completo.
- Generación de texto multilingüe en infraestructura no GPU: para aplicaciones que necesiten inglés, chino y coreano en hardware NPU, con la cuantización W8A16 como opción de mayor precisión (5,56 GB).
- Evaluación de cuantización: comparar el impacto de las tres precisiones (W8A16, W6A16 GPTQ, W4A16 mixed-W8) sobre el mismo decodificador en tareas de generación de texto.
- Integración en pipelines de investigación sobre formatos n40pack: validar el flujo de conversión de contenedores y la carga con npu40-rt antes de pasar a producción.
- Fine-tuning o destilación no aplicable directamente: el formato compilado no es un checkpoint entrenable en Transformers, por lo que su uso se limita a inferencia.
- Búsqueda y generación con contexto medio: tareas de chat o completado con ventanas de decenas de miles de tokens donde la atención lineal reduce el coste frente a atención densa.

## Benchmarks y rendimiento

La model card del modelo base incluye una tabla comparativa (GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking, Qwen3-30BA3B-Thinking-2507, Qwen3.5-9B y Qwen3.5-4B) y una figura de resultados, pero los valores numéricos no están recogidos íntegramente en la información proporcionada. Tampoco hay benchmarks específicos de la versión NPU40 ni datos de latencia o throughput en NPU.

No se han publicado resultados de benchmarks completos en la información disponible para este paquete.

## Requisitos de hardware

- Memoria: entre 4,48 GB (W4A16 mixed-W8) y 5,56 GB (W8A16) de pesos; el repositorio completo ocupa 14,6 GB. Hay que sumar memoria para el estado de contexto, que crece con la ventana utilizada.
- GPU: no aplica; el paquete está compilado para una tarjeta NPU PCIe con xylo-npu-compiler. No cabe en GPU de consumidor en este formato.
- Despliegue: requiere el runtime npu40-rt, y según la model card las copias actuales usan un contenedor anterior que debe convertirse antes de que npu40-rt pueda cargarlas. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles.
- Alternativa en GPU: para ejecutar el modelo base en GPU convencional habría que usar el repositorio original Qwen/Qwen3.5-4B en safetensors con Transformers, vLLM, SGLang o KTransformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-NPU40 (este) | 4B | 262.144 (ext. 1.010.000) | n40pack para NPU | Propietaria Xylolabs (archivos); Apache 2.0 (base) | Repo HF con 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | 262.144 (ext. 1.010.000) | Safetensors, Transformers/vLLM/SGLang | Apache 2.0 | Repo público de Qwen |
| Qwen3.5-9B | 9B | No disponible | Safetensors | Apache 2.0 (según modelo base) | Repo público de Qwen |
| GPT-OSS-20B | 20B | No disponible | Safetensors | No disponible | Público |

No hay datos de rendimiento de la variante NPU40 para comparar numéricamente con estos modelos.

## Limitaciones y advertencias

- Licencia propietaria: los archivos compilados y los textos asociados están bajo Xylolabs Proprietary License 1.0, no Apache 2.0; el uso comercial de los archivos n40pack requiere revisar los términos de esa licencia.
- Incompatibilidad de contenedor: la propia model card advierte de que las copias actuales usan el layout anterior y npu40-rt solo las cargará tras convertirlas y reemplazarlas en el repositorio.
- Solo decodificador de texto: no incluye el codificador de visión del modelo base, por lo que las capacidades visuales de Qwen3.5-4B no están disponibles.
- Cuantización agresiva: las variantes W4A16 y W6A16 con GPTQ y Hadamard pueden degradar la calidad respecto al modelo original; no hay benchmarks publicados de la degradación en este paquete.
- Idiomas declarados limitados a en, zh, ko y multilingüe en las etiquetas del repo; el soporte real de 201 idiomas del modelo base no está verificado tras la compilación.
- Sin datos de benchmarks, latencia ni throughput para esta variante.
- Riesgo de alucinación y sesgos: propios de un modelo de 4B; no hay evaluación de sesgos en la información proporcionada.
- Estado del repositorio: 0 descargas y 0 likes; creado el 2026-12-20 y actualizado el 2026-12-31, sin validación comunitaria conocida.
- Soporte de tool calling y modo thinking no confirmados para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-NPU40
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Compilador NPU: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de cuantización GPTQ/BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
