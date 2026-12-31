# zenlm/zen1

## Resumen

Zen 1 (7B) es un modelo de lenguaje denso de 7.000 millones de parámetros publicado por Hanzo AI, Inc. y la Zoo Labs Foundation bajo el identificador `zenlm/zen1`. No es un entrenamiento desde cero: se trata de una cuantización en formato Apple MLX 4-bit del checkpoint canónico `Qwen/Qwen2-7B-Instruct` de Alibaba, con `group_size=64` y un peso total de 5,85 GB repartido en 4 shards `.safetensors`.

El modelo se distribuye con licencia Apache 2.0 y hereda la arquitectura `Qwen2ForCausalLM` (28 capas, dimensión oculta de 3.584, ventana de contexto de 32.768 tokens). Su propuesta de valor es práctica: ofrecer una versión lista para ejecutar en Apple Silicon (chips M1/M2/M3/M4) mediante `mlx-lm` o el motor `hanzo-engine`, reduciendo el peso de ~15 GB en BF16 a 5,85 GB sin salir del ecosistema MLX.

Es relevante ahora porque el ecosistema MLX de Apple ha madurado lo suficiente como para servir modelos conversacionales de 7B en local con cuantización de 4 bits, y porque Zen 1 se presenta como la primera generación de una familia ("Zen family") con atribución explícita al modelo base upstream. El repositorio acumula 542 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (`Qwen2ForCausalLM`) |
| Parametros totales | 7B (denso) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`); checkpoint base en BF16 16-bit |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` en 4 shards (formato MLX); tamano de repo 33,6 GB |
| Capas / dimension oculta | 28 capas / 3.584 |
| Huella de pesos (4-bit) | 5,85 GB |
| Modelo base | `Qwen/Qwen2-7B-Instruct` |
| Libreria | `mlx` |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

Zen 1 no aporta un entrenamiento propio documentado: la model card describe explícitamente una cuantización del checkpoint `Qwen/Qwen2-7B-Instruct` desde su versión canónica en BF16 a MLX 4-bit con `group_size=64`. La arquitectura subyacente es la de Qwen2, un transformer decoder-only denso con 28 capas, dimensión oculta de 3.584, atención con RoPE y ventana de contexto de 32.768 tokens. El modelo base Qwen2-7B-Instruct fue entrenado por Alibaba con datos multilingües (con foco en inglés y chino) y posteriormente ajustado con instrucciones; Zen 1 hereda esas características sin cambios en los pesos más allá de la cuantización.

La innovación técnica destacable de esta ficha es de despliegue, no de arquitectura: el uso de cuantización affine 4-bit de MLX optimizada para Apple Silicon, que reduce el peso a 5,85 GB en 4 shards y permite inferencia local en memoria unificada. No se documentan en la información disponible detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO específicos de Zen 1; esos datos corresponden al modelo base Qwen2 y no se reproducen aquí.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas (etiqueta `multilingual`).
- Razonamiento y respuesta a instrucciones, heredados del ajuste instructivo de Qwen2-7B-Instruct.
- Generación de código y resolución de problemas matemáticos básicos, capacidades estándar de la familia Qwen2-7B-Instruct.
- Soporte de conversaciones multi-turno dentro de una ventana de 32.768 tokens.
- Ejecución local en Apple Silicon mediante `mlx-lm` y `hanzo-engine`.
- Verificación de integridad de pesos mediante `SHA256SUMS` incluido en el repositorio.
- No se documentan en la información disponible capacidades de visión, audio, tool calling explícito, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.generate --model zenlm/zen1 --prompt ...` sobre memoria unificada de Apple Silicon, ocupando 5,85 GB de pesos, lo que permite tener un asistente de 7B en un portátil sin GPU dedicada.
- Prototipado rápido de aplicaciones de texto en inglés y chino: la ventana de 32.768 tokens permite procesar documentos largos y conversaciones multi-turno sin truncar el contexto.
- Generación de código en entornos de desarrollo locales: al heredar el ajuste instructivo de Qwen2-7B-Instruct, puede usarse como autocompletado o asistente de programación en editores integrados con MLX.
- Servicio de inferencia con `hanzo-engine`: el comando `hanzo-engine serve --model zenlm/zen1` levanta un endpoint local para integrar el modelo en aplicaciones internas sin depender de la nube.
- Evaluación comparativa de cuantizaciones MLX: al ser una cuantización 4-bit documentada de un modelo conocido, sirve como referencia para medir la degradación de calidad frente al checkpoint BF16 original.
- Despliegue en entornos con restricciones de conectividad o privacidad: la licencia Apache 2.0 y la distribución en `.safetensors` con sumas SHA-256 permiten auditoría y ejecución completamente offline.
- Educación e investigación sobre cuantización: el repositorio incluye `NOTICE` con atribución upstream, lo que facilita estudiar el flujo de cuantización MLX sobre un modelo base público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 5,85 GB de pesos en 4-bit; con overhead de KV cache y activaciones, se recomienda al menos 8 GB de memoria unificada para contexto moderado y 16 GB o más para aprovechar los 32.768 tokens de contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por ser el objetivo nativo de MLX. No se documenta soporte para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en consumer GPU: sí, en Mac con memoria unificada de 8 GB o superior; en GPUs NVIDIA consumer no está documentado el soporte MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine` (`hanzo-engine serve`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zenlm/zen1 | 7B denso | 32.768 | MLX 4-bit | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen2-7B-Instruct | 7B denso | 32.768 | BF16 original | Apache 2.0 | Hugging Face, safetensors |
| Qwen2.5-7B-Instruct | 7B denso | 32.768 (hasta 128K en variantes) | BF16 y cuantizaciones GGUF/AWQ | Apache 2.0 | Hugging Face, múltiples formatos |

Zen 1 se diferencia de Qwen2-7B-Instruct únicamente por la cuantización MLX 4-bit y el empaquetado para Apple Silicon; en parámetros, contexto y licencia son equivalentes. Frente a Qwen2.5-7B-Instruct, Zen 1 parte de una generación anterior del modelo base y no documenta soporte para contextos superiores a 32.768 tokens. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Al ser una cuantización 4-bit, es esperable cierta degradación de calidad frente al checkpoint BF16 original de Qwen2-7B-Instruct; no se documenta la magnitud de esa pérdida.
- Riesgo de alucinación inherente a los modelos de 7B, no mitigado de forma específica en esta ficha.
- El soporte multilingüe está sesgado hacia inglés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribución upstream indicada en `NOTICE` (`Qwen/Qwen2-7B-Instruct`).
- El despliegue está orientado a MLX y Apple Silicon; no se documenta compatibilidad con CUDA, vLLM, llama.cpp ni Ollama, lo que limita su uso en infraestructura NVIDIA.
- El repositorio tiene 0 likes y 542 descargas, sin evidencia pública de validación comunitaria ni benchmarks propios.
- El tamaño del repo (33,6 GB) es muy superior a la huella de pesos 4-bit (5,85 GB), lo que sugiere la presencia de artefactos adicionales no detallados en la model card.
- No se documentan mecanismos de seguridad, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen1
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen1/raw/main/LICENSE
- NOTICE de atribución: https://huggingface.co/zenlm/zen1/raw/main/NOTICE
- Modelo base: https://huggingface.co/Qwen/Qwen2-7B-Instruct
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- LinkedIn CEO (Antje Worring): https://www.linkedin.com/in/antje-worring/
- LinkedIn CTO (Zach Kelling): https://www.linkedin.com/in/zeekay/
