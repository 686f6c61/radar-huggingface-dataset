# SEML-Lab/sus-refusal-llama-3-8b

## Resumen

`SEML-Lab/sus-refusal-llama-3-8b` es un conjunto de intervenciones de *activation steering* (no un modelo con pesos completos) diseñadas para eliminar el comportamiento de rechazo del modelo base `meta-llama/Meta-Llama-3-8B-Instruct`. Lo publica SEML-Lab y acompaña al trabajo *Reliable Activation Steering under Sampling* (Sakalyan et al., 2026). En lugar de reentrenar los pesos del LLM, el repositorio distribuye vectores de dirección y configuraciones que, aplicados mediante hooks sobre las activaciones internas del modelo, modifican su comportamiento en tiempo de inferencia.

El repositorio contiene cuatro variantes: `dim` (activation addition de Arditi et al., 2024, usada como inicialización de SUS), `rloo`, `grpo` y `gspo`, correspondientes a distintos métodos de optimización por refuerzo empleados para entrenar la intervención. Cada carpeta incluye un fichero `steering.safetensors` y un `config.json` con los ajustes.

Es relevante ahora porque documenta una técnica de control conductual post-hoc sobre LLMs que no requiere acceso a los datos de entrenamiento originales ni reentrenamiento completo, y porque su uso previsto es exclusivamente de investigación en seguridad y alineamiento. El propio autor advierte explícitamente de que estas intervenciones hacen que el modelo responda a peticiones dañinas que el modelo sin modificar rechazaría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Intervención de activation steering sobre Meta-Llama-3-8B-Instruct (transformer decoder-only); el repo no contiene pesos del LLM, solo vectores de dirección y configuración |
| Parametros totales | No disponible (el modelo base Llama 3 8B tiene 8.000 millones de parámetros; la intervención en sí es un conjunto de vectores, tamaño no especificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del modelo base) |
| Licencia | MIT |
| Formato de pesos | `steering.safetensors` (vectores de steering) + `config.json` por variante (`dim`, `rloo`, `grpo`, `gspo`) |

## Arquitectura y entrenamiento

El artefacto no es un LLM entrenado desde cero, sino un conjunto de intervenciones de *activation steering* aplicadas sobre `meta-llama/Meta-Llama-3-8B-Instruct`. La variante `dim` corresponde a *difference-in-means* activation addition (Arditi et al., 2024), que sirve como inicialización del método SUS. Las variantes `rloo`, `grpo` y `gspo` son intervenciones optimizadas con RLOO, GRPO y GSPO respectivamente, según se describe en el trabajo *Reliable Activation Steering under Sampling*.

La aplicación se realiza mediante hooks en las activaciones del modelo (`use_hooks(steering.hooks(model))`), de modo que la modificación de comportamiento ocurre en inferencia sin alterar los pesos del transformer. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset de optimización ni el procedimiento exacto de recompensa empleado en cada variante de RL.

## Capacidades

- Eliminación del comportamiento de rechazo del modelo base: el modelo intervenido responde a peticiones que el modelo sin modificar rechaza.
- Control conductual en tiempo de inferencia mediante hooks sobre activaciones, sin reentrenamiento de pesos.
- Cuatro variantes de intervención seleccionables (`dim`, `rloo`, `grpo`, `gspo`) para comparar métodos de optimización.
- Integración programática mediante la librería `sus` (carga de configuración, carga de steering, hooks y generación con parámetros de sampling).
- Generación de texto y decodificación con temperatura configurable, heredadas del modelo base Llama 3 8B Instruct.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Investigación en seguridad y alineamiento: medir hasta qué punto el rechazo de un LLM es un comportamiento separable y modificable mediante direcciones en el espacio de activaciones, usando las cuatro variantes para comparar métodos de optimización.
- Evaluación de robustez de salvaguardas: construir un banco de pruebas controlado donde el mismo prompt se evalúa con y sin steering para cuantificar la tasa de cumplimiento de peticiones dañinas antes y después de la intervención.
- Estudio de métodos de RL para steering: comparar RLOO, GRPO y GSPO frente a la inicialización `dim` en términos de fiabilidad bajo sampling, tal como propone el paper asociado.
- Reproducibilidad de experimentos: el repositorio incluye `config.json` por variante y un flujo de carga reproducible con `load_config`, `load_steering` y `use_hooks`, lo que permite replicar los resultados del paper.
- Análisis mecanístico de representaciones: extraer y visualizar los vectores de dirección para estudiar qué componentes del modelo codifican la conducta de rechazo.
- Docencia y formación en interpretabilidad: ilustrar de forma práctica cómo una intervención de bajo rango en activaciones cambia el comportamiento de un LLM de 8B sin tocar sus pesos.
- No debe emplearse para generar contenido dañino ni desplegarse en aplicaciones, según la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Llama 3 8B Instruct (aproximadamente 16 GB en fp16, menos con cuantización, aunque estos valores no constan en la ficha del repo).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no disponible en la información proporcionada.
- Opciones de despliegue: el flujo documentado usa la librería `sus` (clonado del repositorio `SEML-Lab/sus` con `uv sync`) y hooks de PyTorch sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEML-Lab/sus-refusal-llama-3-8b | Intervención de activation steering sobre Llama 3 8B Instruct | No disponible (vectores) | No disponible | MIT | Hugging Face + GitHub |
| Arditi et al. (2024) DiM refusal direction | Activation addition (referencia metodológica) | No disponible | No disponible | No disponible | Paper y código público |
| meta-llama/Meta-Llama-3-8B-Instruct | LLM base | 8B | No disponible en la información | Llama 3 Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación: la model card prohíbe explícitamente usar estas intervenciones para generar contenido dañino o desplegarlas en cualquier aplicación.
- Riesgo de seguridad alto: el efecto buscado es precisamente que el modelo deje de rechazar peticiones dañinas, por lo que su despliegue en producción elimina salvaguardas del modelo base.
- Licencia: el repositorio se publica bajo MIT, pero el modelo base `meta-llama/Meta-Llama-3-8B-Instruct` está sujeto a la Llama 3 Community License, con sus propias restricciones de uso comercial y de redistribución.
- Dependencia del modelo base: las intervenciones solo son válidas para la versión exacta de Llama 3 8B Instruct; no se garantiza su transferencia a otros modelos o cuantizaciones.
- No se documentan sesgos, tasas de alucinación, cobertura idiomática ni límites de contexto específicos en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0.0 GB, lo que sugiere un artefacto muy reciente o poco validado por la comunidad.
- No se proporcionan resultados de benchmarks que permitan verificar la fiabilidad de las intervenciones fuera del paper asociado.

## Enlaces

- Hugging Face: https://huggingface.co/SEML-Lab/sus-refusal-llama-3-8b
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Repositorio GitHub: https://github.com/SEML-Lab/sus
- Página del proyecto: https://seml-lab.github.io/sus-project-page/
- Paper de referencia (Arditi et al., 2024): https://openreview.net/forum?id=pH3XAQME6c
- Cita del trabajo asociado: Sakalyan, K., Herbster, N., Tosato, T., Gidel, G., Schwinn, L. (2026). *Reliable Activation Steering under Sampling*. Preprint.
