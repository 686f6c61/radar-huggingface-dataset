# TiGa-RCE/orpheus-3b-0.1-ft-oQ3e

## Resumen

orphpus-3b-0.1-ft-oQ3e es una cuantizacion mixta del modelo Orpheus 3B (version 0.1, fine-tuned), publicada por el usuario TiGa-RCE en Hugging Face. El modelo base pertenece a la familia Orpheus, orientada a generacion de habla y texto, aunque la model card del repositorio no documenta el modelo original ni sus capacidades. Esta version ha sido cuantizada con la herramienta oQ de oMLX (v0.8.6rc1), que aplica precision mixta por tensor para reducir el peso del checkpoint manteniendo la calidad en las capas mas sensibles.

El resultado es un checkpoint de 3.300.867.072 parametros (3,3B) almacenado en 1,46 GiB, con un promedio efectivo de 3,8 bits por peso. La mayor parte de los pesos (78,6%) se almacena en 3 bits afines con grupo de 64, mientras que una fraccion menor se conserva en 4, 5 y 6 bits. El formato esta pensado para la libreria MLX, lo que lo hace adecuado para inferencia en Apple Silicon.

La relevancia de esta ficha es limitada: se trata de una cuantizacion de terceros con cero descargas y cero likes en el momento de la consulta, sin model card del modelo original, sin licencia declarada y sin benchmarks publicados. Cualquier evaluacion de produccion debe hacerse contra el modelo base original, no contra este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, segun tag "llama"); detalles no disponibles |
| Parametros totales | 3.300.867.072 (3,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3-bit (grupo 64), 4-bit, 5-bit, 6-bit y BF16 residual; promedio 3,800 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |
| Tamano del checkpoint | 1,46 GiB (1,568 GB) |
| Libreria de inferencia | MLX |
| Fecha de publicacion | 2026-12-09 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. El tag "llama" sugiere una arquitectura transformer decoder-only de la familia Llama, pero no se confirma en la model card. Tampoco se documentan el numero de capas, dimensiones ocultas, cabezas de atencion ni la funcion de activacion.

Respecto al entrenamiento, no hay datos sobre el corpus, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. El sufijo "ft" en el nombre indica que el modelo base ya era un fine-tune, pero se desconoce sobre que tarea o dataset. La unica informacion tecnica verificable es la cuantizacion: oQ asigna precision por tensor segun su sensibilidad, con estos repartos:

| Formato | Pesos logicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 3-bit, grupo 64 | 2,595B | 78,623% | 1,057 GiB | 3,50 |
| Affine 4-bit, grupo 64 | 0,482B | 14,606% | 0,253 GiB | 4,50 |
| Affine 5-bit, grupo 64 | 0,164B | 4,956% | 0,105 GiB | 5,50 |
| Affine 6-bit, grupo 64 | 0,060B | 1,811% | 0,045 GiB | 6,50 |
| BF16 | 0,000B | 0,005% | 0,000 GiB | 16,00 |
| **Total** | **3,301B** | **100%** | **1,460 GiB** | **3,800** |

## Capacidades

- Generacion de texto: capacidad esperable por tratarse de un transformer de 3,3B, pero no verificada en la informacion disponible.
- Generacion de habla: el nombre "Orpheus" asocia la familia a modelos de sintesis de voz, pero la model card no lo confirma para este checkpoint.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Prototipado local en Apple Silicon: el checkpoint esta en formato MLX y ocupa 1,46 GiB, por lo que se puede cargar en un Mac con memoria unificada de 8 GB o superior para experimentar con generacion de texto sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: util para investigadores que quieran medir la degradacion de calidad de oQ a 3,8 bits efectivos frente al modelo original en tareas concretas.
- Pruebas de integracion con MLX: sirve como banco de pruebas para pipelines de inferencia basados en la libreria MLX de Apple antes de adoptar modelos mayores.
- Generacion de texto offline en dispositivos: su tamano reducido permite desplegarlo en entornos sin conectividad, siempre que se valide la calidad frente al modelo base.
- Fine-tuning ligero posterior: al estar en safetensors, puede servir de punto de partida para ajustes con LoRA sobre tareas especificas, aunque la cuantizacion complica el entrenamiento directo.
- Comparacion de checkpoints cuantizados: util para analizar el impacto de la precision mixta por capas en un modelo de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,6 GB para los pesos, mas overhead de activaciones y cache KV (tipicamente 1-3 GB adicionales segun contexto).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con memoria unificada, al ser un checkpoint MLX; no es directamente compatible con CUDA sin conversion.
- Cabe en GPU consumer: si, en cualquier Mac con 8 GB o mas de memoria unificada. En GPUs NVIDIA consumer requeriria conversion a otro formato (GGUF, safetensors estandar).
- Opciones de despliegue: MLX (mlx-lm), conversion a llama.cpp u Ollama si se reempaqueta el checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| orpheus-3b-0.1-ft-oQ3e | 3,3B | no disponible | no disponible | MLX safetensors (3,8 bits) | Hugging Face, 0 descargas |
| Modelo base Orpheus 3B | 3,3B (estimado) | no disponible | no disponible | no disponible | no verificado |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Ampliamente disponible |
| Qwen2.5 3B | 3,1B | 32K | Apache 2.0 | safetensors, GGUF | Ampliamente disponible |

La comparativa con Llama 3.2 3B y Qwen2.5 3B es orientativa por tamano; no se dispone de datos de rendimiento del checkpoint cuantizado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card no documenta el modelo base, su licencia ni sus condiciones de uso, lo que impide determinar si el uso comercial esta permitido.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.
- La cuantizacion a 3,8 bits efectivos puede degradar la calidad en tareas sensibles (codigo, matematicas, razonamiento) frente al modelo original; no se aportan metricas de degradacion.
- El checkpoint esta en formato MLX, lo que limita su uso a entornos Apple Silicon o requiere conversion manual.
- Riesgo de alucinacion no evaluado; sin benchmarks no se puede estimar la fiabilidad.
- Idiomas soportados desconocidos; no se garantiza un rendimiento adecuado en castellano.
- El nombre "Orpheus" sugiere una familia de sintesis de voz, pero la model card no confirma capacidades de audio; no asumir que genera habla sin verificacion.
- Fecha de creacion en 2026 y actualizacion el mismo dia: el repositorio es muy reciente y puede cambiar sin aviso.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/orpheus-3b-0.1-ft-oQ3e
- Repositorio de oQ / oMLX: https://github.com/jundot/omlx
