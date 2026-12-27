# ThakiCloud/Qwen3.8-27B-W4A16-GPTQ

## Resumen
Qwen3.8-27B-W4A16-GPTQ es una version cuantizada a 4 bits (W4A16, GPTQ) del modelo Qwen/Qwen3.8-27B, publicada por ThakiCloud. El checkpoint ocupa 18,57 GB en disco y pesa 5,43 bits por peso sobre los 27,36 B de parametros que incluye (el cabezal de prediccion multi-token de 0,42 B del original no se distribuye). Se presenta como la alternativa mas compacta del modelo base para tarjetas de 32 GB, donde una build NVFP4 de 30,14 GB no deja espacio para la cache KV.

El modelo base es un VL hibrido (64 capas: 16 de atencion completa y 48 de atencion lineal GDN) con torre de vision. La cuantizacion int4 con grupo 128 se aplica solo a las capas lineales del modelo de lenguaje; embeddings, `lm_head`, torre de vision y parametros no lineales pequenos permanecen en BF16, lo que explica que el archivo pese 18,59 GB en lugar de los ~13,5 GB del calculo naif. La ficha incluye un aviso notable sobre no reproducibilidad del pipeline GPTQ en comportamiento de abstención, con diferencias de hasta 27 pp entre dos builds de la misma receta.

Su relevancia actual radica en que llena un hueco de despliegue concreto (32 GB) a costa de rendimiento: es 3,52 veces mas lento que la build NVFP4 en un B200 (1.022,8 frente a 3.597,9 tok/s) y con TTFT 5,1 veces peor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida VL: transformer con 64 capas (16 atencion completa + 48 atencion lineal GDN), torre de vision, modelo base qwen3_5 |
| Parametros totales | 27,36 B en el checkpoint distribuido (27,78 B en el modelo base, sin el cabezal MTP de 0,42 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (nota: KV de 64 KiB/token sobre las 16 capas de atencion completa; `--kv-cache-dtype fp8` la reduce a la mitad y duplica la pool KV, 1,95x) |
| Tipos de cuantizacion | GPTQ W4A16, pack-quantized, grupo 128, int4 simetrico, `actorder: static`, `dampening_frac: 0.01` |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors); repo de 18,6 GB, pesos de 18.568.390.152 bytes |

## Arquitectura y entrenamiento
El checkpoint es una cuantizacion del modelo Qwen/Qwen3.8-27B realizada con `llmcompressor`. Las capas lineales del modelo de lenguaje se cuantizan a int4 simetrico por grupos de 128; se excluyen explicitamente de la cuantizacion `lm_head`, las capas que casan con `.*embed_tokens.*`, `.*vision.*` y `.*visual.*`, ademas de normas y otros parametros no lineales pequenos. El modelo base es hibrido: de sus 64 capas, 16 usan atencion completa y 48 usan atencion lineal (GDN), por lo que el estado recurrente y el proyecto de vision mantienen precision BF16. El calibrado se realizo con 1.024 muestras de 2.048 tokens y el proceso completo tardo aproximadamente 38 minutos en una sola GPU.

La model card documenta un problema de reproducibilidad del pipeline: al repetir la misma receta con idénticos ajustes y calibrado, dos builds difirieron en tasa de fabricacion en tareas RAG con informacion ausente (9,17% frente a 36,25%, con n=240, diferencia de 27,08 pp, 7,5 sigma). La precision de extraccion fue mayor en la build de 36%, por lo que un control basado solo en exactitud no detectaria el fallo. El autor recomienda, si la abstención es critica, usar un artefacto congelado de terceros o evaluar el archivo concreto que se vaya a desplegar.

## Capacidades
- Generacion de texto conversacional multi-turno en inglés y coreano.
- Entrada de imagen y texto (`image-text-to-text`), gracias a la torre de vision que permanece en BF16.
- Razonamiento matematico sobre problemas tipo GSM8K, con los resultados documentados en la tabla de calidad.
- Respuesta concreta con extraccion flexible, aunque con el caveat de formato en modo estricto.
- Soporte limitado de contexto disperso: solo 16 capas de atencion completa contribuyen a la cache KV.
- No con herramientas declaradas por el autor: no se documenta tool calling, function calling ni soporte de agentes.
- No se documenta modo de pensamiento ni entrada de audio.
- No se documenta decodificacion especulativa ni otras tecnicas de aceleracion mas alla del kernel Marlin para dequantizacion.

## Casos de uso
- Despliegue en tarjetas de 32 GB con torre de vision: el checkpoint de 18,59 GB deja espacio para cache KV, mientras que la build NVFP4 de 30,14 GB no lo deja; adecuado cuando el presupuesto de VRAM es el factor limitante.
- Servicio de chat conversacional en inglés y coreano: el modelo conserva capacidad multilingue del base y la cuantizacion int4 no degrada de forma distinguible en las tareas medidas en formato flexible.
- Tareas con imagen y texto (lectura de documentos, descripcion y respuesta a pregunta sobre imagenes): la torre de vision no se cuantiza, por lo que mantiene precision BF16.
- Experimentos de investigacion sobre cuantizacion: el checkpoint sirve como referencia reproducible del pipeline de ThakiCloud y el conjuto de datos del ruido de reconstruccion permite analizar la variabilidad entre builds.
- Evaluacion de compromisos de despliegue (velocidad frente a memoria): util para decidir entre esta W4A16 y la NVFP4 segun la tarjeta disponible (32 GB frente a 96 GB).
- Prototipos offline con GPU de 32 GB: dado que no requiere vLLM para funcionar (tags de transformers y safetensors), sirve para pruebas con la libreria `transformers`.
- No recomendado para pipelines con requisito estricto de abstención (RAG con respuesta a partir de documentos): la tasa de fabricacion medida es de 9,17% en una build y 36,25% en la otra.

## Benchmarks y rendimiento
GSM8K, conjunto completo de 1.319 items, decodificacion greedy, vLLM 0.27.1 y lm-eval 0.4.12, con misma configuracion de servicio y distinta ruta de modelo (con la correccion del autor de que bf16 y esta build provienen de ejecuciones diferentes: 31-08-2026 la primera, 30-08-2026 la segunda).

| Modelo | en strict | en flexible | ko strict | ko flexible |
|---|---|---|---|---|
| bf16 (base) | 0.5421 | 0.5481 | 0.6171 | 0.6353 |
| Esta build | 0.5155 | 0.5603 | 0.5785 | 0.6505 |
| INT4 de terceros | - | - | - | - |

Diferencia frente a bf16 en extraccion flexible: +2,28 pp (en) y +1,52 pp (ko). Frente a la build INT4 de terceros: +0,76 pp (en) y +0,08 pp (ko). El autor indica que, en estas tareas, las tres variantes no son distinguibles. Una tercera ejecucion del brazo bf16 dio 0.5542 / 0.5550 / 0.6149 / 0.6315, con ~1,2 pp de diferencia frente a la fila bf16 de la tabla.

Ruido de reconstruccion documentado (dos builds de la misma receta):

| Tarea | Metrica | Brecha entre builds |
|---|---|---|
| GSM8K (en) | strict | 3,56 pp |
| GSM8K (en) | flexible | 2,27 pp |
| GSM8K (ko) | strict / flexible | 2,13 pp / 1,37 pp |
| RAG, informacion ausente | tasa de fabricacion | 27,08 pp (7,5 sigma) |

Throughput en un B200, misma configuracion de servicio, 2.048 entrada / 256 salida:

| Build | Techo (tok/s) | TTFT | Tamano |
|---|---|---|---|
| NVFP4 | 3.597,9 | 2,09 s | 30,14 GB |
| Esta (W4A16, Marlin) | 1.022,8 | 10,66 s | 18,59 GB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el checkpoint ocupa 18,59 GB en disco y 18.568.390.152 bytes; en inferencia con vLLM hay que sumar cache KV. Con `--kv-cache-dtype fp8` se reduce a la mitad el consumo de KV, que es de 64 KiB/token en FP16 sobre las 16 capas de atencion completa.
- Cabida en consumer GPU: cabe en tarjetas de 32 GB (es exactamente el caso de uso declarado por el autor), dejando margen para cache KV. No cabe en tarjetas de 24 GB con margen operativo para cache KV, segun el tamano del checkpoint.
- GPU recomendadas: el autor reporto mediciones en B200; la build NVFP4 requiere GPU de 96 GB (Blackwell) para tener margen. Para esta W4A16 el objetivo son tarjetas de 32 GB, que el autor no especifica en detalle.
- Opciones de despliegue: vLLM (probado con vLLM 0.27.1), `transformers` (tag de libreria), kernels Marlin para dequantizacion. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: techo de 1.022,8 tok/s y TTFT de 10,66 s en B200 con 2.048 in / 256 out; 3,52x mas lento y 5,1x peor TTFT que la build NVFP4 en la misma configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad GSM8K flexible (en) | Throughput cecho (B200) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B bf16 | 27,78 B | No disponible | 0,5481 | No disponible | Apache 2.0 | Base |
| Qwen3.8-27B W4A16 GPTQ (esta) | 27,36 B | No disponible | 0,5603 | 1.022,8 tok/s | Apache 2.0 | 18,59 GB |
| Qwen3.8-27B NVFP4 | No disponible | No disponible | No disponible | 3.597,9 tok/s | Apache 2.0 | 30,14 GB |
| INT4 de terceros | No disponible | No disponible | 0,5527 (derivado del +0,76 pp) | No disponible | No disponible | No disponible |

La eleccion entre esta build y la NVFP4 depende de la VRAM disponible: 32 GB lleva a esta W4A16; 96 GB lleva a NVFP4, ya que el ahorro de memoria no aporta beneficio. No hay datos de MMLU, HumanEval u otros benchmarks para comparar con alternativas de otros proveedores.

## Limitaciones y advertencias
- No reproducibilidad del pipeline GPTQ: dos builds de la misma receta pueden diferir 27,08 pp en tasa de fabricacion en tareas RAG con informacion ausente (9,17% frente a 36,25%); la causa no esta identificada.
- El fallo de abstención es invisible a metricas de exactitud: la build con 36% de fabricacion tuvo la mayor precision de extraccion y puntuacion identica en respuestas fundamentadas.
- Riesgo de alucinacion medido: 9,17% en esta build (n=240) en preguntas cuya respuesta no esta en el documento recuperado.
- Formato de respuesta: las builds 4 bits tienden a responder correctamente sin el envoltorio que exige strict-match; 35 de 40 casos disputados eran respuestas correctas rechazadas por formato. Evaluar con extraccion flexible.
- Tasa de fabricacion y divergencia considerable entre builds: cualquier diferencia inferior a 2 veces el suelo de ruido de la metrica no es atribuible a la receta.
- Rendimiento: 3,52x mas lento y TTFT 5,1x peor que la NVFP4 en B200; W4A16 pasa por dequantizacion Marlin, sin kernel nativo Blackwell equivalente.
- Idiomas: solo inglés y coreano; no se declaran otros idiomas, por lo que el rendimiento en castellano no esta documentado.
- Contexto no documentado en la ficha; la cache KV es de 64 KiB/token con solo 16 capas de atencion completa.
- Licencia Apache 2.0 permite uso comercial, aunque no se documenta el modelo base completo ni su procedencia de entrenamiento en esta ficha.
- No se documenta soporte de tool calling ni uso en agentes; no asumir esa capacidad en produccion sin evaluacion propia.
- Recomendacion del autor: si la abstención es critica, usar un artefacto congelado de terceros o evaluar el archivo concreto a desplegar.

## Enlaces
- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-W4A16-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Conjunto de datos del suelo de ruido de reconstruccion: https://huggingface.co/datasets/ThakiCloud/quantization-rebuild-noise-floor
- Build NVFP4 de referencia (mencionada en la model card): no disponible como enlace directo
- Paper, blog o repositorio adicional: no disponible
