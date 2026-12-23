# xv0y5ncu/Gemma-4-E4B-it-GLQ-6bpw

## Resumen

Gemma-4-E4B-it-GLQ-6bpw es una cuantización de 6 bits por peso (6.0 bpw uniforme) del modelo instructivo google/gemma-4-E4B-it, publicada por el usuario xv0y5ncu. El modelo base es un transformer de la familia Gemma 4 de Google, orientado a generación de texto conversacional con modo de razonamiento explícito (etiquetas think), y el derivado aplica la técnica GLQ (Golay-Leech Quantization) para reducir el tamaño de los pesos a 7,06 GB, un 2,11× menos que en bf16.

La relevancia de esta ficha radica en que permite ejecutar un modelo Gemma 4 de aproximadamente 3.790 millones de parámetros con una huella de memoria notablemente reducida y sin pérdida apreciable de calidad en tareas de razonamiento matemático: el autor reporta un 92 % de acierto en GSM8K (límite 50, chat+thinking, strict-match) frente al 86 % del bf16 de referencia. Es, por tanto, una opción interesante para despliegues con VRAM limitada que necesiten el modo thinking del modelo original.

La cuantización emplea una retícula E8 con códigos de 65.536 entradas en bloques de 8 dimensiones, rotación Hadamard aleatorizada (RHT) y retroalimentación LDLQ, técnicas propias de la herramienta GLQ del autor. El modelo está pensado para uso con transformers (con el paquete glq) y con vLLM, y hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles internos no disponibles) |
| Parametros totales | 3.788.507.722 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GLQ 6.0 bpw uniforme (retícula E8, RHT, LDLQ, cuantización residual en capas de ≥3 bpw) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 (licencia Gemma; enlace: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (requiere el paquete glq y kernel CUDA personalizado) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B-it es un transformer de la familia Gemma 4 de Google; la información disponible no detalla el número de capas, cabezas de atención, dimensión de embedding ni el volumen o composición de los datos de entrenamiento, ni si se aplicaron fases de RLHF o DPO. Sí se indica que el modelo base es instructivo ("-it") y que admite un modo de razonamiento con etiquetas think activable mediante `enable_thinking=True` en la plantilla de chat.

La innovación técnica de este derivado es la cuantización GLQ, aplicada sobre los pesos bf16 originales. El esquema combina: un libro de códigos de retícula E8 con 65.536 entradas sobre bloques de 8 dimensiones; una transformada de Hadamard aleatorizada (RHT) para rotar entradas y salidas; retroalimentación LDLQ (descomposición LDL por bloques) durante la codificación; cuantización residual en N etapas para capas de ≥3 bpw; y asignación de precisión mixta mediante un proxy de sensibilidad derivado de la traza del hessiano cuando corresponde. El resultado es un promedio de 6,0 bpw uniforme con 7,06 GB de pesos. El autor advierte que el modo thinking de las variantes cuantizadas puede requerir un presupuesto de generación mayor que el bf16 (recomienda 8.192-16.384 tokens nuevos para 4-6 bpw) para converger a la respuesta final; con presupuesto suficiente, la calidad en GSM8K queda dentro del error estándar del bf16.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat integrada.
- Modo de razonamiento explícito (etiquetas think) activable con `enable_thinking=True`, orientado a problemas matemáticos y de varios pasos.
- Razonamiento matemático: el autor reporta 92 % en GSM8K (límite 50, chat+thinking, strict-match) frente al 86 % del bf16.
- Capacidad multilingüe limitada: la model card solo declara inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, a través del modo thinking; no se documentan capacidades de agente.
- Capacidades de visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Razonamiento matemático en producción con recursos limitados: el modelo resuelve problemas aritméticos y de varios pasos activando `enable_thinking=True` con un presupuesto de 8.192-16.384 tokens nuevos; su rendimiento en GSM8K (92 %) supera al del bf16 de referencia, por lo que es adecuado para tutores o asistentes de cálculo en inglés.
- Despliegue en GPU de consumo: con 7,06 GB de pesos, el modelo cabe en tarjetas de 12-16 GB de VRAM (por ejemplo, RTX 4090 o RTX 4080) dejando margen para la caché KV, algo inviable para el bf16 del mismo modelo.
- Asistente conversacional en inglés: la plantilla de chat y el pipeline `text-generation` permiten integrarlo en aplicaciones de chat multi-turno; la ausencia de datos de contexto impide confirmar ventanas largas.
- Servicio de inferencia con vLLM: el paquete `glq[vllm]` y la integración con transformers permiten servir el modelo con batching continuo en entornos con `transformers>=5.13.1,<5.15` y vLLM 0.27.1 (verificado por el autor).
- Evaluación de técnicas de cuantización: investigadores que comparen esquemas de cuantización extrema (retículas E8, RHT, LDLQ) pueden usar este checkpoint como referencia reproducible frente al bf16 en tareas de razonamiento.
- Prototipado en estaciones de trabajo sin GPU de datacenter: al reducir la huella a 7,06 GB, el modelo se puede cargar en `device_map="cuda"` con `dtype=torch.bfloat16` en hardware modesto, útil para pruebas de concepto de asistentes con modo thinking.

## Benchmarks y rendimiento

| Benchmark | Gemma-4-E4B-it-GLQ-6bpw | google/gemma-4-E4B-it (bf16) |
|---|---|---|
| GSM8K (limit=50, chat+thinking, strict-match) | 92 % | 86 % |

No se han publicado resultados de benchmarks adicionales en la información disponible. El autor indica que, con presupuesto de generación suficiente, todas las variantes GLQ convergen dentro del error estándar del bf16 en GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,06 GB de pesos en 6,0 bpw; con `dtype=torch.bfloat16` para activaciones y caché KV se estima un consumo total de entre 9 y 12 GB, dependiendo de la longitud de contexto (dato no confirmado en la model card).
- GPU recomendadas: no se especifican modelos concretos; el autor verifica funcionamiento con vLLM 0.27.1 y CUDA 12.x.
- GPU de consumo: cabe en tarjetas de 12-16 GB (RTX 4090, RTX 4080) y previsiblemente en GPUs de 16 GB; no se confirma compatibilidad con tarjetas de 8 GB.
- Opciones de despliegue: transformers (≥5.0, con pin `<5.15` y ≥5.13.1 para vLLM) + paquete `glq`; vLLM mediante `pip install 'glq[vllm]'`. No se mencionan llama.cpp, Ollama ni TGI.
- Kernel CUDA personalizado: se compila JIT en el primer uso (~30 s); requiere `torch>=2.0` y CUDA 12.x.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (strict-match) | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-GLQ-6bpw | 3.788.507.722 | no disponible | 92 % | Apache 2.0 (Gemma) | safetensors + glq |
| google/gemma-4-E4B-it (bf16) | no disponible (base del anterior) | no disponible | 86 % | Gemma | safetensors |
| Otras variantes GLQ del mismo base (8bpw, 7bpw, 4bpw, 5bpw mix) | no disponible | no disponible | dentro del error estándar del bf16 según el autor | Apache 2.0 (Gemma) | safetensors + glq |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- La cuantización a 6 bpw puede degradar tareas distintas de GSM8K; solo se reporta ese benchmark.
- El modo thinking requiere un presupuesto de generación mayor que el bf16 (8.192-16.384 tokens nuevos); con un presupuesto insuficiente el modelo puede truncar el razonamiento y omitir la respuesta final.
- Incompatibilidad conocida con transformers 5.15.0 o superior: el cambio a configuración por capa hace fallar `config.head_dim` y vLLM muere antes de cargar pesos; se recomienda fijar `transformers>=5.13.1,<5.15`. El fallo no es específico de GLQ (afecta también al bf16).
- El harness `lm-evaluation-harness` no expone `enable_thinking=True` en `apply_chat_template`; requiere un parche manual del tokenizador para evaluar en modo thinking.
- Dependencia de un kernel CUDA JIT y del paquete `glq` de terceros (repositorio de cnygaard), lo que añade una dependencia externa al pipeline de producción.
- Riesgo de alucinación inherente a los modelos de lenguaje: no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La model card declara simultáneamente `license: apache-2.0` y `license: gemma`; conviene revisar los términos de Gemma 4 antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/Gemma-4-E4B-it-GLQ-6bpw
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio GLQ: https://github.com/cnygaard/glq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
