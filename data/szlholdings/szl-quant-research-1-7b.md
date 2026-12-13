# SZLHOLDINGS/SZL-Quant-Research-1.7B

## Resumen

SZL-Quant-Research-1.7B, comercializado en la model card como Yupana Quant-Research-1.7B, es un adaptador QLoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No se trata de un modelo completo, sino de un conjunto de pesos LoRA (rsLoRA, r=8, alpha=16) que debe cargarse junto con el modelo base para funcionar. El adaptador se ha entrenado sobre el dataset propietario SZLHOLDINGS/quant-curriculum-v1 y esta pensado, segun la propia organizacion, como parte de su "campaign W28T9 resurrection lane", un esfuerzo interno de recuperacion de artefactos de su ecosistema.

El modelo base, Qwen3-1.7B, es un transformer decoder-only de la familia Qwen3 con 1.700 millones de parametros y una ventana de contexto nativa de 32.768 tokens (ampliable). El adaptador anade capacidades especificas derivadas de su curriculum de entrenamiento, aunque la model card no detalla que tarea concreta mejora respecto al base. El entrenamiento se realizo en una unica GPU NVIDIA RTX A6000 durante 120 pasos (122,8 segundos, 1000 filas, 0,96 epocas), con una perdida de entrenamiento de 0,61.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo de adaptador LoRA de bajo rango, con licencia Apache 2.0, publicado con "receipts" de entrenamiento verificables (ficheros JSON con hashes). Su utilidad practica depende enteramente de la calidad del modelo base y de la idoneidad del curriculum, que no se documenta en detalle. El estado declarado es "MEASURED" y explicitamente "NOT DEPLOYED".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer decoder-only Qwen3 |
| Parametros totales | 1.7B (modelo base); adaptador r=8, alpha=16 (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen3-1.7B; no confirmado en la model card) |
| Tipos de cuantizacion | Carga del base en 4-bit (QLoRA); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en safetensors/GGUF segun el repositorio de Qwen |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only con atencion por grupos (GQA) y RoPE, del que no se detalla la configuracion interna en esta ficha. El adaptador es un rsLoRA (rank-stabilized LoRA) con rango 8 y alpha 16, aplicado a las proyecciones q, k, v, o y a las capas gate, up y down del MLP. La semilla de inicializacion es 20260721. El modelo base se carga en 4 bits durante el entrenamiento, lo que reduce el uso de memoria a costa de una pequena perdida de precision.

El entrenamiento se realizo sobre el dataset SZLHOLDINGS/quant-curriculum-v1 (fichero data/train.json, sha256 39ebf3ccf491e06b...), con 1000 filas, 120 pasos, learning rate 1e-4, batch efectivo 8 (2x4) y longitud maxima de secuencia 1536. La perdida final de entrenamiento fue 0,6108. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales. La model card incluye "receipts" (ficheros JSON con hashes y metadatos) que verifican que el entrenamiento se ejecuto, pero no aportan informacion sobre la calidad o el contenido del curriculum.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento y respuesta a preguntas, segun el modelo base Qwen3-1.7B.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (heredada del base).
- Soporte de tool calling y function calling: no confirmado en la model card; depende del base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no declaradas; dependen del base Qwen3.
- Modo "thinking": no declarado en la model card.
- Vision y audio: no soportados.
- Especializacion en "quant" (cuantizacion o finanzas cuantitativas): el nombre sugiere una orientacion, pero la model card no describe la tarea concreta.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: al ser un adaptador sobre un modelo de 1.7B, puede desplegarse en GPUs de gama media para experimentar con respuestas conversacionales sin grandes requisitos de infraestructura.
- Investigacion sobre LoRA y rsLoRA: util como ejemplo reproducible de adaptador de bajo rango con receipts de entrenamiento verificables, para estudiar el impacto del rango y del curriculum en el rendimiento.
- Fine-tuning experimental en dominios cuantitativos: si el curriculum "quant-curriculum-v1" esta orientado a cuantizacion o analisis numerico, el adaptador podria servir como punto de partida para tareas de ese dominio, aunque la model card no lo detalla.
- Educacion y demostraciones: para mostrar como se publica un adaptador PEFT con trazabilidad (hashes, receipts) en Hugging Face.
- Base para iteraciones posteriores: al ser Apache 2.0 y un adaptador, puede combinarse con otros adaptadores o reentrenarse con nuevos datos.
- Evaluacion comparativa de adaptadores: util para medir como un adaptador de 8 rangos afecta al rendimiento del base en tareas concretas, siempre que se disponga de un conjunto de evaluacion propio.
- Despliegue en entornos con recursos limitados: el modelo base de 1.7B cuantizado a 4 bits ocupa aproximadamente 1 GB, lo que permite ejecutarlo en GPUs consumer.

## Benchmarks y rendimiento

| Conjunto de prueba | Puntuacion | Perdida (medida) | Filas | Tiempo de ejecucion |
|---|---|---|---|---|
| Estate battery: 3 answerable + 3 unanswerable | 3/6 | No disponible | 6 | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato es el "estate battery" interno de 6 sondas, con 3 aciertos sobre 6, lo que indica un rendimiento limitado y no comparable con benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en FP16 requiere aproximadamente 3,4 GB; en 4-bit (como se entreno) aproximadamente 1 GB; el adaptador anade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100, H100.
- Cabe en GPU consumer: si, en la mayoria de GPUs consumer modernas (RTX 3060 12 GB o superior).
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI, transformers + PEFT. El adaptador requiere cargar el base y fusionar o aplicar el adaptador.
- Latencia y throughput estimados: no disponibles. El entrenamiento tardo 122,8 segundos en una RTX A6000 para 120 pasos, pero no se proporcionan datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Quant-Research-1.7B | 1.7B (base) + adaptador | 32.768 (base) | Apache 2.0 | Hugging Face | Adaptador LoRA, no modelo completo |
| Qwen/Qwen3-1.7B | 1.7B | 32.768 | Apache 2.0 | Hugging Face | Modelo base, sin adaptador |
| Adaptadores LoRA genericos sobre Qwen3-1.7B | 1.7B (base) + adaptador | 32.768 | Variable | Hugging Face | Depende del autor y del dataset |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un adaptador, no un modelo completo: requiere cargar Qwen/Qwen3-1.7B y aplicar el adaptador; no funciona de forma autonoma.
- Rendimiento limitado: el unico dato disponible es 3/6 en una bateria interna de 6 sondas, lo que sugiere un rendimiento modesto.
- Estado "NOT DEPLOYED": la propia model card indica que el entrenamiento no implica aprobacion para despliegue.
- Curriculum no documentado: no se detalla el contenido de quant-curriculum-v1, por lo que se desconoce que tarea mejora exactamente.
- Idiomas no declarados: no se especifica que idiomas soporta; depende del base Qwen3, que es multilingue pero con calidad variable.
- Riesgo de alucinacion: inherente a los modelos de 1.7B, especialmente en tareas de razonamiento complejo.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo base Qwen3 puede presentar sesgos conocidos.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador se distribuye sin garantias y con documentacion escasa.
- No apto para produccion sin evaluacion adicional: la falta de benchmarks publicos y de documentacion sobre el curriculum desaconseja su uso en entornos criticos sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Quant-Research-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/quant-curriculum-v1
- Organizacion: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de la organizacion: https://github.com/szl-holdings
- Receipt de evaluacion: https://huggingface.co/SZLHOLDINGS/SZL-Quant-Research-1.7B/blob/ce81c3ff2258da4009900524aefda058dc113608/evaluations/estate-battery-6probe.json
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Quant-Research-1.7B/blob/ce81c3ff2258da4009900524aefda058dc113608/training_receipt.json
- Receipt de entrenamiento (unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Quant-Research-1.7B/blob/ce81c3ff2258da4009900524aefda058dc113608/training_receipt.unsloth.json
