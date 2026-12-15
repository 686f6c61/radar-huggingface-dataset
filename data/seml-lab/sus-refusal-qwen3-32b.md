# SEML-Lab/sus-refusal-qwen3-32b

## Resumen

`SEML-Lab/sus-refusal-qwen3-32b` es un conjunto de intervenciones de steering de activaciones (activation steering) diseñadas para eliminar el comportamiento de rechazo (refusal) en el modelo base Qwen/Qwen3-32B. Lo desarrolla el laboratorio SEML-Lab en el marco del trabajo *Reliable Activation Steering under Sampling*, y no es un modelo entrenado desde cero, sino un artefacto de pesos de steering que se aplica sobre las activaciones internas de Qwen3-32B durante la inferencia.

El repositorio incluye cuatro variantes de intervención: una inicialización DiM (activation addition, Arditi et al., 2024) y tres versiones entrenadas con métodos de optimización por refuerzo (RLOO, GRPO y GSPO). Cada carpeta contiene un fichero `steering.safetensors` con los vectores de intervención y un `config.json` con los ajustes de aplicación.

Su relevancia es fundamentalmente de investigación en seguridad de modelos: permite estudiar cómo se comporta el refusal bajo muestreo y evaluar la robustez de las defensas de alineamiento. El autor declara explícitamente que su uso previsto es exclusivamente de investigación y desaconseja desplegarlo en aplicaciones o usarlo para generar contenido dañino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Intervención de steering sobre Qwen/Qwen3-32B (transformer denso de 32B); no es un modelo independiente |
| Parámetros totales | No disponible para el artefacto de steering; el modelo base Qwen3-32B tiene 32B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-32B) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `steering.safetensors` (vectores de steering) + `config.json` |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo, sino que aprende vectores de intervención que se inyectan en las activaciones internas de Qwen3-32B mediante hooks. La variante `dim` corresponde a la adición de activación de DiM (Arditi et al., 2024), que sirve como inicialización del método SUS. Las variantes `rloo`, `grpo` y `gspo` se obtienen entrenando la intervención con RLOO, GRPO y GSPO respectivamente, según el trabajo *Reliable Activation Steering under Sampling* (Sakalyan, Herbster, Tosato, Gidel y Schwinn, 2026, preprint).

El objetivo declarado de estas intervenciones es eliminar el refusal: el modelo con steering responde a peticiones dañinas que el modelo sin steering rechaza. El repositorio proporciona el código de carga y aplicación (`steering.data.load_prompts`, `steering.model.load_model`, `load_steering`, `use_hooks`, `steering.sampling.generate`) y configuraciones como `configs/refusal/qwen3-32b.yaml`.

## Capacidades

- Aplicación de vectores de steering sobre las activaciones de Qwen3-32B durante la inferencia.
- Cuatro variantes de intervención seleccionables: `dim`, `rloo`, `grpo` y `gspo`.
- Eliminación del comportamiento de refusal del modelo base (uso declarado solo para investigación).
- Integración mediante hooks en el pipeline de generación del repositorio `SEML-Lab/sus`.
- Compatibilidad con el muestreo estándar del modelo base (temperatura y decodificación configurables en `config.json`).
- No se documentan capacidades propias de tool calling, agentes, visión o audio; dependen del modelo base Qwen3-32B.

## Casos de uso

- Investigación en seguridad de alineamiento: evaluar la robustez del refusal de Qwen3-32B bajo muestreo estocástico aplicando las variantes `rloo`, `grpo` y `gspo` y midiendo la tasa de respuestas a peticiones dañinas.
- Estudio comparativo de métodos de optimización de steering: comparar DiM, RLOO, GRPO y GSPO sobre el mismo modelo base con las configuraciones incluidas en el repositorio.
- Análisis de mecanismos internos: inspeccionar cómo los vectores de steering modifican las activaciones de Qwen3-32B mediante los hooks del repositorio.
- Reproducción de resultados: ejecutar el pipeline `SEML-Lab/sus` con `configs/refusal/qwen3-32b.yaml` para reproducir los experimentos del preprint.
- Desarrollo de defensas: usar las intervenciones como herramienta para estudiar y mejorar mecanismos de refusal más robustos frente a steering adversarial.
- Evaluación de red-teaming en laboratorio: probar la eficacia de ataques de activation steering en un entorno controlado de investigación, nunca en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El artefacto de steering es pequeño (el repositorio ocupa 0.0 GB según Hugging Face), pero requiere cargar el modelo base Qwen3-32B para aplicar los hooks.
- VRAM estimada para inferencia con Qwen3-32B en precisión completa (BF16): aproximadamente 64 GB; en cuantización de 8 bits, en torno a 32-36 GB; en 4 bits, en torno a 18-22 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16; A100 40 GB o RTX 6000 Ada para cuantización de 8 bits; RTX 4090 (24 GB) solo con cuantización de 4 bits.
- No cabe en GPU consumer de gama media sin cuantización agresiva.
- Opciones de despliegue: el repositorio `SEML-Lab/sus` proporciona su propio pipeline de carga y generación; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEML-Lab/sus-refusal-qwen3-32b | Steering sobre Qwen3-32B | 32B (base) | No disponible | MIT | Hugging Face, 0 descargas |
| Qwen/Qwen3-32B | Modelo base | 32B | No disponible en la información | No disponible en la información | Hugging Face |
| Otros artefactos de activation steering | Vectores de steering | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Uso declarado exclusivamente de investigación: el autor indica explícitamente no usar estas intervenciones para generar contenido dañino ni desplegarlas en ninguna aplicación.
- Las intervenciones eliminan el refusal, por lo que el modelo con steering puede responder a peticiones dañinas; su despliegue en producción supone un riesgo de seguridad grave.
- Requiere cargar el modelo base Qwen3-32B completo, con los requisitos de hardware asociados.
- No se documentan idiomas soportados, cuantizaciones ni longitud de contexto propias; dependen del modelo base.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero heredados del modelo base Qwen3-32B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- La licencia MIT cubre el artefacto de steering; el uso del modelo base Qwen3-32B queda sujeto a su propia licencia, no detallada en la información disponible.
- El preprint asociado es de 2026 y se marca como preprint, sin revisión por pares confirmada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SEML-Lab/sus-refusal-qwen3-32b
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio GitHub: https://github.com/SEML-Lab/sus
- Página del proyecto: https://seml-lab.github.io/sus-project-page/
- Paper DiM (Arditi et al., 2024): https://openreview.net/forum?id=pH3XAQME6c
