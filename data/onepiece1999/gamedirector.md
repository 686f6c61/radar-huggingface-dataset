# onepiece1999/GameDirector

## Resumen

GameDirector es un conjunto de checkpoints entrenados para la construccion de agentes que juegan videojuegos mediante un modelo de mundo (world model) causal y autoregresivo. Lo desarrolla el autor identificado como onepiece1999 y el laboratorio YeyingLab, y se publica bajo licencia Apache 2.0. El repositorio contiene tres familias de pesos: AttackNet (detector de impactos para tres juegos), SituationNet (estimador de estado espacial para tres juegos) y un modelo de mundo DiT autoregresivo causal de 9,4 GB.

El modelo resuelve el problema de la prediccion del estado futuro del entorno en un agente de juego: en lugar de depender exclusivamente de la observacion del emulador, el agente utiliza un modelo de difusion generativo que predice fotogramas futuros condicionados por las acciones, lo que permite planificar y evaluar acciones en un espacio latente antes de ejecutarlas. Es relevante porque combina un modelo de mundo generativo con modulos especializados de percepcion (impactos y estado espacial), una arquitectura poco comun en agentes de juego open source.

El checkpoint del modelo de mundo contiene unicamente el DiT entrenado; el VAE de Wan, el codificador UMT5 y el tokenizer deben descargarse por separado. El repositorio ocupa 10,3 GB y esta etiquetado como `diffusion-single-file` en Hugging Face. La informacion publica disponible es escasa: no hay model card extendida, no se declaran idiomas ni pipeline, y el numero de descargas es bajo (46 en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) autoregresivo causal para modelo de mundo; redes especializadas para AttackNet y SituationNet |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pt; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo de mundo, 9,4 GB) y PyTorch .pt (AttackNet, SituationNet) |

## Arquitectura y entrenamiento

El componente principal es un modelo de mundo causal y autoregresivo basado en un Diffusion Transformer (DiT). Predice la evolucion del entorno de juego fotograma a fotograma condicionado por las acciones del agente, y se apoya en un VAE de Wan para la codificacion/decodificacion visual y en un codificador de texto UMT5 junto con su tokenizer, que se distribuyen por separado. El caracter causal y autoregresivo implica que cada prediccion se condiciona sobre el historial previo de observaciones y acciones, lo que lo hace adecuado para planificacion secuencial.

Junto al modelo de mundo se entrenan dos modulos auxiliares: AttackNet, un detector de impactos para tres juegos, y SituationNet, un estimador de estado espacial para tres juegos. Los datos de entrenamiento de las particiones publicas de NRFTW y Hollow Knight estan disponibles en el dataset YeyingLab/GameDirector-Training-Data; la particion de V Rising usada por estos checkpoints no se incluye en dicho dataset. No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Prediccion generativa de fotogramas futuros de un entorno de juego condicionada por acciones (modelo de mundo).
- Planificacion de acciones mediante simulacion en el espacio del modelo de mundo antes de ejecutar en el entorno real.
- Deteccion de impactos en tres juegos concretos mediante AttackNet.
- Estimacion de estado espacial en tres juegos concretos mediante SituationNet.
- Generacion de video corto derivada de la prediccion de fotogramas (etiqueta `video-generation`).
- Integracion como componente de un agente de juego (etiqueta `game-agent`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: parcial, en tanto que el modelo de mundo se usa dentro de un bucle de planificacion; no se documenta una API de agente.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): vision implicita via VAE de Wan; no se documentan otras.

## Casos de uso

- Planificacion de acciones en agentes de juego: el agente puede simular trayectorias de acciones en el modelo de mundo y seleccionar la de mayor recompensa esperada antes de actuar en el emulador, reduciendo el coste de prueba y error en el entorno real.
- Entrenamiento por refuerzo con modelo de mundo: usar las predicciones del DiT como entorno simulado para generar experiencias adicionales y acelerar el aprendizaje de politicas en juegos donde la interaccion real es lenta o costosa.
- Deteccion de eventos de combate: AttackNet permite identificar impactos en tiempo real para construir recompensas o metricas de evaluacion en los tres juegos soportados (NRFTW, Hollow Knight y V Rising).
- Extraccion de estado espacial: SituationNet proporciona una representacion del estado del juego (posiciones, situaciones) util para alimentar la politica del agente o para depuracion y analisis de partidas.
- Generacion de video de gameplay sintetico: el modelo de mundo puede producir secuencias de fotogramas plausibles para aumentar datasets de entrenamiento o para validar visualmente el comportamiento del agente.
- Investigacion en world models: sirve como base reproducible (pesos y dataset publicos para dos de los tres juegos) para estudiar modelos de mundo generativos en entornos de juego con acciones discretas.
- Prototipado de agentes en entornos con observacion parcial: la combinacion de modelo de mundo y estimador de estado permite construir agentes que razonan sobre informacion no visible en el fotograma actual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint del modelo de mundo ocupa 9,4 GB en safetensors; en precision original (fp16/bf16) se estima un consumo de al menos 10-12 GB solo para los pesos, mas el VAE de Wan, el codificador UMT5 y las activaciones, por lo que una GPU de 24 GB es el minimo practico.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia comoda y generacion de secuencias largas; RTX 4090 (24 GB) como opcion consumer viable en fp16 con batch pequeno.
- Cabe en GPU consumer: si, en RTX 4090 o similar con 24 GB, asumiendo precision reducida y batch 1; en GPUs de 16 GB o menos no es probable sin cuantizacion, que no esta documentada.
- Opciones de despliegue: al ser un DiT de difusion, no es compatible con vLLM ni llama.cpp; el despliegue tipico seria con PyTorch y el codigo del repositorio YeyingLab/GameDirector, o con frameworks de difusion como Diffusers si se adapta el checkpoint.
- Latencia y throughput estimados: no disponible; la generacion por difusion de fotogramas suele ser de varios cientos de milisegundos a segundos por fotograma segun pasos de muestreo y GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameDirector (este) | no disponible (9,4 GB de pesos) | no disponible | sin benchmarks publicos | Apache 2.0 | Hugging Face, 46 descargas |
| Alternativas de world models para juego (p. ej. Genie, DreamerV3) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoria; se indica "no disponible".

## Limitaciones y advertencias

- La informacion publica es muy escasa: no hay model card extendida, ni idiomas declarados, ni pipeline, lo que dificulta evaluar el modelo sin leer el paper y el codigo.
- El checkpoint del modelo de mundo no incluye el VAE de Wan, el codificador UMT5 ni el tokenizer; sin descargarlos por separado el modelo no es funcional.
- Los checkpoints estan entrenados especificamente para tres juegos (NRFTW, Hollow Knight y V Rising); su generalizacion a otros juegos no esta documentada.
- La particion de entrenamiento de V Rising no es publica, lo que limita la reproducibilidad completa.
- Riesgo de alucinacion visual: como modelo generativo de fotogramas, puede producir predicciones plausibles pero incorrectas del estado del juego, lo que puede degradar la planificacion del agente.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias del VAE de Wan y del codificador UMT5, que se distribuyen por separado y pueden tener terminos distintos.
- No se documentan cuantizaciones oficiales, por lo que el despliegue en hardware limitado requiere trabajo adicional.
- El bajo numero de descargas y la ausencia de benchmarks publicos implican que el modelo no ha sido validado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/onepiece1999/GameDirector
- Paper: https://arxiv.org/abs/2609.25652
- Codigo: https://github.com/YeyingLab/GameDirector
- Dataset de entrenamiento: https://huggingface.co/datasets/YeyingLab/GameDirector-Training-Data
- Repositorio de modelos referenciado en la model card: https://huggingface.co/YeyingLab/GameDirector
