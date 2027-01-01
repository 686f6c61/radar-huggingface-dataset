# zeekay/zen6-mlx

## Resumen

Zen 6 27B MLX (edición de investigación de Zach Kelling, `zeekay/zen6-mlx`) es la variante para Apple Silicon del modelo denso Zen 6 27B, desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Se distribuye como un finetune cuantizado en formato MLX (safetensors) a partir del repositorio canónico `zenlm/zen6-mlx`, pensado para ejecutarse sobre memoria unificada de chips Apple con `mlx-lm` o el motor `hanzo-engine`.

El modelo emplea una arquitectura transformer densa de 64 capas y dimensión oculta 5.120, con una ventana de contexto de 262.144 tokens, lo que lo sitúa en la gama de contexto largo. Su relevancia práctica radica en que ofrece una ventana de 256K tokens en un paquete cuantizado de unos 19 GB, apto para equipos Apple Silicon con memoria unificada considerable, y con licencia Apache 2.0 que permite uso comercial.

La ficha se basa exclusivamente en la información pública del repositorio; no se han publicado resultados de benchmarks ni datos de entrenamiento detallados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas, hidden size 5.120, 262.144 posiciones máximas |
| Parámetros totales | 27B (según denominación del modelo; recuento no verificado en la información disponible) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | MLX affine mixta (`group_size=64`): 384 módulos en 4-bit y 114 módulos en capas 40–63 en 8-bit |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1.847 tensores en 4 shards, 18.939.374.677 bytes |

## Arquitectura y entrenamiento

Zen 6 27B es un transformer denso de 64 capas con dimensión oculta de 5.120 y ventana máxima de 262.144 tokens. La variante MLX aplica cuantización affine mixta con `group_size=64`: los módulos de las capas 0–39 se cuantizan a 4-bit (384 módulos) y 114 módulos de las capas 40–63 se mantienen a 8-bit, una decisión típica para preservar precisión en las capas superiores del modelo.

El repositorio `zeekay/zen6-mlx` es un finetune derivado del modelo canónico `zenlm/zen6-mlx`, a su vez cuantizado desde los pesos originales de Zen 6 27B de Hanzo AI y Zoo Labs Foundation. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Existen ediciones complementarias para NVIDIA (NVFP4/FP8, `zenlm/zen6`) y en formato GGUF ternario (`zenlm/zen6-gguf`).

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Pipeline declarado como `text-generation`; no se documentan capacidades específicas de razonamiento, código o matemáticas más allá de la generación de texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de visión, audio o modo «thinking»: no disponibles.
- Inferencia nativa en Apple Silicon mediante `mlx-lm` y `hanzo-engine`.

## Casos de uso

- Análisis de documentos extensos en local: con 262.144 tokens de contexto, el modelo puede procesar informes, contratos o bases de código completas en una sola pasada sobre un Mac con memoria unificada amplia.
- Asistentes conversacionales multi-turno: la ventana de contexto permite mantener historiales largos sin truncado agresivo, útil en soporte técnico o tutoría.
- Generación de texto en flujos de trabajo de desarrollo local: integrable con `mlx-lm.generate` para autocompletado, resúmenes y redacción dentro de herramientas de desarrollo en macOS.
- Prototipado de aplicaciones multilingües en inglés y chino: el modelo cubre ambos idiomas según la model card, útil para pruebas de traducción y generación bilingüe.
- Investigación sobre cuantización mixta: la combinación 4-bit/8-bit por capas sirve como caso de estudio para medir el impacto de la precisión en capas superiores en modelos densos de 27B.
- Despliegue privado sin GPU dedicada: mediante `hanzo-engine serve`, se puede exponer una API local en un Mac Studio o MacBook Pro de gama alta sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 18.939.374.677 bytes (unos 17,6 GiB) en 4 shards safetensors MLX.
- VRAM equivalente: al ejecutarse sobre memoria unificada de Apple Silicon, se requiere al menos el tamaño de pesos más overhead de KV cache; para contexto de 256K la KV cache añade varios GiB adicionales, por lo que se recomienda 64 GB o más de memoria unificada para aprovechar el contexto completo.
- GPU recomendadas: chips Apple Silicon (M2 Pro/Max/Ultra, M3 Pro/Max, M4 Pro/Max). Este formato MLX no está pensado para GPU NVIDIA o AMD; para NVIDIA existen las ediciones `zenlm/zen6` (NVFP4/FP8) y `zenlm/zen6-gguf` (ternario GGUF).
- ¿Cabe en GPU consumer? Sí en Apple Silicon de gama alta; no aplica a GPUs consumer NVIDIA/AMD porque el formato es MLX. Una RTX 4090 de 24 GB no puede ejecutar este formato.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine serve`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zeekay/zen6-mlx` (este) | 27B denso | 262.144 | MLX safetensors (4-bit/8-bit mixto) | Apache 2.0 | Hugging Face, MLX |
| `zenlm/zen6` | 27B denso | 262.144 | NVFP4/FP8 | Apache 2.0 | Hugging Face (edición NVIDIA) |
| `zenlm/zen6-gguf` | 27B denso | 262.144 | GGUF ternario | Apache 2.0 | Hugging Face (edición GGUF) |
| `zenlm/zen6-mlx` | 27B denso | 262.144 | MLX safetensors | Apache 2.0 | Hugging Face (canónico) |

Los tres modelos comparten arquitectura base; la diferencia es el formato de cuantización y la plataforma de destino. No se dispone de datos comparativos de rendimiento con modelos de otros fabricantes.

## Limitaciones y advertencias

- Recuento de parámetros sin verificar: la información disponible advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Sin benchmarks publicados: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que el rendimiento debe validarse empíricamente.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos sobre mitigaciones aplicadas.
- Idiomas: la model card solo declara inglés, chino y «multilingüe»; el soporte real en otros idiomas no está documentado.
- Licencia Apache 2.0: permite uso comercial con atribución; revisar el archivo NOTICE para atribuciones de terceros.
- Formato MLX: no ejecutable directamente en GPU NVIDIA o AMD; es necesario usar las ediciones alternativas del repositorio canónico.
- Edición de investigación: se trata de un fork personal de investigación («Zach Kelling Research Edition»), no del lanzamiento oficial, por lo que puede no recibir mantenimiento.
- Contexto de 256K en local: requiere memoria unificada elevada; en equipos con menos de 64 GB puede ser necesario reducir la ventana efectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zeekay/zen6-mlx
- Modelo base canónico: https://huggingface.co/zenlm/zen6-mlx
- Edición NVIDIA: https://huggingface.co/zenlm/zen6
- Edición GGUF ternaria: https://huggingface.co/zenlm/zen6-gguf
- SHA256SUMS: https://huggingface.co/zenlm/zen6-mlx/raw/main/SHA256SUMS
- NOTICE: https://huggingface.co/zenlm/zen6-mlx/raw/main/NOTICE
- Licencia: https://huggingface.co/zenlm/zen6-mlx/raw/main/LICENSE
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
- Blog de Zach Kelling: https://blog.zeekay.io
- Sitio de Zach Kelling: https://zeekay.io
