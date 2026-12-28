# Xylolabs/gemma-4-E2B-it-NVFP4

## Resumen

Gemma 4 E2B it NVFP4 es una comprobación cuantizada a NVFP4 de `google/gemma-4-E2B-it`, el modelo multimodal pequeño de la familia Gemma 4 de Google DeepMind. La publicación la mantiene Xylolabs y su objetivo es permitir servir el modelo con vLLM en un formato de 4 bits nativo de las GPU Blackwell y Hopper, con soporte de entrada de imagen y audio.

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y MoE, ventanas de contexto ampliadas (128K en los modelos pequeños), razonamiento con modos de pensamiento configurables y soporte nativo de *function calling* y del rol `system`. El E2B es la variante más pequeña de la familia y está orientada a ejecución en local y en dispositivos.

La relevancia de este repositorio es práctica: los pesos ocupan 5,8 GB frente a los 8,01 GB de la versión anterior, y la divergencia KL media frente a BF16 baja de 0,0927 a 0,0263 en el conjunto de evaluación del autor. Con buffers de vLLM, el autor estima que basta con una GPU de 12 GB para servir el modelo con 32K de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de atención: ventana deslizante local intercalada con atención global completa (última capa siempre global); RoPE proporcional (p-RoPE) y claves/valores unificados en capas globales. Variante densa o MoE de la familia Gemma 4: no disponible para E2B |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 128K en los modelos pequeños de Gemma 4 (configuración recomendada en la model card: `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (4 bits), formato `compressed-tensors` |
| Idiomas soportados | Más de 140 según la familia Gemma 4; evaluación del autor sobre inglés y coreano. Lista explícita de idiomas del repo: no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors cuantizados NVFP4 (tamaño de repo: 5,8 GB) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B-it`, la variante pequeña instruida de Gemma 4. La familia Gemma 4 usa una atención híbrida que alterna capas de ventana deslizante local con capas de atención global completa, garantizando que la última capa sea global; las capas globales unifican claves y valores y aplican RoPE proporcional para reducir memoria en contextos largos. La familia incluye variantes densas y MoE (tamaños E2B, E4B, 12B, 26B A4B y 31B), pero la model card del repositorio no detalla si E2B es denso o MoE ni el número de parámetros.

Sobre el entrenamiento: la model card de la familia menciona variantes preentrenadas e instruidas, modos de pensamiento configurables, soporte nativo del rol `system` y mejoras en codificación y capacidades agénticas, pero no se proporcionan en la información disponible el número de tokens, la composición del dataset ni si se usó RLHF o DPO. Esta ficha corresponde a una cuantización de esos pesos, no a un reentrenamiento: Xylolabs publica pesos NVFP4 generados con su pipeline `tensix-bfp-gptq`. El único ajuste técnico documentado es la cuantización NVFP4, con métricas de fidelidad frente a BF16: KL media de 0,0263 y acuerdo Top-1 medio del 94,8% sobre 120 preguntas en inglés y coreano, WikiText-2 y texto coreano y de código reservado.

## Capacidades

- Generación de texto con entrada multimodal: texto, imagen (con soporte de relación de aspecto y resolución variables), vídeo y audio nativo en E2B, E4B y 12B; salida únicamente de texto.
- Razonamiento con modos de pensamiento configurables (el modelo base integra etiquetas think en su formato de conversación; en este repositorio están cuantizados los pesos, no se altera el formato).
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores de Gemma.
- *Function calling* y *tool calling* nativos, orientados a agentes autónomos y razonamiento multi-paso.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Multilingüismo: más de 140 idiomas según la documentación de la familia.
- Pipeline `any-to-any` en Hugging Face (entrada texto/imagen/audio, salida texto).
- Ejecución con vLLM, incluida la carga automática de cuantización NVFP4 sin pasar `--quantization`.

## Casos de uso

- Atención al cliente multimodal automatizada: el modelo acepta texto e imágenes (y audio en E2B) y mantiene conversaciones multi-turno con hasta 128K de contexto, lo que permite adjuntar capturas de pantalla, tickets o transcripciones largas sin truncar el historial.
- Transcripción y resumen de reuniones o notas de voz: al admitir audio de forma nativa, se puede alimentar el modelo con grabaciones y obtener resúmenes y extracciones estructuradas en un solo pase, sin cadena ASR-LLM separada.
- Ingesta documental con imágenes: tickets, facturas y formularios pueden procesarse directamente como imagen→texto con salida en JSON mediante *tool calling*, integrándose en pipelines de contabilidad o gestión documental.
- Asistentes agénticos en local: el soporte nativo de *system*, *function calling* y modos de pensamiento permite ejecutar agentes multi-paso en una estación de trabajo con una GPU de 12 GB, sin depender de API externas.
- Generación y revisión de código en entornos de borde: con 5,8 GB de pesos y 128K de contexto, es viable integrarlo en herramientas de desarrollo local (autocompletado, generación de tests, revisión de diffs) e incluso en flujos de CI sobre infraestructura con Blackwell/Hopper.
- Asistencia multilingüe para 140+ idiomas: datos de retención en inglés y coreano sugieren buena fidelidad en idiomas no ingleses, adecuado para traducción asistida, resúmenes y soporte en varios idiomas con un único modelo.
- Despliegue en kioscos o dispositivos con GPU de gama media: el formato NVFP4 y los 32K de contexto por defecto permiten servir prototipos interactivos en una RTX de 12 GB o inferior en memoria.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible miden la fidelidad de la cuantización frente a BF16, no el rendimiento de tareas. Se muestran tal como los publica el autor:

| Metrica | Valor NVFP4 |
|---|---|
| Tamano del repo | 5,787 GB |
| KL en respuestas propias (120 preguntas, EN/KO) | 0,0219 |
| KL en WikiText-2 | 0,0279 |
| KL en held-out (coreano y codigo) | 0,0293 |
| KL media | 0,0263 |
| Acuerdo Top-1 medio | 94,8% |
| Comparativa con build previa (8,01 GB) | KL 0,0927 → 0,0219 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tarea en la información disponible.

## Requisitos de hardware

- VRAM de inferencia: 5,8 GB de pesos más ~0,2 GB de caché KV para un contexto de 32K; con los buffers de vLLM, el autor recomienda planificar una GPU de 12 GB.
- GPU recomendadas: el autor valida con una H200 y vLLM 0.35.0, que gestiona prompts de 20.000 tokens. NVFP4 requiere hardware con soporte de operaciones FP4 (Blackwell; Hopper con backends compatibles en vLLM). No se detalla lista completa de GPU validadas.
- GPU de consumo: las RTX Blackwell (serie 50) son las candidatas naturales por soporte de FP4; no se documenta validación concreta. Con cuantizaciones GGUF alternativas de Gemma 4 E2B podría ejecutarse en tarjetas de 8-12 GB, pero no forman parte de este repositorio.
- Opciones de despliegue: vLLM (soporte de primera clase según la model card, `vllm serve Xylolabs/gemma-4-E2B-it-NVFP4 --max-model-len 32768`); llama.cpp, Ollama y TGI no están documentados para NVFP4.
- Latencia y throughput: no disponibles. El único dato operativo es el límite de contexto gestionado (20.000 tokens de prompt en una H200 con vLLM 0.35.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-NVFP4 (este) | E2B (no disponible) | 128K (64K en la práctica del repo) | Texto, imagen, audio, video | Apache 2.0 | HF, vLLM |
| google/gemma-4-E2B-it (BF16, base) | E2B (no disponible) | 128K | Texto, imagen, audio, video | Apache 2.0 | HF |
| google/gemma-4-E4B-it | E4B (no disponible) | 128K | Texto, imagen, audio, video | Apache 2.0 | HF |
| google/gemma-4-12B | 12B (no disponible) | 256K | Texto, imagen, audio, video | Apache 2.0 | HF |

No hay datos públicos de benchmarks de tarea para comparar NVFP4 frente a BF16 u otros tamaños de la familia.

## Limitaciones y advertencias

- La cuantización introduce degradación frente a BF16: la KL media es 0,0263 y el acuerdo Top-1 es 94,8%, lo que deja un margen de deriva en tareas sensibles (matemáticas, código crítico).
- Las métricas de fidelidad se limitan a inglés y coreano; el comportamiento en el resto de los 140+ idiomas declarados para la familia no está verificado para esta cuantización.
- NVFP4 exige hardware con soporte FP4 (típicamente Blackwell) y backends específicos en vLLM; no funcionará en GPU más antiguas sin fallback, que no está documentado.
- El contexto recomendado en la model card es 32K mediante `--max-model-len`, muy por debajo de los 128K máximos del modelo base; usar contextos mayores implica consumo de memoria no cuantificado por el autor.
- Riesgo habitual de alucinación en modelos de su tamaño, agravado por la cuantización; conviene validar salidas antes de actuar en flujos agénticos.
- El modelo base hereda sesgos de Gemma 4; este repositorio no documenta evaluaciones de sesgo ni de seguridad.
- Licencia Apache 2.0 declarada, pero la model card de Gemma 4 enlaza una página de licencia propia de Google (`ai.google.dev/gemma/docs/gemma_4_license`); conviene revisar la coherencia de licencias antes de uso comercial.
- El repositorio tiene muy poca tracción (503 descargas, 0 likes) y el README está escrito para un modelo futuro fechado en 2026; falta validación independiente.
- El recuento de parámetros del repositorio no está verificado, por lo que no debe usarse para estimar tamaño de pesos o VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio pipeline Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/gemma-4-E2B-it-NVFP4/blob/main/BENCHMARKS.md
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind: https://deepmind.google/models/gemma/
