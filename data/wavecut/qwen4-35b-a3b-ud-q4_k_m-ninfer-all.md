# WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixtura de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por Qwen (Alibaba). Esta ficha describe una cuantización comunitaria publicada por WaveCut: un artefacto GGUF de precisión mixta en formato NInfer v3, derivado de la cuantización dinámica UD-Q4_K_M de Unsloth y empaquetado específicamente para el fork NInfer-all del motor de inferencia NInfer.

El modelo combina 40 capas (30 Gated DeltaNet y 10 de atención dispersa QSA) con 256 expertos enrutados por capa, de los cuales se activan ocho más un experto compartido por token. Incluye además una torre de visión (pipeline image-text-to-text), una tabla de embeddings de n-gramas con hash y un bloque MTP (multi-token prediction) para decodificación especulativa.

Su relevancia práctica es que permite ejecutar un MoE multimodal de 35B con unos 3B activos en GPUs de consumo como la RTX 3090 o la RTX A6000, manteniendo los bloques de cuantización ggml byte a byte y re-cuantizando únicamente las matrices de hiperconexión del bloque MTP a Q8_0. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención dispersa (QSA), con bloque MTP |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | ~3B por token (8 expertos enrutados + 1 compartido de 256 por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Precisión mixta GGUF: Q4_K, Q5_K, Q6_K, IQ4_XS, Q8_0, BF16, FP32 (según tensor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado como artefacto NInfer v3 (repo de 74,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido de 40 capas: 30 capas Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención dispersa QSA. Cada capa contiene 256 expertos enrutados, con 8 activos más un experto compartido por token, lo que reduce el coste computacional a ~3B parámetros efectivos. Se añade una tabla de embeddings de n-gramas con hash, una torre de visión para entrada imagen-texto y un bloque MTP (bloque 40) con cabecera de propuesta para decodificación especulativa.

La cuantización de WaveCut conserva los bloques ggml originales del GGUF UD-Q4_K_M de Unsloth: expertos enrutados en Q4_K/Q5_K/IQ4_XS (gate y up) y Q5_K/Q6_K (down), expertos compartidos en Q8_0, capas QSA en Q8_0 con indexador BF16, capas Gated DeltaNet en Q8_0, cabecera de salida en Q8_0/Q5_K y routers en BF16. La cabecera de propuesta usa 131.072 filas de la cabecera de salida (incluidas 1.024 fichas rusas frecuentes). La torre de visión se incluye en BF16 (0,9 GB) con preprocesadores de imagen y vídeo. Las matrices de hiperconexión y del mezclador final del bloque MTP se re-cuantizan de Q5_K a Q8_0. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con activación eficiente (~3B parámetros activos).
- Procesamiento multimodal imagen-texto mediante torre de visión en BF16 (pipeline image-text-to-text).
- Decodificación especulativa con bloque MTP y cabecera de propuesta de 131.072 filas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la cabecera de propuesta incluye 1.024 fichas rusas frecuentes, lo que sugiere cobertura al menos parcial de ruso.
- Atención lineal con Gated DeltaNet para secuencias largas (longitud máxima no disponible).

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto está diseñado para RTX 3090 y RTX A6000 con el motor NInfer-all; al activar solo ~3B parámetros por token, permite ejecutar un MoE de 35B en 24-48 GB de VRAM con cuantización Q4_K_M mixta.
- Análisis de imágenes y documentos con texto: la torre de visión en BF16 permite tareas image-text-to-text (descripción de imágenes, extracción de información de capturas o diagramas) combinadas con generación de texto en el mismo modelo.
- Decodificación especulativa de alto rendimiento: el bloque MTP y la cabecera de propuesta reducen la latencia de generación al proponer varios tokens por paso, útil en servicios de chat interactivo.
- Procesamiento de secuencias largas: las 30 capas Gated DeltaNet ofrecen atención lineal con coste constante, adecuadas para resúmenes de documentos extensos o conversaciones multi-turno (contexto máximo no disponible).
- Despliegue en entornos con presupuesto de memoria ajustado: la precisión mixta (Q4_K para gate/up, Q5_K/Q6_K para down, Q8_0 para atención y compartidos) equilibra calidad y huella de memoria para servidores con una sola GPU.
- Investigación en cuantización y motores de inferencia: el artefacto preserva los bloques ggml byte a byte y documenta la re-cuantización del bloque MTP, lo que lo convierte en referencia para validar motores NInfer-all y comparar precisiones.
- Uso comercial con Apache 2.0: la licencia permisiva permite integrar el modelo en productos propietarios, siempre que se respete la atribución y se asuma la responsabilidad sobre sesgos y alucinaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 74,1 GB en disco, pero al ser MoE con ~3B activos la inferencia requiere cargar los pesos cuantizados; con Q4_K_M mixto se estima un rango de 20-24 GB para el modelo de texto más ~0,9 GB de la torre de visión, aunque no se proporciona una cifra oficial.
- GPU recomendadas: RTX 3090 (24 GB) y RTX A6000 (48 GB), según las etiquetas del autor; también cabría en GPUs de 24 GB o más con la cuantización indicada.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) según el autor; no se confirma para GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama master, commit e626020593 o posterior); el NInfer estándar rechaza el archivo. Se ofrece imagen Docker ghcr.io/iamwavecut/ninfer-all. No es compatible con llama.cpp, vLLM, Ollama ni TGI según la model card.
- Latencia y throughput: no disponibles; el bloque MTP está pensado para acelerar la decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha, cuantización WaveCut) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF NInfer v3, solo NInfer-all |
| Qwen4-35B-A3B (original Qwen) | 35B totales / ~3B activos | No disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen4-35B-A3B-GGUF (Unsloth UD-Q4_K_M) | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF estándar, compatible con llama.cpp |
| Modelos MoE comparables (p. ej. Mixtral 8x7B) | 46,7B totales / ~12,9B activos | 32K | Apache 2.0 | GGUF, vLLM, llama.cpp |

La comparativa se limita a variantes del mismo modelo base y a un MoE de referencia general; no se dispone de datos de rendimiento para comparar benchmarks. La diferencia clave de esta ficha frente al GGUF de Unsloth es el empaquetado NInfer v3 con bloque MTP actualizado y torre de visión integrada, a cambio de perder compatibilidad con motores estándar.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona en NInfer-all; el NInfer estándar lo rechaza y no es utilizable en llama.cpp, vLLM, Ollama ni TGI.
- Dependencia de un fork comunitario: NInfer-all es mantenido por un único autor que solicita patrocinio para costear GPU; el soporte a largo plazo no está garantizado.
- Bloque MTP actualizado el 7 de diciembre de 2026: descargas anteriores contienen el bloque antiguo y deben repetirse; las cachés de contexto en disco o perfiles de expertos previos quedan invalidados.
- Tabla de n-gramas ausente: el componente `ngram` no está incluido en el archivo y el modelo referencia su tabla por hash SHA-256, lo que puede afectar a funcionalidades dependientes de n-gramas.
- Idiomas no documentados: no se especifican los idiomas soportados; la presencia de 1.024 fichas rusas en la cabecera de propuesta sugiere cobertura parcial de ruso, pero no se confirma.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificar el límite real.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de seguridad, sesgos ni tasas de alucinación; en producción debe aplicarse validación de salidas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de cumplimiento y calidad recae en el integrador.
- Cuantización mixta agresiva: Q4_K en gate/up y Q5_K/IQ4_XS en down pueden degradar la calidad frente a BF16, especialmente en tareas de razonamiento matemático o código; no hay benchmarks que cuantifiquen la pérdida.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer.all
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
