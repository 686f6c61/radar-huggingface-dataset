# Vxtzq/Crowd-v1.6

## Resumen

Crowd-v1.6 es un modelo de lenguaje de tipo transformer, con aproximadamente 1.007 millones de parámetros, desarrollado por el proyecto comunitario CrowdGPT (organización Vxtzq). Se trata de la tercera arquitectura oficial del proyecto, un modelo distribuido de forma comunitaria en el que los participantes contribuyen cómputo para entrenar un modelo compartido. El modelo se publica con pesos parcialmente entrenados: no es un modelo listo para producción, sino una definición de arquitectura y formato de pesos común que los clientes de CrowdGPT descargan y entrenan colectivamente.

El modelo se ha entrenado con 84.500 millones de tokens hasta la fecha, utilizando los conjuntos de datos openbmb/Ultra-FineWeb-L3, HuggingFaceFW/fineweb y Vxtzq/CrowdGPT. Su arquitectura es un transformer causal con atención de consulta agrupada (GQA), codificación posicional rotatoria (RoPE), MLP SwiGLU y un mecanismo adicional denominado EngramMemory, una tabla de embeddings dispersa de 227.865 buckets alojada en CPU que actúa como memoria de n-gramas.

Es relevante ahora porque representa un enfoque poco habitual: un modelo de ~1B de parámetros entrenado de forma distribuida por una comunidad, con licencia GPL-3.0 en el repositorio de Hugging Face (aunque la model card menciona MIT, lo que supone una discrepancia a tener en cuenta). El estado de entrenamiento en progreso implica que sus pesos iniciales contienen conocimiento lingüístico parcial y no debe esperarse texto muy coherente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA, RoPE, SwiGLU y EngramMemory |
| Parametros totales | 1.007.787.392 (~1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | "ia" (etiqueta declarada en el repositorio; no se especifica más) |
| Licencia | GPL-3.0 en Hugging Face; MIT en la model card (discrepancia) |
| Formato de pesos | safetensors (model_bf16.safetensors, engram_bf16.safetensors) |

## Arquitectura y entrenamiento

Crowd-v1.6 es un transformer causal decoder-only de 24 capas, dimensión oculta de 1.536, 16 cabezas de atención y 4 cabezas KV (GQA con 4 grupos de repetición), dimensión de cabeza de 96, dimensión oculta del MLP de 2.560 y vocabulario de 151.669 tokens. Utiliza RoPE con theta de 10.000, MLP SwiGLU, weight tying (compartición de pesos entre embedding de entrada y proyección de salida) e inicialización normal con σ = 0,02. La atención es causal y con chunking.

El componente diferencial es EngramMemory: una tabla de embeddings dispersa con 227.865 buckets y 350 millones de parámetros alojados en CPU, que indexa pares de tokens consecutivos mediante un hash (px * 1000003 + idx) mod ENG_NUM_BUCKETS. Esto funciona como una memoria de n-gramas que complementa la atención. El entrenamiento se ha realizado sobre 84.500 millones de tokens procedentes de Ultra-FineWeb-L3, fineweb y el propio dataset CrowdGPT. No se documenta uso de RLHF, DPO ni ajuste por instrucciones. El estado del modelo es "training in progress", con pesos parciales destinados a ser continuados por la infraestructura de entrenamiento distribuido de CrowdGPT.

## Capacidades

- Generación de texto autoregresiva en formato causal (estado actual: parcialmente entrenado, coherencia limitada).
- Arquitectura preparada para ser consumida por la infraestructura de entrenamiento distribuido de CrowdGPT.
- Soporte de contexto de hasta 2.048 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking) ni etiquetas think.
- No se documenta visión, audio ni multimodalidad.
- Capacidades multilingües: no disponibles (la etiqueta de idioma es "ia", sin más detalle).

## Casos de uso

- Investigación sobre entrenamiento distribuido: el modelo sirve como banco de pruebas para estudiar cómo converge un transformer de ~1B entrenado por participantes comunitarios con cómputo heterogéneo, gracias a su formato de pesos común y a la infraestructura de CrowdGPT.
- Experimentación con memoria de n-gramas (EngramMemory): investigadores pueden evaluar el impacto de una tabla de embeddings dispersa en CPU sobre la perplejidad y la coherencia en tareas de modelado de lenguaje, comparándola con atención pura.
- Base para fine-tuning posterior: una vez completado el preentrenamiento, los pesos pueden servir como punto de partida para ajuste supervisado en dominios concretos, dado el tamaño manejable de ~1B de parámetros.
- Estudio de arquitecturas GQA y weight tying: el código de inferencia publicado permite analizar el efecto de 4 cabezas KV frente a 16 cabezas de consulta en modelos de este tamaño.
- Reproducción de pipelines de entrenamiento comunitario: el repositorio de GitHub y el formato safetensors permiten replicar el flujo de descarga y contribución de cómputo del proyecto CrowdGPT.
- Evaluación de licencias y gobernanza en IA abierta: la discrepancia entre GPL-3.0 y MIT en la documentación lo convierte en un caso de estudio sobre gestión de licencias en proyectos comunitarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para los pesos del transformer (~1B parámetros × 2 bytes), más el estado de activaciones y caché KV para 2.048 tokens.
- La tabla EngramMemory (350 millones de parámetros) se aloja en CPU según el código de inferencia, por lo que no consume VRAM pero sí memoria RAM del sistema.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente para bf16; una RTX 3060, RTX 4060 o superior puede ejecutarlo. Para entrenamiento distribuido se recomiendan GPUs con mayor memoria (A100, H100) según el tamaño de batch.
- Cabe en GPU de consumo: sí, en tarjetas con 4-6 GB o más de VRAM.
- Opciones de despliegue: el código de inferencia publicado usa PyTorch y safetensors directamente; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El código de inferencia se marca como "for testing only" y con deprecación futura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Crowd-v1.6 | ~1B | 2.048 | GPL-3.0 / MIT (discrepancia) | Entrenamiento en progreso | Hugging Face |
| TinyLlama-1.1B | ~1,1B | 2.048 | Apache 2.0 | Completado | Hugging Face |
| Pythia-1B | ~1B | 2.048 | Apache 2.0 | Completado | Hugging Face |
| SmolLM-1.7B | ~1,7B | 2.048 | Apache 2.0 | Completado | Hugging Face |

Los modelos comparables son transformers de ~1B de parámetros con contexto de 2.048 tokens. La diferencia principal de Crowd-v1.6 es su estado de entrenamiento parcial y su enfoque distribuido comunitario, frente a modelos completados y con benchmarks publicados como TinyLlama o Pythia. No se dispone de datos de rendimiento comparativo para Crowd-v1.6.

## Limitaciones y advertencias

- El modelo está en entrenamiento: sus pesos son parciales y no debe esperarse texto coherente ni utilidad en producción.
- Riesgo elevado de alucinación y salidas sin sentido debido al estado incompleto del preentrenamiento.
- Contexto limitado a 2.048 tokens, insuficiente para tareas que requieran ventanas largas.
- Idiomas soportados: solo se declara "ia", sin especificación de cobertura lingüística real.
- Discrepancia de licencia: el repositorio de Hugging Face declara GPL-3.0 mientras la model card indica MIT. Para uso comercial es imprescindible aclarar cuál aplica, ya que GPL-3.0 impone obligaciones copyleft.
- El código de inferencia publicado se marca como "for testing only" y será deprecado en versiones futuras.
- No se documentan sesgos conocidos, pero al estar entrenado sobre FineWeb y Ultra-FineWeb-L3 es previsible que herede sesgos de datos web.
- El componente EngramMemory requiere gestión explícita en CPU, lo que añade complejidad de despliegue frente a un transformer estándar.
- No hay soporte documentado para tool calling, agentes ni despliegue con servidores de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Vxtzq/Crowd-v1.6
- Repositorio GitHub: https://github.com/Vxtzq/CrowdGPT
- Sitio del proyecto: https://crowdgpt.net
- Dataset Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset CrowdGPT: https://huggingface.co/datasets/Vxtzq/CrowdGPT
