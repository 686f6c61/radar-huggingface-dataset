# ssaanndd/dexjoco-x-gr00t-n17-base-7hand-faas-30k

## Resumen

`dexjoco-x-gr00t-n17-base-7hand-faas-30k` es un checkpoint de robótica derivado de NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. Se trata de un ajuste fino completo (full fine-tune) del modelo base sobre el conjunto de datos DexJoCo-X, orientado a manipulación diestra con siete manos robóticas y tres tareas, empleando una representación de acciones de 32 dimensiones alineada por función (FAAS, function-aligned action slots). El entrenamiento se prolongó durante 30 000 pasos con un tamaño de lote global de 128 y semilla 42.

El modelo conserva la arquitectura del backbone GR00T-N1.7-3B (aproximadamente 3 144 millones de parámetros según los metadatos del Hub) junto con la cabeza de acciones ajustada para el dominio dexteroso de DexJoCo-X. Es relevante para la comunidad de robótica porque publica un checkpoint completo (backbone más action head) en safetensors, junto con las configuraciones de experimento y las estadísticas de normalización del procesador, lo que facilita la reproducibilidad y la comparación con las líneas base emparejadas de la misma colección.

El repositorio tiene un tamaño de 12,6 GB, no registra descargas ni "likes" en el momento de redactar esta ficha, y su uso está sujeto a la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (backbone base de NVIDIA GR00T-N1.7-3B más cabeza de acciones para manipulación diestra) |
| Parametros totales | 3 144 016 000 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robótica, no orientado a texto) |
| Licencia | nvidia-open-model-license (etiqueta `other` en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional para robótica con aproximadamente 3 144 millones de parámetros, y se ajusta mediante full fine-tune sobre DexJoCo-X. La receta concreta indicada por el autor es: siete manos diestras, tres tareas, acciones de 32 dimensiones en formato FAAS (function-aligned action slots), 30 000 pasos de entrenamiento, tamaño de lote global de 128 y semilla 42. El checkpoint publicado corresponde al paso 30 000 de su propia ejecución e incluye tanto el backbone como la cabeza de acciones.

El nombre del fichero sigue el esquema `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}`, donde `base` indica un ajuste fino estándar de GR00T-N1.7 y `sand` una variante con SaND. Este checkpoint es de tipo `base`. El repositorio incluye además los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización empleadas en el entrenamiento (con rutas locales convertidas a relativas). No se detallan en la información disponible el número de tokens, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Control robótico de manipulación diestra: genera acciones de 32 dimensiones alineadas por función (FAAS) para siete manos robóticas.
- Ejecución de tres tareas específicas del benchmark DexJoCo-X.
- Modelo de tipo policy/action head: recibe observaciones del entorno y produce comandos de acción; no es un modelo de lenguaje conversacional.
- Integración con el ecosistema GR00T: compatible con las configuraciones de experimento y el procesador incluidos en el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni multilingüismo en la información disponible.

## Casos de uso

- Manipulación diestra en simulación: el modelo puede emplearse como política entrenada para las tres tareas de DexJoCo-X con siete manos, ejecutando las acciones de 32 dimensiones generadas por la cabeza FAAS en entornos simulados de evaluación.
- Investigación en aprendizaje por imitación: sirve como punto de partida para experimentos de fine-tuning adicional sobre nuevos conjuntos de datos de manipulación, ya que se publica el checkpoint completo (backbone y action head) con configuraciones y estadísticas de normalización.
- Comparación de líneas base: al existir variantes `base` y `sand` en la misma colección, este checkpoint permite establecer la referencia emparejada frente a métodos alternativos bajo la misma receta (30k pasos, semilla 42, lote 128).
- Transferencia a manos robóticas reales: el ajuste sobre siete manos distintas busca generalizar la política a morfologías de mano variadas, lo que resulta útil para desplegar un mismo controlador en plataformas con efector final diferente.
- Desarrollo de pipelines de evaluación robótica: los directorios `processor/` y `experiment_cfg/` permiten reproducir la normalización de observaciones y acciones en un entorno de evaluación propio.
- Base para investigación en representaciones de acción: el formato FAAS de 32 dimensiones puede estudiarse como esquema de alineación funcional de acciones frente a representaciones alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3 144 millones de parámetros en safetensors (precisión completa o media), el peso ocupa del orden de 6 a 12 GB, por lo que se requiere una GPU con al menos 12-16 GB de VRAM para cargar el modelo sin cuantizar.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar compatibilidad con GPUs de datacenter (A100, H100) y con GPUs de consumo de gama alta (RTX 4090, 24 GB), aunque el autor no lo especifica.
- Cabe en consumer GPU: previsiblemente sí en GPUs con 16 GB o más, aunque no está confirmado en la documentación.
- Opciones de despliegue: no disponible; el repositorio incluye configuración de GR00T y procesador, pero no se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a políticas robóticas).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dexjoco-x-gr00t-n17-base-7hand-faas-30k` | 3 144 M | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (0 descargas) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | ~3 000 M | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (modelo oficial) |
| Variantes `sand` de la misma colección | ~3 144 M | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (requieren código SaND) |

La comparación principal es frente al modelo base `nvidia/GR00T-N1.7-3B`, del que este checkpoint deriva mediante fine-tune sobre DexJoCo-X. Las variantes `sand` de la misma colección constituyen la comparación emparejada natural, pero requieren el código de la cabeza de acciones SaND, que según el autor se publicará junto con el artículo.

## Limitaciones y advertencias

- El modelo está especializado en las tres tareas y las siete manos de DexJoCo-X; su generalización fuera de ese dominio no está documentada.
- No se han publicado métricas de rendimiento ni comparativas cuantitativas en la información disponible.
- El repositorio no registra descargas ni "likes", lo que indica que no ha sido validado por la comunidad.
- La licencia NVIDIA Open Model License impone condiciones específicas para uso comercial; es necesario revisar el acuerdo antes de desplegar el modelo en producción.
- El modelo no es un modelo de lenguaje: no debe esperarse soporte de conversación, tool calling ni capacidades multilingües.
- Las estadísticas de normalización del procesador están incluidas, pero las rutas locales fueron convertidas a relativas, lo que puede requerir ajustes en la configuración antes de ejecutar inferencia.
- No se dispone de información sobre sesgos, riesgo de alucinación en el sentido habitual de modelos de lenguaje, ni sobre el número de tokens o la composición del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-7hand-faas-30k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
