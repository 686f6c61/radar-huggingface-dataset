# reverie-studio/ltx-2.5-mlx-q4-dev

## Resumen
`reverie-studio/ltx-2.5-mlx-q4-dev` es un espejo de los pesos del modelo de difusion texto-a-video LTX-2.5 de Lightricks, convertidos a formato MLX y cuantizados a int4 por dgrauet y redistribuidos por Reverie Studio para su uso en Apple Silicon. El repositorio contiene dos ficheros: el transformer completo (dev) cuantizado a int4 (`transformer-dev.safetensors`) y el LoRA destilado de Lightricks en bf16 (`ltx-2.5-22b-distilled-lora-450-bf16.safetensors`), que se combinan con un pack destilado compartido para ejecutar recetas de una y dos etapas.

El modelo resuelve la generacion de video a partir de texto en equipos con chips Apple M-series mediante la libreria MLX y la herramienta `ltx-2-mlx`. Por el identificador del LoRA (22B) y el tamano del repo (20,2 GB), el transformer original tiene aproximadamente 22.000 millones de parametros, aunque la model card no detalla arquitectura, contexto ni regimen de entrenamiento. Su relevancia es acotada: es un espejo de conveniencia para que la aplicacion de Reverie Studio no requiera cuenta de Hugging Face, sin modificaciones sobre el repositorio upstream de dgrauet.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-video (familia LTX-2.5); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | ~22.000 millones (inferido del nombre del LoRA `ltx-2.5-22b-distilled-lora-450-bf16`); cifra exacta no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 para el transformer (`transformer-dev.safetensors`); bf16 para el LoRA destilado |
| Idiomas soportados | no disponible (prompts de texto; idiomas no listados) |
| Licencia | LTX-2.x Community License Agreement (`license_name: ltx-2.x-community-license`) |
| Formato de pesos | safetensors (MLX) |
| Pipeline | text-to-video |
| Libreria | mlx (Apple Silicon) |
| Tamano del repositorio | 20,2 GB |
| Modelo base | dgrauet/ltx-2.5-mlx-q4 (commit e9a20add8c5937fcab635fb8e7a52926487a5776) |
| Modelo original | Lightricks/LTX-2.5 |

## Arquitectura y entrenamiento
El modelo pertenece a la familia LTX-2.5 de Lightricks, un generador texto-a-video basado en difusion. La informacion disponible no detalla la arquitectura interna del transformer, los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de alineacion (RLHF, DPO u otras). Lo unico documentado es que existen dos variantes operativas: el transformer completo (dev) y un LoRA destilado que permite recetas de pocos pasos y de dos etapas.

La innovacion tecnica relevante en este repositorio es la conversion a MLX y la cuantizacion a int4 realizada por dgrauet con `mlx-forge`, que permite ejecutar el modelo en Apple Silicon. Reverie Studio no ha introducido cambios sobre los pesos upstream: los ficheros mantienen los mismos tamanos y checksums SHA-256 que el repositorio de dgrauet, y el pack destilado comparte byte a byte los VAE, el text encoder y los upscalers.

## Capacidades
- Generacion de video a partir de prompts de texto en formato MP4 (via la herramienta `ltx-2-mlx`).
- Recetas de una etapa con decodificacion por pasos (ejemplo documentado: `--one-stage --steps 30`, resolucion 1280x704, 121 frames, 24 fps).
- Recetas de dos etapas y de pocos pasos mediante el LoRA destilado en bf16.
- Ejecucion en Apple Silicon mediante MLX (sin CUDA).
- Soporte de resolucion configurable y numero de frames ajustable por parametros de linea de comandos.
- Tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso
- Generacion de clips cortos para prototipado creativo: artistas y disenadores que trabajan en macOS pueden generar videos de 121 frames a 24 fps y 1280x704 con un solo comando, sin depender de servicios en la nube.
- Iteracion rapida de storyboards: el LoRA destilado habilita recetas de pocos pasos, lo que reduce el tiempo por iteracion al explorar variaciones de un prompt antes de fijar una direccion visual.
- Herramientas de edicion integradas en aplicaciones Mac: la aplicacion de Reverie Studio descarga estos pesos directamente sin cuenta de Hugging Face, lo que simplifica la distribucion en un producto de escritorio.
- Investigacion sobre cuantizacion int4 en modelos de difusion: permite medir el impacto de la cuantizacion a 4 bits en la calidad de video frente a los pesos originales de Lightricks.
- Evaluacion de pipelines locales de texto-a-video en entornos sin GPU NVIDIA: sirve como banco de pruebas para comparar latencias y calidad en chips Apple M-series.
- Generacion de material de previsualizacion para produccion audiovisual: clips de baja resolucion y corta duracion para validar guiones o planos antes del render final.
- Integracion en pipelines automatizados de generacion de contenido: la CLI `ltx-2-mlx` permite invocar el modelo desde scripts con parametros de resolucion, frames y fps.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/unificada estimada: no disponible de forma explicita; el transformer int4 mas el LoRA bf16 y el pack destilado (VAE, text encoder, upscalers) ocupan un repositorio de 20,2 GB, por lo que se requiere memoria unificada suficiente para cargar esos pesos mas las activaciones.
- GPU recomendadas: exclusivamente Apple Silicon (chips M-series) por el uso de MLX; modelos concretos no especificados.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este formato MLX; existen los pesos originales de Lightricks/LTX-2.5 para otros entornos.
- Despliegue: herramienta `ltx-2-mlx` (CLI) sobre Apple Silicon; cuantizacion int4 con conversion via `mlx-forge`.
- vLLM, llama.cpp, Ollama, TGI: no aplicables a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reverie-studio/ltx-2.5-mlx-q4-dev | ~22B (inferido) | no disponible | MLX int4, Apple Silicon | LTX-2.x Community License | Hugging Face (espejo) |
| dgrauet/ltx-2.5-mlx-q4 | ~22B (inferido) | no disponible | MLX int4, Apple Silicon | LTX-2.x Community License | Hugging Face (upstream) |
| Lightricks/LTX-2.5 | no disponible | no disponible | Original (Lightricks) | LTX-2.x Community License | Hugging Face |
| reverie-studio/ltx-2.5-mlx-q4-distilled | no disponible | no disponible | MLX int4, Apple Silicon | LTX-2.x Community License | Hugging Face |

Los cuatro modelos pertenecen a la misma familia; las diferencias se limitan al formato, la cuantizacion y el empaquetado. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias
- Licencia restrictiva: la LTX-2.x Community License Agreement (seccion 2) exige una licencia de pago a Lightricks para entidades con ingresos anuales de 10.000.000 USD o mas en cualquier uso que no sea no comercial.
- Aplican la seccion 4 y el Anexo A (restricciones de uso) de la licencia, asi como la Acceptable Use Policy de Lightricks (version del 3 de noviembre de 2026), adjunta en el repositorio.
- Modelo modificado: el transformer ha sido convertido a MLX y cuantizado a int4 por dgrauet; puede haber diferencias de calidad frente a los pesos originales de Lightricks.
- Es un espejo sin cambios: no debe esperarse soporte, mantenimiento ni correcciones por parte de Reverie Studio; el upstream es dgrauet/ltx-2.5-mlx-q4.
- No afiliado ni respaldado por Lightricks.
- Sin datos publicados de sesgos, riesgo de alucinacion, idiomas soportados, contexto maximo ni benchmarks; no se puede evaluar su calidad con la informacion disponible.
- Requiere Apple Silicon y MLX; no es ejecutable en GPUs NVIDIA ni en entornos CUDA convencionales.
- El repositorio no es autocontenido: necesita el pack destilado (VAE, text encoder y upscalers) para funcionar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/reverie-studio/ltx-2.5-mlx-q4-dev
- Modelo base (upstream MLX): https://huggingface.co/dgrauet/ltx-2.5-mlx-q4
- Pack destilado: https://huggingface.co/reverie-studio/ltx-2.5-mlx-q4-distilled
- Modelo original: https://huggingface.co/Lightricks/LTX-2.5
- Herramienta ltx-2-mlx: https://github.com/dgrauet/ltx-2-mlx
- Herramienta mlx-forge: https://github.com/dgrauet/mlx-forge
- Licencia LTX-2.x: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Acceptable Use Policy: https://static.lightricks.com/legal/ltx-acceptable-use-policy.pdf
- Contacto de licencias: licensing@ltx.io
