# Zihant0513/SlimKV-Llama3.1-8B-r8

## Resumen

SlimKV-Llama3.1-8B-r8 es una variante del modelo meta-llama/Llama-3.1-8B-Instruct en la que se ha aplicado la técnica de compresión de caché KV denominada SlimKV, descrita en el artículo arXiv:2610.02953. El modelo lo publica el usuario Zihant0513 como parte de la colección SlimKV, y su propósito es reducir el coste de memoria de la caché KV durante la inferencia sin reentrenar el modelo desde cero: los pesos derivan del checkpoint instruct de Llama 3.1 y conservan la arquitectura transformer original de 8.609.079.296 parámetros.

La innovación no está en el transformer en sí, sino en el mecanismo de atención sobre memoria comprimida: SlimKV comprime conjuntamente la dimensión de token y la dimensión de feature de la caché KV, y en esta variante concreta (sufijo r8) se aplica una compresión de feature de 8× sobre las representaciones KV de tipo beacon, equivalente a SlimKV-f8 en el artículo. La compresión en la dimensión de token se configura aparte mediante el intervalo de beacon, de modo que el factor total nominal es el producto de ambos.

Es relevante para quienes trabajan en despliegue de LLM con contextos largos y presupuesto de VRAM ajustado, porque ataca uno de los cuellos de botella clásicos de la inferencia autorregresiva. Ahora bien, es un artefacto de investigación: requiere la implementación de inferencia propia de SlimKV, no se ha verificado su carga con Transformers sin modificar, y el código se distribuye por separado bajo licencia NTU de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con compresion de cache KV SlimKV (atencion latente sobre memoria beacon, sin reconstruccion) |
| Parametros totales | 8.609.079.296 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.1-8B-Instruct; la model card no la especifica) |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | en |
| Licencia | llama3.1 (Llama 3.1 Community License + Acceptable Use Policy); el codigo SlimKV es aparte, licencia NTU no comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8.609 millones de parámetros con atención causal estándar. Sobre esa base, la variante SlimKV modifica el tratamiento de la caché KV: comprime de forma conjunta la dimensión de token y la de feature, aplica compresión de bajo rango a la rama beacon y realiza atención en espacio latente sobre la memoria beacon durante la decodificación, sin paso de reconstrucción. Los rangos latentes por capa se asignan de forma adaptativa bajo un presupuesto global de features (sección 3.3 del artículo).

En esta variante r8 el factor de compresión de feature es 8× (SlimKV-f8 en el artículo). El factor de token se controla con el intervalo de beacon y no está fijado en el repositorio; el factor total nominal es el producto de ambos (por ejemplo, t4f2, t2f4, t8f2, t4f4, etc.). La model card advierte que la reducción real de memoria depende también de la cola de tokens crudos a dimensión completa y de los sinks, por lo que el factor nominal no equivale al ahorro efectivo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales; los pesos derivan del checkpoint instruct de Meta y la model card no documenta un proceso de ajuste propio más allá de la modificación del mecanismo de caché.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama-3.1-8B-Instruct.
- Razonamiento de propósito general e instrucciones multi-turno propias del checkpoint instruct.
- Generación de código y matemáticas a nivel del modelo base (no se documentan evaluaciones específicas para esta variante).
- Compresión de caché KV en dos ejes (token y feature) con atención latente sin reconstrucción sobre la memoria beacon.
- Factor de compresión de feature fijo en 8×; factor de token configurable mediante el intervalo de beacon.
- Asignación adaptativa de rangos latentes por capa bajo un presupuesto global de features.
- Soporte de tool calling y function calling: no disponible de forma verificada en esta variante.
- Capacidades multimodales, de audio o de visión: no disponibles.
- Modo thinking explícito: no disponible.

## Casos de uso

- Investigación sobre compresión de caché KV: el modelo sirve como artefacto reproducible para medir la degradación de calidad al aplicar 8× de compresión de feature sobre un Llama 3.1-8B Instruct, comparando contra el checkpoint original.
- Despliegue con VRAM limitada en contextos largos: al comprimir la memoria histórica de la caché, permite sostener conversaciones o documentos largos en GPUs donde el checkpoint original agotaría memoria, siempre que se use la implementación SlimKV.
- Evaluación de mecanismos de atención latente: útil para estudiar atención sin reconstrucción sobre memoria comprimida y su impacto en perplejidad y en tareas de razonamiento.
- Prototipado de asistentes conversacionales en inglés: el modelo conserva el comportamiento instruct del base y puede usarse en demos de chat multi-turno con la ventaja de menor huella de caché.
- Ajuste fino de investigación: al ser safetensors compatibles con la arquitectura Llama, puede servir de punto de partida para experimentos de fine-tuning que midan la interacción entre compresión de caché y adaptación.
- Benchmarking de infraestructura de inferencia: comparar latencia y throughput entre el checkpoint original y esta variante bajo el mismo hardware para cuantificar el ahorro real de memoria.
- Estudio de asignación de rangos por capa: analizar cómo el presupuesto global de features se reparte entre capas y qué capas concentran la pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de perplejidad para esta variante, y remite al artículo para las definiciones de compresión, no para resultados de este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un Llama 3.1-8B en fp16 requiere del orden de 16 GB solo para pesos; en esta variante los pesos siguen siendo 8.609 millones de parámetros, por lo que el ahorro proviene de la caché KV, no de los pesos.
- GPU recomendadas: no disponibles en la documentación. Por tamaño de pesos, encaja en GPUs de 24 GB o más (RTX 4090, L40S, A100 40 GB, H100) para fp16, sin contar la caché.
- Cabe en GPU de consumo: probable en RTX 4090 (24 GB) con fp16 si la caché comprimida se mantiene pequeña; no confirmado por el autor.
- Opciones de despliegue: requiere la implementación de inferencia de SlimKV (https://github.com/ntuliuteam/SlimKV). No se ha verificado la carga con Transformers sin modificar; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compresion de cache KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlimKV-Llama3.1-8B-r8 | 8.609 M | no disponible | 8× feature (token configurable) | llama3.1 + codigo NTU no comercial | Hugging Face, requiere runtime propio |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 128K (segun model card de Meta) | ninguna | llama3.1 | Hugging Face, amplio soporte |
| Variantes SlimKV r2 / r4 | 8.609 M | no disponible | 2× / 4× feature | llama3.1 + codigo NTU no comercial | Hugging Face, misma coleccion |

La comparación con el checkpoint original de Meta se basa en datos públicos del modelo base; los datos de contexto de esta variante no están confirmados por el autor.

## Limitaciones y advertencias

- Es un artefacto de investigación: la model card indica que no se ha verificado la carga con Transformers sin modificar y que se necesita la implementación SlimKV.
- El código SlimKV se distribuye bajo licencia NTU de uso no comercial, lo que limita el uso comercial aunque los pesos estén bajo Llama 3.1 Community License.
- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- La compresión de feature de 8× puede degradar la calidad en tareas sensibles a detalles finos; no hay benchmarks publicados que lo cuantifiquen.
- El factor de compresión total nominal (token × feature) no equivale al ahorro real de memoria por la cola de tokens crudos y los sinks.
- Riesgo de alucinación heredado del modelo base instruct; no se documenta mitigación adicional.
- Sesgos conocidos: no documentados específicamente para esta variante; se heredan los del checkpoint Llama 3.1.
- Longitud de contexto efectiva no especificada en la model card.
- Repositorio con muy poca tracción (112 descargas, 0 likes) y sin verificación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Zihant0513/SlimKV-Llama3.1-8B-r8
- Colección SlimKV: https://huggingface.co/collections/Zihant0513/slimkv-6ad04fca65b3da5fceae5a21
- Artículo: https://arxiv.org/abs/2610.02953
- Código SlimKV: https://github.com/ntuliuteam/SlimKV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
