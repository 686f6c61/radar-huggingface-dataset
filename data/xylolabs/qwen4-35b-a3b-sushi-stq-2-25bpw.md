# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw

## Resumen

Este repositorio contiene una cuantización STQ (Sushi, 2,25 bits por peso) del modelo Qwen4-35B-A3B original de Qwen, publicada por Xylolabs. Qwen4-35B-A3B es un modelo de Mixture of Experts (MoE) de 35 000 millones de parámetros con aproximadamente 3 000 millones activos, construido sobre la arquitectura Qwen4 con atención híbrida lineal y dispersa, ventana de contexto nativa de 1 000 000 de tokens y embeddings n-gram.

El paquete cuantizado busca reducir el consumo de memoria hasta el rango de 16-24 GB de memoria unificada en Apple Silicon, manteniendo el tronco de lenguaje, la torre de visión, el drafter MTP y los shards n-gram necesarios para ejecutar inferencia multimodal. El tamaño total del repositorio es de 15,6 GB; los pesos en GPU ocupan 12,106 GiB y los shards enrutados 9,215 GB.

Es relevante porque demuestra que un modelo MoE multimodal con ventana de un millón de tokens puede cifrarse en el rango de un equipo Apple Silicon de gama alta, a costa de una pérdida de precisión medible en KL frente a BF16 (0,1307 de media).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido Qwen4 (attention lineal + sparse attention) con torre de visión y drafter MTP |
| Parametros totales | 35B (según el nombre del modelo, no verificado) |
| Parametros activos | 3B (según el nombre del modelo, no verificado) |
| Longitud de contexto | 1 000 000 tokens (modelo base) |
| Tipos de cuantizacion | STQ 2,25 bpw (Sushi) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards GPU + shards enrutados + n-gram) |

## Arquitectura y entrenamiento

El modelo subyacente Qwen4-35B-A3B incorpora la arquitectura Qwen4 de Qwen, basada en una combinación de attention lineal y sparse attention pensada para reducir la huella de caché KV y acelerar la inferencia en secuencias largas, lo que permite una ventana nativa de 1 000 000 de tokens. Incluye además embeddings n-gram que mejoran la calidad sin coste adicional en memoria o cómputo. El checkpoint también contiene una torre de visión y un drafter MTP, por lo que el paquete original tiene pipeline image-text-to-text.

La cuantización STQ (Sushi) en 2,25 bits por peso transforma el tronco de lenguaje, la torre de visión, el drafter MTP y los primeros shards n-gram; los n-gram 00000 a 00009 deben descargarse del repositorio upstream y verificarse con `shasum -a 256 -c ngram-upstream.sha256`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, aunque sí indica mejoras sustanciales en capacidades agénticas de largo horizonte y en eficiencia de tokens. La cuantización se midió comparando frente a BF16 en WikiText-2, chat y texto reservado, con KL divergence medio de 0,130726.

## Capacidades

- Generación de texto y razonamiento conversacional en múltiples turnos.
- Comprensión de imágenes y tareas image-text-to-text mediante la torre de visión.
- Capacidades agénticas de largo horizonte: planificación y ejecución de tareas prolongadas según la model card del modelo base.
- Programación, incluida generación de frontend y desarrollo asistido con herramientas profesionales.
- Cumplimiento de tareas con ventana de 1 000 000 de tokens, útil para documentos o repositorios extensos.
- Eficiencia de tokens mejorada, con menos rondas de interacción por tarea.
- Soporte de function calling y tool calling en el modelo base (mencionado en el texto de Qwen Cloud, no detallado aquí).

## Casos de uso

- Asistente local en Apple Silicon: usar `sushi serve` en un equipo de 16-24 GB de memoria unificada para conversaciones con contexto largo, aprovechando la ventana de un millón de tokens sin depender de la nube.
- Análisis de documentos extensos: procesar repositorios, informes legales o bases de conocimiento de cientos de miles de tokens con la attention lineal y sparse del modelo base.
- Desarrollo de frontend y tareas de programación visual: combinar la torre de visión con generación de código para iterar sobre capturas de interfaz y especificaciones visuales.
- Agentes de trabajo en local: encadenar varios pasos con llamadas a herramientas en un entorno sin servicios externos, aprovechando las mejoras agénticas descritas por Qwen.
- Prototipado de asistentes multimodales: validar flujos image-text-to-text con el drafter MTP incluido en el paquete antes de pasar a modelos más precisos.
- Inferencia con memoria limitada en el puesto de trabajo: usar la variante de 2,25 bpw cuando no caben las versiones de 3 o 4 bpw, aceptando su menor fidelidad frente a BF16.
- Evaluación de técnicas de cuantización extrema: comparar KL y top-1 frente a BF16 con los datos publicados (WikiText-2, chat y texto reservado) para estudiar el compromiso memoria-calidad.

## Benchmarks y rendimiento

Datos de fidelidad frente a BF16 publicados por Xylolabs en la model card:

| Pack | GPU weights | Routed shards | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27% | 0,025427 / 92,50% | 0,053775 / 88,80% |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72% | 0,042563 / 90,48% | 0,083656 / 86,00% |
| Xylolabs 2,25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91% | 0,084552 / 87,54% | 0,146374 / 80,66% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. Los valores tabulados miden fidelidad de la cuantización frente a BF16, no rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,106 GiB de pesos en GPU más 9,215 GB de shards enrutados; el repositorio completo ocupa 15,6 GB.
- Hardware objetivo declarado: Apple Silicon con 16-24 GB de memoria unificada.
- GPU recomendadas: no disponible; la model card no menciona A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No disponible. El tamaño de pesos sugiere que 16 GB o más de memoria unificada es el mínimo objetivo según el autor.
- Opciones de despliegue: `sushi serve` (beamivalice/sushi, Qwen4 STQ PAIR1/SPEC1) en Apple Silicon. El modelo base original es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero este paquete cuantizado está pensado para sushi.
- Latencia y throughput estimados: no disponible.
- Dependencia de red: requiere descargar llamada con `ngram-00000..00009` a un commit específico (`e45bb9529f2e6c3f4c2c91984926a3e1619f296d`) y verificar el hash.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs 2,25bpw (este) | 35B MoE (no verificado) | 1 000 000 tokens | Mean KL 0,130726; top-1 WikiText-2 83,91% | Apache 2.0 | Hugging Face, sushi |
| Xylolabs 3bpw | 35B MoE | 1 000 000 tokens | Mean KL 0,072025; top-1 87,72% | Apache 2.0 | Hugging Face, sushi |
| Xylolabs 4bpw | 35B MoE | 1 000 000 tokens | Mean KL 0,044292; top-1 90,27% | Apache 2.0 | Hugging Face, sushi |
| Qwen4-35B-A3B (BF16 base) | 35B MoE | 1 000 000 tokens | Referencia BF16 | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang |

No se dispone de datos de modelos de otros fabricantes para comparar.

## Limitaciones y advertencias

- La cuantización a 2,25 bpw está declarada como "por debajo de 4,5 bpw, destinada a entornos con memoria limitada"; el propio autor advierte de la pérdida de fidelidad frente a BF16.
- La KL media de 0,130726 y el top-1 de 80,66% en texto reservado implican riesgo de degradación en tareas sensibles a tokens, posiblemente con mayor tasa de alucinaciones o errores.
- El alcance del recuento de parámetros no está verificado; los 35B/3B provienen solo del nombre del modelo.
- Los idiomas soportados no están disponibles en la model card; no se puede garantizar cobertura multilingüe.
- El despliegue cuantizado depende de `sushi` en Apple Silicon; no se garantiza compatibilidad con vLLM, SGLang o llama.cpp para este paquete.
- Hay que descargar y verificar los shards n-gram 00000-00009 desde el repo upstream; omitirlos produce una ejecución incompleta.
- No se han publicado tamanos de entrenamiento, composición de datos ni método de alineación; no hay datos de sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero el uso en producción debe validar la degradación por cuantización frente a BF16.
- La fecha de creación es reciente (5 de diciembre de 2026) y las descargas son limitadas (376); el ecosistema de soporte puede ser inmaduro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Variante 4bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Repositorio sushi: https://github.com/beamivalice/sushi
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-sushi-stq-2.25bpw/
- Repositorio de cuantización Tensix: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
