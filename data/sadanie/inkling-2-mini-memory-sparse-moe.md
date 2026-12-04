# Sadanie/Inkling-2-Mini-Memory-Sparse-MoE

## Resumen

Inkling-2-Mini-Memory-Sparse-MoE es un adaptador publicado por el usuario Sadanie sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mixture-of-experts (MoE) desarrollado por Thinking Machines. El adaptador implementa una tecnica denominada Memory-Sparse MoE (MS-MoE) que reduce el consumo de memoria en inferencia cargando solo una fraccion de los expertos por capa en lugar de la totalidad. El modelo base completo ocupa 17,3 GB en cuantizacion de 4 bits, lo que lo hace inviable en Macs de 16 GB; con este adaptador se ejecuta en unos 9 GB.

La innovacion principal es un modelo predictor (denominado "receptionist") construido sobre Qwen3-Embedding-0.6B que, dada la pregunta del usuario, selecciona 64 de los 128 expertos por capa antes de la inferencia. Solo esos expertos se cargan en memoria. El router y un adaptador LoRA de atencion (rango 16) se reentrenan para operar con ese subconjunto, mientras que los pesos de los expertos permanecen congelados e inalterados respecto al modelo original.

El modelo es relevante para el despliegue local de MoE en hardware de consumo Apple Silicon: demuestra que es posible mantener una calidad cercana al modelo completo (dentro de 2,5 puntos en code, math y knowledge) con la mitad de los expertos en memoria. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con 128 expertos por capa y 8 activos por token; adaptador MS-MoE sobre el modelo base |
| Parametros totales | no disponible (modelo base Inkling-2-Mini; el repo del adaptador ocupa 1,0 GB) |
| Parametros activos | 8 de 128 expertos por capa (top-8 routing) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (modelo base mlx-community/Inkling-2-Mini-4bit); embeddings en fp16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores: receptionist, router, attention_lora), npy (expert_prior, embed_f16); libreria MLX |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer MoE con 24 capas, cada una con 128 expertos y routing top-8 (8 expertos activos por token). El adaptador MS-MoE anade tres componentes entrenados: un receptionist (red pequena sobre Qwen3-Embedding-0.6B y los embeddings de tokens de Inkling) que predice que 64 expertos por capa usara una respuesta; un router reentrenado para las 24 capas; y un LoRA de rango 16 sobre las proyecciones de atencion. Los pesos de los expertos no se modifican.

El proceso de entrenamiento consistio en: (1) ejecutar el modelo completo sobre 18.271 preguntas (codigo, matematicas, ciencia, chat general y varios idiomas) registrando los expertos usados por cada respuesta; (2) entrenar el receptionist para predecir esa seleccion a partir solo de la pregunta, logrando que sus 64 elecciones por capa cubran aproximadamente el 90% del uso real de expertos; (3) fine-tuning del router y del LoRA de atencion durante dos epocas con el equipo restringido a las elecciones del receptionist, usando las salidas del modelo completo como objetivo. En modo chat, cada mensaje nuevo obtiene sus propias selecciones mezcladas al 50% con las anteriores para minimizar el intercambio de expertos entre turnos.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (thinking effort configurable; el benchmark usa effort 0).
- Razonamiento de codigo: resuelve problemas tipo MBPP con 89,1% de acierto.
- Razonamiento matematico: GSM8K con 95,3%.
- Conocimiento general: MMLU con 76,0%.
- Soporte de conversacion multi-turno mediante el modo `--chat` del script `run.py`.
- Verificacion de integridad del predictor de expertos mediante `--check` (reporta ~99% de coincidencia con las selecciones de referencia).
- Capacidades multilingues: el modelo base fue entrenado con datos en varios idiomas, pero la model card declara unicamente ingles como idioma soportado.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE en Macs de 16 GB: permite ejecutar un modelo que de otro modo requeriria 17,3 GB solo de pesos, cargando 64 de 128 expertos por capa y manteniendo un pico de 9 GB de memoria.
- Asistente de codigo en portatil: con 89,1% en MBPP, es adecuado para autocompletado, generacion de funciones y explicacion de codigo en un entorno de desarrollo local sin GPU dedicada.
- Resolucion de problemas matematicos paso a paso: el 95,3% en GSM8K lo hace util para tutoria o verificacion de calculos en aplicaciones educativas.
- Prototipado de agentes conversacionales en Apple Silicon: el modo chat con seleccion incremental de expertos permite conversaciones multi-turno con bajo coste de intercambio entre mensajes.
- Evaluacion e investigacion sobre routing MoE: el repositorio incluye el receptionist, el router fine-tuned y las selecciones de referencia, lo que permite reproducir y analizar el comportamiento del routing.
- Demostracion de tecnicas de reduccion de memoria para MoE: sirve como referencia para estudiar como el fine-tuning del router compensa la restriccion a un subconjunto de expertos (de 73,2% a 89,1% en MBPP).
- Despliegue en entornos con memoria limitada y sin conectividad: al ejecutarse enteramente en local con MLX, es apto para escenarios offline en hardware Apple.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificacion greedy, thinking effort 0, 64 de 128 expertos por capa):

| Test | Modelo completo | Sin fine-tuning | MS-MoE (este adaptador) |
|---|---|---|---|
| Code, MBPP (257 problemas) | 91,4% | 73,2% | 89,1% |
| Math, GSM8K (1.319 problemas) | 95,4% | 92,6% | 95,3% |
| Knowledge, MMLU (3.000 preguntas) | 78,0% | 75,4% | 76,0% |

Rendimiento en hardware: en un MacBook M1 de 16 GB, pico de memoria de 9,0 GB, aproximadamente 10 tokens por segundo y unos 20 segundos para cargar los expertos en la primera pregunta.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,0 GB de pico en inferencia (frente a 17,3 GB del modelo base en 4 bits).
- Hardware objetivo: Mac con Apple Silicon y 16 GB de memoria; probado en M1.
- Espacio en disco: aproximadamente 20 GB libres (incluye la descarga del modelo base de 17 GB).
- No cabe ni esta soportado en GPU NVIDIA ni en CUDA: la implementacion es exclusivamente MLX.
- Opciones de despliegue: script `run.py` incluido en el repositorio; requiere `mlx==0.32.4` y un commit concreto de `mlx-lm` (0c4c99192230f1943dd468d297f0b8a64ae7b7c2) que anade soporte para Inkling.
- Throughput: aproximadamente 10 tokens por segundo en M1; latencia de carga inicial de expertos de unos 20 segundos.
- Recomendacion del autor: cerrar otras aplicaciones pesadas antes de ejecutar; el script comprueba memoria libre y avisa si es insuficiente.

## Comparativa con modelos similares

| Modelo | Parametros / expertos | Contexto | MBPP | GSM8K | MMLU | Licencia | Hardware |
|---|---|---|---|---|---|---|---|
| Inkling-2-Mini (completo, 4 bits) | MoE, 128 expertos/capa, top-8 | no disponible | 91,4% | 95,4% | 78,0% | Apache 2.0 | 17,3 GB, requiere >16 GB |
| Inkling-2-Mini-Memory-Sparse-MoE | MoE, 64 de 128 expertos en memoria | no disponible | 89,1% | 95,3% | 76,0% | Apache 2.0 | 9 GB, Mac 16 GB |
| Inkling-2-Mini sin fine-tuning (64 expertos) | MoE, 64 de 128 expertos | no disponible | 73,2% | 92,6% | 75,4% | Apache 2.0 | 9 GB, Mac 16 GB |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en Mac con Apple Silicon mediante MLX; no hay soporte para CUDA, ROCm ni CPU generica.
- Idioma declarado: unicamente ingles. El uso en castellano no esta garantizado ni evaluado.
- El receptionist acierta aproximadamente el 90% del uso real de expertos; el 10% restante puede degradar la calidad en dominios no representados en las 18.271 preguntas de entrenamiento.
- La perdida de calidad respecto al modelo completo es medible: 2,3 puntos en MBPP y 2,0 puntos en MMLU; en tareas fuera de code, math y knowledge el impacto no esta documentado.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Requiere descargar el modelo base de 17 GB en el primer uso, ademas del repositorio del adaptador (1,0 GB).
- Dependencia de una version concreta y fijada de `mlx-lm` (commit especifico); actualizaciones de la libreria pueden romper la compatibilidad.
- El rendimiento de 10 tokens por segundo en M1 puede ser insuficiente para aplicaciones interactivas de baja latencia.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el adaptador es un trabajo de un tercero sobre el modelo de Thinking Machines.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sadanie/Inkling-2-Mini-Memory-Sparse-MoE
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Conversion 4-bit MLX del modelo base: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit
- Modelo de embeddings usado por el receptionist: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Articulo tecnico del autor: https://medium.com/@rotteveeladan/mixture-of-experts-models-are-built-wrong-for-laptops-and-local-hardware-9a45165d65d6
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
