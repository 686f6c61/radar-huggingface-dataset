# Obz666/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una versión "abliterated" (sin rechazos) del modelo Qwen/Qwen3.8-27B, publicada por el usuario Obz666 en Hugging Face. La abliteración es una técnica que elimina la dirección de rechazo en el espacio de activaciones de un transformer, de modo que el modelo deja de negarse a responder a ciertas peticiones. El repositorio incluye múltiples variantes de cuantización GGUF orientadas a inferencia local, con soporte declarado para CUDA y Metal, así como una pipeline image-text-to-text que sugiere capacidades multimodales heredadas del modelo base.

El modelo base Qwen3.8-27B es un transformer denso de aproximadamente 27.320 millones de parámetros (dato real de safetensors), con una ventana de contexto declarada de hasta 1.048.576 tokens mediante escalado YaRN sobre una longitud original de 262.144 tokens. El repositorio incorpora variantes derivadas de otras fuentes (unsloth, ISTA-DASLab, prism-ml, ukisai, ConwayResearch) y parches incrementales, lo que lo convierte en un agregado de experimentos de cuantización y ablación más que en un único artefacto.

La relevancia actual radica en su enfoque en despliegue on-device: incluye cuantizaciones ternarias (2-bit) y una serie "Ternary-Bonsai" que requiere un fork específico de llama.cpp (PrismML-Eng/llama.cpp) con kernels de atención híbrida ternaria. El tamaño del repositorio (865,3 GB) refleja la acumulación de decenas de variantes GGUF, desde BF16 hasta IQ1_S. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (según tags: hybrid-attention); detalles no disponibles |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.048.576 con YaRN (rope-scale 4) según la model card |
| Tipos de cuantizacion | BF16, Q8_0, Q8_0_L, Q6_K, Q6_K_L, Q5_K, Q5_K_L, Q4_K, Q4_K_L, Q3_K, Q3_K_L, Q2_K, Q2_K_L, UD-IQ1_S, UD-DW, GSQ-RCO, Ternary (2-bit/PTQ1), entre otras variantes derivadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj separado para visión); también referenciado como transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27.320 millones de parámetros. La model card menciona atención híbrida (tag `hybrid-attention`), estado SSM (`ssm_out` entre los pesos ablacionados) y un módulo MTP (multi-token prediction), lo que sugiere una arquitectura híbrida atención/SSM con decodificación especulativa nativa. La ventana de contexto nativa es de 262.144 tokens, extensible a 1.048.576 mediante YaRN con rope-scale 4, según la configuración de llama-server incluida.

El proceso de abliteración consiste en identificar y restar la dirección de rechazo en las activaciones, siguiendo el enfoque de remove-refusals-with-transformers. En esta ficha, el autor aplica la ablación de forma selectiva: en la serie UD se ablacionan las capas 17 a 52 (índice 0), mientras que en las series Swift, Ternary, GSQ-RCO y Underdog-Saluki solo se ablacionan las capas 22 a 52. Las primeras 15 capas se mantienen sin ablacionar para preservar rendimiento, y MTP y el módulo visual no se modifican. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.8-27B.
- Procesamiento image-text-to-text (pipeline declarada), con archivo `mmproj` separado para el codificador visual.
- Razonamiento y matemáticas: capacidades esperables del modelo base, aunque no verificadas en esta ficha por ausencia de benchmarks.
- Generación de código: presumible por el modelo base, sin datos específicos publicados.
- Tool calling y function calling: no confirmado en la información disponible.
- Modo thinking: la model card no lo detalla explícitamente; no disponible.
- Multilingüismo: no disponible (el campo de idiomas aparece vacío).
- Decodificación especulativa vía MTP (multi-token prediction) según la mención de pesos MTP no modificados.
- Comportamiento sin rechazos (uncensored) por abliteración selectiva de capas.

## Casos de uso

- Investigación sobre alineación y rechazos: el modelo permite estudiar cómo la abliteración selectiva de capas afecta a la tasa de rechazos y a la calidad general, comparando las series UD (capas 17-52) frente a Swift/Ternary (capas 22-52).
- Despliegue local en estaciones de trabajo con dos RTX 6000 Pro: la configuración BF16 con contexto de 1M tokens y YaRN documentada en la model card permite probar tareas de contexto ultralargo en hardware de gama alta.
- Evaluación de cuantizaciones extremas: las variantes ternarias (2-bit) y UD-IQ1_S permiten medir la degradación de calidad frente a BF16 en un mismo modelo, útil para investigación de compresión.
- Prototipado de asistentes multimodales on-device: el pipeline image-text-to-text con mmproj separado posibilita experimentos de descripción de imágenes y VQA en local, sin depender de APIs.
- Pruebas de robustez y red-teaming: al ser uncensored, sirve como sujeto de prueba para evaluar filtros de seguridad externos y clasificadores de contenido en pipelines de producción.
- Benchmarking de kernels de atención híbrida ternaria: la serie Ternary-Bonsai requiere el fork PrismML-Eng/llama.cpp, por lo que es un banco de pruebas para validar el rendimiento de kernels ternarios frente a llama.cpp estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 54,6 GB solo para pesos (27,32B × 2 bytes), más overhead de caché KV; con contexto de 1M tokens y caché bf16 la demanda crece de forma significativa. Las cuantizaciones Q4_K rondan los 15-17 GB y las ternarias/2-bit pueden bajar de 8-10 GB, aunque el autor advierte que Q2_K_L puede ser mayor que Q3_K o Q4_K por la conversión interna a Q8_0 de ciertos tensores.
- GPU recomendadas: la model card documenta 2× RTX 6000 Pro para BF16 con contexto de 1M. Para Q4_K o inferiores, una RTX 4090 (24 GB) o RTX 3090 deberían ser suficientes; para ternario, se recomienda hardware con soporte de los kernels del fork PrismML.
- Cabe en GPU consumer: sí, en cuantizaciones Q4_K y menores (RTX 4090, 3090, 4080). BF16 no cabe en una sola GPU consumer.
- Opciones de despliegue: llama.cpp / llama-server (documentado en la model card), Ollama (presumible por formato GGUF), y el fork PrismML-Eng/llama.cpp exclusivamente para la serie Ternary. vLLM y TGI no están confirmados para estos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF (este) | 27,32B | 262K nativo / 1M con YaRN | Apache 2.0 | Uncensored, múltiples cuantizaciones GGUF, multimodal |
| Qwen/Qwen3.8-27B (base) | 27,32B | 262K nativo / 1M con YaRN | Apache 2.0 | Modelo original con alineación de seguridad |
| unsloth/Qwen3.8-27B-GGUF | 27,32B | Igual que base | Apache 2.0 | Cuantizaciones UD estándar, sin abliteración |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | No disponible | No disponible | Cuantización ternaria 2-bit con kernels propios |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Modelo uncensored: la abliteración elimina los rechazos, por lo que puede generar contenido dañino, ilegal o sesgado sin filtro. No apto para producción orientada al usuario final sin moderación externa.
- Calidad degradada en cuantizaciones extremas: el autor advierte que Q2_K_L puede ocupar más que Q3_K o Q4_K por la conversión de tensores a Q8_0, y que las variantes ternarias pueden diferir del GGUF original en tamaño y precisión.
- Compatibilidad restringida: la serie Ternary-Bonsai no funciona con llama.cpp estándar; requiere el fork PrismML-Eng/llama.cpp. El resto de variantes debería funcionar con llama.cpp estándar, pero no está verificado para todos los casos.
- Abliteración parcial: solo se ablacionan determinadas capas (17-52 o 22-52 según la serie), por lo que el comportamiento sin rechazos puede ser inconsistente entre prompts.
- Idiomas no declarados: el campo de idiomas está vacío; no se puede garantizar calidad multilingüe más allá del modelo base.
- Riesgo de alucinación: no evaluado en esta ficha; el modelo base Qwen3.8-27B no tiene benchmarks publicados aquí.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede acarrear responsabilidad legal para el desplegador.
- Repositorio de 865,3 GB: descargar el repo completo es inviable en la mayoría de entornos; conviene descargar solo el archivo GGUF necesario.
- Fecha de creación futura (2026-12-09): metadatos inconsistentes que sugieren que el repositorio puede ser un artefacto de prueba o tener fechas manipuladas.

## Enlaces

- Hugging Face: https://huggingface.co/Obz666/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de abliteración de referencia: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Cuantizaciones ISTA-DASLab GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Cuantización ternaria: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork llama.cpp para kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Modelo derivado Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Modelo derivado Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
