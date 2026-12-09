# THUSI-Lab/GameScaling-2B-S1

## Resumen

GameScaling-2B-S1 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboración con el equipo de I+D de IA de miHoYo (Honkai), la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-2B, con 2.721.801.024 parámetros totales, orientado a la actuación de agentes encarnados (embodied agents) en entornos de videojuego mediante control de teclado y ratón.

El modelo forma parte de la familia GameScaling, una línea de investigación sobre continued pre-training para agentes encarnados en diversos mundos virtuales. La variante S1 corresponde a una de las etapas de escalado de la familia, que incluye también versiones de 0.8B, 9B y 27B, tanto en configuración S1 como S3. El modelo resuelve el problema de dotar a un modelo de lenguaje compacto de capacidades de percepción visual y decisión de acciones de bajo nivel (pulsaciones de teclas y movimientos de ratón) directamente desde observaciones del juego.

Su relevancia actual radica en que demuestra que un modelo de 2B parámetros, mediante preentrenamiento continuado sobre datos de juego, puede adquirir competencias de agente encarnado sin necesidad de un modelo de gran escala. La licencia Apache 2.0 y el formato safetensors lo hacen directamente desplegable en infraestructura estándar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda de Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 2.721.801.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume compatibilidad con cuantizacion estandar de transformers, pero no se documenta) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de 2.721.801.024 parámetros, y se somete a un proceso de continued pre-training (preentrenamiento continuado) orientado a agentes encarnados en videojuegos. La model card enmarca el trabajo en la línea "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds", lo que indica que el entrenamiento se realizó sobre datos de múltiples mundos virtuales con el objetivo de generalizar la política de actuación del agente.

La modalidad de entrada es image-text-to-text: el modelo recibe observaciones visuales del juego junto con contexto textual y produce acciones de teclado y ratón. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La información sobre la arquitectura interna más allá del modelo base no está disponible.

## Capacidades

- Percepción visual de entornos de videojuego a partir de capturas de pantalla (pipeline image-text-to-text).
- Generación de acciones de agente encarnado mediante control de teclado y ratón (tags keyboard-mouse y game-agent).
- Razonamiento multimodal para la toma de decisiones en entornos virtuales interactivos.
- Conversación multi-turno en el contexto de interacción con el juego (tag conversational).
- Preentrenamiento continuado sobre datos de múltiples mundos virtuales, orientado a generalización entre juegos (tag embodied-agent).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento explícito (thinking mode), visión general, audio: no disponible en la información proporcionada.

## Casos de uso

- Agentes de juego automatizados: el modelo puede controlar personajes en videojuegos mediante pulsaciones de teclado y movimientos de ratón, procesando la imagen de la pantalla como observación y emitiendo la acción de bajo nivel correspondiente, lo que permite construir bots de juego o agentes de prueba automatizados.
- Evaluación de entornos virtuales: al estar entrenado sobre múltiples mundos virtuales, sirve para probar la robustez de políticas de agente en escenarios de juego diversos y detectar fallos de generalización antes de desplegar sistemas mayores.
- Investigación en agentes encarnados: como modelo compacto de 2B parámetros, es adecuado para experimentación académica con recursos limitados, permitiendo iterar sobre políticas de actuación sin el coste de modelos de mayor escala de la misma familia (9B, 27B).
- Generación de datos sintéticos de interacción: el modelo puede registrar secuencias de observación-acción en juegos para construir datasets de entrenamiento de agentes o para aumentar datos existentes.
- Prototipado de asistentes de juego: integrado en una aplicación, puede interpretar la pantalla del jugador y sugerir o ejecutar acciones, útil en herramientas de asistencia o tutoriales interactivos.
- Benchmarking interno de agentes: al ser un modelo pequeño y de licencia permisiva, se puede desplegar en pipelines de CI para comparar regresiones de políticas de agente entre versiones del modelo base o de los datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.721.801.024 parámetros, en FP16 se requieren aproximadamente 5,5 GB solo para los pesos; en cuantización de 8 bits, unos 2,8 GB; en 4 bits, unos 1,4 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: para FP16, una GPU con al menos 8-10 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para cuantización de 4 bits, cabe en GPUs consumer de 4-6 GB (RTX 3050, GTX 1660).
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más en cuantización, y con 8 GB o más en FP16.
- Opciones de despliegue: transformers (librería indicada en la model card); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GameScaling-2B-S1 | 2.721.801.024 | no disponible | apache-2.0 | Hugging Face | Modelo del presente análisis |
| GameScaling-0.8B-S1 | 0.8B (aprox.) | no disponible | apache-2.0 | Hugging Face | Variante menor de la misma familia |
| GameScaling-9B-S1 | 9B (aprox.) | no disponible | apache-2.0 | Hugging Face | Variante mayor de la misma familia |
| Qwen/Qwen3.5-2B | 2B (aprox.) | no disponible | no disponible | Hugging Face | Modelo base del ajuste |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre datos de videojuegos, puede heredar sesgos de los entornos y de las mecánicas de juego utilizadas.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en el contexto de agentes de juego, puede traducirse en acciones inválidas o incoherentes con el estado del entorno.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de inglés; la longitud de contexto no está disponible, lo que impide garantizar conversaciones o secuencias de observación largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3.5-2B y de los datos de entrenamiento, no documentada aquí.
- Caveats para producción: no se han publicado benchmarks ni métricas de latencia; el modelo está orientado a investigación en agentes encarnados y no se garantiza su robustez fuera de los entornos de juego del dataset de entrenamiento.
- La model card no documenta el proceso de alineación (RLHF/DPO) ni las salvaguardas de seguridad, lo que supone un riesgo en despliegues autónomos.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-2B-S1
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Repositorio GitHub: https://github.com/THUSI-Lab/GameScaling
- Página del proyecto: https://gamescaling.github.io
- Variante 0.8B-S1: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1
- Variante 0.8B-S3: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3
- Variante 2B-S3: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Variante 9B-S1: https://huggingface.co/THUSI-Lab/GameScaling-9B-S1
- Variante 9B-S3: https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Variante 27B-S1: https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
