# zenlm/zen6-nano-4b-mlx

## Resumen

Zen 6 Nano 4B MLX 4-bit es una cuantización de 4 bits en formato Apple MLX del modelo multimodal denso Zen 6 Nano 4B, desarrollado por Hanzo AI, Inc. (San Francisco) en colaboración con la Zoo Labs Foundation. El modelo original es un transformer híbrido con Gated DeltaNet de 4.000 millones de parámetros densos que procesa texto y visión, con una ventana de contexto de hasta 262.144 tokens.

Esta variante está cuantizada desde el checkpoint canónico en BF16 a MLX affine 4-bit con `group_size=64`, ocupando 4,19 GB repartidos en dos shards de safetensors. Su propósito es facilitar la inferencia en dispositivos con Apple Silicon (Mac con memoria unificada), lo que permite ejecutar un modelo de 4B con contexto muy largo en hardware de consumo.

Es relevante porque combina tres características poco habituales en modelos de su tamaño: contexto de 262K tokens, capacidades multimodales (texto y visión) y una huella de pesos inferior a 5 GB en cuantización de 4 bits, publicada bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 6 Nano 4B Multimodal Hybrid Gated DeltaNet Transformer |
| Parametros totales | 4B denso (texto + visión) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 262.144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`) |
| Idiomas soportados | inglés, chino y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (2 shards, 4,19 GB; repo de 13,6 GB) |

Datos adicionales de arquitectura: 32 capas, tamaño oculto de 2.560.

## Arquitectura y entrenamiento

Zen 6 Nano 4B emplea una arquitectura híbrida denominada Multimodal Hybrid Gated DeltaNet Transformer, que combina mecanismos de atención con capas Gated DeltaNet (una familia de modelos de espacio de estado con compuertas). Cuenta con 32 capas y un tamaño oculto de 2.560, con un total de 4B parámetros densos, y procesa tanto texto como visión. La ventana de contexto alcanza los 262.144 tokens.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o similar. Esta variante concreta es una cuantización post-entrenamiento del checkpoint BF16 original (`zenlm/zen6-nano-4b`) realizada con MLX en precisión affine 4-bit y `group_size=64`.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Procesamiento multimodal: texto y visión (según la model card, modelo multimodal de texto y visión).
- Ventana de contexto muy extendida, de hasta 262.144 tokens, apta para documentos largos y conversaciones multi-turno extensas.
- Soporte multilingüe con inglés y chino como idiomas declarados, más cobertura multilingüe general.
- Ejecución local en Apple Silicon mediante `mlx-lm` y `hanzo-engine`.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de 4B con contexto de 262K tokens directamente en un portátil con Apple Silicon, sin enviar datos a la nube, aprovechando la memoria unificada y los 4,19 GB de pesos.
- Análisis de documentos extensos: resumir, extraer información o responder preguntas sobre contratos, informes o bases de código que ocupen cientos de miles de tokens gracias a la ventana de 262.144 tokens.
- Procesamiento de imágenes con preguntas en lenguaje natural: descripción de capturas, extracción de texto de imágenes o clasificación visual básica combinada con generación de texto.
- Chatbot de atención al cliente en inglés o chino: conversaciones multi-turno con historial largo, desplegado on-device o en un servidor con Apple Silicon.
- Prototipado de aplicaciones de IA en local: desarrollo iterativo con `mlx-lm` o `hanzo-engine` sin necesidad de GPU dedicada, útil para pruebas de concepto y demos.
- Traducción y asistencia bilingüe inglés-chino: tareas de traducción, reescritura o generación en ambos idiomas dentro de flujos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos en MLX 4-bit ocupan 4,19 GB; con overhead de KV cache y activaciones, se recomienda al menos 8 GB de memoria unificada para contexto moderado, y bastante más para aprovechar los 262K tokens de contexto.
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y superiores). No está pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en equipos de consumo con Apple Silicon: MacBook Air/Pro con al menos 8-16 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine serve`. Para GGUF ternario del modelo base, la model card remite a `zenlm/zen6-nano-4b`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Zen 6 Nano 4B MLX 4-bit | 4B denso | 262.144 tokens | Texto + visión | Apache-2.0 | MLX (Apple Silicon) |
| Zen 6 Nano 4B (base) | 4B denso | 262.144 tokens | Texto + visión | Apache-2.0 | GGUF ternario / BF16 |
| Alternativas de 4B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información suministrada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; como todo modelo entrenado con datos web, puede reflejar sesgos presentes en sus datos, pero no se detallan.
- Riesgo de alucinación no evaluado: no hay benchmarks ni métricas publicadas.
- Idiomas declarados limitados a inglés, chino y multilingüe genérico; el rendimiento en castellano no está verificado.
- La cuantización 4-bit puede degradar la precisión respecto al checkpoint BF16 original; no se han publicado evaluaciones comparativas.
- Restricción de plataforma: al estar en formato MLX, no se ejecuta directamente en GPUs NVIDIA ni en la mayoría de entornos CUDA; requiere Apple Silicon o conversión adicional.
- Para uso comercial, la licencia Apache-2.0 lo permite, pero conviene revisar el archivo NOTICE por atribuciones de terceros.
- Uso en producción: no hay datos de latencia, throughput ni estabilidad publicados; el recuento de parámetros figura como no verificado en los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6-nano-4b-mlx
- Modelo base: https://huggingface.co/zenlm/zen6-nano-4b
- Licencia: https://huggingface.co/zenlm/zen6-nano-4b-mlx/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen6-nano-4b-mlx/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
