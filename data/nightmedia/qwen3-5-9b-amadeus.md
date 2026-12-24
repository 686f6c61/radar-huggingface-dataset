# nightmedia/Qwen3.5-9B-Amadeus

## Resumen

Qwen3.5-9B-Amadeus es un modelo de fusión (merge) publicado por nightmedia, derivado de múltiples modelos de la familia Qwen3.5 de 9B parámetros, entre ellos Qwen3.5-9B-Brainwaves-X, Qwen3.5-9B-USS-Emergent, Qwen3.5-9B-OmniCoder-Claude-Polaris, Qwen3.5-9B-DS9-USS-Defiant, Dystopia-DL-Uncensored-Heretic (DavidAU) y OneJev1.6-9B (OmniJev). El modelo está orientado a generación de texto e imagen-texto, con especial énfasis en razonamiento de cadena larga, escritura creativa y generación de código.

El modelo declara soporte para contextos muy largos (hasta 1M de tokens según las etiquetas), multimodalidad text+imagen, capacidades multilingües (inglés, chino, japonés y español) y técnicas de arquitectura como decodificación especulativa y multi-token prediction. Su publicación es reciente (diciembre de 2026) y el acceso está restringido en Hugging Face, requiriendo aceptar condiciones antes de la descarga.

Es relevante porque combina varias técnicas de fusión de modelos instruidos con datos de destilación de Claude 4.6 y técnicas de razonamiento chain-of-thought, lo que sugiere un intento de consolidar capacidades heterogéneas (código, escritura, razonamiento) en un único checkpoint de 9B con licencia Apache 2.0, útil para despliegues autoalojados con requisitos de privacidad o personalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, multimodal image-text-to-text) |
| Parametros totales | 9B (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 256k / 1M (declarado en etiquetas) |
| Tipos de cuantizacion | bf16 en repo; cuantizaciones GGUF/assets no listadas explícitamente, no disponible |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 19.3 GB |

## Arquitectura y entrenamiento

El modelo es una fusión de checkpoints de la familia Qwen3.5-9B realizada presumiblemente con MergeKit (la etiqueta `mergekit` aparece en los metadatos). Los modelos base incluyen variantes especializadas en distintas capacidades (codificación con OmniCoder/Claude-Polaris, razonamiento con Brainwaves-X y USS-Emergent, así como un modelo denominado Dystopia-DL-Uncensored-Heretic con eliminación de restricciones de contenido y OneJev1.6-9B de OmniJev). Las etiquetas indican que el entrenamiento involucró SFT con LoRA y destilación de Claude 4.6 (claude-distillation), con generación de cadenas de pensamiento extendidas (long-cot).

Se declaran mejoras de decodificación especulativa y multi-token prediction, así como un modo de razonamiento mediante etiquetas think (mencionadas en los tags como `reasoning`/`chain-of-thought`). No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la metodología exacta de fusión.

## Capacidades

- Generación de texto instructivo y conversacional, con soporte para SFT.
- Razonamiento avanzado con cadenas de pensamiento extendidas (long-CoT) y modo de razonamiento mediante etiquetas think.
- Generación de código y soporte a pipelines de programación (etiqueta `coding`).
- Capacidades matemáticas y STEM.
- Escritura creativa y ficción: generación de tramas, subtramas, continuación de escenas, storytelling multigénero (ciencia ficción incluida).
- Roleplay y escritura detallada ("vivid prosing").
- Capacidades multimodales image-text-to-text (pipeline declarado).
- Multilingüe: inglés, chino, japonés y español.
- Soporte de contextos largos (256k / 1M tokens declarados).
- Posible soporte de tool calling y function calling (no confirmado explícitamente en metadatos; no disponible).
- Compatible con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Generación de ficción y novelas: permite continuar escenas, generar tramas y subtramas coherentes a lo largo de capítulos extensos gracias a su ventana de contexto declarada de 256k-1M tokens, evitando la pérdida de contexto narrativo.
- Escritura creativa profesional: útil para redacción de guiones, relatos cortos, ciencia ficción y cualquier género, con estilos detallados ("vivid writing"), orientado a autores y estudios de contenido.
- Asistente de programación en entornos autoalojados: por su base Qwen3.5 con especialización en código mediante fusión con OmniCoder-Polaris, adecuado para autocompletado, revisión y generación de parches dentro de flujos CI/CD con control total de datos.
- Razonamiento matemático/STEM documentado: puede usarse como asistente para resolver problemas de matemáticas y ciencias, con cadenas de pensamiento extensas para auditoría del procedimiento.
- Aplicaciones multimodal: el pipeline image-text-to-text permite tareas de descripción y razonamiento sobre imágenes (por ejemplo, accesibilidad o catalogación).
- Atención al cliente multilingüe: al soportar español, inglés, chino y japonés, puede enrutar conversaciones en varios idiomas, con contexto sostenido en hilos largos.
- Investigación en técnicas de fusión y destilación: dado el uso de mergekit, SFT+LoRA y destilación de Claude, sirve como referencia experimental para estudios de model merging.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 9B parámetros en bf16 se sitúa aproximadamente en 18-20 GB de VRAM (sin cuantizar), lo que permite ejecución en GPUs de 24 GB y superiores. Para cuantizaciones de 8 bits (~9-10 GB) o 4 bits (~5-6 GB) se requeriría hardware inferior, aunque no se listan cuantizaciones oficiales.
- GPU recomendadas: A100 40/80GB, H100, L40S, RTX 4090 (24 GB) para bf16; RTX 3090/3080 16-24 GB en cuantización.
- Cabe en consumer GPU: sí, en RTX 4090 24GB en bf16 (con cabida justa) o en GPUs de 16 GB utilizando cuantización.
- Opciones de despliegue: transformers (librería declarada); también presumiblemente vLLM, llama.cpp, Ollama y TGI, aunque no se listan cuantizaciones GGUF o adaptaciones oficiales en el repo.
- Latencia y throughput: no disponible.
- Tamaño del repo: 19.3 GB (indica pesos completos en bf16 con safetensors).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Amadeus | 9B (según nombre) | 256k-1M | Apache 2.0 | Gated en HF | Fusión de múltiples Qwen3.5-9B |
| Qwen3.5-9B (oficial, base) | 9B | 256k+ | Apache 2.0 (Qwen) | Público | Modelo base original |
| OmniJev/OneJev1.6-9B | 9B | no disponible | Apache 2.0 (según base) | Público | Uno de los modelos fusionados |
| DavidAU/Qwen3.5-9B-Dystopia-DL-Uncensored-Heretic | 9B | no disponible | no disponible | Público | Modelo fusionado con contenido sin restricciones |

## Limitaciones y advertencias

- El autor no publica resultados de evaluación ni benchmarks verificables; el rendimiento real es desconocido.
- Es una fusión de modelos, varios de ellos con personalizaciones (Dystopia-Uncensored-Heretic) que pueden introducir sesgos y contenido no filtrado; requiere auditoría antes de uso en producción.
- Las etiquetas indican `research` y `experimental`, no un uso listo para producción.
- La longitud de contexto 1M declarada en etiquetas no está verificada empíricamente; el uso real a 1M puede degradar la calidad.
- El acceso está restringido (gated) en Hugging Face; hay que aceptar condiciones para descargar.
- Riesgo de alucinación no evaluado; recomendable aplicar guardarraíles y evaluación específica de dominio.
- No hay cuantizaciones oficiales ni integración documentada con servidores de inferencia (vLLM/Ollama), aunque probablemente compatibles por herencia Qwen.
- La licencia Apache 2.0 permite uso comercial, pero al ser una fusión debe verificarse la compatibilidad de licencias de los modelos base (los Qwen3.5 suelen ser Apache 2.0; otros modelos como Dystopia pueden tener términos específicos no verificados aquí).

## Enlaces

- Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-Amadeus
- Repositorio de modelos base referenciados (no confirmados): https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X , https://huggingface.co/nightmedia/Qwen3.5-9B-USS-Emergent , https://huggingface.co/nightmedia/Qwen3.5-9B-DS9-USS-Defiant , https://huggingface.co/nightmedia/Qwen3.5-9B-OmniCoder-Claude-Polaris , https://huggingface.co/allenai/molmoweb2_9B , https://huggingface.co/DavidAU/Qwen3.5-9B-Dystopia-DL-Uncensored-Heretic , https://huggingface.co/OmniJev/OneJev1.6-9B
