# tjarvis91/qovaryx-1b-scratch-base

## Resumen

Qovaryx 1B scratch base es un checkpoint de investigación publicado por Thomas D. Jarvis (JE Horizon LLC) bajo el identificador `tjarvis91/qovaryx-1b-scratch-base`. Se trata de un sustrato de pesos inicializados aleatoriamente con arquitectura decoder-only de tipo transformer, pensado como punto de partida para experimentos de preentrenamiento desde cero, no como un modelo utilizable. El propio autor advierte de forma explícita que los pesos no han sido entrenados y que el artefacto no puede realizar ninguna tarea de lenguaje o clasificación útil sin un entrenamiento previo.

La configuración publicada define un modelo de anchura 2048, 22 capas de decodificador, 16 cabezas de atención, anchura de feed-forward de 5504 y vocabulario de 20 242 tokens, con una longitud máxima de secuencia configurada de 4096 tokens. El repositorio incluye `pytorch_model.bin`, un tokenizador y código de envoltura personalizado (`configuration_qovaryx.py`, `modeling_qovaryx.py`, `_qovaryx_decoder.py`) que requiere `trust_remote_code=True` para cargarse con Transformers.

Su relevancia es acotada y de carácter metodológico: sirve como plantilla reproducible para quienes quieran estudiar el coste de entrenar un transformer de escala ~1B o comparar estrategias de inicialización y curriculum de preentrenamiento. No debe confundirse con los checkpoints especializados Q-* del mismo autor ni con el producto comercial Qovaryx 3.1.22.0, que es un rebalanceador determinista de carteras de ETF sin componentes de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`QovaryxForCausalLM`), pesos inicializados aleatoriamente |
| Parametros totales | No disponible (la etiqueta "1B" del nombre es una etiqueta de familia, no una medición) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (máximo configurado) |
| Tipos de cuantizacion | No disponible (solo se publica `pytorch_model.bin` en precisión original) |
| Idiomas soportados | Inglés (declarado en metadatos; sin capacidad efectiva al no estar entrenado) |
| Licencia | Apache-2.0 |
| Formato de pesos | `pytorch_model.bin` (PyTorch); la v2 del mismo autor usa safetensors |

Parámetros arquitectónicos adicionales publicados en `config.json`: anchura 2048, 22 capas de decodificador, 16 cabezas de atención, anchura de feed-forward 5504, vocabulario 20 242.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con atención multi-cabeza y feed-forward de tipo denso, empaquetado en una clase personalizada `QovaryxForCausalLM`. El autor menciona "mecanismos de arquitectura opcionales" que requieren código, configuración y entrenamiento compatibles, pero no detalla cuáles ni certifica su comportamiento sin entrenamiento. No hay innovaciones técnicas verificadas (ni decodificación especulativa, ni atención lineal, ni MoE) documentadas en la información disponible.

No se ha realizado ningún entrenamiento: el repositorio contiene pesos aleatorios y el autor declara explícitamente `n = 0` evaluaciones de tarea. No se especifican número de tokens, composición del dataset, ni fases de RLHF, DPO o SFT, porque no existen. El repositorio incluye `train_quickstart.py` como referencia de entrenamiento, pero su ejecución no está documentada ni validada en esta actualización.

## Capacidades

- Ninguna capacidad de lenguaje efectiva: los pesos son aleatorios y no han aprendido representaciones.
- No hay generación de texto coherente, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No hay capacidades multilingües reales (el campo `language: en` es declarativo).
- No dispone de modo de pensamiento, visión ni audio.
- Única utilidad: servir como inicialización reproducible para pipelines de preentrenamiento e investigación sobre dinámica de entrenamiento.

## Casos de uso

- Investigación sobre inicialización: comparar distintas semillas y esquemas de inicialización (por ejemplo, escalado de varianza por capa) partiendo de este checkpoint y midiendo la pérdida en los primeros miles de pasos.
- Estudio de curriculum de preentrenamiento: usar el tokenizador y la configuración de 4096 tokens para experimentos controlados con corpus pequeños y observar curvas de aprendizaje.
- Benchmark de infraestructura: medir throughput y uso de memoria de frameworks de entrenamiento (FSDP, DeepSpeed, Megatron-LM) con una arquitectura fija de 22 capas y anchura 2048 antes de escalar a modelos mayores.
- Docencia y formación: ilustrar en cursos la diferencia entre un checkpoint inicializado y un modelo entrenado, inspeccionando pesos y activaciones sin coste de cómputo relevante.
- Reproducibilidad de artefactos: servir como referencia archivada (revisión `59d51c49e5f0`) para trabajos que necesiten citar exactamente el estado inicial de un experimento.
- Pruebas de integración de código personalizado: validar el flujo `AutoConfig`/`AutoModelForCausalLM` con `trust_remote_code=True` en entornos aislados antes de adoptar wrappers propios en modelos entrenados.
- Línea base negativa: usar sus salidas como control en evaluaciones para demostrar que una métrica no se obtiene por azar estructural.

## Benchmarks y rendimiento

El `model-index` del autor declara una lista de resultados vacía (`results: []`). No se han publicado resultados de benchmarks en la información disponible, y el autor afirma explícitamente que no reclama ningún resultado de rendimiento de tarea para estos pesos aleatorios.

## Requisitos de hardware

- VRAM estimada para inferencia: no certificada por el autor. Como referencia de orden de magnitud, un transformer denso de ~1B parámetros en fp32 ocupa aproximadamente 4 GB de pesos; en fp16/bf16, unos 2 GB, más activaciones y caché KV para 4096 tokens.
- GPU recomendadas: no disponible (el autor no certifica compatibilidad con ningún hardware concreto).
- GPU de consumo: previsiblemente cabe en GPUs con 8 GB o más en fp16, pero es una estimación derivada del tamaño del repositorio (2,1 GB) y no una garantía del autor.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la única interfaz documentada. No hay soporte confirmado para vLLM, llama.cpp, Ollama ni TGI, y el flag `inference: false` de la model card desaconseja su uso como modelo de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qovaryx-1b-scratch-base | Etiqueta "1B" (no medida) | 4096 | Pesos aleatorios, sin entrenar | Apache-2.0 | Hugging Face, `pytorch_model.bin` |
| qovaryx-1b-scratch-base-v2 | Etiqueta "1B" | No disponible | Pesos aleatorios, sin entrenar | Apache-2.0 (según metadatos del autor) | Hugging Face, safetensors, carga estándar |
| qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental | Etiqueta "1B" | No disponible | Pesos aleatorios, experimental | No disponible | Hugging Face |
| Modelos entrenados de ~1B (p. ej. familia Llama, Qwen, SmolLM) | ~1B reales | 2048-32 768 según modelo | Entrenados y evaluados | Varía (Llama, Apache-2.0, etc.) | Hugging Face, GGUF, vLLM, Ollama |

La comparación con modelos entrenados de escala similar solo es pertinente para contextualizar: este checkpoint no compite en capacidad porque no ha sido entrenado. Frente a sus propias versiones v2 y v3, la diferencia práctica es el formato de pesos (bin frente a safetensors) y la interfaz de carga (wrapper personalizado frente a Transformers estándar); v2 no es compatible a nivel de checkpoint con v1.

## Limitaciones y advertencias

- Pesos aleatorios: cualquier salida es ruido estadístico; no debe desplegarse en producción ni evaluarse como si fuera un modelo de lenguaje.
- El tamaño "1B" del nombre es una etiqueta de familia, no un recuento verificado de parámetros ni un resultado de benchmark.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del autor; hay que revisar `modeling_qovaryx.py`, `configuration_qovaryx.py` y `_qovaryx_decoder.py` antes de cargarlo.
- Solo se distribuye en `pytorch_model.bin`; no hay GGUF ni safetensors en esta revisión, lo que limita su uso con herramientas de inferencia habituales.
- El campo `inference: false` de la model card indica que no está pensado para inferencia.
- No es compatible a nivel de checkpoint con la v2 del mismo autor.
- Los resultados de los especialistas Q-* entrenados no pueden atribuirse a este checkpoint.
- El autor desvincula este repositorio del producto comercial Qovaryx 3.1.22.0 (rebalanceador de ETF) y advierte de que los clasificadores entrenados sobre esta arquitectura no constituyen una señal de trading.
- Licencia Apache-2.0 permite uso comercial del código y los pesos, pero deben revisarse por separado las dependencias de terceros y los datos de entrenamiento que se utilicen.
- No hay garantía de compatibilidad con hardware concreto ni de soporte en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base
- Revisión archivada: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base/tree/59d51c49e5f01d262db37a1763280041b230e631
- Versión v2: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base-v2
- Versión v3 experimental: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental
- Notas de la familia scratch bases: https://jehorizon.com/research/qovaryx-scratch-bases/
- Página de investigación de JE Horizon: https://jehorizon.com/research/
- Repositorio GitHub de resúmenes e citas: https://github.com/jarvist0254/research
- Notas públicas de investigación: https://github.com/thron-j/qovaryx-ai-research
- Colección en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Registro de superficies canónicas: https://jehorizon.com/status/
- Producto Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Umbral de preparación para trading: https://jehorizon.com/research/trading-readiness-bar/
- Información corporativa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Contacto de soporte: support@jehorizon.com
