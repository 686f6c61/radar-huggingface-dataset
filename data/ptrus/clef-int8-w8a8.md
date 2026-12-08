# ptrus/clef-int8-w8a8

## Resumen

Clef-int8-w8a8 es una cuantización comunitaria de 8 bits del modelo Cloudflare/clef, publicada por el usuario ptrus. No se trata de un lanzamiento oficial de Cloudflare. El objetivo es ofrecer una versión del modelo base que aproveche la ruta rápida de matrices de baja precisión en aceleradores cuyo camino rápido es int8, reduciendo el peso en disco de 51 GB a 31 GB. La cuantización afecta a 192 de las 256 proyecciones grandes del modelo de lenguaje (atención q/k/v, proyecciones de entrada de atención lineal y MLP gate/up/down), mientras que las 64 proyecciones de salida y el resto de tensores (embeddings, normas, LM head, torre de visión y cabeza conjunta) se mantienen en bf16 sin cambios.

El modelo base es un transformer multimodal de tipo image-text-to-text con arquitectura híbrida que combina atención estándar y atención lineal, e incorpora una torre de visión. Según la model card, el modelo tiene 27.000 millones de parámetros en total, aunque el Hub solo contabiliza unos 3.000 millones en bf16 porque no cuenta los tensores int8 almacenados en los ficheros `int8-*.safetensors`. El recuento real de safetensors reportado por el Hub es de 5.043.031.280 parámetros, correspondiente a los tensores no cuantizados.

La relevancia de esta ficha radica en que ilustra un caso de cuantización W8A8 con SmoothQuant aplicada a un modelo multimodal grande, con un esquema de ficheros no estándar que requiere motores de inferencia específicos. La model card incluye una evaluación de fidelidad frente al modelo bf16 en 12 tareas públicas, lo que permite valorar el coste de la cuantización con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal híbrido (atención estándar + atención lineal) con torre de visión; modelo base Cloudflare/clef |
| Parametros totales | 27.000 millones (según model card); 5.043.031.280 contabilizados por el Hub en safetensors (solo tensores bf16 no cuantizados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 W8A8 simétrica con SmoothQuant (alpha = 0,6); pesos int8 simétricos con una escala por canal de salida; activaciones int8 simétricas con una escala por token calculada en tiempo de ejecución |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (ficheros `int8-*.safetensors` para capas cuantizadas y `model-*.safetensors` para tensores bf16); incluye `int8_manifest.json` y `dequantize.py` |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef es un transformer multimodal de tipo image-text-to-text que combina capas de atención estándar con capas de atención lineal, e incorpora una torre de visión y una cabeza conjunta para el procesamiento conjunto de imagen y texto. La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base, que no se incluye en la información proporcionada.

La innovación técnica de esta ficha es el esquema de cuantización. Se aplica SmoothQuant con alpha = 0,6: un factor por canal de entrada `s` divide las activaciones y multiplica los pesos (`X/s · Ws == X·W`), desplazando el rango dinámico fuera de las activaciones. Los factores se obtienen de máximos de activación por canal registrados sobre un pequeño conjunto de prompts sintéticos. Cada capa cuantizada calcula `y = ((round(x · recip / a)) @ w8) · a · scale`, con `a = max|x · recip| / 127` por token. Los pesos se almacenan como int8 simétrico con una escala por canal de salida y redondeo al más cercano. El layout no es un formato estándar de `transformers`: cargarlo para inferencia int8 requiere un motor que implemente la capa descrita, y `dequantize.py` permite reconstruir un peso bf16 aproximado que reproduce el redondeo de pesos pero no el de activaciones.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un modelo de lenguaje de gran tamaño, por lo que conserva las capacidades del original tras la cuantización.
- Procesamiento multimodal image-text-to-text: la torre de visión y la cabeza conjunta se mantienen en bf16, por lo que la entrada de imágenes sigue disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados en la ficha del Hub.
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores con ruta rápida int8: el modelo está pensado para hardware cuya multiplicación matricial de baja precisión más rápida es int8; se usaría sustituyendo el checkpoint bf16 por este en el motor de inferencia que implemente el esquema de capas descrito, reduciendo el peso de 51 GB a 31 GB.
- Inferencia multimodal con restricciones de memoria: al mantener la torre de visión en bf16 y cuantizar solo las proyecciones del LM, permite servir tareas image-text-to-text en GPUs con menos VRAM que las necesarias para el modelo bf16 completo.
- Evaluación de fidelidad de cuantización: la model card publica una comparación con FP8 y NVFP4 sobre 31.275 preguntas; el checkpoint sirve como referencia para estudiar el impacto de W8A8 con SmoothQuant en modelos multimodales.
- Investigación en cuantización: los ficheros `int8_manifest.json` y `dequantize.py` permiten analizar capa a capa el redondeo de pesos y reconstruir pesos bf16 aproximados para experimentos.
- Prototipado de pipelines de clasificación y respuesta: las tareas del benchmark (ARC-Challenge, BANKING77, BoolQ, CLINC150, MMLU, When2Call) sugieren uso en clasificación de intenciones, respuesta a preguntas y selección de herramientas, con una degradación de precisión inferior a 0,1 puntos porcentuales en la mayoría de grupos.
- Servicio de atención al cliente con contexto multimodal: si el motor soporta el esquema, el modelo puede gestionar conversaciones que incluyan imágenes manteniendo el coste de memoria del LM reducido.

## Benchmarks y rendimiento

Resultados de fidelidad frente al modelo bf16, medidos sobre las 12 tareas públicas de Level5Tech/clef-quant-bench (31.275 preguntas). Un "flip" es una pregunta cuya respuesta principal difiere de la del modelo bf16.

| Modelo | Tareas (todas) flipped | Tareas (todas) accuracy | 6 tareas fáciles flipped | 6 tareas fáciles accuracy | 6 tareas difíciles flipped | 6 tareas difíciles accuracy |
|---|---|---|---|---|---|---|
| Segundo motor bf16 (ruido de fondo) | 0,50 % | -0,01 pp | 0,29 % | -0,02 pp | 0,93 % | +0,02 pp |
| FP8 (publicado) | 1,66 % | -0,11 pp | 0,94 % | -0,04 pp | 3,17 % | -0,24 pp |
| Este checkpoint (int8 W8A8) | 1,92 % | -0,07 pp | 1,15 % | -0,09 pp | 3,55 % | -0,04 pp |
| NVFP4 plano (publicado) | 4,80 % | -0,65 pp | 2,83 % | -0,52 pp | 8,94 % | -0,90 pp |

Tareas fáciles: ARC-Challenge, BANKING77, BoolQ, CLINC150, MMLU, When2Call. Tareas difíciles: ANLI R1-R3, ContractNLI, RAGTruth, SST-5. Los cambios de accuracy de este checkpoint están dentro del ruido de cero en todos los grupos; cambia más respuestas que FP8 y menos de la mitad que NVFP4 plano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 31 GB en disco frente a 51 GB del bf16; la VRAM necesaria será al menos del orden del tamaño de los pesos más el estado de activaciones y caché KV, que no se detalla en la información disponible.
- GPU recomendadas: aceleradores con ruta rápida int8 (el motivo declarado de la cuantización); no se especifican modelos concretos en la información disponible.
- ¿Cabe en GPU de consumo? No disponible; con 31 GB de pesos, no cabría en GPUs de consumo de 24 GB sin técnicas adicionales, pero no se confirma en la información proporcionada.
- Opciones de despliegue: Transformers, vLLM y SGLang no pueden cargar este repositorio tal cual; se requiere un motor que implemente la capa int8 descrita. `dequantize.py` permite obtener un modelo bf16 aproximado para usarlo en cualquier motor estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ptrus/clef-int8-w8a8 | 27.000 M (según model card) | no disponible | int8 W8A8 + SmoothQuant | Apache-2.0 | Hugging Face, requiere motor específico |
| Cloudflare/clef (base) | 27.000 M | no disponible | bf16 | Apache-2.0 | Hugging Face |
| Variante FP8 de clef (publicada en el benchmark) | no disponible | no disponible | FP8 | no disponible | referenciada en clef-quant-bench |
| Variante NVFP4 de clef (publicada en el benchmark) | no disponible | no disponible | NVFP4 | no disponible | referenciada en clef-quant-bench |

## Limitaciones y advertencias

- No es un lanzamiento oficial de Cloudflare; es una cuantización comunitaria sin garantías de soporte.
- Los cargadores estándar (Transformers, vLLM, SGLang) no pueden cargar el repositorio tal cual; requiere un motor que implemente el esquema de capas int8 descrito.
- El recuento de parámetros del Hub (unos 3.000 millones en bf16) no refleja el total real de 27.000 millones, lo que puede inducir a error al planificar recursos.
- La cuantización introduce redondeo de pesos y de activaciones; la fidelidad medida muestra un 1,92 % de respuestas cambiadas frente a bf16, con mayor impacto en tareas difíciles (3,55 %).
- `dequantize.py` reproduce el redondeo de pesos pero no el de activaciones, por lo que el modelo bf16 reconstruido no equivale exactamente al comportamiento en inferencia int8.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; aplican los del modelo base.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0, igual que el modelo base; conviene revisar `LICENSE` y `NOTICE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ptrus/clef-int8-w8a8
- Modelo base: https://huggingface.co/Cloudflare/clef
- Benchmark de cuantización: https://github.com/Level5Tech/clef-quant-bench
