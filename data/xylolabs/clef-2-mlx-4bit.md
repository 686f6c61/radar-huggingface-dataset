# Xylolabs/clef-2-MLX-4bit

## Resumen
clef-2-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo Cloudflare/clef-2, publicada por Xylolabs para su uso con `mlx-vlm` en Apple Silicon. Se trata de una conversion de pesos, no de un entrenamiento nuevo: el repositorio contiene los pesos 4-bit del modelo base junto con el codificador de vision en BF16, orientado a inferencia de imagen-texto a texto y a la evaluacion de decisiones (decision model).

El interes practico de esta publicacion es la fidelidad de la cuantizacion: el autor reporta una divergencia KL media por token de 0,0837 frente al BF16 original y un 7,3% menos de KL que el fichero 4-bit de otro publicador (netprojects), medido sobre WikiText-2, chat multilingue y texto y codigo reservados. Ademas, la evaluacion de decisiones alcanza un 100,0% de Top-1 tanto en 114 decisiones de texto como en 5 de imagen.

El modelo base pertenece a la familia Qwen4 MoE (tag `qwen4_moe`) y se distribuye bajo licencia Apache 2.0. El repo ocupa 35,8 GB, lo que refleja el peso del modelo base y del codificador de vision; el recuento de parametros no esta verificado y no debe inferirse el tamano a partir de ese dato.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos) con codificador de vision; pipeline image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (pesos MLX); codificador de vision en BF16; drafter MTP oMLX en 8 bits |
| Idiomas soportados | no disponible (el benchmark menciona chat multilingue) |
| Licencia | Apache 2.0 con atribucion en NOTICE |
| Formato de pesos | safetensors en formato MLX; `model-mtp.safetensors` para el drafter |

## Arquitectura y entrenamiento
La model card identifica el modelo base como Cloudflare/clef-2, etiquetado como `qwen4_moe` y descrito como "decision model". La arquitectura combina un transformer con mezcla de expertos y un codificador de vision, gestionado mediante la libreria `mlx-vlm`. Esta version no se ha reentrenado: Xylolabs aplica cuantizacion de 4 bits sobre los pesos del modelo base, manteniendo el codificador visual en BF16 para no degradar la entrada multimodal.

El repositorio incorpora un drafter MTP (multi-token prediction) de 8 bits (`model-mtp.safetensors`, 913 MB, 76 tensores `mtp.*` extraidos de `0fe0dd3481`), anadido el 2026-12-20, que habilita decodificacion especulativa. La evaluacion de calidad se mide con divergencia KL por token contra BF16 y con acuerdo Top-1 en tokens y en decisiones (texto e imagen). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto multimodal: la pipeline declarada es image-text-to-text, con soporte de imagenes y texto en la misma entrada.
- Modelo de decision: evalua opciones y asigna probabilidades (decision model), con dos cabeceras de evaluacion: texto (114 decisiones) e imagen (5 decisiones).
- Uso con `mlx-vlm` mediante las utilidades de procesamiento y tokenizacion de Qwen4 (`processing_qwen4.py`, `tokenization_qwen4.py`).
- Decodificacion especulativa con el drafter MTP de 8 bits incluido.
- Razonamiento multimodal y chat multilingue segun los conjuntos de evaluacion mencionados (no hay lista formal de idiomas).
- Generacion de texto autonomo en Apple Silicon con la orden de ejemplo `python -m mlx_vlm.generate`.
- Soporte de decisiones conjuntas mediante `joint_schema_model.py` y la cabecera BF16 `joint_head.safetensors`.

## Casos de uso
- Clasificacion y enrutamiento de peticiones en produccion: usar `joint_schema_model.py` con la cabecera `joint_head.safetensors` para asignar probabilidades a opciones discretas (por ejemplo, categorias de ticket o intenciones), aprovechando que el modelo reporta un 100% de Top-1 en las decisiones evaluadas.
- Prototipado multimodal local en Mac: desarrolladores con Apple Silicon pueden ejecutar inferencia imagen-texto sin GPU dedicada instalando `mlx-vlm==0.8.6` y cargando los pesos 4-bit, reduciendo la huella frente al BF16.
- Revision de capturas de pantalla y documentos: el codificador de vision en BF16 permite procesar imagenes en tareas de descripcion o extraccion de informacion, manteniendo la precision de la entrada visual aunque el tronco este cuantizado.
- Generacion de texto de apoyo en asistentes de escritorio: la orden de ejemplo (`--prompt "Explain how a heat pump works."`) sirve como base para resumenes o explicaciones en herramientas de escritorio offline.
- Evaluacion comparativa de cuantizaciones: el repo publica metricas de KL por token y acuerdo Top-1 frente a BF16, lo que lo convierte en una referencia para validar si una cuantizacion 4-bit concreta mantiene la calidad del modelo original.
- Decodificacion acelerada con drafter MTP: utilizar el fichero `model-mtp.safetensors` para decodificacion especulativa en escenarios de generacion larga donde interesa reducir la latencia por token.
- Investigacion sobre modelos de decision multimodales: el modelo puede usarse como banco de pruebas para estudiar calibracion de probabilidades entre opciones (gap medio de probabilidad de 0,00222) en tareas de texto e imagen.

## Benchmarks y rendimiento
| Metrica | Valor |
|---|---|
| Mean token KL (vs BF16) | 0,0837 |
| Token Top-1 | 90,2% |
| Decision KL | 0,0005 |
| Mean option probability gap | 0,00222 |
| Decision Top-1 texto | 100,0% |
| Decision Top-1 imagen | 100,0% |
| Tamano del checkpoint MLX | 35,817 GB |
| Mejora frente al 4-bit de netprojects | 7,3% menos mean token KL |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K y similares no aparecen). Los conjuntos de evaluacion citados son WikiText-2, chat multilingue y texto y codigo reservados, pero solo se reportan las metricas de divergencia anteriores. Ademas, el README incluye dos graficas de precision (KL medio y acuerdo Top-1 por tamano de checkpoint) sin tabular sus valores.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repo ocupa 35,8 GB, por lo que los pesos descomprimidos y las activaciones necesitan memoria unificada o VRAM del orden de decenas de GB; no debe inferirse un tamano de pesos exacto a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponible. La libreria `mlx` esta orientada a Apple Silicon (M1, M2, M3 y M4 en sus variantes Pro y Max).
- Cabe en GPU de consumo: en GPUs NVIDIA no hay soporte declarado para este formato; en Apple Silicon, la viabilidad depende de la memoria unificada del equipo y del tamano real del modelo base, que no se detalla.
- Opciones de despliegue: `mlx-vlm==0.8.6` con `mlx_vlm.generate`; alternativas como vLLM, llama.cpp, Ollama o TGI no se mencionan para esta version.
- Latencia y throughput: no disponibles. La model card solo indica la existencia de un drafter MTP de 8 bits (913 MB) para decodificacion especulativa.

## Comparativa con modelos similares
| Modelo | Tamano | Cuantizacion | Mean token KL | Decision Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs clef-2-MLX-4bit | 35,817 GB | 4-bit MLX, vision BF16 | 0,0837 | 90,2% token / 100% decisiones | Apache 2.0 | Hugging Face (265 descargas) |
| netprojects 4-bit de clef-2 | no disponible | 4-bit | 7,3% peor que Xylolabs | no disponible | no disponible | no disponible |
| Cloudflare/clef-2 (BF16) | no disponible | BF16 | referencia | no disponible | Apache 2.0 | Hugging Face |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria y tamano. Como referencia de familia, el modelo base Cloudflare/clef-2 en BF16 es el punto de comparacion obligado; la cuantizacion 4-bit de Xylolabs reporta menor KL que la de netprojects, segun la propia tabla del README.

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad o alucinacion.
- No se declara la lista de idiomas soportados; solo se indica que el benchmark incluye chat multilingue. La cobertura idiomatica real para produccion en castellano no esta verificada.
- La longitud de contexto no aparece en la informacion disponible, por lo que no deben asumirse ventanas largas para tareas de contexto extendido.
- Se requiere `--trust-remote-code` para ejecutar `processing_qwen4.py` y `tokenization_qwen4.py`, lo que implica ejecutar codigo remoto y conviene auditar antes de usarlo.
- El ejemplo de `mlx_vlm.generate` solo genera texto; las decisiones requieren `joint_schema_model.py` con la cabecera BF16 `joint_head.safetensors`.
- Las metricas de decision Top-1 al 100% corresponden a un numero reducido de items (114 de texto y 5 de imagen) y no son extrapolables a tareas abiertas.
- El recuento de parametros no esta verificado; no debe usarse el tamano del repo para calcular requisitos de memoria con precision.
- Licencia Apache 2.0 con atribucion obligatoria segun el fichero NOTICE.
- Uso del modelo limitado a Apple Silicon con `mlx-vlm`; no hay soporte declarado para otros runtimes.
- La cuantizacion genera una divergencia residual (mean token KL 0,0837, Top-1 90,2%), por lo que en tareas sensibles a tokens exactos conviene comparar contra BF16.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-mlx-4bit/
- Implementacion de mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio tensix-bfp-gptq (XylolabsInc): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafica de divergencia KL media: https://huggingface.co/Xylolabs/clef-2-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo Top-1: https://huggingface.co/Xylolabs/clef-2-MLX-4bit/resolve/main/accuracy-top1-dark.png
- Fichero de benchmarks y metodo: https://huggingface.co/Xylolabs/clef-2-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/clef-2-MLX-4bit/blob/main/LICENSE
- Fichero de atribucion: https://huggingface.co/Xylolabs/clef-2-MLX-4bit/blob/main/NOTICE
