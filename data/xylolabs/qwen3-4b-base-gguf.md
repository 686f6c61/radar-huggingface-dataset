# Xylolabs/Qwen3-4B-Base-GGUF

## Resumen

Xylolabs/Qwen3-4B-Base-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3-4B-Base, publicada por Xylolabs para su ejecución con llama.cpp. El modelo original pertenece a la familia Qwen3, desarrollada por el equipo Qwen de Alibaba, y está orientado a generación de texto autoregresiva sin ajuste conversacional (es un modelo base, no instruct). Cuenta con 4.022.468.096 parámetros y una ventana de contexto de hasta 32K tokens según la model card.

La relevancia de esta publicación radica en que ofrece pesos cuantizados (Q4_K_M, 2,497 GB) con métricas de fidelidad frente a los pesos BF16 de referencia: KL de 0,040775 en WikiText-2 y 0,036195 en held-out, con top-1 de 90,588% y 90,882% respectivamente. Esto permite desplegar un modelo de 4B parámetros en GPUs de 24 GB o en Apple Silicon, manteniendo una divergencia de distribución baja respecto al original.

La licencia es Apache 2.0 y el repositorio ocupa 2,5 GB. Los idiomas declarados en los metadatos son inglés y coreano, aunque el modelo base Qwen3 está entrenado de forma multilingüe más amplia; la model card no detalla la composición idiomática del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens (según la model card, con Q4_K_M) |
| Tipos de cuantizacion | GGUF cuantizado; el archivo destacado es Q4_K_M (2,497 GB); existen otros archivos en BENCHMARKS.md |
| Idiomas soportados | Inglés y coreano (según metadatos); el modelo base Qwen3 es multilingüe pero no se detalla la cobertura |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen3-4B-Base original, que emplea una arquitectura transformer de tipo decoder-only. La información proporcionada no incluye detalles específicos sobre número de capas, dimensiones ocultas, mecanismo de atención (por ejemplo, si usa atención lineal o decodificación especulativa) ni sobre el proceso de entrenamiento del modelo base: no se indica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Al tratarse de un modelo base, no se ha realizado ajuste de instrucciones ni alineación conversacional.

La aportación de Xylolabs consiste en la conversión a GGUF y la cuantización de los pesos BF16 de referencia. La model card reporta métricas de fidelidad para la cuantización Q4_K_M frente a los pesos BF16: KL de 0,040775 y top-1 de 90,588% en WikiText-2, y KL de 0,036195 y top-1 de 90,882% en un conjunto held-out. No se detalla el método de cuantización empleado (por ejemplo, si es GPTQ, AWQ o cuantización estándar de llama.cpp), aunque el repositorio enlazado en la model card se denomina tensix-bfp-gptq.

## Capacidades

- Generación de texto autoregresiva y continuación de prefijos (el ejemplo de uso emplea `llama-completion` con `-no-cnv`).
- Modelo base: no está ajustado para seguir instrucciones ni para mantener conversaciones multi-turno de forma nativa.
- Capacidades de razonamiento, código y matemáticas: no documentadas en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: los metadatos declaran inglés y coreano; no se detalla el resto de idiomas del modelo base.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es únicamente de texto.

## Casos de uso

- Continuación de texto y completado de documentos: el modelo puede recibir un prefijo en `prompt.txt` y continuarlo mediante `llama-completion`, lo que resulta adecuado para tareas de autocompletado o generación de borradores sobre hardware de consumo.
- Fine-tuning posterior sobre dominio específico: al ser un modelo base de 4B parámetros con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado en tareas verticales (clasificación, extracción, resumen) sin restricciones comerciales.
- Despliegue en Apple Silicon y GPUs de 24 GB: el archivo Q4_K_M de 2,5 GB permite ejecutar el modelo con hasta 32K de contexto en estaciones de trabajo locales, útil para prototipado e investigación sin depender de la nube.
- Evaluación de cuantizaciones: el repositorio publica métricas KL y top-1 frente a BF16, por lo que es útil como referencia para comparar el impacto de distintas cuantizaciones en tareas de generación.
- Generación de texto en coreano e inglés: los idiomas declarados permiten su uso en aplicaciones de generación de contenido en esos dos idiomas, aunque no se documenta la calidad relativa.
- Integración en pipelines de llama.cpp: al estar en formato GGUF y ser compatible con endpoints, puede incorporarse en servicios de inferencia locales o en entornos con llama-server para tareas de generación de bajo coste.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización Q4_K_M frente a los pesos BF16 de referencia:

| Metrica | Q4_K_M (2,497 GB) |
|---|---|
| WikiText-2 KL | 0,040775 |
| WikiText-2 top-1 | 90,588% |
| Held-out KL | 0,036195 |
| Held-out top-1 | 90,882% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card remite a BENCHMARKS.md para el resto de archivos y comparativas, pero su contenido no está incluido en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para los pesos Q4_K_M, más el espacio de la caché KV; la model card indica que cabe en GPUs de 24 GB o más y en Apple Silicon con hasta 32K de contexto.
- GPU recomendadas: GPUs de 24 GB o superiores (por ejemplo, RTX 3090, RTX 4090, A10, L4, A100, H100) y Macs con Apple Silicon.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más; no se especifica el comportamiento en GPUs de 8-16 GB.
- Opciones de despliegue: llama.cpp (build concreto enlazado en la model card, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior), mediante `llama-completion`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Base-GGUF | 4,02B | Hasta 32K | Apache 2.0 | GGUF (Q4_K_M 2,5 GB) | Cuantización de Qwen3-4B-Base con métricas KL/top-1 publicadas |
| Qwen/Qwen3-4B-Base | 4,02B | No disponible en la información | Apache 2.0 | BF16 (safetensors, presumiblemente) | Modelo original de referencia |
| Otras cuantizaciones GGUF de Qwen3-4B-Base | 4,02B | Hasta 32K (según cuantización) | Apache 2.0 | GGUF | La model card menciona "rivals" en BENCHMARKS.md, sin datos incluidos |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para instrucciones ni conversación; su uso directo en asistentes requiere fine-tuning o prompting de continuación.
- Riesgo de alucinación: no se han documentado evaluaciones de factualidad en la información disponible.
- Idiomas: solo se declaran inglés y coreano; el rendimiento en castellano u otros idiomas no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.
- La cuantización Q4_K_M introduce una divergencia medible frente a BF16 (KL ~0,04 en WikiText-2); para tareas sensibles a la precisión puede ser preferible usar pesos de mayor precisión.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- La model card no detalla el método exacto de cuantización ni la composición del dataset de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Informe técnico Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
- llama.cpp (build referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
