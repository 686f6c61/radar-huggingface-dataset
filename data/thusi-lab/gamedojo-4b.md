# THUSI-Lab/GameDojo-4B

## Resumen

GameDojo-4B es un modelo multimodal de tipo image-text-to-text desarrollado por THUSI-Lab, un grupo de investigacion vinculado a la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad Nacional de Singapur, la Universidad de Hong Kong y la Universidad de Macao. Se trata de un fine-tuning del modelo base Qwen/Qwen3.5-4B orientado especificamente a la actuacion como agente interactivo en videojuegos en tiempo real, dentro del marco del benchmark GameDojo.

El modelo aborda el problema de la evaluacion y el desempeno de agentes que deben percibir el estado visual de un juego, razonar sobre el en tiempo real y emitir acciones de control (computer-use) de forma secuencial. Frente a modelos generalistas, GameDojo-4B incorpora un entrenamiento especifico sobre el dataset GameDojo, lo que lo hace relevante para investigadores que trabajan en agentes interactivos, benchmarking de computer-use y sistemas que combinan percepcion visual con toma de decisiones bajo latencia.

Con 4.539.265.536 parametros totales (aproximadamente 4,5 mil millones) y un repositorio de 9,1 GB en formato safetensors, el modelo se posiciona en la gama media de modelos multimodales, lo que permite su despliegue en hardware relativamente asequible. La informacion publica disponible no detalla la longitud de contexto, los idiomas soportados ni la licencia, por lo que estos aspectos deben verificarse directamente en el repositorio antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,1 GB |
| Tipo de pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria | transformers |

## Arquitectura y entrenamiento

GameDojo-4B es un fine-tuning supervisado del modelo Qwen3.5-4B, un transformer multimodal con capacidad de procesar entradas de imagen y texto y generar respuestas textuales. La arquitectura conserva el diseno del modelo base, incluyendo su torre de vision y el mecanismo de atencion del modelo de lenguaje, y anade un ajuste especifico sobre el dataset THUSI-Lab/GameDojo, orientado a la prediccion de acciones de agente en entornos de videojuego.

El entrenamiento se enmarca en el benchmark GameDojo, descrito en el paper arXiv:2611.30771, que evalua agentes interactivos en tiempo real en videojuegos. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La informacion disponible se limita a la relacion de fine-tuning sobre Qwen3.5-4B y al uso del dataset GameDojo como fuente de ajuste.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto.
- Percepcion visual de fotogramas de videojuego para interpretar el estado del entorno.
- Prediccion de acciones de control orientadas a computer-use y agentes interactivos.
- Razonamiento multi-paso para secuencias de decision en entornos interactivos.
- Soporte de conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue como servicio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Modo thinking explicito: no confirmado; la model card no menciona etiquetas think.

## Casos de uso

- Investigacion en agentes interactivos: el modelo sirve como politica de referencia para experimentos de computer-use en videojuegos, permitiendo comparar el rendimiento de agentes visuales frente al benchmark GameDojo.
- Benchmarking de modelos multimodales: al estar entrenado sobre GameDojo, se puede usar para reproducir y extender los resultados del paper, evaluando la capacidad de percepcion y accion en entornos dinamicos.
- Prototipado de asistentes de juego: integrado en un bucle de captura de pantalla y envio de acciones, puede generar sugerencias o controlar un personaje en entornos simulados.
- Automatizacion de pruebas de interfaz grafica: su capacidad image-text-to-text permite interpretar capturas de pantalla y emitir acciones, util para testing de UI basado en vision.
- Educacion e investigacion academica: adecuado para cursos y proyectos sobre agentes multimodales, dado su tamano contenido y su disponibilidad en Hugging Face.
- Despliegue en entornos con recursos limitados: con 4,5 mil millones de parametros, puede ejecutarse en GPUs de gama media para experimentacion, aunque la cuantizacion no este oficialmente publicada.
- Generacion de datos sinteticos de interaccion: el modelo puede producir trayectorias de acciones en juegos para aumentar datasets de entrenamiento de otros agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 9-10 GB solo para los pesos, mas el overhead de activaciones y cache KV; se recomienda al menos 16 GB para margen operativo.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5-6 GB para pesos, aunque no se confirman pesos cuantizados oficiales.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 3-4 GB para pesos, sujeta a la disponibilidad de versiones GGUF o AWQ no confirmadas.
- GPUs recomendadas: NVIDIA A100 o H100 para experimentacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en precision completa.
- Cabe en GPUs de consumo: si, en tarjetas con 16 GB o mas en FP16, y potencialmente en 8-12 GB si se dispone de cuantizacion.
- Opciones de despliegue: transformers (soporte nativo), vLLM y TGI para serving; llama.cpp u Ollama solo si se generan pesos GGUF no oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameDojo-4B | 4,54 B | no disponible | Agente interactivo en videojuegos (image-text-to-text) | no disponible | Hugging Face |
| Qwen3.5-4B (base) | ~4 B | no disponible | Multimodal generalista | no disponible | Hugging Face |
| Modelos de computer-use de gama media | no disponible | no disponible | Control de interfaz grafica | variable | variable |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. El principal diferencial de GameDojo-4B frente a su modelo base es el ajuste especifico sobre el dataset GameDojo para tareas de agente interactivo.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia en el repositorio antes de cualquier despliegue en produccion.
- Idiomas soportados no especificados: se desconoce el alcance multilingue real del modelo.
- Longitud de contexto no disponible: limita la planificacion de conversaciones o secuencias largas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente al interpretar fotogramas ambiguos o estados de juego poco representados.
- Sesgos potenciales derivados del dataset GameDojo y del modelo base Qwen3.5-4B, no documentados en la informacion disponible.
- Especializacion estrecha: el fine-tuning sobre videojuegos puede degradar el rendimiento en tareas generales de texto o vision respecto al modelo base.
- Ausencia de cuantizaciones oficiales: dificulta el despliegue en hardware de bajos recursos sin trabajo adicional de conversion.
- No se confirma soporte de tool calling ni de modo thinking, lo que limita su uso en pipelines de agentes que dependan de estas capacidades.
- Fecha de creacion y actualizacion del repositorio (noviembre-diciembre de 2026) y numero reducido de descargas (277) sugieren un modelo reciente con validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/THUSI-Lab/GameDojo-4B
- Dataset y benchmark: https://huggingface.co/datasets/THUSI-Lab/GameDojo
- Paper (arXiv): https://arxiv.org/abs/2611.30771
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2611.30771
- Pagina del proyecto: https://gamedojo-benchmark.github.io/
- Repositorio GitHub: https://github.com/THUSI-Lab/GameDojo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
