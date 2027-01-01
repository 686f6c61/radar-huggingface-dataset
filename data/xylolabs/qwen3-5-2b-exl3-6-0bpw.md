# Xylolabs/Qwen3.5-2B-EXL3-6.0bpw

## Resumen

Qwen3.5-2B-EXL3-6.0bpw es una cuantización en formato EXL3 (ExLlamaV3) a 6,0 bits por peso (bpw) del modelo base Qwen/Qwen3.5-2B, publicada por Xylolabs bajo licencia Apache-2.0. El checkpoint está pensado para su uso con la librería exllamav3, concretamente con el servidor de inferencia TabbyAPI, y ocupa 2,87 GB en disco frente a los aproximadamente 2,87 GB de pesos complentarios derivados de los 1.434.784.576 parámetros de los metadatos del Hub, lo que reduce significativamente el peso respecto a una representación BF16.

El modelo conserva el pipeline de text generation con etiquetas de conversación y cuantiza también las capas de visión del modelo base a 6 bpw, de modo que se mantienen capacidades multimodales de entrada. El interés técnico principal reside en que el autor publica una evaluación de degradación frente a BF16 en ExLlamaV3 1.7.5 sobre NVIDIA H200, con un error medio KL de 0,00183 y una coincidencia top-1 media del 97,61 %, lo que permite cuantificar la pérdida de calidad antes de desplegarlo.

La ficha es relevante para desarrolladores que buscan librar VRAM en GPU de gama media o consumer sin salir del ecosistema ExLlamaV3, manteniendo el soporte de conversación y visión del modelo Qwen3.5-2B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 1.434.784.576 (metadatos del Hub, pesos completos del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6,0 bpw (capas de visión también a 6 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (exl3 / exllamav3) |

## Arquitectura y entrenamiento

Este repositorio no es un modelo entrenado desde cero, sino una cuantización post-entrenamiento de Qwen/Qwen3.5-2B (revisión `15852e8c16`). Los pesos se almacenan en el formato EXL3 de ExLlamaV3, que emplea cuantización de precisión mixta con bloques de pesos comprimidos; el autor indica que las capas de visión elegibles también se cuantizan a 6 bpw. No se dispone de información sobre la arquitectura interna (número de capas, atención, tipo de normalización o si incorpora mecanismos híbridos) más allá de que el modelo base es un transformer de la familia Qwen3.5.

No hay datos sobre tokens de entrenamiento, composición del dataset ni si el modelo base recibió RLHF, DPO u otras técnicas de alineación. El único proceso documentado específicamente en este repositorio es la cuantización: los pesos originales en BF16 se convirtieron a EXL3 con 6,0 bpw, y el autor proporciona una evaluación de la degradación introducida frente a la referencia BF16.

## Capacidades

- Generación de texto y conversación multi-turno, según las etiquetas del Hub (`conversational`, `text-generation`).
- Capacidades de visión: el autor menciona capas de visión cuantizadas a 6 bpw, por lo que el modelo acepta entradas multimodales de imagen, aunque no se detallan tareas concretas.
- Razonamiento y generación de código y matemáticas: heredados presumiblemente del modelo base Qwen3.5-2B, aunque no se documentan en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional local en GPU consumer: el checkpoint ocupa 2,87 GB y puede ejecutarse con TabbyAPI en GPUs de 8 GB o más, gestionando diálogos multi-turno con el tokenizador y la plantilla de chat del modelo base Qwen3.5-2B.
- Despliegue en servidores de inferencia con ExLlamaV3: el README incluye un script de arranque para TabbyAPI (`./start.sh --model-name Qwen3.5-2B-EXL3-6.0bpw`), lo que permite exponer el modelo como API compatible con OpenAI en producción.
- Transcripción y consulta de documentos con imágenes: al conservar capas de visión cuantizadas, el modelo puede emplearse en pipelines que combinen texto e imagen, como extracción de información de capturas o gráficos.
- Prototipado de aplicaciones de chatbot en entornos con VRAM limitada: la reducción a 6 bpw frente a BF16 libera espacio para batching y contexto más largo dentro de la misma GPU.
- Evaluación de calidad tras cuantización: el repositorio publica un CSV y una gráfica de KL por tamaño de pesos, útiles para comparar el compromiso calidad/VRAM de 6,0 bpw frente a otras cuantizaciones.
- Integración en herramientas de desarrollo con exllamav3: el formato safetensors EXL3 es directamente consumible por la librería exllamav3 y por TabbyAPI, lo que simplifica su incorporación a pipelines existentes de evaluación.

## Benchmarks y rendimiento

El autor publica una evaluación de fidelidad frente a BF16 ejecutada con ExLlamaV3 1.7.5 sobre NVIDIA H200, promediando 80 ventanas de WikiText-2, 40 de chat y 40 held-out:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 6.0 bpw | 2,869775 GB | 0,001312571 | 0,002358351 | 0,001828293 | 0,001833072 | 97,6131 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,9 GB solo para pesos; hay que sumar caché KV y overhead de la librería, por lo que se recomienda al menos 6–8 GB de VRAM para uso práctico con contexto moderado (no hay datos publicados de contexto máximo).
- GPU recomendadas: el autor valida el punto de referencia en NVIDIA H200; para producción en servidor son adecuadas A100, H100 o H200 con holgura de batching.
- GPU consumer: cabe en tarjetas de 8 GB o más (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4070, RTX 4090), siempre que se use exllamav3 y se ajuste el contexto.
- Opciones de despliegue: exllamav3 y, particularmente, TabbyAPI, con el flujo de descarga y arranque documentado en el README. No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento frente a BF16 | Licencia | Formato |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.5-2B-EXL3-6.0bpw | 1,43 B (2,87 GB) | no disponible | KL medio 0,00183; top-1 97,61 % | Apache-2.0 | safetensors EXL3 |
| Qwen/Qwen3.5-2B | 1,43 B | no disponible | referencia BF16 | Apache-2.0 | safetensors |
| Otras cuantizaciones EXL3 del mismo base | no disponible | no disponible | no disponible | no disponible | safetensors EXL3 |

Observaciones: el único punto de comparación documentado es con el propio modelo base en BF16. No hay datos públicos en la información disponible para comparar con GGUF, AWQ, GPTQ ni otras cuantizaciones de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación: existe, como en cualquier modelo de 2 B; la cuantización a 6 bpw añade una pérdida medible (coincidencia top-1 del 97,6 % frente a BF16), que conviene validar por tarea.
- Limitaciones de contexto o idioma: no disponibles; la model card no informa longitud de contexto ni idiomas soportados.
- Restricciones de licencia: Apache-2.0, según el repositorio y la cabecera de la model card; el NOTICE atribuye la obra a Jiyong Youn (hletrd) y Xylolabs Inc. (2026). Hay que conservar ambos avisos en redistribuciones.
- Compatibilidad: exl3 es un formato específico de exllamav3; no es directamente usable en llama.cpp, Ollama o vLLM sin conversión adicional.
- Soporte multimodal: solo se afirma que las capas de visión "elegibles" se cuantizaron a 6 bpw; no se detalla qué tareas de visión funcionan.
- Advertencia de madurez: el repositorio tiene 0 descargas y 0 likes en la fecha de publicación, por lo que es un checkpoint recién creado sin comunidad de validación todavía.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-EXL3-6.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revisión del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
