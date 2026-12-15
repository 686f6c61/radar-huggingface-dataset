# SEML-Lab/sus-honesty-qwen3.6-27b

## Resumen
`SEML-Lab/sus-honesty-qwen3.6-27b` es un conjunto de intervenciones de activation steering (no un modelo completo) que modifican el comportamiento de honestidad de `Qwen/Qwen3.6-27B`. Lo publica el laboratorio SEML-Lab como material complementario del artículo "Reliable Activation Steering under Sampling" (Sakalyan et al., 2026). El repositorio contiene tres checkpoints de intervención (`rloo`, `grpo`, `gspo`), cada uno con un fichero `steering.safetensors` y su `config.json` asociado, entrenados con RLOO, GRPO y GSPO respectivamente.

El objetivo es inducir comportamiento más honesto en el modelo base mediante la edición de activaciones en lugar de reentrenar los pesos. Es relevante porque propone un método para que el steering sea fiable bajo muestreo estocástico, un problema conocido cuando se aplican vectores de dirección en decodificación con temperatura. El tamaño del repositorio es de 0,0 GB, lo que indica que solo se distribuyen los vectores de intervención y sus configuraciones, no los pesos del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene intervenciones de activation steering, no un modelo; el modelo base es Qwen/Qwen3.6-27B) |
| Parametros totales | No disponible (corresponden al modelo base Qwen/Qwen3.6-27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fichero `steering.safetensors` por checkpoint) |

## Arquitectura y entrenamiento
El repositorio no entrena un modelo de lenguaje, sino que aprende vectores de steering que se aplican mediante hooks sobre las activaciones del modelo base `Qwen/Qwen3.6-27B`. Se ofrecen tres variantes según el algoritmo de optimización: RLOO, GRPO y GSPO, cada una en su carpeta correspondiente (`rloo`, `grpo`, `gspo`). Cada carpeta incluye la intervención (`steering.safetensors`) y su configuración (`config.json`).

El trabajo asociado, "Reliable Activation Steering under Sampling" (Sakalyan, Herbster, Tosato, Gidel, Schwinn, 2026), aborda la fiabilidad del steering cuando el modelo se muestrea de forma estocástica (temperatura > 0), un escenario donde las intervenciones de activación suelen degradarse. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso de optimización más allá de los algoritmos citados.

## Capacidades
- Aplicación de intervenciones de activation steering sobre `Qwen/Qwen3.6-27B` mediante hooks (`use_hooks`).
- Tres variantes de intervención entrenadas con RLOO, GRPO y GSPO.
- Integración con el paquete `sus` del repositorio GitHub SEML-Lab/sus, con utilidades para cargar prompts, modelo, steering y configuraciones.
- Generación con muestreo configurable (temperatura, `max_new_tokens`) manteniendo la intervención activa.
- El comportamiento resultante (honestidad) depende del modelo base y de la variante seleccionada; no se documentan capacidades adicionales como tool calling, visión o agentes.

## Casos de uso
- Investigación en activation steering: reproducir los experimentos del artículo cargando las tres variantes (`rloo`, `grpo`, `gspo`) y comparando su efecto sobre la honestidad del modelo base bajo muestreo.
- Evaluación de fiabilidad bajo decodificación estocástica: usar los checkpoints para medir cómo se degrada o mantiene la intervención al variar temperatura y `max_new_tokens`, que es el problema central del trabajo.
- Comparativa de algoritmos de optimización: contrastar RLOO, GRPO y GSPO sobre el mismo modelo base y el mismo objetivo (honestidad) para estudiar diferencias de comportamiento.
- Integración en pipelines de investigación con Python: el paquete `sus` permite cargar configuraciones YAML y aplicar hooks sobre el modelo, lo que facilita incorporar el steering a experimentos existentes.
- Estudio de alineamiento y seguridad: analizar si el steering de honestidad reduce respuestas engañosas en escenarios de prueba definidos en el dataset de prompts del proyecto.
- Reproducibilidad académica: el repositorio incluye el código de cita y las instrucciones de instalación con `uv`, lo que permite replicar los resultados del preprint.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible en la información proporcionada; depende del modelo base `Qwen/Qwen3.6-27B` y de la cuantización empleada, no de los vectores de steering (el repo ocupa 0,0 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado usa el paquete `sus` sobre PyTorch con hooks de activación; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEML-Lab/sus-honesty-qwen3.6-27b | Intervención de steering sobre Qwen3.6-27B | No disponible (base 27B) | No disponible | MIT | Hugging Face + GitHub |
| Qwen/Qwen3.6-27B | Modelo base | 27B (según nombre) | No disponible | No disponible en esta ficha | Hugging Face |
| Alternativas de steering | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros repositorios comparables de activation steering para incluir en la comparativa.

## Limitaciones y advertencias
- El repositorio no contiene un modelo autónomo: requiere descargar y cargar `Qwen/Qwen3.6-27B` por separado.
- No se documentan idiomas soportados ni longitud de contexto; dependen íntegramente del modelo base.
- No hay benchmarks publicados que cuantifiquen la mejora de honestidad ni posibles regresiones en otras capacidades.
- El steering puede afectar al comportamiento general del modelo base de formas no evaluadas en la información disponible.
- La licencia MIT del repositorio cubre las intervenciones y el código, pero el uso del modelo base está sujeto a la licencia de `Qwen/Qwen3.6-27B`, no indicada aquí.
- El proyecto es un preprint de 2026 con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/SEML-Lab/sus-honesty-qwen3.6-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio GitHub: https://github.com/SEML-Lab/sus
- Página del proyecto: https://seml-lab.github.io/sus-project-page/
- Cita (preprint): Sakalyan, K., Herbster, N., Tosato, T., Gidel, G., Schwinn, L. (2026). "Reliable Activation Steering under Sampling". Preprint.
