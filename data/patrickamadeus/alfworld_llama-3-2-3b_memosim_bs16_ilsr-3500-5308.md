# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.3500.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.3500.5308 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento de 5.308 pasos, concretamente el correspondiente al paso 3.500, dentro de una ejecución identificada como NR_RUN=srralfmemo, brazo MemoSim, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas del entorno ALFWorld (agente textual en mundos domésticos simulados) con una estrategia denominada MemoSim.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer denso de 3.606.752.256 parámetros (3,6 mil millones), distribuido en safetensors y con un tamaño de repositorio de 7,2 GB. No se publican datos sobre la composición del dataset de ajuste, el número de tokens utilizados ni los hiperparámetros de entrenamiento más allá de la referencia al repositorio del autor.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación reproducible (incluye hashes de dataset y commit de git en la carpeta resume/) que puede interesar a quienes trabajan en agentes basados en modelos de lenguaje para entornos interactivos. No obstante, al ser un checkpoint intermedio, sin métricas publicadas y con cero descargas, debe tratarse como material experimental y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con 3,6 mil millones de parámetros, atención por grupos (GQA) y las innovaciones propias de la familia Llama 3.2. El ajuste fino parte de ese modelo base y se ejecuta durante 5.308 pasos según la model card, de los cuales este checkpoint corresponde al paso 3.500. El nombre del run (srralfmemo), el brazo (MemoSim) y la referencia a ALFWorld apuntan a un entrenamiento con señales de recompensa o preferencias orientado a tareas de agente en entornos simulados, aunque la model card no detalla el algoritmo exacto (RLHF, DPO, ILSR u otro).

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, la presencia de fases de RLHF o DPO, ni innovaciones técnicas concretas más allá de la metodología MemoSim. La carpeta resume/ del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el proceso, pero esos detalles no se reproducen en la model card. El estado del optimizador no se publica; solo los pesos.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama-3.2-3B-Instruct.
- Capacidad de seguir instrucciones conversacionales, propia del modelo Instruct original.
- Posible especialización en tareas de agente textual para entornos tipo ALFWorld (manipulación de objetos, navegación, acciones multi-paso), según indica el nombre del run.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este checkpoint.
- Razonamiento multi-paso y planificación de agentes: plausible por el entrenamiento, pero sin evidencia publicada.
- Capacidades multilingües: no disponibles; el modelo base soporta varios idiomas, pero no se confirma el efecto del ajuste.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes textuales para ALFWorld: el checkpoint puede cargarse para evaluar el comportamiento del agente en tareas domésticas simuladas y comparar el paso 3.500 con otros checkpoints del mismo run.
- Reproducción de experimentos: gracias a la carpeta resume/ con configuración, hashes y commit, sirve para replicar el entrenamiento y validar la metodología MemoSim en un entorno controlado.
- Análisis de la evolución del entrenamiento: al ser un checkpoint intermedio, permite estudiar cómo cambia el comportamiento del modelo entre el paso 3.500 y el final del schedule.
- Prototipado de políticas de agente en entornos de texto: útil para probar estrategias de planificación y ejecución de acciones en simuladores antes de escalar a modelos mayores.
- Evaluación comparativa de ajustes finos sobre Llama-3.2-3B-Instruct: sirve como referencia para medir el impacto de un ajuste orientado a agentes frente al modelo base.
- Docencia y experimentación académica: su tamaño de 3,6 mil millones de parámetros permite ejecutarlo en hardware de gama media, lo que facilita su uso en laboratorios y cursos sobre agentes y aprendizaje por refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estándar).
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para fp16; RTX 3060 de 12 GB o superiores para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16 y en tarjetas con 6-8 GB usando cuantización de 4 u 8 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers, siempre que se conviertan los pesos safetensors a GGUF o se carguen directamente con las librerías compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.3500.5308 | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (según model card oficial) | llama3.2 | Hugging Face, ampliamente usado | Modelo base, sin ajuste específico para agentes |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 128 K (según model card oficial) | llama3.2 | Hugging Face | Alternativa más ligera para prototipado |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.308), por lo que su rendimiento puede ser inferior al del modelo final del schedule.
- No se han publicado benchmarks ni evaluaciones, lo que impide conocer su calidad real frente al modelo base.
- El ajuste está orientado a un dominio muy concreto (ALFWorld y la metodología MemoSim); su generalización a otras tareas no está demostrada.
- Riesgo de alucinación y de sobreajuste al formato de las tareas de entrenamiento.
- No se detallan sesgos conocidos; al heredar el modelo base, puede reproducir sesgos presentes en Llama-3.2-3B-Instruct.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- No se publican datos sobre idiomas soportados tras el ajuste; el multilingüismo del modelo base puede haberse degradado.
- El estado del optimizador no está incluido, lo que limita la reanudación exacta del entrenamiento a partir de este checkpoint.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.3500.5308
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
