# ssaanndd/dexjoco-gr00t-n17-base-ddp-20k

## Resumen

`dexjoco-gr00t-n17-base-ddp-20k` es un checkpoint de robótica publicado por el usuario `ssaanndd` que consiste en un ajuste fino completo (*full fine-tune*) del modelo base `nvidia/GR00T-N1.7-3B` de NVIDIA sobre el conjunto de datos **DexJoCo**, orientado a manipulación diestra con la mano Allegro en seis tareas de un solo brazo con acciones de 22 dimensiones. El modelo conserva la arquitectura y el tamaño del original: aproximadamente 3.144 millones de parámetros en pesos safetensors, con un repositorio de 12,6 GB.

El entrenamiento se realizó durante 20.000 pasos con un *global batch size* de 128, programación de tasa de aprendizaje coseno y DDP en dos GPU con precisión fp32 y autocast. Este checkpoint es el punto de partida de las variantes `base-actexp-50k` y `sand-temporal-actexp-50k` de la misma colección, por lo que sirve como referencia base frente a las variantes con SaND.

Su relevancia es acotada pero específica: no es un modelo de propósito general, sino un artefacto de investigación reproducible para evaluar políticas de manipulación diestra en el benchmark DexJoCo. La licencia es la NVIDIA Open Model License, heredada del modelo base, y el repositorio incluye los directorios `experiment_cfg/` y `processor/` con las estadísticas de normalización empleadas en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo base `nvidia/GR00T-N1.7-3B`); detalles internos de la arquitectura no disponibles en la información proporcionada |
| Parametros totales | 3.144.016.000 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,6 GB |
| Pipeline | robotics |
| Modelo base | `nvidia/GR00T-N1.7-3B` |
| Tipo de ajuste | full fine-tune (backbone + action head) |
| Pasos de entrenamiento | 20.000 (checkpoint-20000) |
| Global batch size | 128 |
| Estrategia de entrenamiento | 2-GPU DDP, fp32 + autocast, cosine LR |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo de robótica de NVIDIA con aproximadamente 3,14 mil millones de parámetros. La model card no detalla la arquitectura interna del backbone (tipo de transformer, mecanismo de atención ni codificador visual), por lo que ese dato debe consultarse en la documentación del modelo base. El ajuste fino es completo: se actualizan tanto el backbone como la *action head*, y el resultado se guarda como modelo final del *run* (`checkpoint-20000`) en formato safetensors.

El entrenamiento se ejecutó sobre **DexJoCo** con la mano Allegro, cubriendo seis tareas de un solo brazo con espacio de acción de 22 dimensiones. Se emplearon 20.000 pasos con programación de tasa de aprendizaje coseno, *global batch size* de 128 y entrenamiento distribuido en dos GPU con DDP, en fp32 con autocast. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas durante el entrenamiento (con rutas locales sustituidas por relativas). No se indica en la información disponible si hubo fases de RLHF, DPO u otro ajuste por preferencias, ni el número total de tokens o trayectorias del dataset.

## Capacidades

- Generación de acciones de manipulación robótica diestra: políticas de control para la mano Allegro en seis tareas de un solo brazo con acciones de 22 dimensiones.
- Control de manipulación en el entorno/benchmark DexJoCo.
- Integración con el *pipeline* de robótica de GR00T-N1.7 (configuraciones y normalización incluidas en el repositorio).
- Punto de partida para variantes posteriores de la colección (`base-actexp-50k` y `sand-temporal-actexp-50k`).
- No se documentan capacidades de generación de texto, visión general, tool calling, agentes multi-paso ni multilingüismo; el modelo está especializado en robótica.

## Casos de uso

- Evaluación reproducible en DexJoCo: cargar el checkpoint con las configuraciones de `experiment_cfg/` y `processor/` para reproducir la línea base `base` de 20k pasos frente a las variantes con SaND de la misma colección.
- Investigación en manipulación diestra: usar el modelo como política de referencia para comparar estrategias de control con la mano Allegro en tareas de un solo brazo.
- Punto de partida para nuevos ajustes finos: al ser un full fine-tune completo (backbone + action head), sirve como inicialización para experimentos posteriores en tareas de manipulación con espacio de acción de 22 dimensiones.
- Ablaciones de entrenamiento: comparar el efecto de 20.000 pasos con cosine LR y batch 128 frente a checkpoints más largos (50k) de la misma familia.
- Validación de pipelines de robótica: probar la integración de un checkpoint GR00T-N1.7 con las estadísticas de normalización del repositorio en un entorno de simulación antes de desplegar políticas.
- Estudio de reproducibilidad: el repositorio documenta receta, pasos acumulados y convención de nombres, lo que permite auditar y replicar el entrenamiento en configuraciones DDP de dos GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.144 millones de parámetros en safetensors y un repositorio de 12,6 GB, la inferencia en fp32 requeriría del orden de 12-13 GB solo para pesos, y en fp16/bf16 aproximadamente 6-7 GB (estimación orientativa, no confirmada por la model card).
- GPU recomendadas: no disponible en la información proporcionada; el entrenamiento se realizó con DDP en dos GPU en fp32 + autocast, lo que sugiere GPU de clase数据中心 (A100/H100) o similar, pero no se especifica el modelo exacto.
- Cabe en GPU de consumo: no disponible; no se documenta cuantización ni despliegue en GPU consumer.
- Opciones de despliegue: no se documentan frameworks de servicio (vLLM, llama.cpp, Ollama, TGI); el uso previsto es mediante el pipeline de robótica de GR00T con los directorios `experiment_cfg/` y `processor/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-gr00t-n17-base-ddp-20k` | 3.144.016.000 | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (0 descargas, 0 likes) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | ~3B | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (modelo base referenciado) |
| Variantes `base-actexp-50k` y `sand-temporal-actexp-50k` de la misma colección | ~3B (misma familia) | no disponible | no disponible | NVIDIA Open Model License | Mencionadas en la model card; SaND requiere código de action-head aún no publicado |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado únicamente a DexJoCo con mano Allegro y seis tareas de un solo brazo; no debe esperarse generalización fuera de ese dominio sin nuevo ajuste.
- Licencia: NVIDIA Open Model License, con restricciones propias del modelo base; revisar los términos antes de cualquier uso comercial o redistribución.
- Las variantes SaND de la colección requieren código de action-head que aún no se ha publicado con el paper, lo que limita la reproducibilidad de esas variantes.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; al ser un modelo de robótica, el riesgo principal es de fallo de política en tareas no cubiertas.
- No hay información sobre cuantización, latencia ni requisitos de hardware verificados, por lo que cualquier despliegue en producción requiere validación propia.
- Repositorio con 0 descargas y 0 likes y creado/actualizado en 2026-12-25: no hay evidencia de uso comunitario ni de validación externa.
- Los directorios `experiment_cfg/` y `processor/` contienen rutas relativas; es necesario revisar que las estadísticas de normalización coincidan con el entorno de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-ddp-20k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
