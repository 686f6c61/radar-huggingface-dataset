# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix es una versión cuantizada del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una redistribución de los pesos del Llama 3.1 8B original en formatos de coma flotante por bloques (block floating point, BFP) que las NPU Tensix pueden consumir directamente mediante las librerías tt-metal, ttnn y tt-forge. El objetivo es permitir la inferencia del Llama 3.1 8B sobre hardware de Tenstorrent con menor huella de memoria y sin necesidad de reconvertir pesos en tiempo de ejecución.

El repositorio ofrece dos niveles de cuantización: BFP4 (atención y proyecciones gate/up del MLP en bfloat4_b, down del MLP en bfloat8_b, resto en bf16) y BFP8 (atención y MLP en bfloat8_b, resto en bf16). Cada variante se distribuye en dos carpetas: una en formato de rejilla estándar y otra empaquetada como tiles de Tensix, lista para cargarse con tensix-runner. El modelo conserva la arquitectura y el tokenizador originales de Llama 3.1 8B, con 8.000 millones de parámetros y una ventana de contexto de 128.000 tokens.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas conversiones públicas de Llama 3.1 8B orientadas a NPU de Tenstorrent; por otro, sirve como referencia para evaluar el coste de precisión de los formatos BFP4 y BFP8 frente a BF16, con métricas de divergencia KL publicadas por el autor. El modelo base es de tipo pretrained, sin plantilla de chat ni ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados en BFP para NPU Tensix |
| Parametros totales | 8.000 millones (modelo base Llama 3.1 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP gate/up, bfloat8_b en MLP down), BFP8 (bfloat8_b en atención y MLP), resto en bf16 |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (carpetas bfp4, bfp4-packed, bfp8, bfp8-packed); packed en tiles Tensix |

## Arquitectura y entrenamiento

El modelo no introduce cambios arquitectónicos respecto a Llama 3.1 8B: se mantiene el transformer decoder-only con atención por cabezas agrupadas (GQA), normalización RMSNorm y activación SwiGLU. Lo que cambia es el proceso de cuantización posterior al entrenamiento (PTQ), implementado en el repositorio tensix-bfp-gptq de Xylolabs. La cuantización emplea formatos de coma flotante por bloques (block floating point) propios de las NPU Tensix: bfloat4_b y bfloat8_b agrupan valores en bloques que comparten un exponente, lo que reduce el almacenamiento manteniendo un rango dinámico razonable.

No se ha realizado ningún entrenamiento adicional ni ajuste por RLHF o DPO sobre estos pesos; son los pesos originales de Llama 3.1 8B transformados. El autor publica la divergencia KL media frente a BF16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,03860 para BFP4 y 0,00095 para BFP8. Las carpetas empaquetadas contienen los mismos valores que las de rejilla, verificados tensor a tensor, y se cargan con tensix-runner (commit 1cd8d64 o posterior). El tamaño empaquetado es de 6,967 GB para BFP4 y 9,517 GB para BFP8.

## Capacidades

- Generación de texto autoregresiva en modo continuación (modelo pretrained, sin plantilla de chat).
- Razonamiento y conocimiento general heredados del Llama 3.1 8B original.
- Generación de código y matemáticas a nivel del modelo base, sin ajuste específico.
- Capacidades multilingües limitadas a los idiomas declarados: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- No incluye soporte nativo de tool calling ni function calling (el modelo base pretrained no lo incorpora).
- No incorpora modo de razonamiento extendido ni etiquetas think.
- No dispone de visión ni audio.
- Ejecución optimizada sobre NPU Tensix (Wormhole, Blackhole) mediante ttnn y tt-forge; también puede cargarse en PyTorch/transformers en bf16.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de Llama 3.1 8B sobre NPU Wormhole o Blackhole usando las carpetas packed y tensix-runner, aprovechando los formatos BFP nativos para reducir el ancho de banda de memoria.
- Prototipado de pipelines de generación de texto en entornos con NPU: uso de la carpeta bfp8 como sustituto casi sin pérdida (KL 0,00095) del modelo en bf16 para validar flujos antes de pasar a producción.
- Evaluación de precisión de cuantización: comparación de BFP4 frente a BFP8 y frente a BF16 en tareas de continuación de texto, usando las métricas KL publicadas como referencia para decidir el formato.
- Generación de texto en inglés y multilingüe (español incluido): continuación de documentos, resúmenes o borradores aprovechando la ventana de 128.000 tokens del modelo base.
- Investigación en eficiencia de hardware: estudio del impacto de los formatos block floating point en la calidad de salida sobre aceleradores especializados.
- Base para ajuste fino posterior: partir de los pesos BFP y reconvertir a bf16 para tareas de instrucción o dominio específico, dado que el modelo original es pretrained.

## Benchmarks y rendimiento

El autor publica únicamente métricas de divergencia KL frente a BF16, no resultados en benchmarks estándar (MMLU, HumanEval, GSM8K).

| Formato | Tamano empaquetado (GB) | KL media a BF16 | Posiciones evaluadas |
|---|---|---|---|
| BFP4 | 6,967 | 0,03860 | 8.184 (WikiText-2 test + Wikipedia coreano) |
| BFP4 packed | 6,985 | 0,03860 | 8.184 |
| BFP8 | 9,517 | 0,00095 | 8.184 |
| BFP8 packed | 9,535 | 0,00095 | 8.184 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU objetivo: Tenstorrent Wormhole y Blackhole (arquitectura Tensix), con tt-metal, ttnn y tt-forge.
- Huella en disco: 6,967 GB (BFP4), 9,517 GB (BFP8); las versiones packed ocupan ligeramente más (6,985 GB y 9,535 GB).
- Memoria en NPU: no disponible en la información proporcionada; depende del tamaño de las tiles y de la configuración de DRAM del dispositivo.
- Inferencia en GPU: posible cargando la carpeta bfp4 o bfp8 en PyTorch/transformers con dtype bfloat16 y device_map auto; requiere VRAM equivalente a un modelo de 8.000 millones en bf16 (aproximadamente 16 GB), no confirmado en la model card.
- GPU consumer: un modelo de 8B en bf16 cabe en GPUs con 16 GB o más (por ejemplo RTX 4090, RTX 4080); no confirmado por el autor para estas carpetas concretas.
- Opciones de despliegue: tensix-runner (para carpetas packed), ttnn/tt-metal (para ejecución nativa en Tensix), transformers (para carga en PyTorch).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix (este) | 8B | 128.000 | BFP4/BFP8 para NPU Tensix | Llama 3.1 | Hugging Face (161 descargas) |
| meta-llama/Llama-3.1-8B | 8B | 128.000 | bf16, propósito general | Llama 3.1 | Hugging Face (oficial) |
| Cuantizaciones GGUF de Llama 3.1 8B (Q4_K_M, Q8_0) | 8B | 128.000 | GGUF para CPU/GPU | Llama 3.1 | Amplia disponibilidad comunitaria |
| Llama-3.1-8B-Instruct | 8B | 128.000 | bf16, ajustado por instrucciones | Llama 3.1 | Hugging Face (oficial) |

La comparativa con cuantizaciones GGUF es la más directa en cuanto a objetivo (reducir huella), pero este repositorio se distingue por apuntar a NPU Tensix y por publicar métricas KL frente a BF16. No se dispone de comparación de rendimiento en tareas con estos rivales en la información proporcionada.

## Limitaciones y advertencias

- Modelo pretrained sin plantilla de chat: no está ajustado para seguir instrucciones ni para diálogo; su uso esperado es la continuación de texto.
- La cuantización BFP4 introduce una divergencia KL media de 0,03860 frente a BF16, superior a la de BFP8 (0,00095); puede degradar tareas sensibles a la precisión numérica.
- Las métricas KL se calcularon sobre 8.184 posiciones en inglés y coreano; el coreano no figura entre los idiomas declarados del modelo, lo que limita la interpretación de esa parte de la evaluación.
- Riesgo de alucinación y sesgos heredados del Llama 3.1 8B original, no mitigados en esta conversión.
- Licencia Llama 3.1 Community License con Acceptable Use Policy: el uso comercial está permitido con condiciones (incluida la atribución "Built with Llama" y restricciones de uso), no es una licencia permisiva tipo Apache-2.0.
- Los scripts pack_tensix.py y verify_grid.py están bajo Apache-2.0, pero los pesos mantienen la licencia Llama 3.1.
- El repositorio tiene 161 descargas y 0 likes; es un artefacto reciente (creado en noviembre de 2026) sin validación comunitaria amplia.
- La ejecución nativa requiere hardware Tenstorrent y las versiones concretas de tensix-runner (1cd8d64 o posterior); no se garantiza compatibilidad con otras versiones.
- No se han publicado benchmarks de tareas estándar, por lo que la calidad en MMLU, HumanEval o GSM8K no está verificada de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner (commit referenciado): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/USE_POLICY.md
