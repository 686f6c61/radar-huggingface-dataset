# Xylolabs/clef-2-Strata

## Resumen

clef-2-Strata es una redistribución cuantizada del modelo multimodal Cloudflare/clef-2, publicada por Xylolabs en formato propietario `.strata` v1.2. El modelo base pertenece a la familia Qwen4 MoE y está etiquetado como "decision-model", con pipeline `image-text-to-text`, lo que indica capacidad de entrada de imagen y texto. El repositorio incluye tres niveles de cuantización (Ultra, Balanced y Compact), además de sidecars para PLE, visión, MTP y la cabeza de decisión (`joint_head.safetensors`) mantenida en BF16 upstream.

Con 20.480.395.008 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 97 GB, el modelo está orientado a despliegues que requieren separar el razonamiento general de una cabeza de decisión estructurada (preguntas de elección, noul y score). La relevancia actual radica en que ofrece una vía de reducción de huella de memoria (de 28 GB a 11,5 GB según tier) manteniendo una tasa de acuerdo de decisión del 97,96-100% frente al BF16 upstream, lo que facilita su ejecución en GPUs de gama alta consumer y profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 20.480.395.008 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `.strata` v1.2 (Ultra, Balanced, Compact); PLE en GGUF Q8_0 y Q4; visión, MTP y cabeza de decisión en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.strata`, GGUF (PLE), safetensors (`joint_head.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clef-2 (commit `0fe0dd34811c`), un transformer MoE de la familia Qwen4 con capacidad multimodal image-text-to-text y una cabeza de decisión denominada `JointSchemaHead`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación destacable de esta redistribución es el esquema de cuantización `.strata` v1.2, que separa los pesos principales del modelo de los sidecars especializados: `clef-2-PLE-Q8_0.gguf` (21,76 GB) y `clef-2-PLE-Q4.gguf` (11,52 GB) para el módulo PLE, `clef-2-Vision.strata` (0,89 GB, 333 tensores BF16/F32) para la torre de visión, `clef-2-MTP.strata` (362,7 MB) para multi-token prediction y `joint_head.safetensors` (218,4 MB) en BF16 upstream. Las mediciones se realizaron en NVIDIA H200 con `strata-q4-lite`, caché KV FP16 y 0 NaN en todos los splits, comparando frente al BF16 upstream sobre WikiText-2, chat y texto retenido.

## Capacidades

- Generación de texto y razonamiento en modalidad multimodal image-text-to-text (entrada de imagen y texto).
- Cabeza de decisión estructurada (`JointSchemaHead`) para preguntas de elección múltiple, noul y score, con acuerdo del 97,96-100% frente al BF16 upstream en 49 preguntas evaluadas.
- Multi-token prediction mediante el sidecar `clef-2-MTP.strata`.
- Procesamiento de visión mediante el sidecar `clef-2-Vision.strata` (333 tensores BF16/F32).
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes o multi-step reasoning.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Evaluación de decisiones estructuradas: el modelo puede emplearse para responder preguntas de elección, noul y score mediante la cabeza `JointSchemaHead`, con una tasa de acuerdo del 97,96-100% frente al BF16 upstream, lo que lo hace adecuado para pipelines de decisión automatizada donde la fidelidad frente al modelo de referencia es crítica.
- Despliegue con restricciones de memoria: el tier Compact (11,49 GB) permite ejecutar el modelo en GPUs con 16-24 GB de VRAM manteniendo un Top-1 del 72,32% y un acuerdo de decisión del 97,96%, útil para entornos de desarrollo o inferencia en el borde.
- Inferencia multimodal en producción: el pipeline image-text-to-text con sidecar de visión (0,89 GB en BF16/F32) permite procesar imágenes junto con texto en tareas de clasificación o descripción, siempre que el caso de uso no requiera contexto extremadamente largo (no documentado).
- Servido con cuantización agresiva: el sidecar PLE-Q4 (11,52 GB) combinado con el tier Compact reduce la huella total por debajo de los 24 GB, facilitando el despliegue en GPUs consumer de gama alta como RTX 4090.
- Benchmarking y validación de cuantizaciones: el repositorio incluye `BENCHMARKS.md` con métricas de KL y Top-1 por split, lo que permite a investigadores reproducir la comparación entre tiers y decidir el equilibrio precisión/memoria.
- Integración en pipelines de decisión con esquema JSON: la presencia de `joint_schema_model.py` y `joint_head_config.json` sugiere que el modelo puede integrarse en flujos que requieran salidas estructuradas según un esquema predefinido, aunque el soporte de tool calling no está documentado explícitamente.

## Benchmarks y rendimiento

| Tier | Tamano | Mean KL (PLE Q8_0) | Top-1 (PLE Q8_0) | Acuerdo de decision (49 Q) | Decision KL |
|---|---:|---:|---:|---:|---:|
| Ultra | 28,08 GB | 0,047604 | 91,05% | 49/49 (100,00%) | 0,000315 |
| Balanced | 22,63 GB | 0,066263 | 89,68% | 49/49 (100,00%) | 0,000669 |
| Compact | 11,49 GB | 0,519630 | 72,32% | 48/49 (97,96%) | 0,009338 |

Mediciones realizadas en NVIDIA H200 con `strata-q4-lite`, caché KV FP16 y 0 NaN en todos los splits, frente al BF16 upstream sobre WikiText-2, chat y texto retenido. El acuerdo de decisión y la KL de decisión se midieron decodificando cada archivo `.strata` directamente en el `JointSchemaHead` BF16 upstream sobre 20 registros (49 preguntas de elección, noul y score). Los números por split y los resultados con PLE Q4 están en `BENCHMARKS.md`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 28,08 GB (Ultra), 22,63 GB (Balanced) y 11,49 GB (Compact) para los pesos `.strata`, más el sidecar PLE elegido (21,76 GB en Q8_0 o 11,52 GB en Q4), la visión (0,89 GB), MTP (362,7 MB) y la cabeza de decisión (218,4 MB). El total efectivo depende de qué sidecars se carguen simultáneamente.
- GPU recomendadas: NVIDIA H200 (entorno de medición documentado); por tamaño, el tier Compact cabe en GPUs consumer de gama alta (RTX 4090, 24 GB) si se combina con PLE-Q4 y se prescinde de sidecars opcionales; el tier Ultra requiere GPUs profesionales o de centro de datos (A100 80 GB, H100, H200).
- Cabe en consumer GPU: sí, únicamente en configuraciones Compact + PLE-Q4 y con margen ajustado en GPUs de 24 GB.
- Opciones de despliegue: el formato `.strata` es propietario de Xylolabs; los sidecars PLE están en GGUF (compatibles con llama.cpp/Ollama para esa parte), y la cabeza de decisión está en safetensors. No se documenta compatibilidad directa con vLLM o TGI para el formato `.strata`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-Strata (Ultra) | 20.480.395.008 | no disponible | Top-1 91,05%, acuerdo 100% | Apache-2.0 | Hugging Face (Xylolabs) |
| Cloudflare/clef-2 (BF16 upstream) | no disponible | no disponible | Referencia BF16 | Apache-2.0 | Hugging Face (Cloudflare) |
| clef-2-Strata (Compact) | 20.480.395.008 | no disponible | Top-1 72,32%, acuerdo 97,96% | Apache-2.0 | Hugging Face (Xylolabs) |

No se dispone de datos de modelos comparables de otras familias en la información proporcionada; la comparación se limita al modelo base upstream y a los distintos tiers de cuantización de la propia redistribución.

## Limitaciones y advertencias

- El formato `.strata` v1.2 es propietario de Xylolabs; la portabilidad a otros runtimes (vLLM, TGI, llama.cpp para el modelo completo) no está documentada.
- El tier Compact degrada notablemente la fidelidad: Mean KL de 0,519630 y Top-1 de 72,32% frente a 0,047604 y 91,05% del tier Ultra, lo que puede ser inaceptable en tareas sensibles a la precisión.
- El acuerdo de decisión se midió sobre una muestra pequeña (20 registros, 49 preguntas), por lo que la generalización a otros dominios no está garantizada.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Aunque la licencia es Apache-2.0, el archivo `NOTICE` documenta modificaciones respecto al upstream; conviene revisarlo antes de uso comercial.
- El repositorio ocupa 97 GB, lo que exige planificación de almacenamiento y ancho de banda para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-Strata
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de assets y utilidades (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face.
