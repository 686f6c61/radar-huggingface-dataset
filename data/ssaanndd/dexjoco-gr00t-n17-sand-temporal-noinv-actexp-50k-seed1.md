# ssaanndd/dexjoco-gr00t-n17-sand-temporal-noinv-actexp-50k-seed1

## Resumen

`ssaanndd/dexjoco-gr00t-n17-sand-temporal-noinv-actexp-50k-seed1` es un ajuste fino (fine-tuning) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario ssaanndd en Hugging Face. El modelo esta especializado en manipulacion diestra ("dexterous manipulation") sobre el benchmark DexJoCo con la mano robotica Allegro, cubriendo 6 tareas de un solo brazo con un espacio de acciones de 22 dimensiones.

El checkpoint corresponde al modelo final de una ejecucion con 50 000 pasos acumulados desde GR00T-N1.7-3B (paso 30 000 de su propia ejecucion en la etapa de expertos de accion), con batch global de 128. La variante `sand` incorpora la tecnica SaND (presumiblemente "action expert" temporal con normalizacion invariante), frente a la variante `base` de ajuste fino plano, y usa la semilla 1.

Es relevante porque muestra un pipeline reproducible de adaptacion de un modelo de robotica generalista a una tarea de manipulacion especifica, con configuraciones y estadisticas de normalizacion incluidas (`experiment_cfg/` y `processor/`), pensado para comparaciones controladas frente a baselines equivalentes de la misma coleccion. El repo pesa 12.6 GB en safetensors y requiere codigo adicional del autor (aun no publicado, ligado a un articulo) para cargar las variantes SaND.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de NVIDIA GR00T-N1.7 (backbone + cabecera de accion), con modificacion SaND en la variante `sand`; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del modelo base indica 3B, pero el recuento de parametros de este checkpoint no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (modelo de robotica; no es un modelo de lenguaje) |
| Licencia | NVIDIA Open Model License (etiqueta `license: other`) |
| Formato de pesos | safetensors (repo de 12.6 GB, modelo completo: backbone + cabecera de accion) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robotica de NVIDIA orientado a control y planificacion de acciones sobre robots, y se ajusta sobre el benchmark DexJoCo con la mano Allegro en 6 tareas de manipulacion de un solo brazo con acciones de 22 dimensiones. La variante `sand` aplica la receta "temporal-noinv-actexp" con SaND, una modificacion del pipeline que afecta a la etapa de expertos de accion.

El entrenamiento acumula 50 000 pasos desde el modelo base, con un batch global de 128; este checkpoint es el paso 30 000 de la ejecucion de ajuste fino (final del run). La model card no detalla numero de tokens, composicion del dataset, ni si hubo RLHF/DPO. Se incluyen en el repo `experiment_cfg/` (configuraciones de GR00T usadas en el entrenamiento) y `processor/` (estadisticas de normalizacion), con rutas locales sustituidas por relativas. Cargar las variantes SaND requiere codigo de la cabecera de accion SaND que se publicara junto al articulo.

## Capacidades

- Generacion de acciones motoras para manipulacion diestra con mano Allegro en 6 tareas de DexJoCo (vector de accion de 22 dimensiones por paso).
- Control de un solo brazo; no se documentan tareas bimanuales.
- Especializacion por tarea sobre el checkpoint base GR00T-N1.7-3B, no generalista.
- Soporte de tool calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible como funcion documentada del modelo.
- Capacidades multilingues: no aplica; no se documentan idiomas.
- Modo "thinking", vision o audio: no disponible en la documentacion.

## Casos de uso

- Investigacion comparativa sobre manipulacion diestra: el checkpoint sirve como punto de medida para comparar la variante SaND frente a la linea base (`base`) en DexJoCo con la misma receta y semilla, permitiendo aislar el efecto de SaND.
- Reproduccion de experimentos de robotica: el repo incluye `experiment_cfg/` y `processor/` con las estadisticas de normalizacion, lo que facilita reproducir el entrenamiento y la evaluacion en el mismo entorno.
- Base para ajuste fino a una tarea concreta: al cubrir 6 tareas de DexJoCo con mano Allegro, se puede partir de este checkpoint para adaptar la politica a una tarea nueva del mismo dominio.
- Evaluacion de generalizacion temporal: la variante `temporal-noinv` sugiere evaluacion de politicas con variacion temporal; util para diagnosticar robustez ante cambios de fase o ritmo de la tarea.
- Benchmarking de pipelines de entrenamiento: con 50 000 pasos acumulados y batch 128, el checkpoint sirve de referencia reproducible para medir coste computacional y calidad de politicas en robotica.
- Integracion en simulacion robotica: el modelo emite acciones de 22 dimensiones compatibles con entornos tipo DexJoCo/Allegro, utiles para pruebas en simulador antes de transferir a hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repo pesa 12.6 GB en safetensors y el modelo base se denomina 3B, pero no hay cifras oficiales de VRAM ni cuantizaciones publicadas.
- GPU recomendadas: no disponibles; el checkpoint esta orientado a robotica y no se documenta hardware probado.
- Cabe en GPU de consumo: no disponible, aunque un modelo de ~3B en safetensors podria caber en GPUs de 16-24 GB; esto no esta confirmado en la informacion.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la carga de las variantes SaND requiere codigo de la cabecera de accion SaND aun no publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ssaanndd/dexjoco-gr00t-n17-sand-temporal-noinv-actexp-50k-seed1 | No disponible (base 3B) | No disponible | Sin benchmarks publicados | NVIDIA Open Model License | Hugging Face |
| nvidia/GR00T-N1.7-3B | 3B (segun nombre) | No disponible | No disponible aqui | NVIDIA Open Model License | Hugging Face |
| Variantes `base` de la misma coleccion (ssaanndd) | No disponibles | No disponible | No disponible | NVIDIA Open Model License | Mencionadas en la model card |

No se dispone de datos suficientes para comparar rendimiento ni cifras verificadas de los modelos listados.

## Limitaciones y advertencias

- Modelo altamente especializado en 6 tareas de DexJoCo con mano Allegro; no es un modelo generalista de lenguaje ni de robotica fuera de ese dominio.
- Cargar las variantes SaND requiere codigo de la cabecera de accion SaND que aun no se ha publicado (se liberara con el articulo), por lo que el modelo no es solo-descarga.
- No hay benchmarks ni metricas de exito publicadas en la informacion disponible; no se puede afirmar ventaja frente a la variante `base`.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto/idioma por tratarse de un modelo de robotica; estas propiedades no aplican de forma directa, pero tampoco se documentan garantias de seguridad en despliegue fisico.
- Licencia NVIDIA Open Model License: revisar los terminos de uso comercial antes de produccion; el uso esta sujeto a esa licencia y al modelo derivado.
- El repositorio tiene 0 descargas y 0 likes, y el autor no es la organizacion NVIDIA; la calidad y reproducibilidad no estan respaldadas por terceros.
- No hay cifras de parametros ni VRAM verificadas; el nombre "3B" proviene del modelo base y no del recuento de este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-temporal-noinv-actexp-50k-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
