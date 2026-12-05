# Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP

## Resumen

Gemma-4-E2B-Tensix-BFP4-MLP es una cuantización del modelo google/gemma-4-E2B realizada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El modelo base es la variante E2B de la familia Gemma 4 de Google, un modelo multimodal any-to-any que combina procesamiento de lenguaje con otras modalidades. Esta versión no reentrena el modelo, sino que aplica cuantización de bloque en punto flotante (block floating point, BFP) sobre las capas MLP y de atención, manteniendo el resto de pesos en bf16.

La relevancia de esta ficha radica en que es una de las pocas publicaciones que ofrece pesos cuantizados específicamente para el stack tt-metal/ttnn de Tenstorrent, lo que permite desplegar un modelo de aproximadamente 5.500 millones de parámetros en hardware NPU con un coste de memoria notablemente inferior al bf16. El repositorio incluye dos variantes, bfp4 y bfp8, con scripts de empaquetado y verificación para el dispositivo.

El modelo conserva la licencia Apache 2.0 del modelo base y se distribuye en formato safetensors, con una media de divergencia KL medida frente a bf16 de 0,03708 para bfp4 y 0,00151 para bfp8 sobre 8.176 posiciones de texto en inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) del modelo base Gemma 4; cuantizacion BFP sobre MLP y atencion |
| Parametros totales | 5.525.831.235 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (bfp4), bfloat8_b (bfp8); resto de pesos en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con index.json y quant4.json por carpeta) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del checkpoint google/gemma-4-E2B, por lo que hereda la arquitectura del modelo base: un transformer multimodal any-to-any de aproximadamente 5.500 millones de parámetros. No se ha realizado entrenamiento adicional; el proceso consiste en aplicar cuantización de bloque en punto flotante (block floating point) mediante la herramienta tensix-bfp-gptq de Xylolabs, que empaqueta los tensores en formatos bfloat4_b y bfloat8_b compatibles con tt-metal y ttnn.

La innovación técnica principal es el uso de BFP con un bloque compartido de exponente, lo que permite reducir el ancho de bits efectivo de los pesos sin perder el rango dinámico necesario para la inferencia en NPU Tensix. La variante bfp4 cuantiza las capas MLP a bfloat4_b y la atención a bfloat8_b, mientras que bfp8 cuantiza atención y MLP a bfloat8_b. El resto de pesos permanece en bf16. El repositorio incluye scripts pack_tensix.py y verify_grid.py para empaquetar y verificar el round-trip en el dispositivo.

## Capacidades

- Generación de texto y continuación de texto (el modelo es la variante pretrained, sin plantilla de chat).
- Procesamiento multimodal any-to-any heredado del modelo base Gemma 4.
- Razonamiento y matemáticas: capacidades del modelo base, no evaluadas de forma específica en esta cuantización.
- Generación de código: capacidades del modelo base, no verificadas en esta versión.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: el modelo base las posee, pero esta ficha no documenta idiomas concretos; la evaluación KL cubre inglés y coreano.
- Capacidad especial: ejecución sobre NPU Tenstorrent Tensix mediante tt-metal/ttnn, con verificación de fidelidad de pesos.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está empaquetado para ejecutarse en NPU Wormhole y Blackhole mediante ttnn, lo que permite aprovechar aceleradores de bajo consumo en lugar de GPUs convencionales.
- Inferencia con restricciones de memoria: la variante bfp4 ocupa 6,778 GB empaquetada frente a 9,29 GB en bf16, lo que facilita su carga en dispositivos con DRAM limitada.
- Investigación en cuantización BFP: los scripts pack_tensix.py y verify_grid.py permiten reproducir el empaquetado y validar la fidelidad de los pesos en el dispositivo, útil para estudiar el impacto de BFP4/BFP8 en la calidad.
- Evaluación de calidad de cuantización: la métrica de divergencia KL frente a bf16 (0,03708 en bfp4 y 0,00151 en bfp8) permite comparar el compromiso entre tamaño y fidelidad antes de desplegar.
- Prototipado de pipelines multimodales: al ser un modelo any-to-any, puede emplearse para experimentar con tareas que combinen texto y otras modalidades en entornos de investigación.
- Benchmarking de NPU: sirve como carga de trabajo de referencia para medir throughput y latencia de tt-metal/ttnn en modelos de ~5.500 millones de parámetros.

## Benchmarks y rendimiento

| Modelo / formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (MLP bfloat4_b, atencion bfloat8_b) | 6,778 | 0,03708 |
| bfp8 (atencion y MLP bfloat8_b) | 7,556 | 0,00151 |
| BF16 (google/gemma-4-E2B) | 9,29 | 0 |
| Q4_K_M (llama.cpp) | 3,428 | 0,10733 |

La KL se midió sobre 8.176 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,778 GB para bfp4 y 7,556 GB para bfp8 en formato empaquetado; el modelo en bf16 ocupa 9,29 GB.
- GPU recomendadas: no aplica de forma nativa; el modelo está pensado para NPU Tenstorrent Tensix (Wormhole, Blackhole). Puede cargarse en GPU mediante transformers con dtype bfloat16, pero la cuantización BFP solo se aprovecha en tt-metal/ttnn.
- Cabe en GPU de consumo: el checkpoint en bf16 (9,29 GB) podría cargarse en GPUs con al menos 12 GB de VRAM, aunque la cuantización BFP no se aplica fuera de Tensix.
- Opciones de despliegue: ttnn/tt-metal en NPU Tenstorrent; transformers para carga en GPU/CPU; scripts pack_tensix.py y verify_grid.py para empaquetado y verificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| gemma-4-E2B-Tensix-BFP4-MLP (este) | 5.525.831.235 | no disponible | Apache 2.0 | safetensors BFP4/BFP8 para Tensix |
| google/gemma-4-E2B (base) | ~5.500 millones | no disponible | Apache 2.0 | safetensors bf16 |
| Q4_K_M de gemma-4-E2B (llama.cpp) | ~5.500 millones | no disponible | Apache 2.0 | GGUF Q4_K_M para CPU/GPU |

La comparativa se limita al modelo base y a su cuantización Q4_K_M, únicos datos disponibles. No se dispone de información sobre modelos alternativos de otros fabricantes con los que comparar rendimiento en tareas.

## Limitaciones y advertencias

- Es la variante pretrained: no incluye plantilla de chat, por lo que no está optimizada para diálogo directo sin ajuste adicional.
- La cuantización BFP4 introduce una divergencia KL media de 0,03708 frente a bf16, superior a la de bfp8 (0,00151); puede degradar tareas sensibles a la precisión numérica.
- La evaluación de calidad se limita a inglés y coreano sobre 8.176 posiciones; no hay datos sobre otros idiomas ni sobre tareas de razonamiento o código.
- El aprovechamiento real de la cuantización requiere hardware Tenstorrent Tensix; en GPU o CPU se carga en bf16 y se pierde la ventaja de tamaño.
- No se documentan sesgos conocidos, riesgo de alucinación ni restricciones adicionales de licencia más allá de Apache 2.0.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar el NOTICE y la licencia del modelo original para uso comercial.
- El repositorio tiene 149 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4 Technical Report: https://arxiv.org/abs/2607.02770
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/LICENSE
