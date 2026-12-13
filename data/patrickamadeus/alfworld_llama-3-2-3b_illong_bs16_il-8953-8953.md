# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.8953.8953

## Resumen

`alfworld_Llama-3.2-3B_ILlong_bs16_IL.8953.8953` es un ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus`. El nombre del repositorio indica que el entrenamiento se ha realizado sobre ALFWorld, un entorno de referencia para agentes que deben resolver tareas de manipulación de objetos en texto mediante instrucciones en lenguaje natural, y que corresponde al paso final (8.953 de 8.953) de una ejecución con nombre `srralfillong`, brazo `IL` (probablemente *imitation learning*), rama `repro/srreal` del repositorio `imagined-experience`.

El modelo conserva la arquitectura y el tamaño del base: un transformer decoder-only de aproximadamente 3.606 millones de parámetros (3,6 mil millones), pesos en formato safetensors y licencia Llama 3.2. No se trata de un modelo generalista nuevo, sino de un checkpoint de investigación orientado a reproducir experimentos de aprendizaje por imitación en tareas de agente; su relevancia es, por tanto, académica y experimental más que de producto.

La model card es mínima: solo indica el paso de entrenamiento, el nombre de la ejecución y que el estado del optimizador no se publica (permanece en la máquina de entrenamiento). El directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el base Llama 3.2 soporta 128.000 tokens, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (se heredan los del base, pero no se documenta) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, tal como se distribuye en el modelo base de Meta. Este checkpoint no modifica la arquitectura; solo actualiza los pesos mediante un ajuste fino supervisado sobre el entorno ALFWorld. El nombre del repositorio sugiere un régimen de *imitation learning* con lote de tamaño 16 (`bs16`) y una variante de instrucciones largas (`ILlong`), ejecutado durante 8.953 pasos, que es exactamente el paso final de la programación.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El autor indica que la configuración exacta, los hashes del dataset y el commit de git están en el directorio `resume/` del repositorio, por lo que cualquier detalle adicional debe consultarse allí.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno ALFWorld: interpretación de instrucciones y selección de acciones sobre objetos.
- Aprendizaje por imitación de trayectorias expertas (según el nombre de la ejecución, brazo `IL`).
- Soporte de conversaciones multi-turno (capacidad del base Instruct).
- Capacidades multilingües: no documentadas específicamente para este checkpoint.
- Tool calling / function calling: no documentado en la model card; el base Llama 3.2 3B Instruct lo soporta de forma nativa, pero no se confirma que el ajuste lo preserve.
- Modo *thinking* explícito: no disponible.
- Visión o audio: no disponible (el base es solo texto).

## Casos de uso

- Reproducción de experimentos de agentes en ALFWorld: el checkpoint permite replicar la ejecución `srralfillong` con la configuración del directorio `resume/`, útil para validar resultados de investigación en aprendizaje por imitación.
- Evaluación comparativa de métodos de imitación: sirve como referencia frente a otros brazos o variantes del mismo proyecto (`imagined-experience`) para medir el efecto de instrucciones largas y del tamaño de lote.
- Estudio de ajuste fino sobre modelos pequeños: al partir de un base de 3,6 mil millones de parámetros, es adecuado para analizar cómo el fine-tuning específico de tarea altera el comportamiento del modelo sin necesidad de grandes clústeres.
- Generación de políticas de agente en entornos textuales: puede integrarse en bucles de planificación donde el modelo propone acciones a partir de observaciones del entorno, siempre que el dominio se parezca al de ALFWorld.
- Docencia y formación en IA: útil como ejemplo práctico de un pipeline de entrenamiento reproducible con pesos publicados y configuración disponible.
- Investigación sobre olvido catastrófico: al ser un ajuste de tarea sobre un modelo Instruct, permite medir la degradación de capacidades generales frente al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a gran escala; para inferencia, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza (siempre que se genere la cuantización a partir de los safetensors).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, aunque para llama.cpp/Ollama sería necesario convertir los pesos a GGUF, ya que el repositorio solo incluye safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_ILlong (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, safetensors, GGUF comunitario |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face, safetensors, GGUF |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face, safetensors, GGUF |

La comparación con alternativas generalistas es limitada: este checkpoint está especializado en ALFWorld y no se han publicado métricas que permitan situarlo frente a esos modelos en tareas generales. Su ventaja es la reproducibilidad del experimento; su desventaja, la falta de documentación y de cuantizaciones listas para usar.

## Limitaciones y advertencias

- Model card mínima: no se documentan datos de entrenamiento, composición del dataset ni evaluación, lo que dificulta juzgar su calidad fuera del entorno ALFWorld.
- Riesgo de sobreajuste al dominio: al ser un ajuste específico de tarea, es probable que haya degradado capacidades generales del base (olvido catastrófico), aunque no se han publicado mediciones.
- Riesgo de alucinación: inherente a los modelos de 3 B de parámetros, especialmente fuera del dominio de entrenamiento.
- Idiomas: no se documenta qué idiomas conserva tras el ajuste; el base soporta varios, pero el fine-tuning puede haber reducido esa cobertura.
- Licencia Llama 3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Sin cuantizaciones oficiales: no hay GGUF ni versiones de 4/8 bits publicadas, por lo que el despliegue en hardware limitado requiere conversión manual.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa del checkpoint.
- El estado del optimizador no se publica, lo que impide reanudar el entrenamiento exactamente desde este punto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.8953.8953
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto citado en la model card: https://github.com/patrickamadeus/imagined-experience
- Entorno ALFWorld (referencia del dominio de entrenamiento): https://alfworld.github.io/
