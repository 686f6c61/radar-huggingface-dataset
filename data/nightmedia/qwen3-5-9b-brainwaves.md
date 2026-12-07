# nightmedia/Qwen3.5-9B-Brainwaves

## Resumen

Qwen3.5-9B-Brainwaves es un modelo de lenguaje experimental de 9.653 millones de parámetros publicado por nightmedia, un laboratorio independiente con sede en Montana (EE. UU.) que trabaja sobre un MacBook Pro de 128 GB. Se trata de un merge (fusión de pesos) construido con mergekit a partir de dos modelos: schneewolflabs/Wichtelchen-Qwen3.5-9B y nightmedia/Qwen3.5-9B-Holodeck-Lounge, ambos derivados de la familia Qwen3.5. El resultado es un modelo instruction-tuned orientado a razonamiento con cadena de pensamiento larga, generación de código, matemáticas y escritura creativa de ficción, con licencia Apache 2.0.

El modelo se distribuye en formato safetensors y bf16, con un repositorio de 19,8 GB, y la model card incluye una batería de evaluaciones de cuantización realizadas sobre MLX en Apple Silicon (mxfp8, q8-hi, qx86-hi, q6-hi, qx64-hi, q5-hi, q4-hi, mxfp4), con medidas de perplejidad, memoria pico y tokens por segundo, además de resultados en ARC, ARC/e, BoolQ, HellaSwag, OpenBookQA, PIQA y Winogrande. También reporta un 89,69 % en GSM8K con cuantización q8-hi en modo zero-shot.

Su relevancia actual es doble: por un lado, demuestra que un merge artesanal de 9B puede acercarse a modelos MoE de clase servidor en matemáticas (la model card compara con DeepSeek-V4-Flash-Base y DeepSeek-V4.1-Flash-Base, que logran sus cifras con 8-shot); por otro, documenta con detalle el comportamiento de distintas cuantizaciones MLX, lo que lo convierte en una referencia práctica para despliegue local en Apple Silicon. Es, sin embargo, un modelo experimental y con muy poca tracción (63 descargas, 2 likes en el momento de la consulta).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), pesos fusionados mediante mergekit |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256k tokens; las etiquetas de la model card mencionan también 1M de contexto |
| Tipos de cuantización | bf16, mxfp8, q8-hi, qx86-hi, q6-hi, qx64-hi, q5-hi, q4-hi, mxfp4 (MLX); GGUF no documentado |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); cuantizaciones MLX publicadas como métricas, no como repositorios separados verificados |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen3.5, con 9.653 millones de parámetros en bf16. No es un modelo entrenado desde cero: es un merge de dos derivados de Qwen3.5-9B, uno de ellos (Wichtelchen-Qwen3.5-9B) y otro (Holodeck-Lounge) que actúa como rama de comportamiento orientada a escritura de ficción y roleplay. La model card menciona el uso de mergekit y etiquetas relacionadas con SFT, LoRA, destilación de Claude (claude-distillation, claude4.6) y un componente llamado Polaris/Polaris-alpha, aunque no se detalla la receta exacta de mezcla ni los coeficientes aplicados.

En cuanto a datos de entrenamiento, no se especifica el número de tokens, la composición del dataset ni si hubo RLHF o DPO en ninguna de las dos ramas. Las etiquetas sí indican instruction tuning, chain-of-thought y long-cot, además de multi-token-prediction y speculative-decoding, lo que sugiere que el modelo está pensado para aprovechar decodificación especulativa. La innovación técnica más destacable y verificable es la evaluación sistemática de cuantizaciones MLX: la model card reporta que q8-hi mantiene una perplejidad de 4,156 frente a 4,157 en bf16, con una reducción de memoria pico de 24,69 GB a 16,86 GB, y que q4-hi sube solo hasta 4,249 con 12,38 GB de memoria pico. También se documenta una evaluación con contexto de 1M tokens (fila "1M") para q8-hi, con perplejidad de 4,163 y 569 tokens/s.

## Capacidades

- Generación de texto conversacional e instruction-following en inglés, chino, japonés y español.
- Razonamiento con cadena de pensamiento larga (long-cot) y modo de razonamiento explícito, con etiquetas think según la model card.
- Generación de código, con etiquetas específicas de coding y orientación a casos de uso de desarrollo.
- Matemáticas y STEM: la model card reporta 89,69 % en GSM8K con q8-hi en zero-shot.
- Escritura creativa de ficción: generación de tramas, subtramas, escenas, continuación de escenas, storytelling y roleplay, con etiquetas para todos los géneros y ciencia ficción.
- Capacidades multimodales declaradas por el pipeline image-text-to-text, aunque la model card no documenta evaluación de visión ni arquitectura de visión.
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: implícito por las etiquetas de reasoning y long-cot, sin evaluación específica publicada.
- Compatibilidad con endpoints y con MLX para ejecución local en Apple Silicon.

## Casos de uso

- Razonamiento matemático en local: el modelo alcanza 89,69 % en GSM8K zero-shot con cuantización q8-hi, lo que permite resolver problemas aritméticos y de lógica de varios pasos en un Mac Studio sin depender de API externa.
- Asistente de escritura de ficción: gracias a la rama Holodeck-Lounge, puede generar tramas, subtramas, continuaciones de escena y diálogos consistentes en géneros diversos, útil para autores que necesitan borradores rápidos con control de estilo.
- Roleplay y narrativa interactiva: el modelo está etiquetado para roleplaying y conversación multi-turno, adecuado para motores de aventuras de texto o simulaciones de personajes donde se requiere mantener voz y contexto durante sesiones largas.
- Generación de código en flujos de desarrollo: con etiquetas de coding y soporte de contexto de 256k, puede usarse para revisar repositorios completos, generar tests o completar funciones dentro de un IDE o pipeline de CI, siempre con revisión humana dado su carácter experimental.
- Procesamiento de documentos largos en varios idiomas: la ventana de 256k (y la evaluación a 1M) permite resumir o extraer información de informes extensos en inglés, chino, japonés y español sin trocear el documento.
- Despliegue en hardware de consumo Apple: las cuantizaciones q4-hi y mxfp4 caben en 12,38 GB y 11,55 GB de memoria pico respectivamente, lo que permite ejecutar el modelo en un MacBook Pro o Mac Studio con memoria unificada de 16 GB o más, con velocidades de 636 y 635 tokens/s según la model card.
- Experimentación en investigación sobre merges: al estar documentada la comparación entre el modelo fusionado, sus componentes y el Qwen3.5-9B Instruct base, sirve como caso de estudio reproducible de cómo un merge altera el rendimiento en ARC, HellaSwag o OpenBookQA.

## Benchmarks y rendimiento

Resultados reportados en la model card (Brainwaves, cuantización MLX salvo indicación):

| Benchmark | Brainwaves bf16 | Brainwaves q8-hi | Holodeck-Lounge bf16 | Wichtelchen mxfp8 | Qwen3.5-9B Instruct mxfp8 |
|---|---|---|---|---|---|
| ARC | 0,686 | 0,687 | 0,656 | 0,669 | 0,571 |
| ARC/e | 0,860 | 0,860 | 0,834 | 0,849 | 0,719 |
| BoolQ | 0,903 | 0,904 | 0,898 | 0,903 | 0,895 |
| HellaSwag | 0,768 | 0,768 | 0,719 | 0,760 | 0,683 |
| OpenBookQA | 0,516 | 0,518 | 0,474 | 0,492 | 0,426 |
| PIQA | 0,800 | 0,797 | 0,784 | 0,800 | 0,770 |
| Winogrande | 0,713 | 0,715 | 0,702 | 0,707 | 0,671 |

Métricas de eficiencia y cuantización (Brainwaves):

| Cuantización | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|
| bf16 | 4,157 ± 0,027 | 24,69 GB | 767 |
| mxfp8 | 4,292 ± 0,028 | 16,02 GB | 624 |
| q8-hi | 4,156 ± 0,027 | 16,86 GB | 652 |
| qx86-hi | 4,161 ± 0,027 | 15,72 GB | 665 |
| q6-hi | 4,160 ± 0,027 | 14,62 GB | 597 |
| qx64-hi | 4,194 ± 0,027 | 13,62 GB | 627 |
| q5-hi | 4,178 ± 0,027 | 13,50 GB | 581 |
| q4-hi | 4,249 ± 0,028 | 12,38 GB | 636 |
| mxfp4 | 4,501 ± 0,030 | 11,55 GB | 635 |
| q8-hi (contexto 1M) | 4,163 ± 0,027 | 16,85 GB | 569 |

GSM8K: 89,69 % con q8-hi y 89,16 % con mxfp8, ambos zero-shot según la model card. La comparación con DeepSeek-V4-Flash-Base (90,8 %) y DeepSeek-V4.1-Flash-Base (93,0 %) procede de un texto de revisión generado por Gemini e incluido en la model card, no de una evaluación independiente; debe tomarse con cautela porque esas cifras de referencia son 8-shot. No hay resultados publicados de MMLU, HumanEval ni de benchmarks multimodales.

## Requisitos de hardware

- VRAM o memoria unificada para bf16: aproximadamente 24,69 GB de memoria pico según la medición MLX, lo que exige GPU de 24 GB o más o un Mac con 32 GB de memoria unificada.
- Cuantización q8-hi: 16,86 GB de memoria pico, apta para RTX 4090 (24 GB), A100 40 GB, H100 y Mac con 24 GB o más.
- Cuantización q4-hi: 12,38 GB de memoria pico, viable en RTX 4080/4070 Ti Super (16 GB) y en Mac con 16 GB de memoria unificada.
- Cuantización mxfp4: 11,55 GB de memoria pico, la opción más ligera documentada, con perplejidad de 4,501.
- GPU recomendadas: para bf16, A100 40 GB u H100; para cuantizaciones, RTX 4090, RTX 4080 y Apple Silicon con memoria unificada (las métricas de tokens/s de la model card están medidas en MLX sobre Apple Silicon, no en CUDA).
- Despliegue: transformers es la librería declarada; la model card está orientada a MLX para las cuantizaciones. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni se publican pesos GGUF.
- Rendimiento: 767 tokens/s en bf16 y 652 tokens/s en q8-hi según las mediciones del autor en MLX; la latencia no se reporta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Brainwaves | 9,65B | 256k (1M según etiquetas) | 89,69 % (q8-hi, zero-shot) | Apache 2.0 | Hugging Face, safetensors |
| Qwen3.5-9B Instruct (base) | 9B (no confirmado en la información) | No disponible | No disponible | No disponible en la información | Referencia en la model card |
| nightmedia/Qwen3.5-9B-Holodeck-Lounge | No disponible | No disponible | No disponible | Apache 2.0 (según el ecosistema del autor) | Hugging Face, safetensors |
| schneewolflabs/Wichtelchen-Qwen3.5-9B | No disponible | No disponible | No disponible | No disponible en la información | Hugging Face, safetensors |

No se dispone de datos suficientes para comparar con modelos de otras familias del mismo tamaño (por ejemplo, Llama o Mistral) porque la información proporcionada no incluye sus resultados. La comparación con DeepSeek-V4-Flash-Base y DeepSeek-V4.1-Flash-Base aparece en la model card, pero corresponde a arquitecturas MoE de clase servidor y a evaluaciones 8-shot, por lo que no es una comparación homogénea.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental; no hay evaluación independiente ni validación por terceros de los resultados reportados.
- Los benchmarks de la model card están medidos en MLX sobre Apple Silicon; el rendimiento en CUDA o en otras pilas puede diferir y no está documentado.
- La comparación con DeepSeek incluida en la ficha proviene de un texto de revisión generado por Gemini, no de un benchmark reproducible, y mezcla regímenes zero-shot y 8-shot.
- La cifra de 1M de contexto aparece solo como etiqueta; la única evaluación a 1M documentada es una fila de q8-hi en perplejidad y benchmarks, sin pruebas de recuperación de información en contextos largos.
- Capacidad multimodal incierta: el pipeline declarado es image-text-to-text, pero no se documenta arquitectura de visión, evaluación de imágenes ni ejemplos de uso multimodal.
- No se documenta soporte de tool calling ni de agentes con evaluación específica, pese a las etiquetas de reasoning.
- Idiomas limitados a en, zh, ja y es; no hay evaluación de calidad por idioma ni datos sobre el español más allá de la etiqueta.
- Riesgo de alucinación no cuantificado: no se publican tasas de alucinación ni evaluaciones de fidelidad.
- Sesgos no evaluados: no hay análisis de sesgos demográficos, políticos o culturales.
- Tracción muy baja (63 descargas, 2 likes) y un solo mantenedor con infraestructura limitada, lo que implica riesgo de falta de mantenimiento.
- Licencia Apache 2.0 permite uso comercial, pero al ser un merge de modelos derivados conviene verificar las licencias de las ramas originales antes de desplegarlo en producción.
- El modelo base declarado incluye dos entradas (Wichtelchen-Qwen3.5-9B y Holodeck-Lounge), lo que puede generar confusión sobre la procedencia exacta de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves
- Modelo base 1: https://huggingface.co/schneewolflabs/Wichtelchen-Qwen3.5-9B
- Modelo base 2: https://huggingface.co/nightmedia/Qwen3.5-9B-Holodeck-Lounge
- Imagen de portada de la model card: https://cdn-uploads.huggingface.co/production/uploads/67b0caceb06805a4370c44c5/bbo7wKlPMiC3vNbpf9Lyg.png
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
