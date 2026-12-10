# nyu-visionx/solaris

## Resumen

Solaris es un modelo de mundo (world model) generativo de vídeo para Minecraft multijugador, desarrollado por el grupo NYU Vision-X. Dado un estado visual y las acciones de varios jugadores, el modelo predice fotogramas futuros coherentes del entorno compartido, lo que permite simular dinámicas de juego con múltiples agentes simultáneos. Se trata de un modelo de difusión vídeo-a-vídeo construido sobre la arquitectura de Wan 2.1 (con su VAE 3D y codificador CLIP), adaptada al dominio de Minecraft.

El modelo se entrena en tres etapas: un preentrenamiento monojugador inicializado desde Matrix Game 2.0, una fase bidireccional multijugador y una fase causal multijugador que habilita la generación autoregresiva en tiempo real. Su relevancia actual radica en que aborda un problema poco explorado: modelar interacciones entre varios agentes dentro de un mismo mundo generado, algo clave para investigación en agentes, simulación y generación de vídeo condicionada por acciones.

Los pesos se distribuyen en formato JAX (no safetensors ni GGUF), con un repositorio de 29,2 GB que incluye los pesos finales, los intermedios de cada etapa y los modelos auxiliares necesarios (CLIP, VAE, inicializaciones). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo (world model) basado en Wan 2.1, con VAE 3D y codificador CLIP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionado por acciones y fotogramas, no por tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; dominio Minecraft) |
| Licencia | Apache 2.0 |
| Formato de pesos | JAX (`.pt` en el repo, ejecutables vía el repositorio GitHub oficial) |

## Arquitectura y entrenamiento

Solaris es un modelo de difusión para generación de vídeo condicionada por acciones, construido sobre los componentes de Wan 2.1: un VAE 3D para comprimir el vídeo y un codificador CLIP para las condiciones visuales. La innovación principal es la extensión a múltiples jugadores: el modelo recibe acciones de varios agentes (teclado, con la MLP de acciones ampliada a 23 dimensiones en la inicialización) y genera el siguiente estado del mundo compartido de forma coherente entre jugadores.

El entrenamiento se organiza en tres etapas documentadas en el repositorio: (1) preentrenamiento monojugador bidireccional inicializado desde Matrix Game 2.0, (2) entrenamiento multijugador bidireccional, y (3) entrenamiento multijugador causal, que produce el modelo final capaz de generación autoregresiva. El repositorio incluye los checkpoints intermedios de cada etapa (`sp_bidirectional_pretrain_120000.pt`, `mp_bidirectional_120000.pt`, `mp_causal_60000.pt`). No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de vídeo de mundo en Minecraft condicionada por acciones de jugador.
- Modelado multijugador: simula dinámicas con varios agentes simultáneos en el mismo entorno.
- Generación causal autoregresiva (modelo final `solaris.pt`) para predicción de fotogramas en secuencia.
- Variante bidireccional para generación no causal (checkpoint de etapa 2).
- Inicialización monojugador disponible para experimentación (etapa 1).
- Integración con los componentes de Wan 2.1 (CLIP y VAE 3D) para inferencia y entrenamiento.
- No dispone de tool calling, capacidades de texto, visión general ni razonamiento lingüístico: es un modelo específico de dominio.

## Casos de uso

- Investigación en world models: servir de base para estudiar cómo se modelan interacciones multiagente en entornos generados, usando los checkpoints intermedios para analizar cada etapa de entrenamiento.
- Simulación de entornos para agentes: generar trayectorias visuales de Minecraft multijugador para entrenar o evaluar agentes de RL sin necesidad de ejecutar el juego real.
- Generación de vídeo condicionada por acciones: producir clips de gameplay sintético controlados por secuencias de acciones de teclado para datasets de vídeo.
- Benchmarking de modelos de mundo: comparar la coherencia temporal y la consistencia entre jugadores frente a otros world models de vídeo.
- Prototipado de herramientas creativas: generar escenas de Minecraft con múltiples personajes para previsualización o contenido.
- Reproducción de experimentos académicos: al publicarse pesos de todas las etapas, permite replicar el pipeline de entrenamiento y ablation studies.
- Desarrollo de variantes: la licencia Apache 2.0 y la disponibilidad de pesos intermedios facilitan fine-tuning sobre dominios o configuraciones de jugadores distintas (existe ya una variante de tres jugadores en `daohanlu/solaris-3player`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo pesa 29,2 GB e incluye pesos finales, intermedios y modelos auxiliares, por lo que el modelo final requiere presumiblemente una GPU de gama alta, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio y la naturaleza de difusión de vídeo, es probable que requiera GPUs de datacenter (A100/H100), pero no se especifica.
- Opciones de despliegue: inferencia vía el repositorio GitHub oficial (JAX); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Multijugador | Licencia | Disponibilidad |
|---|---|---|---|---|
| Solaris | World model de vídeo (difusión, Wan 2.1) | Sí | Apache 2.0 | Pesos en HF (JAX) |
| Matrix Game 2.0 | World model de vídeo interactivo | No (monojugador) | no disponible | Pesos en HF |
| Wan 2.1 | Modelo de generación de vídeo | No | no disponible | Pesos en HF/GitHub |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo modela Minecraft; no es un modelo general de vídeo ni de lenguaje.
- Formato JAX: requiere el repositorio GitHub oficial para su ejecución; no hay soporte estándar en pipelines de Hugging Face Transformers.
- Pesos en `.pt` dentro de un repo de 29,2 GB: la descarga e infraestructura de inferencia son costosas.
- No se documentan sesgos, tasas de alucinación visual ni métricas de fidelidad en la información disponible.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar producción.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la dependencia de componentes de Wan 2.1 y Matrix Game 2.0 puede introducir condiciones adicionales no detalladas.
- Modelo de investigación con 0 descargas en el momento de la consulta: ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/nyu-visionx/solaris
- Página del proyecto: https://solaris-wm.github.io/
- Paper (arXiv): https://huggingface.co/papers/2602.22208
- Repositorio GitHub: https://github.com/solaris-wm/solaris
- Variante de tres jugadores: https://huggingface.co/daohanlu/solaris-3player
- Pesos de Matrix Game 2.0: https://huggingface.co/Skywork/Matrix-Game-2.0/tree/main/base_distilled_model
- Repositorio Wan 2.1: https://github.com/Wan-Video/Wan2.1
