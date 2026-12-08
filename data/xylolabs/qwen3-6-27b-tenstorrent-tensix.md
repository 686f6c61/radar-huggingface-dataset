# Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix

## Resumen

Qwen3.6-27B-Tenstorrent-Tensix es una versión cuantizada del modelo denso Qwen/Qwen3.6-27B, adaptada específicamente para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs, que publica los pesos en dos carpetas independientes según el formato de cuantización: BFP4 (bfloat4_b) y BFP8 (bfloat8_b), ambas basadas en block floating point y empaquetadas con ttnn para su uso directo con el stack tt-metal y tt-forge.

El modelo base es un transformer denso de 27 000 millones de parámetros orientado a generación de código de nivel insignia, con capacidades multimodales (pipeline image-text-to-text) y una arquitectura que incluye capas DeltaNet además de atención y MLP convencionales. La cuantización de Xylolabs reduce el peso empaquetado a 18,8 GB en BFP4 y 31,0 GB en BFP8, frente a los 104,3 GB del repositorio completo, manteniendo el resto de tensores en bf16.

La relevancia de esta ficha es doble: por un lado, demuestra la viabilidad de desplegar un modelo de 27B en hardware no-GPU (NPU de Tenstorrent) con pérdida de calidad medida y documentada; por otro, establece un protocolo de validación reproducible mediante divergencia KL sobre 16 240 posiciones de texto en inglés y coreano, con un límite de 1,5 veces la referencia Q4_K_M.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas DeltaNet (según model card del base: Qwen3.6-27B) |
| Parámetros totales | 27 000 millones (modelo base Qwen3.6-27B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) sobre atención, DeltaNet y MLP; resto en bf16 |
| Idiomas soportados | No disponible en la información proporcionada (la validación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con índices de cuantización quant4.json / quant8.json y scripts pack_tensix.py, verify_grid.py) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-27B es un transformer denso de 27B parámetros que, según la model card del autor del quant, incorpora capas DeltaNet junto con atención y MLP estándar. La cuantización de Xylolabs se aplica exclusivamente a los tensores de atención, DeltaNet y MLP en formato block floating point (bfloat4_b o bfloat8_b), dejando el resto de pesos en bf16. El empaquetado se realiza con ttnn y se valida mediante un round-trip a torch para garantizar que los valores empaquetados coinciden con los originales.

No se detalla en la información disponible el volumen de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable de esta publicación es el pipeline de cuantización BFP específico para Tensix, con verificación de fidelidad mediante KL divergence sobre 16 240 posiciones (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, y con un umbral de aceptación de 1,5 veces la KL del formato Q4_K_M de referencia.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.6-27B.
- Generación de código de nivel insignia (el modelo base se presenta como "Flagship-Level Coding in a 27B Dense Model").
- Procesamiento multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Soporte de plantilla de chat (chat template) para conversaciones multi-turno.
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante ttnn y tt-metal.
- Compatibilidad con transformers estándar para inferencia en GPU/CPU usando dtype bfloat16.
- Soporte multilingüe: validado en inglés y coreano; resto de idiomas no confirmado en la información disponible.
- Tool calling, function calling y modo thinking: no confirmados en la información proporcionada.

## Casos de uso

- Despliegue en clústeres con aceleradores Tenstorrent: el formato BFP4 permite cargar un modelo de 27B en 18,8 GB empaquetados sobre NPUs Wormhole o Blackhole, habilitando inferencia de código y texto sin depender de GPUs NVIDIA.
- Generación de código en pipelines internos: al heredar las capacidades de codificación del base Qwen3.6-27B, puede integrarse en flujos de autocompletado y revisión de código sobre infraestructura Tenstorrent.
- Asistentes conversacionales multi-turno: la plantilla de chat y el soporte de contexto del modelo base permiten gestionar diálogos con historial, siempre que se valide la longitud de contexto real en el despliegue.
- Evaluación comparativa de cuantizaciones: la métrica de KL divergence publicada (0,03097 para BFP4 y 0,00081 para BFP8) permite a los equipos elegir el formato según el compromiso calidad/memoria.
- Investigación en cuantización block floating point: los scripts pack_tensix.py y verify_grid.py sirven como referencia reproducible para empaquetar otros modelos en Tensix.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text del base sugiere aplicaciones de OCR o VQA, aunque la información disponible no detalla el módulo de visión.
- Validación de fidelidad en producción: el protocolo KL sobre WikiText-2 e inglés/coreano puede replicarse como test de regresión antes de actualizar pesos en un servicio.

## Benchmarks y rendimiento

| Formato | Tamaño empaquetado (GB) | KL media vs BF16 | Notas |
|---|---|---|---|
| BFP4 | 18,788 | 0,03097 | Atención, DeltaNet y MLP en bfloat4_b; resto bf16 |
| BFP8 | 30,963 | 0,00081 | Atención, DeltaNet y MLP en bfloat8_b; resto bf16 |

La KL se mide sobre 16 240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat, con un límite de 1,5 veces la KL del formato Q4_K_M de referencia. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 18,8 GB empaquetados en BFP4 y 31,0 GB en BFP8; el repositorio completo ocupa 104,3 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole) con el stack tt-metal (versión v0.81.1 citada en la model card) y ttnn.
- GPU de consumo: no es el objetivo del quant, pero los pesos pueden cargarse en transformers con dtype bfloat16; un modelo de 27B en bf16 requiere aproximadamente 54 GB, por lo que no cabe en GPUs de consumo de 24 GB sin cuantización adicional.
- GPU recomendadas para la ruta transformers: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Opciones de despliegue: ttnn/tt-metal sobre Tensix; transformers con device_map="auto" para la ruta GPU/CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix | 27B denso | No disponible | BFP4/BFP8 para Tensix; safetensors | Apache 2.0 | Hugging Face (147 descargas) |
| Qwen/Qwen3.6-27B (base) | 27B denso | No disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M (citada como baseline KL) | No disponible | No disponible | GGUF Q4_K_M | No disponible | No disponible |

La comparativa se limita a estos tres elementos porque la información proporcionada no incluye otros modelos cuantizados para Tensix ni resultados de benchmarks de tareas que permitan una comparación cuantitativa adicional.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una KL media de 0,03097 frente a BF16, superior a la de BFP8 (0,00081); para tareas sensibles a la precisión conviene usar BFP8 o validar con el protocolo KL.
- La validación KL solo cubre inglés y coreano; el comportamiento en castellano u otros idiomas no está verificado en la información disponible.
- El modelo está diseñado para NPUs Tenstorrent; fuera de ese hardware pierde la ventaja de empaquetado y requiere la ruta transformers en bf16.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de seguridad específicas para esta versión cuantizada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE por los cambios introducidos respecto al base.
- La longitud de contexto efectiva no se detalla en la información proporcionada; debe confirmarse antes de usos con documentos largos.
- El repositorio tiene 0 likes y 147 descargas, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Blog del modelo base: https://qwen.ai/blog?id=qwen3.6-27b
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
