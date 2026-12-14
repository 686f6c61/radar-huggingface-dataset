# Xylolabs/gemma-4-31B-it-MLX-6bit

## Resumen

Xylolabs/gemma-4-31B-it-MLX-6bit es una cuantización a 6 bits de los pesos de google/gemma-4-31B-it, el modelo denso de 31.000 millones de parámetros de la familia Gemma 4 de Google DeepMind. La conversión la firma Xylolabs, que aplica un pipeline propio de cuantización (OBS con reconstrucción por bloques) sobre los pesos originales en BF16 y los empaqueta en formato MLX para su uso con la librería `mlx-lm` en Apple Silicon. El repositorio ocupa 25,0 GB y omite la torre de visión del modelo base, por lo que la variante resultante es solo de texto.

El modelo base es un transformer denso con atención híbrida (ventana deslizante local intercalada con atención global completa), ventana de contexto de hasta 256K tokens, soporte multilingüe en más de 140 idiomas y modos de razonamiento configurables. La familia Gemma 4 combina variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B) y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha concreta es práctica: permite ejecutar un modelo de 31B con una degradación mínima respecto a BF16 en equipos Apple con memoria unificada de 48 GB o más. Según las mediciones del autor, la cuantización a 6 bits mantiene un 97,676 % de coincidencia top-1 con BF16 y una divergencia KL de 0,007726 sobre la plantilla de chat, muy por encima de la variante de 4 bits (92,135 % top-1, KL 0,061549).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window local + atención global completa); multimodal en el modelo base, torre de visión omitida en esta conversión |
| Parametros totales | 31B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; 96K recomendados por el autor para esta variante de 6 bits en 48 GB de memoria unificada |
| Tipos de cuantizacion | 6 bits (esta variante); el autor publica también 3, 4 y 8 bits |
| Idiomas soportados | Más de 140 idiomas en el modelo base; no se detalla lista en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso que intercala capas de atención local con ventana deslizante y capas de atención global completa, de modo que la última capa siempre es global. Esta combinación reduce el coste de atención en contextos largos sin perder alcance global. El modelo base es multimodal (texto, imagen, vídeo y audio en las variantes pequeñas), pero esta conversión de Xylolabs elimina explícitamente la torre de visión y conserva solo los pesos de texto.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base en la información proporcionada. La model card original menciona modos de razonamiento configurables, soporte nativo del rol `system` y capacidades mejoradas de código y agentes, pero no detalla el proceso de entrenamiento. La innovación técnica de esta ficha concreta es el pipeline de cuantización: OBS (Optimal Brain Surgeon) combinado con reconstrucción por bloques, que según el autor preserva mejor la fidelidad que una cuantización ingenua a 6 bits.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat propia.
- Razonamiento con modos de pensamiento configurables (etiquetas think en el modelo base).
- Generación de código y tareas de programación, con mejoras notables en benchmarks de coding según la model card del modelo base.
- Capacidades agénticas y function calling nativo en el modelo base.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingüe en más de 140 idiomas.
- Solo texto en esta variante: la torre de visión ha sido omitida, por lo que no procesa imágenes, vídeo ni audio.

## Casos de uso

- Asistente de código local en Mac: con 24,9 GB de pesos y 96K de contexto en 48 GB de memoria unificada, se puede ejecutar un modelo de 31B para autocompletado, refactorización y explicación de código sin salir del portátil o del estudio.
- Atención al cliente con contexto largo: la ventana de hasta 96K tokens en esta variante permite arrastrar historiales extensos y documentación de producto en una sola conversación.
- Procesamiento de documentos largos en local: resúmenes y extracción de información sobre contratos, informes o expedientes que caben en decenas de miles de tokens, con la ventaja de privacidad de no enviar datos a la nube.
- Agentes autónomos con tool calling: el modelo base soporta function calling nativo, lo que permite orquestar herramientas y flujos multi-paso desde `mlx-lm` en un equipo Apple.
- Desarrollo y prototipado en macOS: integración directa con `mlx-lm` (versión 0.32.2) mediante `mlx_lm.generate` y `mlx_lm.chat`, útil para iterar rápido sin GPU dedicada.
- Traducción y generación multilingüe: cobertura de más de 140 idiomas heredada del modelo base, adecuada para contenidos en castellano y otras lenguas europeas.
- Evaluación de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, lo que lo convierte en una referencia para comparar el impacto de 3, 4, 6 y 8 bits sobre la fidelidad.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a BF16 medidas en una NVIDIA H200 con `mlx-lm`, sobre WikiText-2, chat y texto reservado:

| Cuantización | Tamaño | KL plantilla de chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| MLX 8-bit | 32,617 GB | 0,003032 | 98,360 % | 7/7 |
| MLX 6-bit (esta ficha) | 24,943 GB | 0,007726 | 97,676 % | 7/7 |
| MLX 4-bit | 17,974 GB | 0,061549 | 92,135 % | 7/7 |
| MLX 3-bit | 14,726 GB | 0,215754 | 84,779 % | 7/7 |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria: 24,943 GB de pesos; el autor recomienda 48 GB de memoria unificada para usar esta variante con 96K de contexto.
- Hardware objetivo: Apple Silicon con memoria unificada. El autor cita Mac Studio M5 Max de 40 núcleos de GPU con 48 GB como configuración de referencia.
- ¿Cabe en GPU de consumo? No en el sentido habitual: requiere memoria unificada de Apple o GPU con al menos ~25 GB libres para los pesos, más margen para KV cache. En una RTX 4090 (24 GB) no cabe con holgura.
- Alternativas por memoria: 3 bits (14,7 GB) para Mac de 24 GB; 4 bits (18,0 GB) para 36 GB con 73K de contexto; 8 bits (32,6 GB) para 64-512 GB con 128K-256K de contexto.
- Despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate` y `mlx_lm.chat`. No es compatible directamente con vLLM, llama.cpp, Ollama o TGI al estar en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs gemma-4-31B-it MLX 6-bit | 31B | 96K (recomendado) | MLX | Apache 2.0 | 97,676 % top-1 vs BF16; solo texto |
| Xylolabs gemma-4-31B-it MLX 4-bit | 31B | 73K (recomendado) | MLX | Apache 2.0 | 18,0 GB; 92,135 % top-1 vs BF16 |
| Xylolabs gemma-4-31B-it MLX 8-bit | 31B | 128K-256K | MLX | Apache 2.0 | 32,6 GB; 98,360 % top-1 vs BF16 |
| google/gemma-4-31B-it (BF16) | 31B | 256K | safetensors | Apache 2.0 | Modelo base de referencia, multimodal |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión fue omitida, por lo que no procesa imágenes, vídeo ni audio aunque el modelo base sí lo haga.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta conversión.
- La cuantización a 6 bits introduce una divergencia medible frente a BF16 (KL 0,007726, top-1 97,676 %); para tareas sensibles a la fidelidad exacta conviene valorar la variante de 8 bits.
- El contexto recomendado por el autor para esta variante es 96K, no los 256K del modelo base; superarlo puede degradar el rendimiento o agotar la memoria.
- Dependencia de `mlx-lm==0.32.2` y de hardware Apple Silicon; no es portable a ecosistemas CUDA sin reconversión.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar el NOTICE del repositorio y la licencia del modelo base de Google.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Recuento de parámetros no verificado: el tamaño de 31B proviene del nombre del modelo base y no de un recuento independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en DeepMind: https://deepmind.google/models/gemma/
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
