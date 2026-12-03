# x1250x/Inkling-2-Mini-NVFP4-GGUF

## Resumen

Inkling-2-Mini-NVFP4-GGUF es una cuantización GGUF publicada por el usuario x1250x a partir del modelo multimodal thinkingmachines/Inkling-2-Mini. Se trata de una mezcla de expertos (MoE) de 26.070.390.272 parámetros totales con 128 expertos y 8 activos, orientada a tareas image-text-to-text. El checkpoint original almacena los expertos en NVFP4, un formato que ggml no puede representar de forma nativa, y esta receta preserva esos tensores byte a byte mientras cuantiza el tronco a Q8_0 y el embedding a BF16.

La relevancia de esta publicación es doble. Por un lado, ofrece un GGUF que conserva la precisión original de los expertos en lugar de recuantizarlos a K-quant o I-quant, algo que las diez variantes publicadas por Unsloth no hacen. Por otro, documenta con detalle la receta de conversión, la verificación tensor por tensor y la medición de divergencia KL, lo que facilita reproducir el proceso.

El modelo declara un contexto nativo de 1.048.576 tokens, capacidades de visión, razonamiento y tool calling, y licencia Apache 2.0. El repo ocupa 18,6 GB y contiene el GGUF del tronco, el proyector de visión en F16 y un archivo de sumas de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 128 expertos con 8 activos |
| Parametros totales | 26.070.390.272 |
| Parametros activos | 8 de 128 expertos (proporcion no disponible en detalle) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo declarado) |
| Tipos de cuantizacion | Tronco Q8_0, expertos NVFP4, token embedding BF16, proyector de visión F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 18,6 GB |
| Archivo principal | Inkling-2-Mini-NVFP4-Q8_0.gguf (18.005.552.096 bytes) |
| Proyector de visión | mmproj-F16.gguf (639.348.160 bytes) |
| Modelo base | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos con 128 expertos por capa y 8 activos por token, según la model card del GGUF. El checkpoint original almacena los expertos en NVFP4, un formato de coma flotante de 4 bits con escala por bloque, mientras que el resto de pesos se distribuye entre BF16 y otras precisiones. La receta de cuantización deja intactos 40 tensores de expertos NVFP4 (el 67 % del archivo) y lleva el tronco a Q8_0 y el token embedding a BF16.

El proceso de conversión se realizó con `llama-quantize --allow-requantize --token-embedding-type bf16 --output-tensor-type Q8_0 --tensor-type 'blk\.([0-9]|1[0-9])\.ffn_(gate_up|down)_exps=nvfp4'` partiendo de una fuente en BF16, con una compuerta de comparación byte a byte de los tensores conservados. La divergencia KL frente a la fuente se midió en tres modos: prefill, mat-vec del decode y prefill partido. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento multi-paso (el modelo base declara capacidades de razonamiento).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión incluido.
- Tool calling y function calling, según la model card.
- Capacidades de agente y razonamiento encadenado.
- Contexto muy largo: hasta 1.048.576 tokens nativos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Análisis de documentos extensos con imágenes: el contexto de 1.048.576 tokens permite procesar manuales técnicos, informes o expedientes completos con figuras intercaladas en una sola pasada, sin fragmentar el contenido.
- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de pantalla o fotos de productos, combinando visión y contexto largo para resolver incidencias.
- Automatización de agentes con tool calling: integrado en un orquestador que exponga funciones (consulta de bases de datos, APIs internas), el modelo puede planificar y ejecutar cadenas de llamadas gracias a su soporte declarado de function calling.
- Extracción de información de facturas y formularios escaneados: el pipeline image-text-to-text permite transcribir y estructurar datos de documentos, con el tronco en 8 bits para reducir el coste de memoria frente a BF16.
- Asistente de código sobre repositorios grandes: con contexto de un millón de tokens, puede recibir varios archivos y el historial de cambios para responder preguntas o proponer parches, siempre que el fork de llama.cpp con soporte NVFP4 esté desplegado.
- Investigación sobre cuantización: el repo sirve como referencia reproducible para estudiar el impacto de preservar expertos en NVFP4 frente a recuantizarlos, gracias a la receta documentada y a la medición de divergencia KL.
- Procesamiento por lotes en local con llama.cpp: al caber en 18 GB de pesos, es viable en estaciones de trabajo con GPU de 24 GB o en configuraciones con offload parcial a CPU, útil para prototipos sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la medición de divergencia KL contra la fuente en tres modos (prefill, mat-vec del decode y prefill partido), sin cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal pesa 18,0 GB; con overhead de contexto y caché KV, se recomienda un mínimo de 24 GB de VRAM para el modelo completo en GPU.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB o RTX 4090 24 GB (esta última al límite, con contexto reducido).
- Cabe en GPU de consumo: sí, en RTX 3090/4090 de 24 GB con contexto moderado; para aprovechar el contexto de 1M tokens harán falta GPUs de mayor memoria o offload.
- Opciones de despliegue: llama.cpp con un fork que soporte kernels NVFP4 (MMQ cooperativo); el `master` de upstream rechaza o degrada estos tensores según la model card. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion de expertos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| x1250x/Inkling-2-Mini-NVFP4-GGUF | 26,07 B (MoE, 8/128 activos) | 1.048.576 | NVFP4 preservado | Apache 2.0 | GGUF en Hub, requiere fork de llama.cpp |
| unsloth/Inkling-2-Mini-GGUF | 26,07 B (MoE, 8/128 activos) | 1.048.576 | K-quant/I-quant (UD-IQ1_M a UD-Q8_K_XL) | Apache 2.0 | GGUF en Hub, compatible con llama.cpp estándar |
| thinkingmachines/Inkling-2-Mini | 26,07 B (MoE, 8/128 activos) | 1.048.576 | NVFP4 original | Apache 2.0 | Checkpoint base en Hub |

La diferencia principal frente a la variante de Unsloth es la preservación de los expertos en NVFP4, que evita la recuantización de dos tercios del archivo. El coste es la dependencia de un fork de llama.cpp no estándar.

## Limitaciones y advertencias

- Requiere un fork de llama.cpp con soporte de kernels NVFP4; el `master` de upstream rechaza o degrada los tensores, lo que rompe la portabilidad del despliegue.
- El autor no publica cifras de benchmarks ni evaluaciones de calidad; solo mediciones de divergencia KL sin valores numéricos en el texto disponible.
- Los idiomas soportados no están documentados, lo que impide garantizar cobertura multilingüe en producción.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- El contexto de 1.048.576 tokens es el nativo declarado, pero su uso efectivo depende de la memoria disponible y del backend; no se documenta el rendimiento a esa longitud.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de desplegar.
- El repo tiene 521 descargas y 0 likes en el momento de la consulta, con un único autor y sin revisión comunitaria amplia; tratar como artefacto experimental.
- El proyector de visión se copia verbatim de Unsloth, por lo que su comportamiento depende de esa fuente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/x1250x/Inkling-2-Mini-NVFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
