# Xylolabs/clef-2-Sushi-STQ-3bpw

## Resumen

clef-2-Sushi-STQ-3bpw es una cuantización de 3 bits por peso (3 bpw) del modelo multimodal Cloudflare/clef-2, publicada por Xylolabs. Utiliza el esquema Sushi STQ (trellis quantization) sobre los pesos expertos del modelo base, manteniendo el resto de componentes (torre de visión, joint_head y shards n-gram PLE) en BF16 original. El objetivo es reducir drásticamente el tamaño del checkpoint (de 56,98 GB a 12,24 GB en capas expertas) con una pérdida de precisión medida y acotada.

El modelo base pertenece a la familia Qwen4 MoE y está etiquetado como "decision-model" e "image-text-to-text", lo que indica capacidad de entrada imagen+texto y salida de decisiones estructuradas. La cuantización está pensada para despliegues con VRAM limitada que necesiten mantener el comportamiento de decisión del modelo original.

Es relevante porque demuestra que la cuantización trellis a 3 bpw puede preservar un 100% de acuerdo en decisiones (49/49) y un Top-1 medio del 85,80% frente al BF16 de referencia, con un KL medio de 0,120941, lo que facilita servir modelos multimodales grandes en hardware más modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (etiqueta qwen4_moe); incluye torre de visión y shards n-gram PLE |
| Parametros totales | no disponible (recuento sin verificar; no inferir de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ trellis 3 bpw en capas expertas; BF16 en torre de visión, joint_head y shards PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantización del base Cloudflare/clef-2 (commit `0fe0dd34811c`), un modelo multimodal image-text-to-text de arquitectura MoE de la familia Qwen4. La cuantización aplica Sushi STQ (trellis quantization) a 3 bits por peso sobre las capas expertas, reduciendo su tamaño a 12,24 GB (de un total de 56,98 GB de pesos). Se conservan sin cuantizar en BF16 el `joint_head.safetensors` (218,4 MB), la torre de visión y los shards n-gram PLE (`ngram-00000..00010.safetensors`), además de `mtp-0.safetensors`.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La evaluación de la cuantización se realizó en NVIDIA H200 con PyTorch y decodificación trellis STQ exacta, comparando contra el BF16 original en WikiText-2, chat y texto retenido, y sobre 20 registros de decisión deterministas de Clef-2 (49 preguntas de tipo `choice`, `noul` y `score`) usando el `JointSchemaHead` BF16 sin modificar.

## Capacidades

- Generación de texto y procesamiento multimodal image-text-to-text (entrada de imagen y texto).
- Modelo orientado a decisión ("decision-model"): soporta preguntas estructuradas de tipo `choice`, `noul` y `score` mediante el `JointSchemaHead`.
- Razonamiento multi-paso y salida estructurada a través del esquema de decisión conjunto.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión: sí, incluye torre de visión en BF16.
- Shards n-gram PLE para modelado de lenguaje a nivel de n-gramas.

## Casos de uso

- Sistemas de decisión estructurada: el modelo puede responder preguntas de opción múltiple (`choice`), puntuación (`score`) y abstención (`noul`) con el `JointSchemaHead`, adecuado para pipelines de clasificación y enrutamiento automatizado.
- Asistentes multimodales con presupuesto de VRAM reducido: la cuantización a 3 bpw permite desplegar un modelo MoE multimodal grande en GPUs de menor capacidad manteniendo el 100% de acuerdo en decisiones frente al BF16.
- Evaluación y benchmarking de cuantizaciones: sirve como referencia reproducible para medir el impacto de STQ trellis en modelos de decisión (métricas KL y Top-1 publicadas).
- Procesamiento de documentos con imagen y texto: al soportar image-text-to-text, puede extraer y decidir sobre información de capturas, formularios o documentos escaneados.
- Clasificación y scoring en producción: el esquema de decisión con `score` permite generar puntuaciones calibradas para ranking o filtrado.
- Investigación en cuantización de MoE: útil para estudiar la degradación de capas expertas a 3 bpw y comparar con otras técnicas (GPTQ, AWQ, etc.).

## Benchmarks y rendimiento

| Variante | Capas expertas | Pesos totales | KL medio | Top-1 medio | Acuerdo en decisión (49 Q) | KL de decisión |
|---|---:|---:|---:|---:|---:|---:|
| Sushi-STQ-3bpw | 12,24 GB | 56,98 GB | 0,120941 | 85,80% | 49/49 (100,00%) | 0,001135 |

Medido en NVIDIA H200 (PyTorch, decodificación trellis STQ exacta) frente al BF16 original en WikiText-2, chat y texto retenido, y sobre 20 registros de decisión deterministas de Clef-2. Las métricas por split están en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo ocupa 57,2 GB en disco, con capas expertas cuantizadas de 12,24 GB más componentes BF16 (torre de visión, joint_head, shards n-gram y mtp-0). El total en memoria dependerá de cómo se carguen los componentes BF16.
- GPU recomendadas: la evaluación se realizó en NVIDIA H200; no se especifican requisitos mínimos.
- Cabe en GPU consumer: no disponible (no se confirma).
- Opciones de despliegue: no disponible; la evaluación usó PyTorch con decodificación trellis STQ exacta. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-Sushi-STQ-3bpw | no disponible | no disponible | KL medio 0,120941; Top-1 85,80%; acuerdo 49/49 | Apache-2.0 | Hugging Face (Xylolabs) |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | Referencia BF16 | Apache-2.0 | Hugging Face (Cloudflare) |
| Otras cuantizaciones de clef-2 | no disponible | no disponible | no disponible | Apache-2.0 (base) | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL medio de 0,120941 y Top-1 medio del 85,80% frente al BF16, aunque el acuerdo en decisiones es del 100% en la muestra evaluada (49 preguntas).
- El recuento de parámetros no está verificado; no debe inferirse el tamaño del modelo ni la VRAM a partir de los pesos.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Longitud de contexto no disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Licencia Apache-2.0 heredada del modelo base; el archivo LICENSE se incluye sin cambios y NOTICE documenta las modificaciones.
- La evaluación se limitó a WikiText-2, chat, texto retenido y 20 registros de decisión; el rendimiento en otros dominios no está verificado.
- El modelo está etiquetado como "decision-model" y "image-text-to-text"; su uso fuera de esos escenarios no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio de la técnica de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: incluido en el repositorio de Hugging Face del modelo
