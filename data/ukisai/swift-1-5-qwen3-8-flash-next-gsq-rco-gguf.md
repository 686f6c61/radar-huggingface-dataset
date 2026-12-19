# ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF

## Resumen

Swift 1.5 Qwen3.8-Flash-Next GSQ-RCO es una familia de cuantizaciones GGUF de precisión mixta del modelo Swift Flash Next, un derivado de Qwen3.8-Flash-Next desarrollado por UkisAI y orientado a razonamiento eficiente en tokens. El modelo base es un transformer híbrido con mezcla de expertos (MoE) que combina 36 capas de atención lineal Gated DeltaNet con capas de atención estándar, y está post-entrenado para reducir la longitud de las trazas de razonamiento en tareas de código, agentes y horizontes largos.

La relevancia de esta publicación reside en su estrategia de cuantización: perfiles de asignación por tensor GSQ-RCO con refinamiento específico para Swift, que permiten ejecutar un modelo de 176.943.899.520 parámetros totales en máquinas de 64 a 128 GB de memoria mediante llama.cpp. Según la model card, Swift 1.5 Flash-Next reduce un 63,4 % los tokens de pensamiento con una aceleración de 1,8x y una pérdida de precisión inferior al 1 % frente al modelo base en modo xhigh.

El repositorio incluye cinco niveles de cuantización (desde IQ3_S_G8 de 84,42 GB hasta Q2_0 experimental de 66,55 GB), un proyector de visión BF16 separado de 0,91 GB y manifiestos de verificación de integridad. La licencia es swift-open-license-1.0, con acceso empresarial gestionado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 36 capas de atención lineal (Gated DeltaNet) y capas de atención estándar |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las mediciones de KLD se realizaron a 512, 2K, 8K y 32K tokens) |
| Tipos de cuantizacion | IQ3_S_G8 (G8), IQ3_S, IQ3_XXS, IQ2_XS, Q2_0 (experimental); proyector de visión BF16 |
| Idiomas soportados | no disponible (evaluación KLD en inglés, alemán, francés, español y chino) |
| Licencia | swift-open-license-1.0 |
| Formato de pesos | GGUF (dos shards por nivel), mmproj BF16 para visión |

## Arquitectura y entrenamiento

El modelo base, Swift-Qwen3.8-Flash-Next, es un derivado de Qwen3.8-Flash-Next con post-entrenamiento específico de UkisAI orientado a eficiencia de tokens: trazas de razonamiento más cortas, menor consumo de tokens de pensamiento y mejor rendimiento en tareas de programación, agentes y horizontes largos. La arquitectura combina 36 capas de atención lineal Gated DeltaNet (108 matrices de pesos) con capas de atención estándar dentro de un diseño MoE; el número de parámetros activos por token no se detalla en la información disponible.

Esta publicación no es un modelo nuevo, sino un conjunto de cuantizaciones GGUF de precisión mixta con refinamiento GSQ específico para Swift y perfiles de asignación por tensor GSQ-RCO reutilizados de ISTA. El nivel G8 (IQ3_S_G8) aplica Q8_0 a las 108 matrices de las capas Gated DeltaNet y mantiene el resto de tensores idénticos byte a byte a IQ3_S, con un incremento de 0,67 GB. El detalle de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no está disponible en la información proporcionada y se remite a la model card del modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), con un 63,4 % menos de tokens de pensamiento que el modelo base.
- Generación y edición de código, con evaluación KLD específica sobre CodeParrot.
- Razonamiento matemático, con evaluación KLD sobre textos de GSM8K.
- Capacidades de imagen a texto (pipeline image-text-to-text) mediante el proyector de visión BF16 incluido por separado; la evaluación publicada no mide precisión en tareas de visión.
- Soporte multilingüe parcial: hay mediciones de divergencia en inglés, alemán, francés, español y chino, aunque la lista oficial de idiomas soportados no está disponible.
- Tareas agénticas y de horizonte largo, según el objetivo declarado del post-entrenamiento.
- Compatibilidad con endpoints y con llama.cpp; el nivel G8 es el archivo por defecto del motor Swift en acceso anticipado (por invitación).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento en local para estaciones de trabajo de 128 GB: el nivel G8 (84,42 GB) es el archivo por defecto del motor Swift y está pensado para máquinas de 128 GB, ofreciendo la menor divergencia frente al BF16 dentro de la familia IQ3.
- Despliegue en servidores con GPU de 80 GB: el nivel IQ2_XS (68,15 GB) permite cargar el modelo completo en una sola A100 o H100 de 80 GB, con una KLD de 0,341275 en el protocolo de desarrollo, adecuado para prototipos y evaluación interna.
- Generación de código en pipelines de desarrollo: la evaluación sobre CodeParrot (KLD de 0,069016 en IQ3_S) respalda su uso como asistente de código en entornos con restricciones de memoria, siempre que se valide la calidad con pruebas propias.
- Razonamiento matemático con presupuesto de tokens ajustado: el post-entrenamiento reduce las trazas de pensamiento, lo que abarata tareas de tipo GSM8K en producción donde el coste por consulta depende de los tokens generados.
- Atención al cliente multilingüe en español, francés y alemán: las mediciones de KLD en estos idiomas (0,042848 en español con IQ3_S) indican que la cuantización degrada menos la distribución en español que en chino o inglés, aunque la lista oficial de idiomas no está disponible.
- Análisis de documentos e imágenes en entornos sin conexión: el proyector de visión BF16 (0,91 GB) habilita entrada image-text-to-text en llama.cpp, útil para extracción de información de capturas o documentos escaneados, con la advertencia de que no hay evaluación publicada de precisión en visión.
- Investigación sobre cuantización: los perfiles GSQ-RCO, los manifiestos de release y los archivos de recuperación exacta permiten reproducir byte a byte los GGUF originales, lo que resulta útil para estudios de divergencia KL y asignación de precisión por tensor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; la model card remite a la del modelo base para esas métricas. Los datos publicados son de divergencia KL (KLD) frente a Swift Flash Next BF16, con 100 chunks a contexto de 512 tokens (25 chunks para alemán, francés, español y chino):

| Texto de evaluación | IQ3_S | IQ3_XXS | IQ2_XS | Q2_0 (experimental) |
|---|---:|---:|---:|---:|
| Prosa en inglés | 0,062556 | 0,116077 | 0,188117 | 0,234242 |
| Muestra fresca en inglés | 0,067801 | — | 0,186271 | 0,236228 |
| Código CodeParrot | 0,069016 | 0,118707 | 0,174294 | 0,235256 |
| Texto matemático GSM8K | 0,054960 | 0,086821 | 0,120991 | 0,149809 |
| Alemán | 0,063634 | 0,109100 | 0,166814 | 0,219444 |
| Francés | 0,076760 | 0,133624 | 0,213379 | 0,300467 |
| Español | 0,042848 | 0,073681 | 0,119114 | 0,148757 |
| Chino | 0,095915 | 0,174102 | 0,264923 | 0,385924 |

KLD global de desarrollo: IQ3_S 0,144674; IQ3_XXS 0,240139; IQ2_XS 0,341275; Q2_0 0,424350. Para G8 frente a IQ3_S (mismo motor, 2026-11-16): wikitext-2 a 2K de contexto 0,0933 frente a 0,0942 y a 32K 0,1075 frente a 0,1061; textos de referencia propios a 2K/8K/32K 0,0169/0,0164/0,0273 frente a 0,0173/0,0167/0,0278.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: entre 66,55 GB (Q2_0) y 84,42 GB (G8) solo para pesos, según el nivel; hay que sumar la memoria de contexto y caché en tiempo de ejecución. El proyector de visión añade 0,91 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para los niveles IQ2_XS, Q2_0 e IQ3_XXS; los niveles IQ3_S y G8 (83,74 y 84,42 GB) exceden los 80 GB de una sola GPU y requieren reparto entre varias GPU o memoria unificada.
- Cabe en GPU de consumo: no en tarjetas de 24 GB o menos; el nivel mínimo (66,55 GB) supera ampliamente la VRAM de una RTX 4090. En configuraciones multi-GPU con RTX 4090 (por ejemplo, cuatro unidades) sería posible técnicamente, aunque no hay datos publicados de rendimiento en ese escenario.
- Opciones de despliegue: llama.cpp (formato GGUF con dos shards; se carga el shard 1 y el motor localiza el 2), motor Swift en acceso anticipado por invitación (G8 como archivo por defecto), y endpoints compatibles según los tags del repositorio. vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. La model card cita una aceleración de 1,8x del modelo Swift 1.5 frente al base por la reducción de tokens de pensamiento, no una medición de throughput de la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift 1.5 Qwen3.8-Flash-Next GSQ-RCO (esta ficha) | 176.943.899.520 | no disponible | swift-open-license-1.0 | GGUF en Hugging Face, 3.130.187 descargas |
| Swift-Qwen3.8-Flash-Next (BF16, modelo base) | no disponible | no disponible | no disponible | Hugging Face, referencia de las cuantizaciones |
| Swift-1.5-Qwen3.8-Flash-Next-GGUF (GGUF estándar) | no disponible | no disponible | no disponible | Hugging Face, cuantizaciones estándar sin refinamiento GSQ-RCO |

No hay datos suficientes en la información proporcionada para comparar con modelos de otras familias (por ejemplo, Qwen3.8-Flash-Next original u otros MoE de tamaño similar) en parámetros activos, contexto o rendimiento de tareas.

## Limitaciones y advertencias

- La evaluación publicada mide divergencia KL frente al BF16, no precisión en tareas; no hay benchmarks de MMLU, HumanEval o GSM8K para esta cuantización.
- El proyector de visión no tiene evaluación de precisión publicada; su uso en tareas de imagen requiere validación propia.
- El nivel Q2_0 está marcado como experimental y presenta la mayor divergencia (KLD global de 0,424350); no se recomienda para producción sin pruebas.
- La lista oficial de idiomas soportados no está disponible; las mediciones cubren cinco idiomas, con mayor degradación en chino (KLD de 0,095915 en IQ3_S).
- La licencia swift-open-license-1.0 es de tipo "other" con acceso empresarial gestionado; es necesario revisar el texto completo antes de cualquier uso comercial.
- El número de parámetros activos no está disponible, lo que dificulta estimar el coste computacional por token.
- El nivel G8 está vinculado al motor Swift en acceso anticipado por invitación; su uso con llama.cpp estándar no está confirmado en la información disponible.
- Los archivos se distribuyen en dos shards por nivel; cargar solo un shard produce un modelo incompleto.
- Riesgo de alucinación y sesgos: no hay información específica publicada para esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo base BF16: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next
- GGUFs estándar: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GGUF
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF/blob/main/LICENSE
- Web del autor: https://ukisai.com
- Página de producto: https://ukisai.com/products/swift
- Motor Swift en acceso anticipado: https://github.com/UkisAI-EarlyAccess/swift.cpp-early-access
- Manifiesto de release: release-manifest.json (en el repositorio)
- Sumas de verificación: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Archivos de recuperación exacta: exact-source-recovery/README.md (en el repositorio)
- Artículos referenciados en los tags: arXiv:2604.18556 y arXiv:2605.00649 (sin título disponible en la información proporcionada)
