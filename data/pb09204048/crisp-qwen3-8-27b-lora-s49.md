# pb09204048/CRISP-Qwen3.8-27B-LoRA-s49

## Resumen

CRISP-Qwen3.8-27B-LoRA-s49 es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3.8-27B (arquitectura Hybrid Gated-DeltaNet Dense), publicado por el usuario pb09204048. El adaptador se entrena con el metodo CRISP (Compressed Reasoning via Iterative Self-Policy Distillation), descrito en el paper arXiv:2603.05433, cuyo objetivo es reducir la longitud de las cadenas de razonamiento en tareas de matematicas y razonamiento sin degradar la precision respecto al modelo base.

El checkpoint corresponde al paso 49 de entrenamiento, con configuracion LoRA de rango 16 y alpha 32. Su propuesta practica es conseguir un ahorro medio del 27,4% en tokens generados manteniendose dentro de 0,5 puntos porcentuales de la precision del modelo base en un conjunto de cuatro benchmarks de matematicas y razonamiento cientifico, sin necesidad de inyectar en tiempo de inferencia un prompt de concision.

Es relevante porque aborda un coste real de despliegue: en modelos de razonamiento con ventanas de contexto largas, la mayoria del gasto computacional proviene de las cadenas de pensamiento. Un adaptador ligero (0,2 GB en el repositorio) que comprime esas cadenas mediante auto-destilacion on-policy ofrece una via de reduccion de coste sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.8-27B (Hybrid Gated-DeltaNet Dense) |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB en el repositorio; los parametros del modelo base no se detallan) |
| Parametros activos | No aplica (el modelo base es denso, no MoE) |
| Longitud de contexto | 64K (presupuesto de evaluacion indicado en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de la familia Qwen3.8 con arquitectura Hybrid Gated-DeltaNet Dense, que combina capas de atencion con mecanismos de estado lineal de tipo DeltaNet. El adaptador en si es un LoRA estandar con r=16 y lora_alpha=32, entrenado con tasa de aprendizaje 2e-6 y guardado en el paso 49. El repositorio incluye, ademas de los pesos, el adapter_config.json de PEFT, un adapter_parametrization.json con metadatos de parametrizacion de Miles y un training_state.json con el estado del entrenamiento.

El metodo CRISP consiste en auto-destilacion on-policy con divergencia KL inversa, ejecutada con LoRA colocado en el mismo dispositivo y con el framework Miles junto a SGLang. No se usan etiquetas de respuesta correcta: el conjunto de datos son unicamente los enunciados de DAPO-Math-17k. El profesor se refresca periodicamente tomando una instantanea del adaptador cada M=50 pasos. La instruccion de profesor empleada (r3_pct70_keep) pide resolver el problema matematico con un 70% menos de tokens, eliminando elaboracion redundante pero conservando todos los calculos de los que depende la respuesta. La evaluacion se realizo con temperatura 0,6, top_p=0,95, top_k=20 y un corrector de matematicas de doble via (etiqueta Answer y formato boxed).

## Capacidades

- Generacion de texto y razonamiento matematico en ingles.
- Compresion de cadenas de razonamiento: reduce la longitud de las trazas de pensamiento manteniendo la precision, sin prompt adicional en inferencia.
- Razonamiento cientifico de nivel avanzado, evaluado en GPQA-Diamond.
- Resolucion de problemas de competicion matematica (AIME 2024, AIME 2025, MATH-500).
- Auto-destilacion on-policy como tecnica de entrenamiento (sin etiquetas de respuesta correcta).
- Soporte de tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Servicio de tutoria matematica: el adaptador reduce entre un 22% y un 36% los tokens de las explicaciones segun el benchmark, lo que abarata el coste por consulta en un asistente educativo que genera soluciones paso a paso.
- Evaluacion de modelos de razonamiento en produccion: permite comparar la precision del modelo base frente a la version comprimida en el mismo pipeline, con el checkpoint s49 como punto de operacion conservador (perdida maxima de 0,5 pp de media).
- Investigacion en compresion de razonamiento: sirve como referencia reproducible del metodo CRISP, con receta de entrenamiento completa (rango LoRA, learning rate, refresco del profesor, dataset) para replicar o extender el enfoque.
- Generacion de soluciones en entornos con presupuesto de tokens ajustado: al no requerir prompt de concision en tiempo de ejecucion, el adaptador se puede desplegar como sustituto directo del modelo base en APIs existentes sin cambiar las plantillas de prompt.
- Procesamiento de problemas de competicion en lotes: en tareas tipo AIME, la reduccion de longitud (30,9% en AIME 2024, 22,5% en AIME 2025) disminuye el tiempo total de generacion en evaluaciones con k=8 muestras por problema.
- Filtrado y verificacion de razonamientos cientificos: el rendimiento en GPQA-Diamond (90,03% frente a 89,39% del base) lo hace apto para generar y revisar explicaciones en dominios de fisica, quimica y biologia de nivel graduado.
- Base para checkpoints de mayor compresion: el propio autor remite al checkpoint s99 para una compresion de 2,0x, por lo que s49 puede usarse como punto intermedio en una curva de compromiso precision-longitud.

## Benchmarks y rendimiento

| Benchmark | Base (Acc / Len) | Prompt conciso r3_pct70_keep | CRISP LoRA s49 | Delta acc vs base | Reduccion vs base |
|---|---:|---:|---:|---:|---:|
| MATH-500 (k=4) | 99,05% / 2.157 | 98,65% / 981 (54,5%) | 98,65% / 1.370 | -0,40 pp | 36,5% |
| AIME 2024 (k=8) | 96,67% / 15.965 | 95,83% / 7.859 (50,8%) | 96,25% / 11.039 | -0,42 pp | 30,9% |
| AIME 2025 (k=8) | 97,92% / 16.954 | 94,17% / 10.617 (37,4%) | 96,25% / 13.133 | -1,67 pp | 22,5% |
| GPQA-Diamond (k=4) | 89,39% / 13.507 | 89,77% / 8.951 (33,7%) | 90,03% / 10.863 | +0,64 pp | 19,6% |
| Media de los 4 conjuntos | — | -1,2 pp / 44,1% red. | -0,5 pp / 27,4% red. | -0,5 pp | 27,4% |

La model card indica que el adaptador supera en +2,08 pp al prompt de profesor equivalente en AIME 2025. Las longitudes se expresan en tokens y las evaluaciones usan temperatura 0,6, top_p=0,95 y top_k=20 con un presupuesto de contexto de 64K.

## Requisitos de hardware

- El adaptador pesa 0,2 GB, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.8-27B completo; la VRAM necesaria depende de la cuantizacion del base, que no se detalla en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT y el entrenamiento se realizo con Miles y SGLang; no se detallan opciones de inferencia como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Como referencia indirecta, la reduccion de tokens generados (27,4% de media) implica una reduccion proporcional del coste de decodificacion frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3.8-27B-LoRA-s49 | Adaptador LoRA r=16 sobre 27B | 64K (presupuesto de evaluacion) | 98,65% MATH-500; 90,03% GPQA-Diamond | Apache 2.0 | Hugging Face (PEFT) |
| CRISP-Qwen3.8-27B-LoRA-s99 | Adaptador LoRA sobre el mismo base | No disponible | Compresion 2,0x (datos no detallados) | Apache 2.0 | Hugging Face (referenciado en la model card) |
| Qwen/Qwen3.8-27B (base) | 27B (denso) | 64K (presupuesto de evaluacion) | 99,05% MATH-500; 89,39% GPQA-Diamond | No disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta evaluado.
- La evaluacion se limita a cuatro benchmarks de matematicas y razonamiento cientifico; no hay datos sobre generacion general, codigo o tareas conversacionales.
- En AIME 2025 la perdida de precision es de 1,67 pp, mayor que la media de 0,5 pp; conviene validar el checkpoint en el dominio concreto antes de desplegarlo.
- El entrenamiento usa solo enunciados de DAPO-Math-17k sin respuestas de referencia, por lo que el adaptador hereda los sesgos y errores del modelo base en dominios fuera de matematicas.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- El adaptador no es un modelo autonomo: requiere el modelo base Qwen/Qwen3.8-27B y la libreria PEFT para cargarse.
- Licencia Apache 2.0 en el adaptador; las condiciones del modelo base no se detallan en la informacion proporcionada y deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion comunitaria independiente del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pb09204048/CRISP-Qwen3.8-27B-LoRA-s49
- Paper CRISP: https://arxiv.org/abs/2603.05433
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
