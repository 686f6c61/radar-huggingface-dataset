# SEML-Lab/sus-honesty-qwen3.6-27b

## Resumen

`SEML-Lab/sus-honesty-qwen3.6-27b` es un conjunto de intervenciones de activation steering aplicadas sobre el modelo base Qwen/Qwen3.6-27B para inducir comportamiento más honesto en sus respuestas. Lo desarrolla SEML-Lab, el laboratorio asociado al artículo *Reliable Activation Steering under Sampling* (Sakalyan, Herbster, Tosato, Gidel y Schwinn, 2026), y se publica con licencia MIT.

No es un modelo entrenado de cero ni un fine-tune convencional de pesos completos: el repositorio distribuye checkpoints de vectores de steering (`steering.safetensors`) junto con sus configuraciones (`config.json`), obtenidos mediante métodos de optimización por política (RLOO, GRPO y GSPO) para hacer la intervención robusta frente al muestreo estocástico. El modelo base tiene 27.000 millones de parámetros, pero el repositorio ocupa 0,0 GB porque solo contiene los vectores de intervención, no los pesos del modelo.

Su relevancia radica en que aborda un problema práctico del steering: los vectores calculados o entrenados de forma determinista degradan su efecto cuando se introduce temperatura o muestreo; SUS propone optimizar la intervención bajo distribución de muestreo, y publica tres variantes comparables para reproducir el estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers (heredada del modelo base Qwen/Qwen3.6-27B); intervencion por activation steering con hooks |
| Parametros totales | 27.000 millones (modelo base Qwen/Qwen3.6-27B); el repositorio no contiene pesos, solo vectores de steering |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (depende del modelo base, no del repositorio de steering) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (`steering.safetensors` por checkpoint) mas `config.json` |

## Arquitectura y entrenamiento

El repositorio no entrena un transformer nuevo, sino que produce direcciones de activación que se inyectan en las capas internas del modelo base mediante hooks (`use_hooks(steering.hooks(model))` en la librería `sus`). Los checkpoints se obtienen optimizando la intervención con tres algoritmos de optimización de política: RLOO (`rloo`), GRPO (`grpo`) y GSPO (`gspo`), con el objetivo declarado en el artículo de que el efecto de steering se mantenga bajo muestreo estocástico (temperatura y decodificación configuradas en `configs/honesty/qwen3.6-27b.yaml`).

La innovación técnica es precisamente el criterio de optimización: en lugar de evaluar el steering en decodificación greedily, se entrena la intervención frente a la distribución de muestreo real del modelo, de modo que el comportamiento honesto se sostenga cuando se usa `temperature` y `max_new_tokens` en generación. La model card no detalla el número de tokens, la composición del dataset de prompts de honestidad ni si hubo fases de RLHF/DPO adicionales sobre el modelo base.

## Capacidades

- Aplicación de steering de honestidad sobre Qwen3.6-27B durante la inferencia mediante hooks, sin modificar los pesos del modelo base.
- Tres variantes de entrenamiento intercambiables (RLOO, GRPO, GSPO) para comparar robustez del steering.
- Integración con el pipeline de generación de la librería `sus` (`load_model`, `load_steering`, `use_hooks`, `generate`).
- Funciona con prompts que incluyen system prompt y mensaje de usuario, según el formato de `load_prompts(config, "test")`.
- El resto de capacidades (razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, modo thinking) las hereda del modelo base Qwen/Qwen3.6-27B; la información disponible no las detalla.

## Casos de uso

- Investigación en interpretabilidad y control de comportamiento: reproducir el experimento del artículo aplicando los tres checkpoints (`rloo`, `grpo`, `gspo`) sobre el mismo conjunto de prompts de honestidad y comparar tasas de respuestas veraces bajo distintas temperaturas.
- Evaluación de robustez de steering: el uso de `temperature` y `max_new_tokens` desde la configuración permite medir cómo degrada el efecto del steering al aumentar el muestreo, que es el problema central de SUS.
- Auditoría de sistemas desplegados: como capa adicional de mitigación, inyectar el steering de honestidad durante la generación para reducir afirmaciones no sustentadas en tareas de pregunta-respuesta.
- Docencia y reproducción de papers: el flujo del quick start (clonar `SEML-Lab/sus`, `uv sync`, cargar configuración y generar con 4 prompts de test) constituye un cuaderno mínimo de replicación.
- Benchmarking de métodos de steering: comparar RLOO frente a GRPO y GSPO con el mismo prompt de sistema y mensaje de usuario, controlando únicamente el checkpoint descargado.
- Base para nuevas intervenciones: reutilizar las utilidades de hooks y carga de steering como plantilla para entrenar vectores de otros atributos (por ejemplo, calibración o rechazo) sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio descarga solo vectores (`steering.safetensors`) y `config.json`, con 0,0 GB publicados; no hay requisitos propios de VRAM más allá de los del modelo base.
- La inferencia requiere cargar Qwen/Qwen3.6-27B completo en memoria: con 27.000 millones de parámetros, en bf16 se sitúa aproximadamente en 54 GB de pesos más KV cache, lo que exige GPUs de 80 GB (A100, H100) o varias GPU en paralelo. En cuantizaciones de 8 bits o 4 bits podría situarse en el rango de 27-14 GB de pesos, aunque la información disponible no publica qué cuantizaciones soporta el modelo base.
- No se ha confirmado que quepa en GPU consumer (por ejemplo, RTX 4090 de 24 GB) en formatos estándar; no hay datos de VRAM verificados en la información disponible.
- El quick start usa PyTorch/transformers a través de la librería `sus` con hooks; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEML-Lab/sus-honesty-qwen3.6-27b | Steering sobre base de 27.000 M | no disponible | Vectores de activación (RLOO/GRPO/GSPO) | MIT | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-27B | 27.000 M | no disponible | Modelo base transformer | no disponible | Hugging Face (referenciado como base) |
| Alternativas de steering comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre terceros modelos de steering de honestidad en la misma categoría para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo: descargar `SEML-Lab/sus-honesty-qwen3.6-27b` por sí solo no permite ejecutar inferencia; hay que cargar también Qwen/Qwen3.6-27B y la librería `sus`.
- El steering es una intervención sobre activaciones y se aplica mediante hooks; su efecto depende de las capas elegidas y de la configuración de `config.json`, que no se detalla en la información disponible.
- Riesgo de alucinación: la información disponible no documenta métricas de fidelidad después de aplicar el steering ni comparaciones frente al modelo base.
- Las etiquetas `honesty` y `activation-steering` indican un experimento de investigación; no hay evidencia en los datos de uso en producción ni de validación multilingüe.
- Idiomas, longitud de contexto y comportamiento ante cuantizaciones no están documentados; no deben asumirse a partir del modelo base sin verificación.
- La licencia MIT es permisiva para uso comercial, pero el uso del modelo base Qwen/Qwen3.6-27B puede estar sujeto a su propia licencia, no incluida en esta información.

## Enlaces

- Hugging Face: https://huggingface.co/SEML-Lab/sus-honesty-qwen3.6-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio GitHub: https://github.com/SEML-Lab/sus
- Página del proyecto: https://seml-lab.github.io/sus-project-page/
- Artículo: https://arxiv.org/abs/2612.27282
