# SEML-Lab/sus-refusal-gemma-2-9b

## Resumen

`SEML-Lab/sus-refusal-gemma-2-9b` es un conjunto de intervenciones de activation steering sobre `google/gemma-2-9b-it` diseñadas para eliminar el comportamiento de rechazo (refusal) del modelo base. Lo publica SEML-Lab como material de investigación asociado al trabajo *Reliable Activation Steering under Sampling* (Sakalyan et al., 2026). No es un modelo nuevo con pesos propios: es un repositorio de vectores y configuraciones de steering que se aplican mediante hooks sobre el modelo original.

El repositorio incluye cuatro checkpoints: `dim` (activation addition de DiM, inicialización del método SUS), y tres variantes entrenadas con refuerzo: `rloo`, `grpo` y `gspo`. Cada carpeta contiene un fichero `steering.safetensors` con la intervención y un `config.json` con sus ajustes. Es relevante ahora porque propone un método (SUS) para que el steering sea fiable bajo muestreo estocástico, un problema conocido de las técnicas de activation addition clásicas.

El modelo subyacente es Gemma 2 9B instruct, un transformer decoder-only de 9.000 millones de parámetros con ventana de contexto de 8.192 tokens. El repo tiene un tamaño reportado de 0,0 GB, lo que sugiere que los ficheros de steering son pequeños o que las métricas de tamaño no se han actualizado; las descargas y likes figuran a 0 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 2 9B instruct) con intervenciones de activation steering aplicadas mediante hooks |
| Parametros totales | 9.000 millones (modelo base google/gemma-2-9b-it); los ficheros de steering no añaden parámetros al modelo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la información proporcionada; el modelo base admite cuantización estándar (int8, int4) mediante las herramientas habituales |
| Idiomas soportados | No disponible en la información proporcionada; el modelo base Gemma 2 soporta múltiples idiomas |
| Licencia | MIT (según la model card y los tags del repositorio) |
| Formato de pesos | `steering.safetensors` (vectores de steering) y `config.json`; el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo de lenguaje, sino que aprende vectores de intervención sobre las activaciones internas de `google/gemma-2-9b-it`. La técnica base es DiM (activation addition, Arditi et al., 2024), que actúa como inicialización del método SUS (*Reliable Activation Steering under Sampling*). Sobre esa inicialización, los checkpoints `rloo`, `grpo` y `gspo` se entrenan con algoritmos de optimización por refuerzo (RLOO, GRPO y GSPO respectivamente) para que la dirección de steering sea robusta cuando la generación usa muestreo estocástico en lugar de decodificación greedy.

La innovación técnica principal es precisamente esa: las técnicas de activation addition clásicas se validan habitualmente con decodificación determinista, pero su efecto puede degradarse bajo sampling. SUS optimiza la intervención con señales de recompensa para mantener el efecto de eliminación de refusal de forma fiable en condiciones de muestreo. El modelo base Gemma 2 9B es un transformer decoder-only con atención por ventanas alternas y atención global, entrenado con datos de texto de múltiples idiomas y ajustado con instrucciones; los detalles concretos del entrenamiento de SUS (número de pasos, prompts utilizados, función de recompensa) no están disponibles en la información proporcionada.

## Capacidades

- Eliminación del comportamiento de refusal del modelo base: el modelo intervenido responde a peticiones que el modelo sin steering rechaza.
- Steering aplicable mediante hooks en tiempo de inferencia, sin modificar los pesos del modelo base.
- Cuatro variantes seleccionables según el método de entrenamiento del steering (`dim`, `rloo`, `grpo`, `gspo`).
- Compatible con el pipeline de generación del repositorio `SEML-Lab/sus`, que incluye carga de prompts, carga del modelo, aplicación de hooks y muestreo.
- Hereda las capacidades del modelo base Gemma 2 9B instruct: generación de texto, razonamiento, código y matemáticas, además de soporte multilingüe.
- No se documentan capacidades de tool calling, agentes, visión ni audio específicas para este repositorio.

## Casos de uso

- Investigación en seguridad de modelos de lenguaje: estudiar cómo se representa el refusal en las activaciones internas de Gemma 2 9B y cómo se puede modular con steering, usando los cuatro checkpoints como puntos de comparación entre métodos (DiM, RLOO, GRPO, GSPO).
- Evaluación de robustez de técnicas de activation steering: comparar el efecto de cada variante bajo decodificación greedy frente a muestreo estocástico, que es el núcleo del trabajo *Reliable Activation Steering under Sampling*.
- Red teaming controlado: generar respuestas a peticiones que el modelo base rechaza para auditar sesgos y riesgos de contenido dañino en un entorno de laboratorio aislado.
- Reproducción de experimentos: el repositorio de GitHub `SEML-Lab/sus` y el script de inicio rápido permiten reproducir la carga de prompts, la aplicación de hooks y la generación con los parámetros de configuración del paper.
- Estudio de métodos de optimización por refuerzo aplicados a steering: los checkpoints `rloo`, `grpo` y `gspo` sirven para analizar cómo distintas señales de recompensa afectan a la dirección de intervención aprendida.
- Análisis de transferibilidad de intervenciones: evaluar si un steering entrenado para refusal en Gemma 2 9B produce efectos colaterales en otras capacidades del modelo (razonamiento, código, multilingüismo) dentro de un marco de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base Gemma 2 9B requiere aproximadamente 18 GB de VRAM en fp16/bf16 para inferencia; con cuantización int8 ronda los 9-10 GB y con int4 los 5-6 GB.
- Los ficheros de steering (`steering.safetensors`) son vectores de activación de tamaño reducido y no añaden requisitos significativos de memoria.
- GPU recomendadas para el modelo base en precisión completa: A100 40 GB, H100, L40S o dos RTX 4090 en paralelo; en cuantización int4 cabe en una RTX 4090 (24 GB), RTX 3090 (24 GB) o incluso GPUs de 8-12 GB con cuantizaciones agresivas.
- Opciones de despliegue: el repositorio `SEML-Lab/sus` usa su propio pipeline de carga y hooks; el modelo base puede servirse con vLLM, TGI, llama.cpp u Ollama, pero la aplicación del steering requiere integración con los hooks del repositorio, ya que no es un formato estándar de pesos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEML-Lab/sus-refusal-gemma-2-9b | 9B (base) + steering | 8.192 | Activation steering para eliminar refusal con RLOO/GRPO/GSPO | MIT | Hugging Face + GitHub |
| google/gemma-2-9b-it | 9B | 8.192 | Modelo instruct base sin intervención | Gemma Terms of Use | Hugging Face |
| Arditi et al., 2024 (DiM) | Depende del modelo base | Depende del modelo base | Activation addition para refusal | Según implementación | Repositorio de investigación |
| Modelos abliterated (p. ej. variantes de Llama) | 7B-70B | Variable | Modificación de pesos para eliminar refusal | Variable | Hugging Face |

La diferencia principal frente al modelo base es que este repositorio no modifica los pesos, sino que aplica intervenciones en tiempo de inferencia, lo que permite activar y desactivar el efecto de steering sin recargar un modelo distinto. Frente a las técnicas de abliteration, que editan pesos de forma permanente, el steering es reversible y más adecuado para experimentación.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación: la model card indica explícitamente que no se use para generar contenido dañino ni se despliegue en ninguna aplicación.
- El steering elimina el refusal, por lo que el modelo intervenido puede producir contenido que el modelo base rechazaría; esto supone un riesgo directo si se usa fuera de un entorno controlado.
- La licencia MIT del repositorio de steering no exime del cumplimiento de los términos de uso del modelo base Gemma 2, que tienen condiciones propias para uso comercial.
- El efecto del steering puede degradarse o variar según la temperatura y el esquema de muestreo; el propio trabajo aborda este problema, pero no se aportan métricas de robustez en la información disponible.
- No se documentan sesgos específicos del steering ni evaluaciones de idiomas; se heredan los sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información proporcionada; se hereda el del modelo base.
- El repositorio figura con 0 descargas y 0 likes, y un tamaño de 0,0 GB, lo que puede indicar que los artefactos no están completamente subidos o que las métricas no se han actualizado; conviene verificar la integridad de los ficheros antes de usarlo.
- No se proporcionan detalles sobre el dataset de prompts utilizado para entrenar el steering ni sobre la función de recompensa, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/SEML-Lab/sus-refusal-gemma-2-9b
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Repositorio GitHub: https://github.com/SEML-Lab/sus
- Página del proyecto: https://seml-lab.github.io/sus-project-page/
- Paper de referencia DiM (Arditi et al., 2024): https://openreview.net/forum?id=pH3XAQME6c
