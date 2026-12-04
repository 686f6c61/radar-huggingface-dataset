# patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.500.5474

## Resumen

webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.500.5474 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un banco de pruebas de compra electronica en el que el modelo debe navegar un catalogo, buscar productos y completar objetivos sinteticos en varios pasos. Lo publica el usuario patrickamadeus como parte de una linea de experimentos de investigacion sobre aprendizaje de agentes mediante "early experience", siguiendo el metodo descrito por Zhang et al. (arXiv 2510.08558) y utilizando el conjunto de datos osunlp/early-experience.

El modelo no introduce arquitectura nueva: es un transformer decoder-only de 3.606.752.256 parametros, heredado integramente de Llama 3.2 3B Instruct, con la misma ventana de contexto y tokenizador del modelo base. La relevancia es acotada y experimental: se trata de un checkpoint intermedio (actualizacion 500 de 5.474), entrenado solo 0,09 epocas sobre 21.894 filas, y con una tasa de exito declarada del 3,5% en el conjunto de prueba del autor. No es un modelo de proposito general ni un asistente listo para produccion.

Su interes para desarrolladores e investigadores radica en la reproducibilidad del pipeline (LlamaFactory, DeepSpeed ZeRO-2, 4 x A100 40GB) y en que documenta de forma explicita las decisiones de datos y evaluacion, incluidas sus limitaciones metodologicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, denso) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo del modelo base no detallado en la informacion disponible |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos en bf16) |
| Idiomas soportados | no disponibles (heredados del modelo base, no documentados por el autor) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones: transformer decoder-only denso con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios. El ajuste es de parametros completos en bf16 con gradient checkpointing, ejecutado con LlamaFactory sobre 4 x A100 40GB en paralelo de datos con DeepSpeed ZeRO-2. El optimizador es paged AdamW de 8 bits con learning rate 1e-05, schedule coseno con 3% de warmup y semilla 0. El lote es de 4 filas por actualizacion (una por GPU) con longitud maxima de 4.096 tokens, y la perdida se calcula sobre todos los turnos del asistente en filas multiturno.

Los datos de entrenamiento son las filas publicadas de WebShop dentro de osunlp/early-experience: 15.678 filas de experto procedentes de las demostraciones humanas incluidas y 6.216 filas de reflexion del propio release, mezcladas. El checkpoint publicado corresponde a la actualizacion 500 de un schedule de 5.474 actualizaciones, es decir, 0,09 epocas sobre 21.894 filas. La evaluacion se hizo sobre 256 episodios generados como en la validacion de verl-agent (semillas 1000+), con un catalogo de 1.000 productos, objetivos sinteticos, un maximo de 15 pasos y decodificacion con temperatura 0,4 y top-p 1,0. No hay conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista segun el propio autor.

## Capacidades

- Navegacion de entornos WebShop: generacion de acciones de busqueda, seleccion de producto y compra dentro del bucle del agente.
- Razonamiento multi-paso de horizonte corto (hasta 15 pasos en evaluacion).
- Generacion de texto conversacional multiturno heredada del modelo base Instruct.
- Aprendizaje a partir de filas de reflexion propias combinadas con demostraciones de experto.
- No hay evidencia de soporte de tool calling o function calling especifico en la informacion disponible.
- No hay evidencia de modo thinking, vision, audio ni capacidades multimodales.
- Capacidades multilingues no documentadas por el autor.

## Casos de uso

- Investigacion sobre aprendizaje de agentes: servir como checkpoint de referencia para reproducir el metodo de early experience de Zhang et al. y comparar curvas de entrenamiento en WebShop.
- Estudio de mezcla de datos experto/reflexion: permite analizar como afecta la inclusion de 6.216 filas de reflexion frente a las 15.678 de experto en una tarea de decision secuencial.
- Baseline para evaluacion con verl-agent: utilizable como punto de partida en el pipeline de validacion descrito (256 episodios, catalogo de 1.000 productos, 15 pasos) para medir mejoras de recetas posteriores.
- Analisis de checkpoints intermedios: al publicarse en la actualizacion 500 de 5.474, sirve para estudiar el comportamiento temprano del ajuste fino completo antes de la convergencia.
- Prototipado de agentes de compra en entornos simulados: permite experimentar con politicas de busqueda y seleccion sin coste real, siempre en el entorno WebShop y no en produccion.
- Docencia y ejercicios de evaluacion de agentes: su model card documenta explicitamente el sesgo de seleccion de checkpoint, lo que lo convierte en un caso practico util para discutir metodologia de evaluacion.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Tasa de exito en WebShop | 3,5% | 256 episodios, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0, checkpoint 500/5.474 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar, ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; el repo ocupa 7,2 GB.
- Entrenamiento documentado: 4 x A100 40GB con DeepSpeed ZeRO-2 y gradient checkpointing.
- GPU recomendadas para inferencia: A100 40GB o H100 para lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para bf16 en una sola GPU.
- Cabe en GPU de consumo con 24 GB en bf16; con cuantizacion a 8 o 4 bits cabria en tarjetas de 8-12 GB, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: transformers con safetensors; vLLM, TGI o llama.cpp/Ollama requeririan conversion o cuantizacion propia, no incluidas en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.500.5474 | 3,6B | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 27 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | contexto nativo del base | Asistente general | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints de la misma receta (bs16-ciai) | 3,6B | 4.096 | Agente WebShop | llama3.2 | Referenciados en la model card, sin datos de rendimiento publicados |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Tasa de exito muy baja (3,5%): no es adecuado para uso en produccion ni para tareas reales de compra.
- Checkpoint intermedio: solo 0,09 epocas y 500 de 5.474 actualizaciones; el modelo esta lejos de la convergencia del schedule.
- Evaluacion optimista: no hay conjunto de validacion separado y los checkpoints se comparan sobre el mismo conjunto de prueba, tal como advierte el autor.
- Desajuste entre entrenamiento y prueba: el entrenamiento usa demostraciones humanas sobre el catalogo completo y la prueba objetivos sinteticos sobre un catalogo de 1.000 productos.
- Riesgo de alucinacion: heredado de un modelo de 3B ajustado con pocos datos; puede generar acciones o referencias de producto inexistentes.
- Sesgos: no documentados por el autor; los sesgos del modelo base Llama 3.2 3B Instruct no se han reevaluado tras el ajuste.
- Idiomas: no documentados; el ajuste se realiza sobre datos en ingles de WebShop, lo que puede degradar el rendimiento en castellano.
- Licencia: Llama 3.2 Community License, con las restricciones de uso comercial y de redistribucion que impone; revisar antes de cualquier despliegue.
- Solo se publican pesos, sin estado del optimizador, lo que limita reanudar el entrenamiento exactamente desde este punto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.500.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Conjunto de datos: https://huggingface.co/datasets/osunlp/early-experience
- Paper del metodo: Zhang et al., Agent Learning via Early Experience, arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Framework de entrenamiento: LlamaFactory (https://github.com/hiyouga/LLaMA-Factory)
- Entorno de evaluacion: verl-agent (https://github.com/langfengQ/verl-agent)
