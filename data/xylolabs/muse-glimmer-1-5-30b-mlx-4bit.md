# Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado originalmente por Meta Superintelligence Labs y cuantizado por Xylolabs. El modelo base es un transformer causal denso de aproximadamente 29,6B parámetros que combina un decodificador de lenguaje con un codificador de percepción ViT-G/14 de unos 1,8B parámetros, lo que le permite procesar entradas de texto, imagen y vídeo y generar texto.

La relevancia de esta variante concreta reside en su orientación a despliegue local en Apple Silicon: la cuantización de 4 bits reduce el peso de los checkpoints a 19,514 GB, manteniendo el codificador de visión, el adaptador y las proyecciones en BF16. Según la model card, el modelo está optimizado para flujos agénticos y de programación, con ventana de contexto de 1M+ tokens, razonamiento más conciso y decodificación especulativa para acelerar la inferencia en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador de visión de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 4 bits MLX (group size 64, escalas BF16); existen variantes de 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (19,514 GB en 4 bits) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Muse Glimmer 1.0: un transformer causal denso de 52 capas con dimensión oculta de 6656, patrón de atención [Local, Local, Local, Global] repetido con ventana deslizante de 2048 tokens, atención con compuerta (gated attention) y GQA con 32 cabezas de consulta y 2 de clave/valor (ratio 16:1). La dimensión de cabeza es 128 y el FFN es SwiGLU con dimensión intermedia de 19.968. El codificador de posición es RoPE con θ = 500.000, aplicado solo en las capas locales. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales) y admite hasta 4.096 tokens visuales por imagen.

El entrenamiento combina contenido multimodal de fuentes públicas, datos de terceros e información de productos de Meta, curado por proveedores externos y personal de Meta; el corte de conocimiento es el 28 de febrero de 2026. La versión 1.5 incorpora entrenamiento extendido en contexto largo, destilación con conciencia de cuantización y decodificación especulativa para acelerar la inferencia local. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto en modo conversacional y multimodal (entrada de texto, imagen y vídeo; salida de texto).
- Razonamiento y resolución de tareas de programación de varios pasos, con trazas de razonamiento más cortas que la versión 1.0.
- Uso de herramientas (tool calling) con secuencias de llamadas más concisas.
- Flujos agénticos de larga duración gracias a la ventana de 1M+ tokens.
- Comprensión de imágenes y vídeo mediante el codificador ViT-G/14.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido: la model card menciona etiquetas think en el contexto del modelo base, aunque no se detalla su funcionamiento en esta cuantización.

## Casos de uso

- Asistente de programación local: el modelo puede completar tareas de código multi-archivo y mantener contexto de repositorios extensos gracias a la ventana de 1M+ tokens, ejecutándose en un Mac con 24 GB o más de memoria unificada.
- Agentes autónomos de varios pasos: su soporte de tool calling y su contexto largo permiten encadenar llamadas a APIs y herramientas en flujos de trabajo que duran minutos u horas sin perder el hilo.
- Análisis de documentación técnica con imágenes: al aceptar imágenes y vídeo, puede interpretar diagramas de arquitectura, capturas de pantalla de errores o esquemas junto con texto explicativo.
- Revisión de código asistida por visión: útil para analizar capturas de interfaces, diagramas de flujo o documentación escaneada y generar parches o explicaciones.
- Automatización de soporte técnico con contexto largo: gestiona conversaciones multi-turno con historial extenso y puede consultar herramientas internas mediante function calling.
- Prototipado de aplicaciones multimodales en local: al ser una cuantización de 4 bits en MLX, permite iterar sobre pipelines de visión-lenguaje sin depender de la nube, con un coste de memoria contenido.
- Investigación en agentes de código: su combinación de razonamiento conciso y contexto de 1M+ tokens lo hace adecuado para experimentos de planificación y ejecución de tareas de programación.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo BF16 (medidas en NVIDIA GB10 sobre WikiText-2, chat y texto reservado, en fragmentos de 512 tokens):

| Build | Pesos (GB) | KL media | Top-1 medio | Verificación de 7 prompts |
|---|---:|---:|---:|---:|
| MLX 3-bit | 16,033 | 0,124522 | 87,11% | 7/7 |
| **MLX 4-bit (este repo)** | 19,514 | 0,036091 | 93,13% | 7/7 |
| MLX 6-bit | 26,478 | 0,004168 | 97,79% | 7/7 |
| MLX 8-bit | 33,441 | 0,001223 | 98,26% | 7/7 |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantización.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 19,5 GB solo para los pesos en 4 bits; con overhead de ejecución se recomienda Apple Silicon con 24 GB o más de memoria unificada, según la model card.
- GPU recomendadas: Apple Silicon (M-series) con 24 GB+ de memoria unificada; la evaluación de precisión se realizó en NVIDIA GB10, pero el formato MLX está orientado a Apple Silicon.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon de gama alta con 24 GB o más; no está pensado para GPUs NVIDIA de consumo en formato MLX.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando `python -m mlx_vlm.generate`); el ecosistema MLX es el soporte principal.
- Latencia y throughput: no disponibles en la información proporcionada; la model card menciona decodificación especulativa y destilación con conciencia de cuantización para acelerar la inferencia local, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-4bit | ~29,6B | 1M+ | Apache-2.0 | MLX 4-bit | Este repo; 19,5 GB |
| Muse-Glimmer-1.5-30B-MLX-3bit | ~29,6B | 1M+ | Apache-2.0 | MLX 3-bit | 16,0 GB; KL 0,1245 |
| Muse-Glimmer-1.5-30B-MLX-6bit | ~29,6B | 1M+ | Apache-2.0 | MLX 6-bit | 26,5 GB; KL 0,0042 |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | Apache-2.0 | Safetensors BF16 | Modelo base sin cuantizar |

No se dispone en la información proporcionada de comparativas con modelos de otras familias (por ejemplo, otros modelos multimodales de tamaño similar); por tanto, la comparación se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; al entrenarse con datos de productos de Meta y fuentes públicas, es previsible que herede sesgos de esas fuentes, pero no hay documentación específica.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento largo.
- Limitaciones de contexto o idioma: el contexto es de 1M+ tokens, pero no se especifican idiomas soportados ni su calidad relativa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card incluye un archivo USAGE_POLICY.md que conviene revisar antes de producción.
- Caveats de producción: esta es una cuantización de 4 bits con pérdida de fidelidad respecto a BF16 (KL media 0,036091, top-1 93,13%); para tareas sensibles a la precisión puede ser preferible la variante de 6 u 8 bits. El soporte nativo de Muse Glimmer 1.5 en motores upstream es temporalmente limitado según la model card, y el formato MLX restringe el despliegue a entornos Apple.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Variante 3-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper adicional citado en los tags: https://arxiv.org/abs/2609.19969
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
