# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1500.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1500.5308 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas de hogar descritas en lenguaje natural del benchmark ALFWorld (TextWorld), un entorno clásico de evaluación de agentes que deben ejecutar secuencias de acciones sobre objetos y habitaciones. No se trata de un modelo de propósito general, sino de un checkpoint de investigación orientado a la experimentación con agentes y aprendizaje por simulación de memoria.

La relevancia del modelo es metodológica: forma parte de una línea de trabajo que combina datos de experto con filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) y filtradas mediante un mecanismo denominado MemoSim, que simula los resultados de las alternativas propuestas. El checkpoint publicado corresponde a una instantánea intermedia del entrenamiento (paso 1.500 de 5.308), no al modelo final, lo que debe tenerse en cuenta al evaluar su rendimiento.

Con 3.606.752.256 parámetros reales y un tamaño de repositorio de 7,2 GB, el modelo hereda la arquitectura transformer densa de Llama 3.2 3B y su ventana de contexto, y se distribuye en formato safetensors bajo la licencia Llama 3.2. Su interés práctico se limita al ámbito de la investigación en agentes y al estudio de técnicas de ajuste con datos sintéticos de reflexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max length 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (heredados del modelo base Llama 3.2, sin documentar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de Llama-3.2-3B-Instruct mediante LlamaFactory SFT, con learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento se organiza por etapas; la publicada es la etapa 1, etiquetada ILSR, que combina 21.335 filas de experto liberadas del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas con el modelo base. En total, 42.461 filas con batch efectivo de 16 filas por paso.

El checkpoint corresponde al paso 1.500 de un schedule de 5.308 pasos, es decir, aproximadamente 0,57 épocas sobre el conjunto de 42.461 filas. Al no haberse completado la etapa (los dos números del bloque de etapa no coinciden), los pesos son una instantánea intermedia. La innovación técnica destacable no está en la arquitectura, que es la estándar de Llama 3.2, sino en la metodología de datos: generación de reflexiones con un modelo profesor y simulación de consecuencias (MemoSim) para enriquecer el señal de entrenamiento en entornos de agente.

## Capacidades

- Ejecución de tareas de agente en entornos tipo ALFWorld: navegación por habitaciones, manipulación de objetos, secuencias de acciones de varios pasos.
- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama-3.2-3B-Instruct.
- Seguimiento de instrucciones en formato de diálogo y de trayectoria de agente.
- Razonamiento multi-paso orientado a la planificación de acciones (entrenado explícitamente con filas de reflexión).
- Soporte de tool calling / function calling: no documentado en la información proporcionada (el modelo base lo soporta, pero este ajuste no lo declara).
- Capacidades multilingües: no documentadas; el ajuste se realizó sobre datos en inglés de ALFWorld.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de texto: evaluación de políticas de actuación en ALFWorld y entornos similares, aprovechando el ajuste específico sobre tareas de hogar y la comparación con el modelo base.
- Estudio de métodos de destilación y reflexión sintética: análisis del efecto de las filas de reflexión generadas por un modelo profesor (Qwen3.8-27B-FP8) y filtradas con MemoSim frente a entrenamiento solo con datos de experto.
- Reproducción de experimentos: el nombre del checkpoint codifica benchmark, modelo, método, batch y schedule, lo que facilita la trazabilidad en estudios comparativos de ajuste fino.
- Generación de trayectorias de agente para aumentar datasets: el modelo puede producir secuencias de acciones plausibles que sirvan como datos candidatos para anotación o filtrado posterior.
- Evaluación de robustez de agentes de talla pequeña: al ser un modelo de 3B, permite medir hasta qué punto un modelo compacto puede resolver tareas multi-paso con contexto de 4.096 tokens.
- Prototipado de asistentes de instrucciones domésticas en entornos simulados, siempre con supervisión humana y sin uso en producción real.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld (split seen) | 78,1 de éxito | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en la actualización 1.500 de 5.308 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB con contexto moderado.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contexto corto.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) sin problema en bf16, y en GPUs de 12-16 GB con cuantización o contexto reducido.
- Opciones de despliegue: al ser safetensors con arquitectura Llama, es compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF) y Ollama (tras conversión), aunque no se documenta ninguna integración oficial.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1500.5308 | 3,6B | no disponible (entrenado a 4.096) | 78,1 | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (según model card de Meta) | no disponible en esta ficha | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de mayor tamaño | variable | variable | no disponible | variable | no disponible |

No se dispone de resultados comparables de otros ajustes ALFWorld en la información proporcionada; la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 5.308; el modelo no ha completado el schedule de entrenamiento, por lo que su rendimiento puede no ser representativo del ajuste final.
- Especialización estrecha: entrenado exclusivamente con datos de ALFWorld en inglés; su comportamiento fuera de ese dominio no está evaluado y probablemente degrade respecto al modelo base.
- Sesgos: no documentados; al heredar Llama 3.2 3B, arrastra los sesgos del modelo base y de los datos de experto y de reflexión sintética.
- Riesgo de alucinación: alto en tareas abiertas, especialmente porque parte de los datos de entrenamiento son reflexiones generadas por otro modelo y resultados simulados, no verificados en el entorno real.
- Limitaciones de idioma y contexto: sin documentación multilingüe; el ajuste se hizo con longitud máxima de 4.096 tokens, lo que limita trayectorias largas.
- Licencia: Llama 3.2, con las restricciones de uso comercial y de redistribución de la licencia de Meta; requiere aceptar sus términos.
- Uso en producción: no recomendado sin validación adicional; el modelo está pensado para investigación y experimentación.
- Trazabilidad de datos: las filas de reflexión se generaron con un modelo profesor (Qwen3.8-27B-FP8) y se filtraron con el modelo base, lo que introduce dependencias de terceros no auditadas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto citado: osunlp/early-experience (alfworld/expert_sft.jsonl), referenciado en la model card; enlace directo no disponible en la información proporcionada.
- Repositorio de LlamaFactory (herramienta de entrenamiento): no disponible en la información proporcionada.
- Paper o blog de MemoSim: no disponible en la información proporcionada.
- Repositorio de verl-agent (referenciado para la evaluación): no disponible en la información proporcionada.
