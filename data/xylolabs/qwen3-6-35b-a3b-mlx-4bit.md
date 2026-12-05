# Xylolabs/Qwen3.6-35B-A3B-MLX-4bit

## Resumen

Qwen3.6-35B-A3B-MLX-4bit es una cuantización de 4 bits del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs y empaquetada para su ejecución con la librería `mlx-lm` sobre el framework MLX de Apple. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 34.660.608.768 parámetros totales y una ventana de contexto de hasta 256K tokens. Esta variante está pensada específicamente para hardware Apple Silicon con memoria unificada, donde MLX ofrece mejor rendimiento que otras pilas de inferencia.

La conversión omite la torre de visión y la capa MTP (multi-token prediction) del modelo original, por lo que este checkpoint es exclusivamente de texto: no procesa imágenes ni audio. El resultado pesa 20,72 GB en disco y está diseñado para caber en equipos con 32 GB de memoria unificada o más, manteniendo una fidelidad respecto a BF16 notablemente superior a otras cuantizaciones de 4 bits del mismo modelo.

Su relevancia radica en que permite ejecutar un MoE de ~35B parámetros en un portátil o un Mac Studio de gama alta, con una divergencia KL media de 0,018 frente a BF16 en WikiText-2 y un 94,53% de acuerdo top-1. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_5_moe`) |
| Parametros totales | 34.660.608.768 (~34,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256K tokens (203K en equipos de 36 GB) |
| Tipos de cuantizacion | 4-bit (este repo); 8-bit disponible en el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx-lm` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) identificado con la arquitectura `qwen3_5_moe`, que activa un subconjunto de parámetros por token para reducir el coste computacional frente a un modelo denso de tamaño equivalente. El checkpoint original de Qwen incluye una torre de visión y una capa MTP (multi-token prediction); esta conversión de Xylolabs elimina ambas, conservando únicamente los pesos de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO aplicadas al modelo base.

La innovación técnica de esta ficha está en el proceso de cuantización. Xylolabs aplica una cuantización de 4 bits sobre los pesos en BF16 y evalúa la fidelidad con divergencia KL media y acuerdo top-1 sobre WikiText-2, un corpus de chat y texto reservado. Los resultados (KL de 0,018223 en WikiText-2, 96,07% top-1 en chat) superan a las cuantizaciones de 4 bits de Unsloth (KL 0,022258) y de lmstudio-community/mlx-community (KL 0,077826), lo que indica una preservación de la distribución de salida sensiblemente mejor. El modelo conserva el modo de razonamiento por defecto del original, con etiquetas think gestionables mediante el parámetro `enable_thinking`.

## Capacidades

- Generación de texto conversacional y de formato largo en inglés y otros idiomas (lista de idiomas no especificada).
- Razonamiento multi-paso mediante modo thinking activado por defecto, desactivable con `enable_thinking: false`.
- Generación de código y tareas de matemáticas, heredadas del modelo base Qwen3.6.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno con contexto de hasta 256K tokens.
- No incluye visión: la torre visual fue eliminada en la conversión.
- No incluye audio ni otras modalidades.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta conversión.
- Soporte de agentes: no confirmado explícitamente, aunque el contexto largo del modelo base lo hace viable.

## Casos de uso

- Asistente de desarrollo en local sobre Mac: el modelo puede generar y explicar código en un Mac Studio con 48 GB o más, sin enviar datos a la nube, gracias a sus 256K tokens de contexto para cargar repositorios completos.
- Análisis de documentos extensos: con 203K-256K tokens de ventana, permite resumir contratos, informes o papers de decenas de miles de palabras en una sola pasada, manteniendo coherencia entre secciones.
- Chat multi-turno privado: el modo thinking y la ventana larga permiten conversaciones de atención al cliente o soporte técnico con historial extenso, ejecutadas íntegramente en hardware Apple.
- Prototipado de agentes: la combinación de razonamiento multi-paso y contexto largo facilita pipelines de agente que iteran sobre planes y herramientas, aunque el soporte de tool calling debe validarse empíricamente.
- Educación y tutoría: generación de explicaciones paso a paso con razonamiento visible (etiquetas think), útil para material didáctico de matemáticas y programación.
- Investigación en cuantización: el checkpoint sirve como referencia para comparar fidelidad de cuantizaciones de 4 bits frente a BF16 y 8-bit en tareas de texto.
- Despliegue en entornos con requisitos de soberanía del dato: al ejecutarse en local con MLX, cumple escenarios donde no se permite salida a servicios externos.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente a BF16), no benchmarks de tareas estándar como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Check 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 36,83 GB | 0,004650 | 97,48% | 0,005061 | 98,30% | 0,006632 | 97,31% | 6/7 (BF16: 7/7) |
| MLX 4-bit (este repo) | 20,72 GB | 0,018223 | 94,53% | 0,019602 | 96,07% | 0,033360 | 94,16% | 6/7 (BF16: 7/7) |
| Unsloth 8-bit | 36,83 GB | 0,006494 | 96,28% | 0,007554 | 97,46% | 0,010713 | 96,53% | no disponible |
| lmstudio-community 8-bit | 36,83 GB | 0,006841 | 96,12% | 0,007307 | 97,50% | 0,010103 | 96,58% | no disponible |
| mlx-community 8-bit | 36,83 GB | 0,006841 | 96,12% | 0,007307 | 97,50% | 0,010103 | 96,58% | no disponible |
| Unsloth 4-bit | 20,74 GB | 0,022258 | 93,87% | 0,019646 | 95,70% | 0,040040 | 92,91% | no disponible |
| lmstudio-community 4-bit | 19,51 GB | 0,077826 | 87,17% | 0,059252 | 91,72% | 0,150164 | 87,02% | no disponible |
| mlx-community 4-bit | 19,51 GB | 0,077826 | 87,17% | 0,059252 | 91,72% | 0,150164 | 87,02% | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 32 GB para el checkpoint de 4 bits (20,72 GB de pesos), con contexto reducido a 203K en el Mac Studio M5 Max de 36 GB.
- 48 GB permiten el 4-bit con contexto completo de 256K en M5 Max de 40 núcleos GPU.
- 64 GB o más permiten usar el checkpoint de 8 bits (36,83 GB) con 256K de contexto.
- GPU recomendadas: Apple Silicon (M5 Max, M5 Ultra); no está pensado para GPU NVIDIA ni CUDA, ya que usa MLX.
- Cabe en equipos de consumo Apple de gama alta (Mac Studio, MacBook Pro con memoria unificada suficiente); no en GPUs de consumo convencionales con 8-24 GB.
- Despliegue: `mlx-lm==0.32.2` (comandos `mlx_lm.generate` y `mlx_lm.chat`). No compatible con vLLM, llama.cpp, Ollama ni TGI, que requieren formatos GGUF o safetensors estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Fidelidad 4-bit (WikiText-2 KL) |
|---|---|---:|---|---|---:|
| Xylolabs Qwen3.6-35B-A3B MLX 4-bit | ~34,7B (MoE) | 256K | MLX safetensors | Apache 2.0 | 0,018223 |
| Unsloth Qwen3.6-35B-A3B 4-bit | ~34,7B (MoE) | no disponible | safetensors/GGUF | Apache 2.0 | 0,022258 |
| lmstudio-community Qwen3.6-35B-A3B 4-bit | ~34,7B (MoE) | no disponible | GGUF | Apache 2.0 | 0,077826 |
| mlx-community Qwen3.6-35B-A3B 4-bit | ~34,7B (MoE) | no disponible | MLX safetensors | Apache 2.0 | 0,077826 |

## Limitaciones y advertencias

- Solo texto: la torre de visión y la capa MTP fueron eliminadas, por lo que no procesa imágenes ni aprovecha decodificación multi-token.
- Exclusivo de MLX: no puede cargarse en vLLM, llama.cpp, Ollama, TGI ni en GPUs NVIDIA; requiere hardware Apple Silicon.
- La lista de idiomas soportados no está documentada en esta ficha; el modelo base Qwen3.6 es multilingüe, pero conviene validar el rendimiento en castellano antes de producción.
- Riesgo de alucinación inherente a los modelos generativos; el modo thinking por defecto puede aumentar la latencia si no se desactiva.
- La cuantización de 4 bits introduce degradación medible: 94,53% de acuerdo top-1 en WikiText-2 frente a BF16, y 6/7 en la prueba de 7 preguntas (BF16: 7/7).
- El soporte de tool calling y de agentes no está confirmado para esta conversión; debe probarse empíricamente.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` por las atribuciones del modelo base.
- El checkpoint se actualizó el 2026-12-02 (pesos de 4 bits reemplazados); verificar la versión antes de fijar una dependencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
