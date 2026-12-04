# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4000.5308

## Resumen

`alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4000.5308` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: los pesos corresponden al paso 4.000 de un entrenamiento planificado de 5.308 pasos, dentro de una ejecución identificada como `srralfmemos2`, en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre sugiere un entrenamiento orientado a tareas de agente en el entorno ALFWorld, con una variante metodológica denominada "MemoSim" y un tamaño de batch de 16.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, es decir, un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros, con licencia Llama 3.2. No se trata de un modelo de propósito general nuevo ni de un lanzamiento oficial: es un artefacto de investigación reproducido para experimentos de ajuste fino sobre tareas de razonamiento encarnado y manipulación de objetos en entornos simulados.

Su relevancia es acotada y fundamentalmente experimental. Al ser un checkpoint intermedio (paso 4.000 de 5.308) y no un modelo final, su utilidad principal es la reproducibilidad de experimentos académicos y la inspección del proceso de entrenamiento, no el despliegue en producción. La model card es extremadamente escueta y no documenta datos de entrenamiento, hiperparámetros completos ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B Instruct, 128.000 tokens segun la documentacion oficial de Meta; no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se distribuyen en safetensors, presumiblemente en bf16/fp16; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | no disponible (heredados del modelo base, sin documentar para este checkpoint) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con un corpus multilingüe y ajustado por instrucciones con RLHF. Este checkpoint no modifica la arquitectura; solo sustituye los pesos mediante un ajuste fino adicional.

El entrenamiento documentado en la model card es mínimo: se indica que los pesos corresponden al paso 4.000 de un total de 5.308 pasos, dentro de la ejecución `srralfmemos2`, con la variante `MemoSim` y batch de 16 (`bs16-s2`). El repositorio de referencia es `github.com/patrickamadeus/imagined-experience`, en la rama `repro/srreal`. El directorio `resume/` del repositorio de Hugging Face contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero esa información no se ha incluido en la model card ni en la información proporcionada. No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni ninguna innovación técnica concreta. El nombre del modelo apunta a ALFWorld, un entorno de texto para tareas de agente doméstico, y a una metodología de "experiencia imaginada" (imagined experience), pero no hay detalles verificables en la información disponible.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del modelo base, aunque no documentados para este checkpoint.
- Razonamiento multi-paso orientado a tareas de agente, presumiblemente entrenado sobre ALFWorld.
- Seguimiento de instrucciones conversacionales, heredado de Llama 3.2 3B Instruct.
- Posible soporte de tool calling y function calling heredado del modelo base, no verificado en este checkpoint.
- Capacidad de planificación secuencial en entornos simulados (manipulación de objetos, navegación entre habitaciones), si el ajuste fino ha funcionado según lo previsto.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).
- No se documenta el soporte multilingüe específico de este ajuste.

## Casos de uso

- Reproducción de experimentos académicos: el checkpoint permite replicar los resultados intermedios del entrenamiento `srralfmemos2` en la rama `repro/srreal`, comparando el estado del modelo en el paso 4.000 con el checkpoint final.
- Investigación en aprendizaje por refuerzo con entornos de texto: sirve como punto de partida para estudiar cómo evoluciona el comportamiento de un agente Llama 3.2 3B durante el ajuste fino en ALFWorld.
- Evaluación de metodologías de "experiencia imaginada" (MemoSim): útil para analizar si la simulación de memoria mejora la planificación en tareas de manipulación de objetos.
- Ablación de checkpoints intermedios: al ser un paso intermedio de un schedule más largo, permite estudiar la curva de aprendizaje y el olvido catastrófico respecto al modelo base.
- Docencia y divulgación: ejemplo práctico de fine-tuning de un modelo pequeño sobre tareas de agente, con configuración y hashes disponibles en `resume/`.
- Base para ajustes posteriores: al estar en formato safetensors y ser compatible con el ecosistema Llama, puede servir como inicialización para otros experimentos de investigación.
- No se recomienda su uso en producción, atención al cliente ni generación de código, dado que es un checkpoint intermedio sin evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits (GGUF Q4_K_M), alrededor de 2,5 GB.
- GPU recomendadas para bf16: NVIDIA A100 40 GB, H100 80 GB, L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM`. Al ser un checkpoint de Llama 3.2 3B, es compatible con las herramientas estándar del ecosistema.
- Latencia y throughput estimados: no disponibles. Como referencia orientativa del modelo base, un Llama 3.2 3B en una RTX 4090 suele generar decenas de tokens por segundo en bf16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4000.5308 | 3,6 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens (documentado por Meta) | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, ajustado por instrucciones |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia permisiva |

La comparación con modelos de la misma categoría (3-4 B) muestra que este checkpoint no ofrece ventajas documentadas frente a los modelos base oficiales; su interés es exclusivamente experimental.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.000 de 5.308), no un modelo final entrenado hasta convergencia; su rendimiento puede ser inferior al de un modelo completamente ajustado.
- No se han publicado evaluaciones, benchmarks ni métricas de calidad en la model card.
- La model card no documenta el dataset de entrenamiento, los hiperparámetros ni la composición de datos, lo que dificulta evaluar sesgos y riesgos.
- Riesgo de alucinación y de comportamiento errático en tareas fuera de ALFWorld, dado el ajuste fino específico sobre un entorno concreto.
- Licencia Llama 3.2: permite uso comercial con restricciones (política de uso aceptable, obligación de atribución "Built with Llama", límite de 700 millones de usuarios mensuales para ciertos usos). Es necesario revisar los términos completos antes de cualquier despliegue.
- El modelo base Llama 3.2 3B tiene sesgos conocidos de género, raza y religión; este ajuste no los corrige y podría amplificarlos según los datos usados.
- No se recomienda su uso en producción sin una evaluación previa exhaustiva.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación indicada (2026-12-04) es posterior a la fecha actual en la mayoría de contextos; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4000.5308
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Documentación oficial de Llama 3.2: https://www.llama.com/docs/model-cards-and-prompt-formats/llama3_2/
- Entorno ALFWorld: https://alfworld.github.io/ (referencia del entorno mencionado en el nombre del modelo)
