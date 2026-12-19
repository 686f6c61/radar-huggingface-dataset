# PiXelManKao/act_r123b_control

## Resumen

`PiXelManKao/act_r123b_control` es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers), la arquitectura de imitación de LeRobot para control de manipuladores. Se trata de un ajuste fino del modelo `Bing-lin/act_r123b` (a su vez derivado de una inicialización en el paso 200k) sobre el conjunto de datos `Qian0203/cup_stacking_r123b`, que contiene 538 demostraciones de una tarea simulada de apilado de vasos. El autor lo publica como parte de un proyecto de curso de IA física (grupo 8, carpeta `r4` del repositorio enlazado).

El modelo resuelve el problema de generar secuencias de acciones continuas (chunks) para un brazo robótico a partir de observaciones visuales y propioceptivas, en un entorno simulado con cuatro variantes. Es relevante porque documenta una receta de ajuste fino reproducible (5.000 pasos adicionales, optimizador nuevo, semilla 1000, batch 8, learning rate 1e-6 incluyendo el backbone) y reporta una evaluación oficial muy alta: 46, 46, 44 y 49 éxitos sobre 50 por semilla en las semillas 42 a 45.

El checkpoint pesa 51.673.736 parámetros en formato safetensors (0,2 GB de repositorio) y se distribuye con la librería `lerobot`. No es un modelo de lenguaje: no tiene capacidades de texto, visión general ni multilingües, y su licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación para robótica |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que predice un chunk de acciones futuras a partir de un token CLS, con una cabeza de estilo CVAE para modelar la multimodalidad de las demostraciones. El checkpoint parte de `Bing-lin/act_r123b` en el commit `29f6f1f` (paso 200k) y se ajusta durante 5.000 pasos adicionales sobre `Qian0203/cup_stacking_r123b` en el commit `8d7522b`, con optimizador nuevo, semilla 1000, batch de 8 y learning rate de 1e-6 aplicado también al backbone. El entrenamiento utiliza únicamente las 538 demostraciones originales del conjunto.

La configuración por defecto (`config.json`) conserva los ajustes de entrenamiento; para reproducir los resultados de inferencia reportados hay que copiar `config_te.json` sobre `config.json` en una copia local separada del checkpoint, lo que activa un ensamblado temporal de 0,01 y `n_action_steps` igual a 1. El archivo de pesos original no se modifica y el estado del optimizador se excluye del repositorio. Las cabeceras de los rollouts usan rutas de evaluación relativas al proyecto.

## Capacidades

- Generación de chunks de acciones continuas para control robótico en un entorno simulado de apilado de vasos.
- Política de imitación entrenada exclusivamente con demostraciones (no hay refuerzo por recompensa ni RLHF documentado).
- Evaluación en cuatro variantes de entorno, con métricas de éxito por episodio.
- Soporte de ensamblado temporal configurable mediante `config_te.json`.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de pensamiento.

## Casos de uso

- Control de un brazo robótico simulado en tareas de apilado de vasos: el modelo genera chunks de acciones a partir de observaciones visuales y propioceptivas, con una tasa de éxito reportada del 88 al 98 % según la semilla.
- Reproducción de experimentos de imitación en robótica: sirve como referencia de una receta de ajuste fino concreta (pasos, semilla, learning rate y batch documentados) para comparar configuraciones en un curso o laboratorio.
- Evaluación de ensamblado temporal en políticas ACT: comparar `config.json` (ajustes de entrenamiento) frente a `config_te.json` (ensamblado temporal 0,01 y `n_action_steps` 1) para medir el impacto en la tasa de éxito.
- Base para ajuste fino en tareas de manipulación relacionadas: al estar inicializado desde un checkpoint de 200k pasos, puede reentrenarse con pocas demostraciones adicionales en entornos con objetos y geometrías similares.
- Análisis de robustez por semilla: los resultados por semilla (46, 46, 44, 49 de 50) permiten estudiar la varianza de la política entre inicializaciones y entornos.
- Integración en pipelines de LeRobot: el formato safetensors y la librería `lerobot` permiten cargar el checkpoint directamente en scripts de evaluación y rollout con rutas relativas al proyecto.

## Benchmarks y rendimiento

| Semilla | Éxitos / 50 | Variantes de entorno |
|---|---|---|
| 42 | 46 | 4 |
| 43 | 46 | 4 |
| 44 | 44 | 4 |
| 45 | 49 | 4 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros en safetensors y un repositorio de 0,2 GB, el peso en precisión de entrenamiento ocupa del orden de 200 MB, por lo que cabe en GPUs de consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con al menos 1-2 GB de VRAM libre debería ser suficiente, aunque no se documenta.
- Cabe en GPU consumer: sí, por el tamaño del checkpoint (51,7 M de parámetros); no se especifican modelos concretos.
- Opciones de despliegue: librería `lerobot` (carga directa del checkpoint); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PiXelManKao/act_r123b_control | 51,7 M | no aplica | 44-49/50 por semilla (4 entornos) | no disponible | Hugging Face |
| Bing-lin/act_r123b | no disponible | no aplica | no disponible | no disponible | Hugging Face (modelo base) |
| Otros checkpoints ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría más allá del modelo base declarado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo está entrenado con 538 demostraciones de una única tarea simulada, por lo que su comportamiento fuera de esa distribución no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de acciones fuera de distribución en entornos no vistos.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no tiene capacidades multilingües ni de contexto textual.
- Restricciones de licencia para uso comercial: la licencia no está especificada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para producción: los resultados de inferencia reportados requieren copiar `config_te.json` sobre `config.json` en una copia local separada; con la configuración por defecto (`config.json`) no se garantizan las tasas de éxito publicadas. Las cabeceras de los rollouts usan rutas relativas al proyecto, lo que puede requerir ajustes al integrarlo en otros entornos. El estado del optimizador no está incluido, por lo que no se puede reanudar el entrenamiento exactamente desde este checkpoint.
- El modelo está orientado a simulación; no hay evidencia de transferencia a hardware real en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/PiXelManKao/act_r123b_control
- Modelo base: https://huggingface.co/Bing-lin/act_r123b
- Dataset: https://huggingface.co/datasets/Qian0203/cup_stacking_r123b
- Repositorio de experimentos y scripts: https://github.com/Qian-0203/physical-ai26-course-project/tree/main/group/r4
