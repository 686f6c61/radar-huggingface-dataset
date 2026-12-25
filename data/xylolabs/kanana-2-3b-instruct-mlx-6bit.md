# Xylolabs/kanana-2-3b-instruct-MLX-6bit

## Resumen

kanana-2-3b-instruct-MLX-6bit es una cuantización en 6 bits, en formato MLX, del modelo instructivo kakaocorp/kanana-2-3b-instruct (Kakao), publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería mlx-lm. El repositorio contiene únicamente pesos cuantizados en safetensors con un tamaño de 2,6 GB, derivados del commit `6a5d788996` del modelo base.

El modelo original Kanana-2-3B es la segunda generación de Small Language Models de Kakao, preentrenados desde cero en clústeres de TPU y ajustados con supervisión y aprendizaje por refuerzo para seguir instrucciones y razonar. La serie incluye también variantes de 1,3B y 0,9B obtenidas por poda en cascada y destilación, así como atención de ventana deslizante (SWA) en la variante de 1,3B; el modelo de 3B publicado emplea contexto nativo de hasta 32 768 tokens y un tokenizador propio que mejora en más de un 30 % la eficiencia de tokenización en coreano.

Esta ficha es relevante para desarrolladores que trabajan en portátiles y equipos Mac con memoria unificada y necesitan un SLM instruccional coreano-inglés de 3B con cuantización de precisión media-alta (6 bits) y métricas de fidelidad de cuantización medidas contra la referencia en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3 según las etiquetas del repositorio; el modelo base emplea SWA en capas seleccionadas y YaRN en las capas de atención completa) |
| Parámetros totales | 3B (según el nombre del modelo base; recuento no verificado en el repositorio) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32 768 tokens (nativo en el modelo base) |
| Tipos de cuantización | 6 bits (MLX); la familia Xylolabs publica también 8, 4 y 3 bits |
| Idiomas soportados | no disponible en la información proporcionada (el modelo base destaca coreano e inglés) |
| Licencia | Kanana Open License (etiqueta `other`, `license_name: kanana-open-license`) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Kanana-2-3B-Instruct es un transformer decoder-only preentrenado desde cero en clústeres de TPU y sometido posteriormente a ajuste supervisado (SFT) y aprendizaje por refuerzo (RL). El tokenizador Kanana-2 reduce el número de tokens necesarios para coreano en más de un 30 % respecto a la generación anterior. La familia incorpora atención de ventana deslizante en disposición híbrida 3:1 (tres capas SWA por cada capa de atención completa) con ventana de 1024 tokens y YaRN aplicado a las capas de atención completa; según la documentación de Kakao, esto reduce el uso de KV-cache hasta un ~72,7 % en contexto de 32K frente a un modelo solo de atención completa.

La versión de este repositorio es una cuantización de 6 bits realizada por Xylolabs con su pipeline Tensix BFP GPTQ. La fidelidad de la cuantización se midió en una GPU NVIDIA H200 con el modelo BF16 como referencia, sobre 80 fragmentos de WikiText-2, 35 de chat sintético y 39 de prosa retenida, a 512 tokens: KL media de 0,00652 y 95,89 % de acuerdo top-1, con 7/7 respuestas correctas en la evaluación interna. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo DPO o RLHF adicional en la variante instructiva.

## Capacidades

- Generación de texto conversacional e instruccional en un modelo de 3B.
- Razonamiento y seguimiento de instrucciones gracias al post-entrenamiento con SFT y RL del modelo base.
- Contexto largo de hasta 32 768 tokens, útil para documentos extensos y conversaciones multi-turno.
- Tokenización eficiente en coreano (más de 30 % de mejora frente a la generación anterior).
- Ejecución local en Apple Silicon mediante mlx-lm.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible; el pipeline es text-generation.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: los 2,6 GB del repositorio permiten cargar el modelo en un MacBook con 8 GB o más de memoria unificada y ejecutar generación de texto con `mlx_lm.generate`, sin GPU dedicada.
- Asistente conversacional de escritorio: integrado en una aplicación macOS mediante mlx-lm como backend de un chat multi-turno con hasta 32K tokens de contexto, adecuado para resumir documentos largos o mantener conversaciones extensas.
- Procesamiento de textos en coreano: el tokenizador Kanana-2 reduce el coste de tokenización en coreano, lo que resulta útil para resumen, clasificación y extracción de información en corpus coreanos.
- Prototipado rápido de prompts: al ser un SLM de 3B cuantizado a 6 bits, permite iterar sobre prompts y plantillas en local con baja latencia antes de escalar a modelos mayores.
- Educación y experimentación en MLX: sirve como ejemplo reproducible de cuantización MLX con métricas de KL y acuerdo top-1 publicadas frente a BF16.
- Evaluación de fidelidad de cuantización: como referencia práctica para comparar 8, 6, 4 y 3 bits en aplicaciones sensibles a la degradación de calidad, usando los datos de las gráficas de KL y top-1 del repositorio.
- Generación de texto en entornos sin conexión: escenarios de privacidad donde los datos no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad de cuantización frente a BF16 del modelo base:

| Cuantización | Tamaño | KL WikiText-2 | KL chat | KL prosa retenida | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8 bits | 3,38 GB | 0,00296 | 0,00297 | 0,00296 | 0,00296 | 97,42 % | 7/7 |
| **MLX 6 bits** | 2,58 GB | 0,00645 | 0,00659 | 0,00651 | 0,00652 | 95,89 % | 7/7 |
| MLX 4 bits | 1,99 GB | 0,04280 | 0,05182 | 0,04911 | 0,04791 | 88,79 % | 7/7 |
| MLX 3 bits | 1,59 GB | 0,20069 | 0,22717 | 0,20392 | 0,21059 | 77,03 % | 6/7 |

## Requisitos de hardware

- Tamaño en disco: 2,6 GB para los pesos en 6 bits (repositorio completo 2,6 GB).
- VRAM/memoria unificada: alrededor de 2,6 a 3,5 GB para cargar los pesos, más el KV-cache; con 32K de contexto el KV-cache crece, aunque el modelo base emplea SWA para reducirlo.
- GPU recomendadas: alredor en Apple Silicon con MLX (Mac M1/M2/M3/M4, con al menos 8 GB de memoria unificada); no está pensado para CUDA.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama entrada y media; no aplica a RTX 4090/A100/H100 en este formato (MLX).
- Despliegue: mlx-lm (`mlx_lm.generate`), con opciones de cuantización adicionales para reducir memoria.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-3b-instruct-MLX-6bit | 3B | 32 768 | safetensors MLX, 6 bits | Kanana Open License | Hugging Face (51 descargas) |
| Xylolabs/kanana-2-3b-instruct-MLX-8bit | 3B | 32 768 | safetensors MLX, 8 bits | Kanana Open License | Hugging Face |
| Xylolabs/kanana-2-3b-instruct-MLX-4bit | 3B | 32 768 | safetensors MLX, 4 bits | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-3b-instruct | 3B | 32 768 | safetensors | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-1.3b-instruct | 1,3B | 32 768 | safetensors | Kanana Open License | Hugging Face |

No se dispone de comparativas de rendimiento con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 3B parámetros: capacidad de razonamiento y conocimiento limitada frente a modelos de mayor tamaño; el riesgo de alucinación es relevante en tareas abiertas.
- La cuantización a 6 bits introduce una pérdida medible respecto a BF16 (KL media 0,00652, top-1 95,89 %); para aplicaciones sensibles conviene usar la variante de 8 bits o el modelo en BF16.
- Solo texto: no dispone de visión, audio ni modo de razonamiento documentado.
- Licencia Kanana Open License: es una licencia "other", no una licencia estándar de código abierto; revisar sus términos antes de uso comercial o de redistribución.
- Restricciones de contexto: 32 768 tokens como máximo nativo; superar ese límite requiere estrategias adicionales no documentadas.
- Idiomas: la información no detalla la cobertura multilingüe más allá de las mejoras en coreano; no asumir buen rendimiento en castellano sin evaluarlo.
- Formato MLX: no es portable a CUDA ni a llama.cpp; requiere Apple Silicon y la librería mlx-lm.
- El recuento de parámetros no está verificado en el repositorio (es un dato del nombre del modelo base).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog técnico de Kakao sobre Kanana-2: https://tech.kakao.com/posts/826
- Repositorio de cuantización Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante 8 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit/blob/main/BENCHMARKS.md
- Datos de precisión: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit/blob/main/accuracy-by-size.csv
