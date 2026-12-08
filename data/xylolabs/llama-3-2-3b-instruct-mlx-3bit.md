# Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit

## Resumen

Llama-3.2-3B-Instruct-MLX-3bit es una version cuantizada a 3 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs. El modelo base es un transformer autorregresivo de 3.212.749.824 parametros (3,21B) desarrollado por Meta, afinado con SFT y RLHF para casos de uso conversacionales y de asistencia. Esta release concreta convierte los pesos originales a formato MLX (Apple Silicon) con cuantizacion de 3 bits, reduciendo el tamano del repositorio a 1,7 GB (1,68 GB de pesos) frente a los aproximadamente 6,4 GB que ocuparian los pesos en BF16.

La relevancia de esta ficha radica en que la cuantizacion a 3 bits permite ejecutar un modelo de 3,21B en dispositivos con memoria unificada limitada, como Macs con 8 GB de RAM, a costa de una perdida de fidelidad medible. Xylolabs documenta metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en GPU completa, lo que permite cuantificar esa perdida de forma objetiva: 0,097 de KL en WikiText-2 y un 85,86% de acuerdo top-1, con una verificacion de respuesta de 7/7 en el conjunto de prueba propio.

El modelo hereda las capacidades del Llama 3.2 original: contexto nativo de 128k tokens (reducido a 8k en la version cuantizada segun la model card heredada de Meta), soporte multilingue oficial en ocho idiomas (incluido el espanol), generacion de codigo y uso en aplicaciones agente. La licencia es la Llama 3.2 Community License, que permite uso comercial con condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Grouped-Query Attention (GQA) y shared embeddings |
| Parametros totales | 3.212.749.824 (3,21B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128k tokens en el modelo base; 8k tokens en la version cuantizada segun la model card de Meta |
| Tipos de cuantizacion | 3 bits (esta release); la familia Xylolabs incluye tambien 4, 6 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (soporte oficial); entrenado en una coleccion mas amplia |
| Licencia | llama3.2 (Llama 3.2 Community License, acuerdo comercial personalizado) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer autorregresivo denso de 3,21B parametros con Grouped-Query Attention (GQA) para mejorar la escalabilidad en inferencia y shared embeddings entre la capa de entrada y la de salida. Segun la model card de Meta heredada, el entrenamiento utilizo una mezcla nueva de datos publicos en linea con hasta 9 billones (9T) de tokens, con fecha de corte de conocimiento en diciembre de 2023. La version instruct se afino con supervised fine-tuning (SFT) y reinforcement learning with human feedback (RLHF) para alinear el modelo con preferencias humanas de utilidad y seguridad.

Esta release concreta no reentrena el modelo: aplica cuantizacion de 3 bits sobre los pesos originales (commit 0cb88a4f764b) y los convierte al formato MLX para ejecucion en Apple Silicon. La innovacion tecnica de la release es la propia cuantizacion agresiva por debajo de 4,5 bits por peso, orientada a entornos con memoria limitada, acompanada de una evaluacion de fidelidad frente a la referencia BF16 en GPU completa con control de auto-KL a 0,000000. No se documentan en la informacion disponible detalles sobre el algoritmo exacto de cuantizacion (por ejemplo, si usa GPTQ, AWQ u otra tecnica) mas alla de la referencia al repositorio tensix-bfp-gptq de Xylolabs.

## Capacidades

- Generacion de texto y dialogo multi-turno en modo asistente, heredado del ajuste instruct de Llama 3.2.
- Razonamiento y respuesta a preguntas en ocho idiomas oficiales, incluido el espanol.
- Generacion de codigo y salida de texto y codigo combinados.
- Casos de uso agente: recuperacion de conocimiento (retrieval) y resumen, segun la model card de Meta.
- Asistentes de escritura y reescritura de consultas y prompts.
- Soporte de conversacion con contexto largo en el modelo base (128k), limitado a 8k en la version cuantizada.
- No se documenta en la informacion disponible soporte explicito de tool calling, vision, audio ni modo de razonamiento extendido (thinking mode) para esta release.

## Casos de uso

- Asistente de escritura local en Mac: el modelo cabe en 1,68 GB de pesos y puede ejecutarse con MLX en un Mac con memoria unificada de 8 GB, sirviendo para reescribir textos, resumir documentos y generar borradores sin conexion.
- Prototipado rapido de chatbots en Apple Silicon: al cargarse con la libreria mlx, permite iterar sobre prompts y flujos conversacionales en un portatil antes de desplegar en infraestructura mayor.
- Resumen de documentos con contexto medio: con 8k tokens de contexto en la version cuantizada, es adecuado para resumir articulos, informes o hilos de correo de longitud moderada.
- Traduccion y asistencia multilingue: el soporte oficial de espanol, frances, aleman, italiano, portugues, hindi y thai lo hace util para tareas de traduccion asistida y reescritura en esos idiomas.
- Generacion de codigo en entornos con recursos limitados: puede emplearse como autocompletado o generador de fragmentos en editores locales, aceptando la perdida de fidelidad del 3 bits frente a cuantizaciones mayores.
- Educacion y demostraciones: al ser una release ligera, sirve para ensenar conceptos de cuantizacion y evaluacion de fidelidad (KL, top-1) comparando las variantes de 3, 4, 6 y 8 bits del mismo autor.
- Filtrado y clasificacion de texto en local: tareas de etiquetado o moderacion de contenido de baja complejidad donde la latencia y el consumo de memoria priman sobre la precision maxima.

## Benchmarks y rendimiento

Metricas de fidelidad publicadas por Xylolabs frente a la referencia BF16 en GPU completa (control de auto-KL a 0,000000):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta release) | 1,68 GB | 0,097052 | 85,86% | 0,104113 | 86,78% | 0,112110 | 81,71% | 7/7 |
| MLX 4-bit | 1,85 GB | 0,037574 | 90,15% | 0,041731 | 91,31% | 0,050510 | 87,10% | no disponible |
| MLX 6-bit | 2,77 GB | 0,001929 | 97,65% | 0,002904 | 97,80% | 0,002717 | 96,71% | 7/7 |
| MLX 8-bit | 3,41 GB | 0,001313 | 98,14% | 0,001379 | 98,69% | 0,001863 | 97,75% | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta release cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada: 1,68 GB de pesos en 3 bits; con overhead de ejecucion, el consumo real de memoria unificada ronda los 2-3 GB, por lo que cabe en equipos con 8 GB.
- Plataforma: los pesos estan en formato MLX, por lo que la inferencia esta pensada para Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante la libreria mlx. No es un formato directamente compatible con CUDA.
- GPU recomendadas: no aplica GPU discreta en el formato nativo; para Apple Silicon se recomienda al menos un chip de la familia M con 8 GB de memoria unificada, y 16 GB o mas para trabajar con contextos largos.
- Cabe en GPU consumer: si, en el sentido de que cabe en Macs consumer con memoria unificada; no esta pensado para GPUs NVIDIA consumer en su formato actual.
- Opciones de despliegue: libreria mlx y mlx-lm en macOS; para otros entornos seria necesario reconvertir o usar las variantes oficiales de Meta en otros formatos (no disponibles en esta release).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Plataforma |
|---|---|---:|---|---:|---|---|
| Xylolabs Llama-3.2-3B-Instruct MLX 3-bit | 3,21B | 8k (cuantizado) | 3 bits | 1,68 GB | llama3.2 | Apple Silicon (MLX) |
| Xylolabs Llama-3.2-3B-Instruct MLX 8-bit | 3,21B | 8k (cuantizado) | 8 bits | 3,41 GB | llama3.2 | Apple Silicon (MLX) |
| meta-llama/Llama-3.2-3B-Instruct (original) | 3,21B | 128k | BF16 | ~6,4 GB | llama3.2 | Multiplataforma |
| Xylolabs Llama-3.2-3B-Instruct MLX 4-bit | 3,21B | 8k (cuantizado) | 4 bits | 1,85 GB | llama3.2 | Apple Silicon (MLX) |

La comparativa se limita a variantes del mismo modelo base porque no se dispone en la informacion proporcionada de datos de benchmarks frente a otros modelos de tamano similar (por ejemplo, Qwen2.5-3B o Phi-3.5-mini) para esta release.

## Limitaciones y advertencias

- Perdida de fidelidad significativa frente a cuantizaciones mayores: el acuerdo top-1 cae al 85,86% en WikiText-2 y al 81,71% en el conjunto held-out, con una KL de 0,097-0,112, muy superior a la de las variantes de 6 y 8 bits.
- Contexto reducido: la model card de Meta indica 8k tokens para las versiones cuantizadas, frente a los 128k del modelo original; no debe asumirse contexto largo en esta release.
- Plataforma restringida: los pesos MLX solo se ejecutan de forma nativa en Apple Silicon; no son directamente utilizables en CUDA, vLLM ni llama.cpp sin conversion.
- Riesgo de alucinacion: inherente al modelo base de 3,21B, que tiene menor capacidad de razonamiento y factualidad que modelos mayores; la cuantizacion a 3 bits puede agravar este riesgo.
- Sesgos: el modelo hereda los sesgos de los datos de entrenamiento de Llama 3.2 (datos publicos en linea hasta diciembre de 2023); no se documentan evaluaciones de sesgo especificas para esta release.
- Licencia: la Llama 3.2 Community License permite uso comercial pero impone condiciones (por ejemplo, politicas de uso aceptable y obligaciones de atribucion); debe revisarse antes de un despliegue en produccion.
- Madurez de la release: creada el 2026-12-08 con 0 descargas y 0 likes, sin validacion de la comunidad; conviene verificar la calidad en el caso de uso concreto antes de adoptarla.
- Idiomas: el soporte oficial se limita a ocho idiomas; el rendimiento en otros idiomas no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio de modelos Llama: https://github.com/meta-llama/llama-models
- Recetas de Llama: https://github.com/meta-llama/llama-recipes
- Paper referenciado (arxiv:2204.05149): https://arxiv.org/abs/2204.05149
- Paper referenciado (arxiv:2405.16406): https://arxiv.org/abs/2405.16406
