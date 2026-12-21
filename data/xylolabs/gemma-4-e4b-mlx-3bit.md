# Xylolabs/gemma-4-E4B-MLX-3bit

## Resumen

`Xylolabs/gemma-4-E4B-MLX-3bit` es una cuantización de 3 bits en formato MLX del modelo `google/gemma-4-E4B`, desarrollado por Google DeepMind y convertido por Xylolabs mediante una técnica de cuantización OBS/GPTQ con asignación de precisión por capas. El modelo base pertenece a la familia Gemma 4, que incluye variantes densas y de mezcla de expertos (MoE) en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal de texto, imagen, vídeo y audio en los modelos pequeños.

El propósito de esta variante es reducir el peso del modelo a 3,715 GB para permitir su ejecución en memoria limitada dentro del ecosistema Apple Silicon mediante `mlx-lm`, manteniendo una fidelidad razonable frente a la referencia BF16. La cuantización no es uniforme: las capas más sensibles conservan 6 u 8 bits, mientras que las proyecciones MLP de mayor tamaño se comprimen a 3 bits, lo que permite un equilibrio entre tamaño y calidad.

Es relevante ahora porque Gemma 4 incorpora ventana de contexto de 128K tokens en los modelos pequeños, soporte nativo de rol `system`, modos de razonamiento configurables y capacidad de llamada a funciones, lo que lo convierte en candidato para despliegue local en portátiles y dispositivos con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Gemma 4 (familia con variantes densas y MoE; no se especifica la arquitectura exacta de E4B en la información disponible) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (según la documentación de Gemma 4 para modelos pequeños) |
| Tipos de cuantizacion | 3-bit, 4-bit, 6-bit y 8-bit (esta variante es 3-bit con precisión mixta por capas) |
| Idiomas soportados | Más de 140 idiomas según la documentación de Gemma 4 |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B` es un modelo multimodal de Google DeepMind que procesa texto, imagen, vídeo y audio (el audio está soportado nativamente en E2B, E4B y 12B) y genera texto. La familia Gemma 4 combina arquitecturas densas y MoE, con ventana de contexto de 128K en los modelos pequeños y 256K en los medianos. El modelo incorpora modos de razonamiento configurables (etiquetas think), soporte nativo del rol `system` y capacidades mejoradas de codificación y agentes con llamada a funciones nativa.

La variante de Xylolabs aplica cuantización OBS/GPTQ con un mapa de precisión por capas: `embed_tokens` y `lm_head` en 6 bits con `group_size=128`; `embed_tokens_per_layer` en 3 bits con `group_size=128`; proyecciones por capa (`per_layer_model_projection`, `per_layer_input_gate`, `per_layer_projection`) en 8 bits con `group_size=64`; proyecciones de atención (`q, k, v, o`) en 6 bits con `group_size=64`; `mlp.down_proj` en 4 bits con `group_size=128`; `mlp.gate_proj` y `mlp.up_proj` en 3 bits con `group_size=128`; y los pesos de `RMSNorm` y `layer_scalar` en BF16. La cuantización usa recorte L2-MSE y ALS, con una reducción declarada del 29,6% en MSE para `embed_tokens_per_layer`. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto con modos de razonamiento configurables (etiquetas think).
- Procesamiento multimodal: texto, imagen con soporte de relación de aspecto y resolución variable, vídeo y audio (audio nativo en E2B, E4B y 12B).
- Generación de código y razonamiento matemático, con mejoras declaradas en benchmarks de codificación.
- Llamada a funciones nativa (function calling) y soporte para agentes autónomos y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidades de razonamiento extendido mediante modos de pensamiento configurables.

## Casos de uso

- Asistente local en portátil Apple Silicon: con 3,715 GB de pesos en 3 bits y ventana de 128K tokens, el modelo puede ejecutarse íntegramente en memoria unificada de un MacBook con 16 GB o más, gestionando conversaciones largas sin conexión a la nube.
- Atención al cliente automatizada: el soporte nativo del rol `system` y la ventana de 128K permiten mantener instrucciones de negocio persistentes y conversaciones multi-turno con historial extenso.
- Generación de código en pipelines de desarrollo: el soporte de function calling y las mejoras en benchmarks de codificación lo hacen adecuado para asistentes de programación integrados en editores o scripts de automatización.
- Agentes autónomos de múltiples pasos: la llamada a funciones nativa y el razonamiento configurable permiten construir agentes que planifican, invocan herramientas y verifican resultados en entornos locales.
- Procesamiento de documentos con imagen y audio: al aceptar imagen, vídeo y audio, puede usarse para extraer información de capturas, transcribir audio o analizar vídeo en flujos de trabajo offline.
- Análisis de documentos multilingües: con más de 140 idiomas, es adecuado para resúmenes, traducción y extracción de información en entornos con diversidad lingüística.
- Prototipado de investigación en MLX: al estar en formato MLX con métricas de fidelidad publicadas (KL y top-1 frente a BF16), sirve para experimentar con cuantización de bajo bit en Apple Silicon sin salir del ecosistema local.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la cuantización frente a la referencia BF16 en `mlx-lm` (WikiText-2 con 80×512 y prosa reservada con 40×512), no benchmarks de tareas como MMLU o HumanEval.

| Cuantización | Tamaño (GB) | KL WikiText-2 | top-1 WikiText-2 | KL prosa reservada | top-1 prosa reservada | Verificación de respuesta |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta variante) | 3,715 | 0,126246 | 84,71% | 0,106294 | 85,57% | 7/7 |
| Xylolabs MLX 4-bit | 5,282 | 0,029642 | 92,34% | 0,023972 | 93,23% | 7/7 |
| Xylolabs MLX 6-bit | 6,400 | 0,008834 | 95,50% | 0,007882 | 95,87% | 7/7 |
| Xylolabs MLX 8-bit | 7,930 | 0,007998 | 95,64% | 0,007503 | 95,92% | no disponible |

La variante 3-bit sacrifica aproximadamente 10 puntos porcentuales de acuerdo top-1 frente a la de 8 bits a cambio de reducir el tamaño a menos de la mitad. La verificación de respuesta con decodificación greedy es de 7/7 en las variantes de 3, 4 y 6 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 3,715 GB solo para los pesos en 3 bits; en la práctica se necesita margen para la caché KV y activaciones, por lo que se recomienda un mínimo de 6-8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada (M1, M2, M3, M4 en configuraciones de 8 GB o más); no está pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama consumer; no aplica a RTX 4090 ni similares sin conversión previa a otro formato.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model Xylolabs/gemma-4-E4B-MLX-3bit --prompt "Hello"`), con guía adicional en el Model Zoo de Xylolabs.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño en disco | Cuantización | KL WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Xylolabs gemma-4-E4B MLX 3-bit | 3,715 GB | 3-bit mixta | 0,126246 | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-E4B MLX 4-bit | 5,282 GB | 4-bit mixta | 0,029642 | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-E4B MLX 6-bit | 6,400 GB | 6-bit mixta | 0,008834 | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-E4B MLX 8-bit | 7,930 GB | 8-bit mixta | 0,007998 | Apache 2.0 | Hugging Face |

No se dispone de datos de comparación con modelos de otros autores o familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada notablemente la fidelidad: el acuerdo top-1 cae al 84,71% en WikiText-2 frente al 95,64% de la variante de 8 bits, con un KL de 0,126246, más de 15 veces superior al de 8 bits.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente usable en GPUs NVIDIA ni en servidores x86 sin conversión previa.
- No hay datos publicados sobre sesgos del modelo base en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación para esta cuantización; la degradación de fidelidad en 3 bits puede aumentar los errores en tareas sensibles.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la licencia de Gemma 4 enlazada por el autor para confirmar compatibilidad en el modelo base.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- El modelo está pensado para memoria limitada; en producción con requisitos de precisión alta se recomienda evaluar las variantes de 4, 6 u 8 bits.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-3bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
