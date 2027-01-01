# zooai/zen6-nano-2b-mlx

## Resumen
Zen 6 Nano 2B — MLX 4-bit es la edición Zoo Labs de un modelo de lenguaje multimodal denso de 2.000 millones de parámetros perteneciente a la familia Zen 6, desarrollado por Hanzo AI, Inc. y distribuido por la Zoo Labs Foundation (organización sin ánimo de lucro 501(c)(3)) bajo el identificador `zooai/zen6-nano-2b-mlx`. Es un fine-tune derivado del checkpoint canónico `zenlm/zen6-nano-2b-mlx`, requantizado desde BF16 a MLX affine 4-bit con `group_size=64`, lo que reduce el peso a 1,84 GB en un único archivo `.safetensors`.

El modelo está pensado para ejecución en dispositivo (edge) sobre Apple Silicon mediante la librería MLX. Combina texto y visión en una arquitectura híbrida Gated DeltaNet Transformer de 24 capas y 2.048 de dimensión oculta, con una ventana de contexto declarada de hasta 262.144 tokens. Licenciado bajo Apache 2.0, resulta relevante ahora por su combinación de tamaño compacto, contexto largo y soporte multimodal en un ecosistema de inferencia local con Apple MLX.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 6 Nano 2B Multimodal Hybrid Gated DeltaNet Transformer |
| Parametros totales | 2B (denso, multimodal texto + visión) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 262.144 tokens |
| Tipos de cuantizacion | Apple MLX affine 4-bit (`group_size=64`) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit, 1 archivo, 1,84 GB) |

Otros datos: 24 capas, dimensión oculta 2.048. Modelo base `zenlm/zen6-nano-2b-mlx` (relación finetune).

## Arquitectura y entrenamiento
La arquitectura descrita es un Transformer híbrido multimodal con atención Gated DeltaNet, de 24 capas y dimensión oculta 2.048, con 2B parámetros densos y modalidad texto + visión. El checkpoint aquí distribuido es un fine-tune de `zenlm/zen6-nano-2b-mlx` requantizado a MLX affine 4-bit con `group_size=64`, partiendo de un checkpoint BF16 de 16 bits.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones específicas de decodificación (decodificación especulativa, atención lineal, etc.) más allá de la propia atención Gated DeltaNet descrita en la arquitectura.

## Capacidades
- Generación de texto en modalidad conversacional (`text-generation`, `conversational`).
- Capacidades multimodales texto + visión según la especificación de arquitectura (2B dense multimodal).
- Soporte multilingüe con inglés y chino como idiomas declarados, más etiqueta `multilingual`.
- Ventana de contexto larga (hasta 262.144 tokens declarados).
- Ejecución local con Apple MLX y `mlx-lm`/`hanzo-engine`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso
- Asistentes conversacionales en dispositivo Apple Silicon: gracias al formato MLX 4-bit (1,84 GB) puede ejecutarse en portátiles Mac con memoria unificada moderada y gestionar conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens).
- Análisis de documentos largos con contexto extendido: resumen y preguntas sobre textos extensos aprovechando la ventana de 262K tokens para ingerir manuales o informes completos en una sola pasada.
- Procesamiento multimodal de texto e imagen: clasificación, descripción y QA sobre imágenes en aplicaciones locales sin enviar datos a la nube, apoyándose en la especificación multimodal del modelo.
- Investigación descentralizada (DeSci): la edición Zoo Labs está orientada a investigación colectiva y evolución federada sobre `zoo.network`, siendo útil para experimentos reproducibles en local.
- Generación de código asistida en local: el ejemplo de la model card muestra generación de funciones Python; encaja en editores locales con MLX.
- Prototipado rápido con `hanzo-engine serve` o `mlx_lm.generate`: puesta en marcha inmediata en entornos de desarrollo Mac para validar ideas sin infraestructura GPU dedicada.
- Aplicaciones multilingües inglés–chino: soporte declarado de ambos idiomas para tareas de traducción, resumen o chat bilingüe en edge.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada: el repo ocupa 1,84 GB en 4-bit MLX; se requiere memoria unificada suficiente para los pesos más overhead de inferencia (no se especifica el mínimo exacto).
- GPU recomendadas: Apple Silicon (MLX está optimizado para chips de Apple); no se detallan modelos concretos como M1/M2/M3.
- Compatibilidad con GPU consumer NVIDIA (RTX 4090, etc.): no disponible (formato MLX orientado a Apple Silicon).
- Despliegue: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine serve`; vLLM, llama.cpp, Ollama o TGI no se mencionan para este checkpoint (el autor remite a la versión GGUF ternaria Zen 6 Mini 2B para otros formatos).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|
| zooai/zen6-nano-2b-mlx | 2B denso | 262.144 | Apache 2.0 | MLX 4-bit, safetensors |
| zenlm/zen6-nano-2b-mlx (canónico) | 2B denso | 262.144 | Apache 2.0 | MLX, checkpoint base |
| Zen 6 Mini 2B (zenlm/zen6-nano-2b) | 2B | no disponible | Apache 2.0 (según referencia) | GGUF ternario |

Los tres modelos comparten familia y tamaño; la diferencia principal es el formato de cuantización (MLX 4-bit frente a GGUF ternario). No se dispone de datos de benchmarks para comparar rendimiento con otras alternativas de 2B.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a modelos de 2B; no se han publicado evaluaciones fiables de fidelidad.
- Limitación de idioma: solo inglés y chino declarados explícitamente; el castellano no figura como idioma soportado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el NOTICE del repositorio para atribuciones de terceros.
- Restricción de plataforma: los pesos MLX están orientados a Apple Silicon; no son directamente utilizables en GPUs NVIDIA sin conversión.
- Contexto de 262.144 tokens: es un máximo declarado; no hay validación pública de degradación de calidad a longitudes extremas.
- Recuento de parámetros sin verificar según metadatos; no deben inferirse tamaños de pesos ni VRAM adicionales a partir de él más allá del repo (1,84 GB).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/zooai/zen6-nano-2b-mlx
- Modelo base canónico: https://huggingface.co/zenlm/zen6-nano-2b-mlx
- Zen 6 Mini 2B (GGUF ternario): https://huggingface.co/zenlm/zen6-nano-2b
- Licencia: https://huggingface.co/zenlm/zen6-nano-2b-mlx/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen6-nano-2b-mlx/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
