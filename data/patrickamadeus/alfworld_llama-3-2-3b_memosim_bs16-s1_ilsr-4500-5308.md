# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4500.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4500.5308 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación procedente de un experimento de entrenamiento con aprendizaje por refuerzo sobre tareas de ALFWorld, un entorno de referencia para agentes que deben resolver tareas de manipulación doméstica mediante instrucciones en lenguaje natural. El nombre del repositorio codifica los detalles del experimento: brazo "MemoSim", batch size 16, semilla 1, variante ILSR y paso 4.500 de una programación total de 5.308 pasos.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct, un transformer denso de 3.606.752.256 parámetros, y se distribuye únicamente en formato safetensors (7,2 GB de repositorio). No incluye el estado del optimizador; el autor indica que este permanece en la máquina de entrenamiento. El repositorio incluye un directorio `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad del experimento.

Su relevancia es acotada y experimental: no es un modelo de propósito general ni un lanzamiento de producto, sino un punto intermedio de un estudio sobre agentes y experiencia imaginada (imagined experience) aplicada a tareas de ALFWorld. Resulta útil para investigadores que quieran reproducir o analizar el efecto del ajuste con RL en un modelo pequeño de 3B orientado a toma de decisiones secuencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct, ajustado) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Llama 3.2 3B Instruct, no confirmada en la informacion) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (el modelo base soporta varios idiomas, pero no se detalla en la informacion) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer denso con atención por grupos (GQA) y 3.606.752.256 parámetros. Sobre esa base se aplicó un ajuste fino con aprendizaje por refuerzo en el marco de un experimento denominado "MemoSim", dentro del repositorio github.com/patrickamadeus/imagined-experience, rama `repro/srreal`. El checkpoint corresponde al paso 4.500 de una programación de 5.308 pasos, con batch size 16 y semilla 1, y la variante identificada como ILSR.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales más allá del procedimiento de RL implícito en el experimento. El repositorio incluye un directorio `resume/` con la configuración de entrenamiento, hashes del dataset y el commit de git, lo que permite reconstruir el pipeline. No se documentan innovaciones arquitectónicas propias; las capacidades del modelo derivan de la base Llama 3.2 y del ajuste con refuerzo sobre ALFWorld.

## Capacidades

- Generación de texto y razonamiento heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos tipo ALFWorld (manipulación de objetos, navegación por habitaciones, secuencias de acciones).
- Razonamiento multi-paso orientado a la resolución de instrucciones en lenguaje natural dentro de un entorno simulado.
- Posible soporte de tool calling y function calling heredado del modelo base, aunque no se confirma en la información disponible para este checkpoint.
- Capacidades multilingües no verificadas en este ajuste; el modelo base soporta varios idiomas, pero el fine-tuning se orienta a instrucciones en inglés de ALFWorld.
- No se documentan modos especiales (thinking mode, visión, audio) en la información proporcionada.

## Casos de uso

- Investigación en agentes de RL: el checkpoint sirve como punto de partida para reproducir el experimento "MemoSim" y comparar el efecto del entrenamiento con refuerzo en tareas de ALFWorld. Es adecuado porque incluye configuración, hashes y commit en `resume/`.
- Evaluación de experiencia imaginada: permite analizar cómo un modelo de 3B utiliza simulaciones internas para planificar acciones en entornos domésticos, comparando el paso 4.500 con otros checkpoints de la misma ejecución.
- Benchmark de agentes en entornos simulados: se puede integrar en pipelines de evaluación de ALFWorld para medir tasas de éxito en tareas de manipulación de objetos.
- Estudio de estabilidad del entrenamiento: al ser un checkpoint intermedio de una programación de 5.308 pasos, es útil para analizar la evolución de las políticas durante el RL.
- Base para ajuste posterior: investigadores que quieran continuar el entrenamiento desde el paso 4.500 pueden cargar los pesos y reanudar con la configuración de `resume/`.
- Prototipado de asistentes domésticos simulados: en entornos de laboratorio, el modelo puede generar secuencias de acciones para instrucciones como "calienta un huevo y ponlo en la mesa", siempre dentro de un simulador y no en producción real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- VRAM estimada con cuantización de 8 bits: alrededor de 4 GB para pesos, con 6-8 GB totales recomendados.
- VRAM estimada con cuantización de 4 bits: alrededor de 2 GB para pesos, con 4-6 GB totales recomendados.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10G, L4, A100 o H100 para inferencia en fp16; tarjetas con 8 GB o más para cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con aceleración CUDA; al no publicarse variantes GGUF, sería necesario convertir los pesos safetensors para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4500.5308 | 3.606.752.256 | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint experimental de RL sobre ALFWorld |
| meta-llama/Llama-3.2-3B-Instruct | 3.2B aprox. | 128k (según model card oficial) | llama3.2 | Hugging Face, ampliamente disponible | Modelo base instructivo de propósito general |
| Qwen2.5-3B-Instruct | 3.09B | 32k (ampliable) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3.8B | 128k | MIT | Hugging Face | Alternativa pequeña orientada a razonamiento |

La comparación con el modelo base es la más directa: este checkpoint hereda sus capacidades generales pero está especializado en tareas de agente en ALFWorld. Frente a Qwen2.5-3B-Instruct o Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 o MIT) y el propósito experimental del ajuste, que no está pensado para uso general.

## Limitaciones y advertencias

- Modelo experimental de investigación: no es un lanzamiento de producción y no se han publicado evaluaciones de robustez, sesgos o seguridad.
- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos del modelo base Llama 3.2 3B Instruct.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en tareas de agente puede producir acciones inválidas o planes incoherentes dentro del entorno.
- Limitaciones de contexto e idioma: no se confirman la longitud de contexto efectiva ni los idiomas soportados tras el ajuste; el entrenamiento se orienta a instrucciones en inglés de ALFWorld.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; es necesario revisar los términos antes de cualquier despliegue.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración y el estado guardados en la máquina original, aunque `resume/` contiene la configuración y los hashes.
- Sin variantes cuantizadas publicadas: para desplegar en llama.cpp u Ollama habría que convertir los pesos manualmente.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- ALFWorld (entorno de referencia): no se proporciona enlace en la información disponible.
