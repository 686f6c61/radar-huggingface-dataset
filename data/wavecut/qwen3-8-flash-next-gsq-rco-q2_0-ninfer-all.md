# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all

## Resumen

WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all es un artefacto cuantizado en formato NInfer v3 del modelo Qwen3.8-Flash-Next, publicado originalmente por ISTA-DASLab en formato GGUF. El modelo base es un mixture of experts (MoE) de 125B parámetros con 48 capas, 512 expertos enrutados por capa y 10 expertos activos por token, lo que resulta en aproximadamente 6B parámetros activos. Esta variante está cuantizada a 2,40 bits por peso sobre los pesos del transformer, con un tamaño de repositorio de 41,0 GB.

La relevancia de este artefacto reside en su objetivo de despliegue eficiente en GPU de consumo: los tags del repositorio mencionan explícitamente RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000 como hardware objetivo. El formato NInfer v3, junto con el uso de decodificación especulativa mediante DFlash2 e MTP (multi-token prediction), permite servir el modelo con hasta 64 peticiones concurrentes, reutilización de prefijos de prompt y salida estructurada. El modelo es multimodal (pipeline image-text-to-text) e incluye una torre de visión en BF16 de 0,9 GB.

Es importante señalar que este artefacto solo funciona con NInfer-all, el fork de NInfer mantenido por el autor (iamwavecut), y no con las builds estándar de NInfer upstream, que rechazan estos ficheros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 36 capas Gated DeltaNet (atención lineal) y 12 capas de atención dispersa (QSA), más torre de visión con 27 bloques de ancho 1152 |
| Parámetros totales | 125B |
| Parámetros activos | ~6B (10 de 512 expertos enrutados activos por token, en 48 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_0 (expertos enrutados), Q2_0 a Q6_K por tensor en expertos compartidos, capas GDN y QSA; Q5_K y Q3_K en cabeza de salida y tabla de tokens; router en BF16; proyecciones de hiperconexión en Q8_0; torre de visión en BF16; 2,40 bits por peso en pesos del transformer |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | NInfer v3 (derivado de GGUF de ISTA-DASLab); torre de visión en mmproj GGUF BF16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE híbrida que combina 36 capas de Gated DeltaNet (atención lineal) con 12 capas de atención dispersa (QSA, Qwen Sparse Attention). Las capas MoE contienen 512 expertos enrutados por capa, con 10 activos por token, dando lugar a unos 6B parámetros activos sobre un total de 125B. La torre de visión corresponde a la arquitectura Qwen3.5/3.6, con 27 bloques de ancho 1152 que fusionan parches 2×2 sobre el modelo de texto de dimensión 2560, e incluye las configuraciones de preprocesamiento de imagen y vídeo del checkpoint original.

Esta variante cuantizada conserva los bloques ggml de cada tensor byte a byte respecto al GGUF de origen, salvo las proyecciones de hiperconexión, que se recuantizan de BF16 a Q8_0. El motor multiplica los bloques en el sitio. Q2_0 es la versión construida para velocidad, evitando formatos con tablas de búsqueda. El artefacto incluye el bloque MTP (multi-token prediction) y el drafter DFlash2 de incoai; NInfer usa DFlash2 por defecto para decodificación especulativa, con expertos en host y, en releases posteriores al 24 de diciembre de 2026, con todos los expertos en memoria de dispositivo para una petición. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto multimodal (pipeline image-text-to-text), con procesamiento de imagen y vídeo mediante la torre de visión incluida.
- Razonamiento y generación de texto mediante arquitectura MoE de 125B parámetros totales.
- Decodificación especulativa con DFlash2 y multi-token prediction (MTP) para acelerar la inferencia.
- Salida estructurada (structured output) soportada por el motor NInfer.
- Servicio de hasta 64 peticiones concurrentes con reutilización de prefijos de prompt.
- Componente n-gram table externo (publicado por separado) que el modelo referencia para su componente ngram.
- No se dispone de información sobre soporte de tool calling o function calling, agentes, capacidades multilingües específicas ni modo de razonamiento explícito en la documentación proporcionada.

## Casos de uso

- Inferencia local multimodal en GPU de consumo: el artefacto está diseñado para RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000, permitiendo ejecutar un MoE de 125B parámetros con ~6B activos en hardware de gama alta de consumo gracias a la cuantización a 2,40 bits.
- Servidor de alto rendimiento con concurrencia: NInfer permite servir hasta 64 peticiones simultáneas con reutilización de prefijos de prompt, adecuado para despliegues de atención al público con múltiples usuarios.
- Aplicaciones de imagen a texto: clasificación, descripción o preguntas sobre imágenes mediante la torre de visión Qwen3.5/3.6 integrada, con procesamiento de vídeo incluido.
- Generación acelerada con decodificación especulativa: el drafter DFlash2 y el bloque MTP reducen la latencia en generación autoregresiva frente a decodificación estándar.
- Despliegue de salida estructurada: para pipelines que requieren JSON u otros formatos restringidos, el motor ofrece structured output nativo.
- Experimentación con cuantización extrema: como referencia para investigar el impacto de 2,40 bits por peso en modelos MoE grandes, sirve para evaluar trade-offs de precisión y velocidad frente a cuantizaciones Q4 o Q8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 41,0 GB; la cuantización a 2,40 bits por peso sobre los pesos del transformer (Q2_0 en expertos enrutados) está orientada a caber en GPU de consumo.
- Hardware objetivo declarado en los tags: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer, rama master, build desde el commit 5395ec30b en adelante); imagen Docker ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta). Las builds estándar de NInfer upstream rechazan estos ficheros.
- Decodificación especulativa DFlash2 activa por defecto (salvable con `--spec`), con expertos en host; en releases posteriores al 24 de diciembre de 2026, todos los expertos en memoria de dispositivo para una petición.
- Concurrencia soportada: hasta 64 peticiones concurrentes.
- No se dispone de datos sobre latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all | 125B (6B activos) | no disponible | 2,40 bits/peso (Q2_0) | qwen-community-license-1.0 | Solo NInfer-all |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (base) | 125B (6B activos) | no disponible | GGUF mixto (Q2_0 a Q8_0) | qwen-community-license-1.0 (según repo base) | GGUF estándar (llama.cpp, NInfer) |
| WaveCut ngram table (componente auxiliar) | no aplica | no aplica | IQ4_NL | no disponible | NInfer-all |

La comparativa con otros modelos de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Compatibilidad restringida**: este artefacto solo funciona con NInfer-all, el fork de iamwavecut/ninfer; las builds estándar de NInfer upstream rechazan estos ficheros. Requiere el commit 5395ec30b (o posterior) de la rama master.
- **Cuantización agresiva**: 2,40 bits por peso sobre los pesos del transformer puede degradar la precisión del modelo; no se han publicado benchmarks que cuantifiquen la pérdida.
- **Componente externo obligatorio**: la tabla n-gram no está incluida en este fichero; el modelo referencia su tabla (hash SHA-256 dd55c289…6cc3) publicada como WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all.
- **Licencia restrictiva**: licencia qwen-community-license-1.0 (etiquetada como "other" en el repo); revisar los términos de uso comercial antes de producción.
- **Idiomas no declarados**: no se especifica lista de idiomas soportados.
- **Longitud de contexto no especificada**: no disponible en la documentación.
- **Riesgo de alucinación**: no cuantificado; aplica el riesgo habitual de modelos de generación de texto.
- **Sesgos**: no documentados en la información disponible.
- **Dependencia de mantenimiento**: el proyecto NInfer-all es mantenido por un desarrollador individual que busca patrocinadores; esto supone un riesgo para pipelines de producción que dependan de su continuidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
- Modelo base GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla n-gram auxiliar: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit mínimo requerido: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta)
- Papers referenciados en tags: arXiv 2604.18556, arXiv 2605.00649
