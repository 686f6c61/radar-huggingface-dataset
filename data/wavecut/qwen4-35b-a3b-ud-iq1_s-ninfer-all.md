# WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture of experts (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen. Esta ficha describe el artefacto de cuantización UD-IQ1_S en formato GGUF publicado por el usuario WaveCut, adaptado específicamente para el motor de inferencia NInfer-all (un fork de NInfer), no para motores estándar como llama.cpp o vLLM.

El modelo combina 40 capas con dos mecanismos de atención distintos: 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención dispersa (QSA), además de un bloque MTP (multi-token prediction) para decodificación especulativa, una torre de visión y un embedding de n-gramas con hash. El artefacto ocupa 32,4 GB e incluye pesos cuantizados de forma mixta por tensor (IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q4_K, Q5_K, Q8_0 y BF16 según el componente).

Su relevancia radica en que permite ejecutar un MoE multimodal de 35B en GPU de consumo (RTX 3090, RTX A6000) gracias a la cuantización agresiva a ~1 bit por peso en los expertos enrutados, aunque a costa de requerir un motor propietario y de una calidad degradada en los pesos más comprimidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención dispersa (QSA), con bloque MTP y torre de visión |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta por tensor: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q4_K, Q5_K, Q8_0, BF16 |
| Idiomas soportados | no disponible (la card menciona 1.024 tokens rusos frecuentes en el corpus de ranking del cabezal de propuesta) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (NInfer v3, no compatible con llama.cpp estándar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas que alterna dos mecanismos: 30 capas Gated DeltaNet (atención lineal con estado recurrente, eficiente en contexto largo) y 10 capas de atención dispersa QSA. Cada capa MoE contiene 256 expertos enrutados más un experto compartido; por token se activan 8 expertos enrutados y el compartido, lo que da los ~3B parámetros activos. Incluye además un embedding de n-gramas con hash, una torre de visión para entrada de imagen y vídeo, y un bloque MTP con su cabezal de propuesta para decodificación especulativa.

El artefacto de WaveCut conserva los bloques ggml del GGUF de Unsloth byte a byte, con dos excepciones: las 80 matrices de hiperconexión "up" se recuantizan de Q4_K a Q8_0 con el redondeo de referencia de ggml, y las matrices de hiperconexión "down" e "inject" se almacenan como Q8_0. Los expertos enrutados se distribuyen por tipo según capa y proyección: gate/up en IQ1_S (24 capas), IQ1_M (8) e IQ2_XXS (8); down en IQ2_XXS (32) e IQ2_XS (8). El cabezal de propuesta contiene 131.072 filas del cabezal de salida en Q4_K. La torre de visión es el `mmproj-BF16.gguf` de Unsloth (0,9 GB). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multietapa gracias al bloque MTP y decodificación especulativa.
- Comprensión de imagen y vídeo mediante la torre de visión incluida (pipeline image-text-to-text).
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen4-35B-A3B, sin benchmarks publicados en esta ficha).
- Decodificación especulativa nativa con el bloque MTP y su cabezal de propuesta.
- Soporte multilingüe: no disponible (solo se mencionan tokens rusos en el corpus de ranking del cabezal de propuesta).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Inferencia multimodal en GPU de consumo: ejecutar un MoE de 35B con visión en una RTX 3090 o RTX A6000 usando NInfer-all, aprovechando la cuantización IQ1_S para caber en 24-48 GB de VRAM.
- Decodificación especulativa de bajo coste: el bloque MTP incluido permite generar borradores de tokens y verificarlos con el cabezal completo, acelerando la generación en entornos con ancho de banda de memoria limitado.
- Procesamiento de documentos con imagen: la torre de visión en BF16 permite extraer información de capturas, diagramas o documentos escaneados en pipelines locales.
- Experimentación con arquitecturas híbridas SSM/atención: las 30 capas Gated DeltaNet hacen del modelo un banco de pruebas para investigar atención lineal frente a atención dispersa en contexto largo.
- Despliegue en estaciones de trabajo con presupuesto de VRAM ajustado: el artefacto de 32,4 GB cabe en una A6000 (48 GB) con margen para el contexto y en una 3090 (24 GB) solo con offloading parcial o contexto reducido.
- Evaluación comparativa de cuantizaciones extremas: útil para medir la degradación de calidad de IQ1_S frente a Q4_K o BF16 en tareas de razonamiento y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~32,4 GB de pesos más overhead de contexto y caché; en la práctica requiere ~34-40 GB para contexto moderado.
- GPU recomendadas: RTX A6000 (48 GB) para carga completa; RTX 3090 (24 GB) solo con offloading parcial o contexto muy reducido.
- Cabe en consumer GPU: sí, en RTX 3090 con cuantización IQ1_S y contexto limitado; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer, commit `e626020593` o posterior) o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. No es compatible con llama.cpp, vLLM, Ollama ni TGI estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Motor compatible | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (UD-IQ1_S, NInfer) | 35B totales / ~3B activos | no disponible | Apache 2.0 | NInfer-all | Hugging Face (WaveCut) |
| Qwen4-35B-A3B (GGUF Unsloth) | 35B totales / ~3B activos | no disponible | Apache 2.0 | llama.cpp, Ollama | Hugging Face (unsloth) |
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Transformers, vLLM | Hugging Face (Qwen) |

## Limitaciones y advertencias

- El artefacto solo funciona con NInfer-all; las builds estándar de NInfer lo rechazan. No es portable a llama.cpp, vLLM ni Ollama.
- La cuantización IQ1_S en los expertos enrutados (24 capas de gate/up) implica una degradación de calidad significativa frente al modelo en BF16 o Q4_K; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El archivo incluye el bloque MTP actualizado el 7 de diciembre de 2026; descargas anteriores tienen el bloque antiguo y deben repetirse.
- La caché de contexto en disco y los perfiles de expertos registrados con el archivo anterior no son compatibles con el nuevo artefacto.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la mención a 1.024 tokens rusos en el cabezal de propuesta sugiere un sesgo hacia el ruso en el corpus de ranking, sin más datos.
- Uso comercial permitido por la licencia Apache 2.0, pero la dependencia de un fork comunitario (NInfer-all) sin garantías de mantenimiento es un riesgo para producción.
- El autor solicita patrocinio para costear las GPU de desarrollo; no hay garantía de soporte continuado.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer.all
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
