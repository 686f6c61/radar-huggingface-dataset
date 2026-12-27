# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw

## Resumen

Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw es una cuantización de 3 bits por peso (3 bpw) del modelo Qwen/Qwen4-35B-A3B, realizada por Xylolabs con su esquema Sushi STQ. El objetivo declarado es reducir el peso del modelo a unos 14,9 GiB en GPU y 12,2 GB en shards enrutados, de modo que quepa en configuraciones de Apple Silicon con 24 GB o más de memoria unificada. Incluye el tronco de lenguaje, la torre de visión, el drafter MTP y el módulo `ngram-00010`; los shards `ngram-00000..00009` deben descargarse del repositorio upstream de Qwen.

El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, que combina atención lineal y atención dispersa, con una ventana de contexto nativa de 1.000.000 de tokens y embeddings n-gram para mejorar la calidad sin coste adicional de cómputo ni de memoria del acelerador. Es un modelo MoE de 35.000 millones de parámetros totales y 3.000 millones activos (según la nomenclatura A3B), orientado a cargas agénticas de largo horizonte y a la generación de código, con soporte de entrada imagen-texto.

Esta ficha es relevante porque documenta una alternativa cuantizada para despliegue local en Apple Silicon con una pérdida de calidad medida de forma explícita frente a BF16 (KL media de 0,072025 y acuerdo top-1 del 87,72% en WikiText-2), lo que permite evaluar el compromiso memoria/precisión antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (híbrido de atención lineal y atención dispersa) con embeddings n-gram, torre de visión y drafter MTP |
| Parametros totales | 35B (nomenclatura del modelo base; recuento no verificado en la ficha) |
| Parametros activos | 3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (nativa, según el modelo base) |
| Tipos de cuantizacion | STQ 3 bpw (Sushi STQ); el repo etiqueta también 8-bit en metadatos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 18,6 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se construye sobre la arquitectura Qwen4, que combina atención lineal con atención dispersa. Según la documentación de Qwen recogida en la model card, este diseño reduce la huella de la caché KV y acelera la inferencia en secuencias largas, habilitando una ventana nativa de 1.000.000 de tokens. La arquitectura incorpora además embeddings n-gram, que mejoran la calidad del modelo sin añadir cómputo ni memoria del acelerador. El modelo cuenta con torre de visión (pipeline `image-text-to-text`) y un drafter MTP (multi-token prediction), elementos ambos incluidos en esta cuantización.

La cuantización de Xylolabs es de tipo STQ (Sushi STQ) a 3 bits por peso, con pares de especificación PAIR1/SPEC1 para el runtime `beamivalice/sushi`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de ajuste (RLHF/DPO) del modelo base. La cuantización se mide frente a BF16 en WikiText-2, chat y texto reservado (held-out), con los resultados de divergencia KL que se recogen en la sección de benchmarks.

## Capacidades

- Generación de texto conversacional en modo multiturno (`conversational`).
- Entrada imagen-texto (`image-text-to-text`), gracias a la torre de visión incluida.
- Razonamiento de largo horizonte y tareas agénticas, según los objetivos declarados del modelo base.
- Generación de código para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de juegos con software profesional.
- Eficiencia de tokens mejorada: menos rondas de interacción y menos tokens de razonamiento por ronda, según la documentación de Qwen4.
- Contexto nativo de 1.000.000 de tokens aprovechando la arquitectura híbrida de atención.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): mencionado de forma parcial en la documentación de Qwen4 sobre tokens de razonamiento, sin detalle técnico disponible.

## Casos de uso

- Despliegue local en Apple Silicon: el objetivo declarado es memoria unificada de 24 GB o más. Con 14,919 GiB de pesos en GPU, un Mac con 24 GB puede cargar el modelo y dejar margen para la caché KV, gracias a los 1.000.000 de tokens de contexto del modelo base.
- Asistentes de código con ventana de contexto amplia: el modelo puede mantener en contexto repositorios o ficheros extensos sin truncar, algo habilitado por la atención lineal y los embeddings n-gram que reducen la huella de la caché.
- Desarrollo frontend y de videojuegos asistido: el modelo base declara mejoras en código para entregables creativos con herramientas profesionales, por lo que resulta adecuado para agentes que editan interfaces, escenas 3D o scripts de motor.
- Análisis de capturas e imágenes integradas en conversaciones: al incluir la torre de visión y el pipeline `image-text-to-text`, puede recibir una imagen junto a una consulta y responder de forma conversacional, por ejemplo para revisar diseños o depurar errores mostrados en pantalla.
- Tareas agénticas de larga duración: el modelo base está orientado a flujos de trabajo de conocimiento prolongados; con una cuantización de 3 bpw se puede ejecutar en portátiles donde un BF16 de 35B sería inviable.
- Evaluación y benchmarking de cuantizaciones: el repo publica KL frente a BF16 en WikiText-2, chat y held-out, lo que permite usarlo como referencia reproducible para comparar el compromiso calidad/memoria en un pipeline propio.
- Prototipado offline sin GPU dedicada: al ejecutarse en Apple Silicon con `sushi`, sirve para pruebas de prompts y agentes en entornos sin acceso a A100/H100, a cambio de asumir una caída de calidad medida (acuerdo top-1 del 87,72% en WikiText-2).

## Benchmarks y rendimiento

Los únicos datos publicados son los de divergencia KL frente a BF16 medidos por Xylolabs para las distintas cuantizaciones STQ:

| Pack | Pesos en GPU (GiB) | Shards enrutados (GB) | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 | 16,263 | 0,044292 | 0,053673 / 90,27% | 0,025427 / 92,50% | 0,053775 / 88,80% |
| **Xylolabs 3bpw (este modelo)** | **14,919** | **12,235** | **0,072025** | **0,089854 / 87,72%** | **0,042563 / 90,48%** | **0,083656 / 86,00%** |
| Xylolabs 2.25bpw | 12,106 | 9,215 | 0,130726 | 0,161252 / 83,91% | 0,084552 / 87,54% | 0,146374 / 80,66% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card advierte que las cuantizaciones por debajo de 4,5 bpw están pensadas para configuraciones con memoria limitada.

## Requisitos de hardware

- VRAM/unified memory estimada: 14,919 GiB en pesos de GPU para el pack de 3 bpw, más la caché KV del contexto usado. El objetivo declarado por el autor es Apple Silicon con 24 GB o más de memoria unificada.
- GPU recomendadas: no se especifican GPU discretas en la información disponible; el runtime indicado (`beamivalice/sushi`) es para Apple Silicon.
- Cabe en GPU de consumo: sí, previsiblemente en Mac con 24 GB o más de memoria unificada; no hay datos para GPUs de consumo NVIDIA en la información proporcionada.
- Opciones de despliegue: el autor prescribe el runtime `sushi` (`beamivalice/sushi`) con cuantizaciones Qwen4 STQ PAIR1/SPEC1. Para el modelo base sin cuantizar, la documentación de Qwen cita compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponibles en la información proporcionada.
- Proceso de carga: descargar el pack, obtener los shards `ngram-00000..00009` del repositorio Qwen/Qwen4-35B-A3B (revisión `e45bb9529f2e6c3f4c2c91984926a3e1619f296d`), renombrarlos y verificar con `shasum -a 256 -c ngram-upstream.sha256` antes de `sushi serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa (frente a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs 4bpw (mismo base) | 35B MoE (3B activos) | 1.000.000 | KL media 0,044292; 90,27% top-1 WikiText-2 | apache-2.0 | Hugging Face, 18,671 GiB GPU |
| **Xylolabs 3bpw (este modelo)** | 35B MoE (3B activos) | 1.000.000 | KL media 0,072025; 87,72% top-1 WikiText-2 | apache-2.0 | Hugging Face, 14,919 GiB GPU |
| Xylolabs 2.25bpw (mismo base) | 35B MoE (3B activos) | 1.000.000 | KL media 0,130726; 83,91% top-1 WikiText-2 | apache-2.0 | Hugging Face, 12,106 GiB GPU |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B MoE (3B activos) | 1.000.000 | Referencia (sin pérdida de cuantización) | apache-2.0 | Hugging Face, ~70 GB |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bpw introduce pérdida de calidad medible: KL media de 0,072025 frente a BF16 y acuerdo top-1 del 86,00% en texto reservado. El propio autor advierte que los packs por debajo de 4,5 bpw están pensados para entornos con memoria limitada.
- El pack no está completo por sí solo: requiere descargar y verificar los shards `ngram-00000..00009` del repositorio upstream Qwen/Qwen4-35B-A3B; un error en el renombrado o en la verificación SHA-256 puede impedir la carga.
- Depende de un runtime específico (`beamivalice/sushi`) y de pares Qwen4 STQ PAIR1/SPEC1; no se garantiza compatibilidad con vLLM, llama.cpp u Ollama en esta cuantización concreta.
- La torre de visión está incluida en el pack, pero no hay datos sobre la degradación de calidad de la parte visual tras la cuantización.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe del modelo base ni de su cuantización.
- Riesgo de alucinación: inherente a un modelo de lenguaje de este tipo; no hay tasas medidas en la información disponible.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0, que permite uso comercial y modificación con atribución; los pesos derivan de Qwen/Qwen4-35B-A3B, por lo que conviene conservar los avisos de licencia originales.
- El recuento de parámetros (35B totales, 3B activos) es no verificado en la ficha de Hugging Face y procede de la nomenclatura del modelo base; no debe usarse para inferir tamaños exactos de pesos o VRAM fuera de las cifras publicadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía del Model Zoo run: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-sushi-stq-3bpw/
- Runtime Sushi: https://github.com/beamivalice/sushi
- Repositorio Tensix BFP GPTQ (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Página de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
