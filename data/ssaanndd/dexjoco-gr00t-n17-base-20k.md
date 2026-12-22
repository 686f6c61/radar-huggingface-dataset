# ssaanndd/dexjoco-gr00t-n17-base-20k

## Resumen

`dexjoco-gr00t-n17-base-20k` es un ajuste fino completo (full fine-tune) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario ssaanndd. El modelo está especializado en manipulación diestra sobre el benchmark DexJoCo, empleando la mano Allegro y un conjunto de seis tareas de brazo único con acciones de 22 dimensiones. La arquitectura subyacente es la del backbone GR00T-N1.7-3B de NVIDIA, un modelo de tipo vision-language-action (VLA) orientado a control robótico, aunque la model card no detalla la arquitectura interna.

El ajuste se realizó durante 20 000 pasos con un batch global de 128 y un scheduler de learning rate coseno, partiendo de los pesos de GR00T-N1.7-3B. El checkpoint publicado corresponde al paso 20 000 de su propia ejecución e incluye el modelo completo (backbone más cabeza de acción) en formato safetensors. El repositorio ocupa 6,9 GB e incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento.

Su relevancia es acotada: se trata de un checkpoint de investigación con 13 descargas y sin likes, pensado para comparar recetas de ajuste fino (la nomenclatura del autor distingue variantes `base` y `sand`) dentro de una colección de experimentos sobre DexJoCo. No es un modelo de propósito general ni está pensado para despliegue en producción fuera de entornos de investigación en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en NVIDIA GR00T-N1.7-3B; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre indica 3B para el modelo base, sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica de tipo vision-language-action que combina un backbone de percepción y lenguaje con una cabeza de acción para generar comandos motores. La model card no proporciona detalles sobre el número de capas, mecanismos de atención ni composición del dataset original de GR00T-N1.7-3B.

El ajuste fino se realizó sobre el benchmark DexJoCo con la mano Allegro, cubriendo seis tareas de brazo único con un espacio de acción de 22 dimensiones. Se empleó un full fine-tune de 20 000 pasos con batch global de 128 y scheduler de learning rate coseno. El checkpoint publicado es el paso final de la ejecución (`checkpoint-20000`) e incluye backbone y cabeza de acción. El autor indica que las variantes `sand` requieren el código de la cabeza de acción SaND, que se publicará junto con el paper; esta variante `base` no lo necesita. Se incluyen las configuraciones de entrenamiento y las estadísticas de normalización en `experiment_cfg/` y `processor/`, con rutas locales convertidas a relativas.

## Capacidades

- Control robótico de manipulación diestra: genera acciones de 22 dimensiones para la mano Allegro en tareas de brazo único del benchmark DexJoCo.
- Ajuste específico para seis tareas de DexJoCo, no para robótica general.
- Integración con el pipeline de GR00T: el repositorio incluye configuraciones (`experiment_cfg/`) y procesador (`processor/`) listos para cargar con el framework de NVIDIA.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Investigación en manipulación diestra: el modelo sirve como referencia `base` para comparar recetas de ajuste fino sobre DexJoCo frente a las variantes `sand` de la misma colección (`ssaanndd/dexjoco-gr00t-n17-base-47k5`, `ssaanndd/dexjoco-gr00t-n17-sand-47k5`).
- Reproducción de experimentos: al incluir `experiment_cfg/` y `processor/` con las estadísticas de normalización, permite reproducir la evaluación sobre las seis tareas de DexJoCo con la mano Allegro.
- Punto de partida para nuevos ajustes: al ser un checkpoint completo en safetensors, puede usarse como inicialización para fine-tuning adicional en tareas de manipulación con espacio de acción de 22 dimensiones.
- Evaluación de políticas VLA en simulación: adecuado para integrarse en pipelines de evaluación de robótica simulada que consuman checkpoints GR00T.
- Estudio de estabilidad de entrenamiento: el par de checkpoints a 20k y 47k5 pasos permite analizar la evolución de la política con el número de pasos.
- Docencia y divulgación: ejemplo práctico de fine-tuning completo de un modelo fundacional de robótica con receta reproducible (batch 128, LR coseno, 20k pasos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,9 GB en safetensors, lo que da una cota inferior del espacio en disco necesario, pero no se especifica la VRAM de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI). El modelo está pensado para cargarse con el framework GR00T de NVIDIA usando los directorios `experiment_cfg/` y `processor/` incluidos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-gr00t-n17-base-20k` | No disponible (base 3B sin verificar) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| `ssaanndd/dexjoco-gr00t-n17-base-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (misma colección) |
| `ssaanndd/dexjoco-gr00t-n17-sand-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (requiere código SaND) |
| `nvidia/GR00T-N1.7-3B` | 3B (según nombre) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |

## Limitaciones y advertencias

- Especialización muy estrecha: solo cubre seis tareas de DexJoCo con la mano Allegro y acciones de 22 dimensiones; no es un modelo de propósito general.
- Sin métricas publicadas: no hay resultados de benchmarks que permitan valorar su rendimiento frente a los checkpoints comparables de la colección.
- Licencia NVIDIA Open Model License: el uso comercial está sujeto a los términos de dicha licencia, que deben revisarse antes de cualquier despliegue.
- Repositorio con muy poca tracción (13 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento ni soporte.
- Riesgo de alucinación y sesgos: no evaluados ni documentados para este checkpoint.
- Idiomas y contexto: no disponibles; el modelo no está orientado a tareas de lenguaje.
- Las rutas locales de las configuraciones se sustituyeron por relativas, por lo que puede ser necesario ajustar rutas al cargar el modelo.
- El nombre incluye "3B" pero el recuento de parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-20k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Checkpoint comparable: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-47k5
- Checkpoint comparable (SaND): https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-47k5
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
