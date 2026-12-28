# vadhri/qwen3-1.7b-distill

## Resumen

`vadhri/qwen3-1.7b-distill` es un ajuste fino del modelo Qwen/Qwen3-1.7B publicado por el usuario vadhri en Hugging Face. Se ha entrenado con TRL aplicando una técnica de destilación, según la model card basada en el método "On-Policy Distillation of Language Models: Learning from Self-Generated Mistakes" (Agarwal et al., ICLR 2024). El modelo deriva de un transformer de 1.720.574.976 parámetros y se distribuye en formato safetensors dentro de la librería `transformers`.

La ficha del Hub es muy escasa: no se declara licencia, no se indican idiomas soportados ni se documentan datos de entrenamiento, hiperparámetros, conjunto de datos o resultados de benchmarks. El repositorio ocupa 3,5 GB y las etiquetas del Hub sugieren un uso orientado a generación de texto conversacional (`text-generation-inference`, `endpoints_compatible`), además de haber sido generado dentro de un curso sobre agentes (`training-agents-course`) y entrenado con Hugging Face Jobs sobre hardware `a100-large`.

Su relevancia es limitada y de carácter experimental: se trata de un modelo recién creado (28 de diciembre de 2026) con 0 descargas y 0 likes, sin validación pública. Resulta útil como ejemplo reproducible de destilación con TRL sobre un modelo pequeño de la familia Qwen3, pero no hay evidencia publicada de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-1.7B; detalles internos no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no hay GGUF publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card contiene el literal "licence: license", sin licencia identificable) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen/Qwen3-1.7B base, un transformer denso de aproximadamente 1.720 millones de parámetros. La model card no detalla configuración de capas, número de cabezas de atención, mecanismo de atención ni ventana de contexto; estos datos deben consultarse en la ficha del modelo base.

El entrenamiento se realizó mediante destilación on-policy con TRL 1.20.0, siguiendo el método de Agarwal et al. (ICLR 2024), que entrena al estudiante sobre errores autogenerados para reducir el sesgo de exposición típico de la destilación clásica fuera de política. El proceso se ejecutó con Hugging Face Jobs en una instancia `a100-large`. No se especifican el profesor utilizado, el conjunto de datos, el número de tokens de entrenamiento, el número de pasos, los hiperparámetros ni si hubo etapas adicionales de RLHF, DPO o SFT. Las versiones de framework declaradas son Transformers 5.25.1, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Generación de texto conversacional en formato de chat: la model card muestra un ejemplo con `pipeline` y una lista de mensajes con roles `user`, por lo que el tokenizador espera el formato de chat heredado de Qwen3.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen3-1.7B, aunque no hay evaluación publicada que las cuantifique en este ajuste.
- Compatibilidad con Text Generation Inference y con Endpoints de Hugging Face, según las etiquetas del Hub (`text-generation-inference`, `endpoints_compatible`).
- Posible soporte de modo de razonamiento (etiquetas think) heredado de Qwen3: no confirmado en la model card de este ajuste.
- Tool calling y function calling: no disponible como capacidad declarada; dependerá de lo que conserve el modelo base.
- Capacidades de agente multi-paso: no documentadas, aunque la etiqueta `training-agents-course` sugiere un contexto formativo, no una garantía funcional.
- Multilingüismo: no disponible; no se declaran idiomas.

## Casos de uso

- Prototipado de asistentes conversacionales ligeros: el modelo se puede cargar con `pipeline("text-generation", device_map="auto")` para probar respuestas de chat en una GPU de consumo, lo que sirve para validar interfaces antes de migrar a un modelo mayor.
- Experimentos académicos de destilación: sirve como referencia reproducible de un ajuste con TRL 1.20.0 y el método de destilación on-policy, útil para comparar curvas de entrenamiento o configuraciones de destilación.
- Evaluación de la familia Qwen3 en tamaño pequeño: permite analizar cómo se comporta un ajuste de 1.7B frente al Qwen3-1.7B original en tareas de razonamiento y generación de código, aunque sin benchmarks publicados.
- Despliegue en entornos con recursos limitados: con ~1.7B parámetros, el modelo cabe en GPUs de 8-16 GB en cuantización FP16 o BF16, adecuado para demos locales o servicios internos de baja concurrencia.
- Integración en pipelines de TGI o Endpoints: las etiquetas del Hub indican compatibilidad con Text Generation Inference y Endpoints, lo que facilita desplegarlo como API HTTP en infraestructura de Hugging Face.
- Base para ajustes posteriores: al ser un checkpoint pequeño y reciente, puede emplearse como punto de partida para SFT o DPO adicionales en dominios concretos, siempre que se resuelva primero la ambigüedad de licencia.
- Generación de texto exploratoria en cuadernos de investigación: el ejemplo de la model card (pregunta abierta sobre una máquina del tiempo) ilustra un uso de generación creativa de un solo turno con `max_new_tokens=128`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB en FP16/BF16 (1.72B parámetros × 2 bytes más overhead de activaciones y KV cache); en cuantizaciones de 8 bits o 4 bits bajaría a ~1,8-2,5 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: A100 40/80 GB (fue la usada para entrenar en `a100-large`), H100, L40S o A10G para servicio; en inferencia real el modelo es pequeño y no requiere estas GPU.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con holgura, y en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB) en FP16 siempre que la longitud de contexto no sea muy grande.
- Opciones de despliegue: `transformers` (librería declarada), Text Generation Inference y Endpoints de Hugging Face (según tags). No hay GGUF publicado, por lo que llama.cpp u Ollama requerirían convertir los pesos manualmente.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vadhri/qwen3-1.7b-distill | 1.720.574.976 | No disponible | Sin benchmarks | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B (base) | ~1.7B | No disponible en esta ficha | Benchmarks oficiales en su model card | Apache 2.0 (según Qwen3) | Hugging Face |
| Modelos de 1-2B tipo Llama 3.2 1B o Gemma 2 2B | ~1-2B | 8K-128K según modelo | Benchmarks públicos | Licencias específicas | Hugging Face |

La comparación directa con alternativas no está respaldada por datos de la información disponible; el único punto claro es que este ajuste hereda el tamaño del Qwen3-1.7B y no aporta métricas propias.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que la destilación mejore al modelo base; podría degradarlo.
- Licencia indefinida: la model card contiene "licence: license", lo que impide confirmar si el uso comercial está permitido. Conviene verificar la licencia del modelo base Qwen/Qwen3-1.7B antes de cualquier uso productivo.
- Idiomas no declarados: no se sabe si mantiene el multilingüismo del modelo base ni en qué idiomas.
- Contexto no documentado: se desconoce la ventana máxima efectiva tras el ajuste.
- Sesgos y alucinaciones: no hay análisis publicados; al ser un ajuste sobre un modelo de 1.7B, el riesgo de alucinación es alto y no hay mitigaciones documentadas.
- Modelo recién publicado y sin validación comunitaria (0 descargas, 0 likes): no recomendado para producción sin evaluación propia.
- Datos de entrenamiento desconocidos: no se puede valorar contaminación, composición del dataset ni calidad del profesor usado en la destilación.
- El autor ha entrenado en el contexto de un curso (`training-agents-course`), lo que sugiere un ejercicio formativo más que un lanzamiento con garantías.

## Enlaces

- Hugging Face: https://huggingface.co/vadhri/qwen3-1.7b-distill
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper de destilación: https://huggingface.co/papers/2306.13649
- OpenReview (ICLR 2024): https://openreview.net/forum?id=3zKtaqxLhW
- Repositorio TRL: https://github.com/huggingface/trl
