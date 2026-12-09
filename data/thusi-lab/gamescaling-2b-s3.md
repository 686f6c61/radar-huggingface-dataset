# THUSI-Lab/GameScaling-2B-S3

## Resumen

GameScaling-2B-S3 es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab en colaboracion con el equipo de I+D de Honkai AI de miHoYo, la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekin. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-2B, orientado especificamente a la actuacion de agentes embodied en entornos de videojuego mediante control de teclado y raton.

El modelo forma parte de la familia GameScaling, que explora el continued pre-training como estrategia para dotar a modelos de lenguaje y vision-lenguaje de capacidades de agente dentro de mundos virtuales diversos. La variante S3 corresponde a una de las etapas de la escala de entrenamiento de la familia, y esta version concreta cuenta con 2.721.801.024 parametros totales (segun los pesos en safetensors) sobre una arquitectura derivada de Qwen3.5.

Su relevancia actual radica en que aborda un nicho poco cubierto por los modelos generalistas: la interaccion perceptiva y motora de un agente dentro de videojuegos, con entrada visual y salida de acciones de teclado y raton. La licencia Apache 2.0 y su tamano contenido lo hacen accesible para investigacion y prototipado en entornos de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5 (image-text-to-text) |
| Parametros totales | 2.721.801.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones de la comunidad no confirmadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-2B mediante un proceso de continued pre-training seguido de ajuste, segun la descripcion de la familia GameScaling ("Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds"). La arquitectura es de tipo transformer multimodal con pipeline image-text-to-text, lo que implica un codificador visual acoplado a un decodificador de lenguaje que genera texto y, en este caso, acciones de control de teclado y raton.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La informacion disponible indica que el entrenamiento se centra en datos de multiples mundos virtuales y en la generacion de acciones de agente (keyboard-mouse), con etiquetas que incluyen gamescaling, game-agent, embodied-agent y continued-pretraining. No se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension de imagenes (entrada image-text) para interpretar el estado visual del entorno.
- Generacion de acciones de agente embodied: salidas de control de teclado y raton orientadas a la interaccion en videojuegos.
- Razonamiento multi-paso para la toma de decisiones secuenciales dentro de un mundo virtual.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: orientacion a agentes embodied y continued pre-training sobre entornos de juego; no se documentan modos de razonamiento explicito ni capacidades de audio.

## Casos de uso

- Agentes autonomos en videojuegos: el modelo recibe capturas del estado visual del juego y emite acciones de teclado y raton, lo que permite construir bots que navegan menus, combaten o resuelven puzzles en entornos virtuales.
- Investigacion en agentes embodied: sirve como punto de partida para estudiar la transferencia de politicas entre distintos mundos virtuales gracias a su entrenamiento en multiples entornos.
- Prototipado de asistentes de juego: puede integrarse en herramientas que guian al jugador paso a paso interpretando la pantalla y sugiriendo acciones concretas.
- Evaluacion de modelos de vision-lenguaje en tareas de control: util como baseline para comparar el rendimiento de agentes de 2B parametros frente a variantes mayores de la misma familia (9B, 27B).
- Automatizacion de pruebas de videojuegos: un agente basado en este modelo puede ejecutar secuencias de interaccion para pruebas de regresion de UI y jugabilidad.
- Educacion e investigacion en IA para juegos: su licencia Apache 2.0 y tamano reducido facilitan su uso en cursos y laboratorios que necesiten desplegar un agente multimodal en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.721.801.024 parametros en precision completa (BF16) se requieren aproximadamente 5,5 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 3 GB y en 4 bits alrededor de 1,5-2 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para inferencia en BF16 con lotes grandes; RTX 4090 o RTX 3090 para uso individual en BF16.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4070 y superiores en BF16; en cuantizaciones de 4-8 bits podria caber en GPUs de 8 GB.
- Opciones de despliegue: transformers (libreria indicada en la model card); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| GameScaling-2B-S3 | 2,72B | no disponible | apache-2.0 | Agente embodied en videojuegos |
| Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Modelo generalista multimodal |
| GameScaling-9B-S3 | ~9B (familia) | no disponible | apache-2.0 (familia) | Agente embodied en videojuegos |
| GameScaling-27B-S3 | ~27B (familia) | no disponible | apache-2.0 (familia) | Agente embodied en videojuegos |

La comparativa con modelos de otras familias orientados a agentes de juego no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre entornos de juego concretos puede heredar sesgos de esos datos.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; en tareas de control puede producir acciones invalidas o incoherentes con el estado visual.
- Limitaciones de idioma: solo se declara soporte de ingles.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que dificulta planificar tareas de largo horizonte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-2B y de los datos de entrenamiento.
- Caveats para produccion: no hay benchmarks publicados, ni datos de latencia, ni confirmacion de soporte en motores de inferencia distintos de transformers; conviene validar el comportamiento en el entorno concreto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- GitHub: https://github.com/THUSI-Lab/GameScaling
- Pagina del proyecto: https://gamescaling.github.io
- arXiv (paper principal): https://arxiv.org/abs/2610.28698
- Daily Paper en Hugging Face: https://huggingface.co/papers/2610.28698
- Variantes de la familia: https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S1, https://huggingface.co/THUSI-Lab/GameScaling-0.8B-S3, https://huggingface.co/THUSI-Lab/GameScaling-2B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S1, https://huggingface.co/THUSI-Lab/GameScaling-9B-S3, https://huggingface.co/THUSI-Lab/GameScaling-27B-S1
- Referencias arXiv adicionales citadas en los tags: arxiv:2611.30771, arxiv:2605.09965, arxiv:2611.18397 (sin URL directa en la informacion disponible)
