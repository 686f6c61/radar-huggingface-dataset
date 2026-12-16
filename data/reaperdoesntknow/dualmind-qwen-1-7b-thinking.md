# reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking

## Resumen

Dualmind-Qwen-1.7B-Thinking es un modelo de lenguaje de 2.031.739.904 parametros (aproximadamente 2,03B, con 1,7B efectivos) desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) sobre la arquitectura Qwen3ForCausalLM. Se trata de un ajuste fino por SFT del modelo base reaperdoesntknow/DualMinded-Qwen3-1.7B, entrenado con aproximadamente 2,5 millones de tokens de trazas de razonamiento de Claude Opus 4.6 procedentes del dataset nohurry/Opus-4.6-Reasoning-3000x-filtered, con las respuestas de rechazo eliminadas.

El objetivo del modelo es destilar en un modelo pequeno de 1,7B el patron de deliberacion de un modelo frontera: cadenas de razonamiento mas largas, autocorreccion matizada, backtracking cuando una linea de pensamiento se debilita y sintesis entre enfoques alternativos. La tesis de la familia DualMind es que el bucle cognitivo (explorar, examinar, responder) puede transmitirse como senal de entrenamiento mediante SFT estandar, sin necesidad de cambios arquitectonicos.

Es relevante porque demuestra que un modelo de menos de 2B parametros puede absorber estructura deliberativa compleja con un presupuesto de entrenamiento modesto (512 pasos, 7,4 epocas, hardware H100), lo que lo hace candidato para despliegues en el borde (edge) y entornos con recursos limitados. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (max position); entrenado con longitud maxima de secuencia de 4.096 |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en BF16 es compatible con cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

Datos arquitectonicos adicionales: hidden size 2048, 28 capas, 16 cabezas de atencion Q y 8 KV (GQA), dimension intermedia 6144, head dimension 128, vocabulario de 151.936 tokens, activacion SiLU, precision BF16. Tamano del repositorio en el Hub: 8,1 GB.

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3ForCausalLM, un transformer decoder-only con Grouped Query Attention (16 cabezas de consulta y 8 de clave/valor), 28 capas, hidden size de 2048 y una ventana de contexto maxima de 40.960 posiciones. El vocabulario es amplio (151.936 tokens), lo que favorece la eficiencia en tokenizacion multilingue aunque el modelo solo declara soporte para ingles.

El entrenamiento se realizo mediante SFT con TRL SFTTrainer en precision BF16 sobre NVIDIA H100, durante 512 pasos y aproximadamente 7,4 epocas, con una longitud maxima de secuencia de 4.096 tokens. Los datos provienen del dataset nohurry/Opus-4.6-Reasoning-3000x-filtered (trazas de razonamiento extendido de Claude Opus 4.6 con rechazos eliminados) y se menciona tambien el dataset zai-org/LongWriter-6k en las etiquetas del Hub. La perdida de entrenamiento paso de 1,744 a 1,455 y la perdida de evaluacion final fue de 1,406, por debajo de la perdida de entrenamiento final, lo que segun el autor indica ausencia de sobreajuste. La precision de token paso del 61,0% al 67,8%.

La cadena de linaje es: Qwen3-1.7B, seguido de DiStil-Qwen3-1.7B-uncensored (SFT sin censura), Disctil-Qwen3-1.7B (refinamiento DISC) y finalmente Dualmind-Qwen-1.7B-Thinking. No se documenta el uso de RLHF ni DPO; el metodo es exclusivamente SFT. Tampoco se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con cadenas de razonamiento extendidas.
- Razonamiento deliberativo multi-fase: el modelo puede explorar, reconsiderar y concluir de forma natural, reflejando el bucle cognitivo DualMind inducido por las trazas de Opus.
- Autocorreccion y backtracking: tiende a revisar lineas de pensamiento debiles antes de responder.
- Razonamiento logico y deductivo estructurado, heredado de la cadena de destilacion DistilQwen.
- Generacion de codigo y matematicas: no documentado explicitamente en la model card, pero es una capacidad esperable de la base Qwen3 (no verificado con benchmarks).
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito por las cadenas de razonamiento extendidas, aunque no se documenta integracion con frameworks de agentes.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking: si, el modelo esta orientado a razonamiento extendido; la model card menciona etiquetas think en el contexto de la familia Qwen3, aunque no se detalla el formato exacto de activacion.
- Vision y audio: no soportados.

## Casos de uso

- Asistente de razonamiento en el borde (edge): con 1,7B parametros efectivos y cuantizacion a 4 bits (aproximadamente 1,1-1,3 GB de VRAM), puede desplegarse en dispositivos con GPU integrada o portatiles para tareas de analisis y explicacion de problemas, aprovechando su capacidad de deliberacion extendida sin depender de la nube.
- Generacion de explicaciones didacticas: el modelo produce cadenas de razonamiento con autocorreccion, adecuadas para explicar conceptos complejos (por ejemplo, paradojas fisicas como la paradoja de la informacion en agujeros negros, caso citado en la model card) paso a paso.
- Prototipado de agentes de razonamiento multi-paso: su tendencia a explorar, reconsiderar y concluir lo hace util como componente de bajo coste en pipelines de planificacion donde se requiera justificar decisiones intermedias.
- Filtrado y revision de textos tecnicos: la capacidad de autocritica permite usarlo para detectar inconsistencias en borradores o resumenes, generando una cadena de revision antes de la salida final.
- Investigacion en destilacion de conocimiento: sirve como caso de estudio reproducible de como SFT sobre trazas de un modelo frontera transfiere patrones deliberativos a modelos pequenos, util para laboratorios que investigan eficiencia de entrenamiento.
- Generacion de codigo asistida en entornos con restricciones de memoria: aunque no hay benchmarks publicados, la base Qwen3 y la ventana de contexto de 40.960 tokens permiten manejar archivos y contextos de repositorio moderados en estaciones de trabajo sin GPU dedicada de gran capacidad.
- Chat conversacional en ingles con ventanas largas: soporta conversaciones multi-turno con contexto de hasta 40.960 tokens, aunque el entrenamiento se realizo con secuencias de 4.096, por lo que el rendimiento mas alla de esa longitud no esta validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: perdida de entrenamiento de 1,744 a 1,455, perdida de evaluacion final de 1,406 y precision de token del 61,0% al 67,8%. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos (2,03B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 5 y 6 GB para secuencias moderadas.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,2-2,5 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4_K_M o similar): aproximadamente 1,2-1,5 GB, con cache KV adicional.
- GPU recomendadas: NVIDIA H100 para entrenamiento (hardware usado por el autor); para inferencia, cualquier GPU con 6 GB o mas en BF16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090) o GPUs de datacenter (A100, H100, L40S) para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en BF16 y en tarjetas con 4 GB o mas usando cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta text-generation-inference), endpoints compatibles; al ser safetensors en BF16 es convertible a GGUF para llama.cpp y Ollama mediante herramientas estandar, aunque no se documenta soporte nativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dualmind-Qwen-1.7B-Thinking | ~2,03B (1,7B efectivos) | 40.960 tokens | Sin benchmarks publicados; perdida eval 1,406 | Apache 2.0 | Hugging Face (1971 descargas, 1 like) |
| Qwen3-1.7B (base) | 1,7B | 40.960 tokens (familia Qwen3) | Benchmarks publicados por Qwen (no incluidos aqui) | Apache 2.0 | Hugging Face |
| DualMind (LogicInference) | ~1,7B | no disponible | no disponible | no disponible en la informacion | Hugging Face (reaperdoesntknow/DualMind) |
| TopologicalQwen | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (reaperdoesntknow/TopologicalQwen) |

La comparativa se limita a modelos de la misma familia y al base Qwen3-1.7B; no se dispone de datos de benchmarks para comparar rendimiento frente a alternativas de otros autores del mismo tamano (por ejemplo, Llama 3.2 1B o Gemma 2 2B), por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre trazas de un modelo frontera y datos filtrados, pueden heredarse sesgos del profesor y del dataset, pero no se cuantifican.
- Riesgo de alucinacion: no evaluado con benchmarks; los modelos pequenos destilados de trazas de razonamiento pueden generar cadenas plausibles pero incorrectas, especialmente en dominios fuera del ingles.
- Limitaciones de contexto e idioma: solo se declara ingles; aunque la ventana maxima es de 40.960 tokens, el entrenamiento se realizo con secuencias de 4.096, por lo que el comportamiento mas alla de esa longitud no esta validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo procede de una cadena de ajustes (uncensored SFT, refinamiento DISC, SFT DualMind) sin evaluacion independiente publicada; las recomendaciones de generacion (temperatura 0,6-0,8, repetition penalty 1,1-1,2, max tokens 1024-2048) provienen del autor y no de una evaluacion sistematica. El modelo puede producir razonamiento multi-fase de forma natural, lo que incrementa la latencia y el consumo de tokens en produccion.
- El dataset de entrenamiento tiene las respuestas de rechazo eliminadas, lo que puede reducir la tendencia a rechazar peticiones daninas; debe considerarse en despliegues con requisitos de seguridad.
- No se documenta soporte de tool calling ni integracion con frameworks de agentes, por lo que no debe asumirse en produccion sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Modelo base: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Modelo Disctil-Qwen3-1.7B: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- Modelo TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
