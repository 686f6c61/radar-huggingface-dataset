# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3

## Resumen
Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros desarrollado por Qwen, con unos 3.000 millones de parámetros activos por token. Combina 30 capas Gated DeltaNet con 10 capas de atención dispersa (QSA), 256 expertos enrutados por capa (8 activos por token más un experto compartido), un tower de visión, un bloque MTP (predicción multi-token) y una tabla de embeddings de n-gramas con hash (PLE). El artefacto aquí descrito es una cuantización comunitaria de tipo GGUF realizada por WaveCut sobre la cuantización GSQ-RCO de ISTA-DASLab, empaquetada en formato NInfer v3 y pensada para un fork del motor de inferencia denominado NInfer-all.

Esta variante IQ3_S ocupa 18,2 GB en disco y promedia 3,50 bits por peso, con precisión mixta asignada tensor a tensor: los expertos enrutados usan tipos IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S; los expertos compartidos, routers, tablas de tokens y proyecciones n-gram están en Q8_0 o BF16. La relevancia práctica es que permite ejecutar un modelo MoE multimodal de 35B con un presupuesto de bits muy reducido, orientado específicamente a GPUs de gama alta de consumo como la RTX 3090.

El modelo destaca por incluir spec decoding nativo: el fichero contiene la torre de visión, el bloque MTP con su cabeza de propuesta (131.072 filas de la cabeza de salida) y el drafter DFlash2 de RadixArk. La contrapartida es que el artefacto es incompatible con NInfer upstream y solo funciona en NInfer-all, lo que limita su portabilidad fuera de ese ecosistema.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa + experto compartido, tower de visión, bloque MTP |
| Parametros totales | 35.000 millones (aproximado, según el identificador 35B-A3B) |
| Parametros activos | ~3.000 millones (8 de 256 expertos por token + compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precisión mixta: IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0 y BF16; media de 3,50 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (NInfer v3, formato gguf_* específico de NInfer-all) |

## Arquitectura y entrenamiento
La arquitectura combina dos mecanismos de secuencia: 30 capas de Gated DeltaNet (un modelo de estado espacio recursivo con compuerta) intercaladas con 10 capas de atención dispersa (QSA). Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, más un experto compartido, un esquema de enrutamiento habitual en modelos MoE de gran escala. Adicionalmente incorpora una tabla de embeddings de n-gramas con hash (PLE) que se proyecta en BF16, y un bloque MTP (multi-token prediction) que actúa como drafter para decodificación especulativa. La cabeza de propuesta recupera las 131.072 filas más frecuentes de la cabeza de salida para proyectar borradores, lo que es específico de la implementación de spec decoding de NInfer.

La cuantización proviene de GSQ (quantización granular por tensor o por grupo) y RCO, un asignador que decide el tipo ggml de cada tensor según un presupuesto de tamaño total. En este artefacto se conservan los bloques ggml del GGUF de ISTA-DASLab byte a byte, salvo las matrices de hyper-connection, que se recuantizan a Q8_0. El bloque MTP fue actualizado el 7 de diciembre de 2026 con los pesos que Qwen publicó ese día, tomados del GGUF actualizado de ISTA-DASLab (revisión cd2fc3d8); el resto de pesos es idéntico byte a byte. No se dispone de información sobre datos de entrenamiento, número de tokens, composicióndel dataset ni procesos de RLHF/DPO en la documentación proporcionada.

## Capacidades
- Generación de texto autoregresiva y razonamiento de múltiples pasos mediante el mecanismo MoE.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, con tower de visión incluido en el fichero).
- Decodificación especulativa acelerada mediante MTP y drafter DFlash2: predice varios tokens por paso con la cabeza de propuesta.
- Soporte de tool calling y function calling: no se indica en la documentación, pero es esperable en la familia Qwen; no disponible como confirmación explícita.
- Capacidades de agentes y razonamiento multi-step: no confirmado explícitamente en la documentación.
- Capacidad multilingüe: los idiomas soportados figuran como no disponibles.
- Expertos compartidos por capa que reducen la varianza en tareas de conocimiento general.
- Integración con el motor NInfer-all: decodificación con RadixArk DFlash2 y bloque MTP activo.

## Casos de uso
- Inferencia de imagen a texto en un presupuesto de VRAM reducido: el tower de visión está incluido en el GGUF de 18,2 GB y, con cuantización IQ3_S, cabe junto a KV cache en una GPU de 24 GB (RTX 3090), lo que permite responder preguntas sobre imágenes en local.
- Generación de código asistida con decodificación especulativa: el bloque MTP y el drafter DFlash2 aceleran la generación de código al proponer múltiples tokens por paso, útil en asistentes de programación que requieren baja latencia.
- Razonamiento de múltiples pasos y agentes: el modelo combina 3B de parámetros activos con 256 expertos enrutados, lo que permite escalar a reasoning complejo manteniendo coste de inferencia reducido; se integraría en pipelines agénticos siempre que se acepte depender de NInfer-all.
- Atención al cliente multimodal automatizada: conversaciones multi-turno con imágenes de ticket o producto, usando el tower de visión y la arquitectura híbrida (DeltaNet + QSA) que permite procesar contexto sin recálculo completo de atención; no obstante, la longitud de contexto no está documentada.
- Despliegue en estaciones de trabajo de investigación con RTX 3090: al ser un artefacto orientado específicamente a esa GPU, es adecuado para experimentos de cuantización, evaluación de precisión mixta IQ1_M-IQ3_S y comparación de tipos de bloque.
- Decodificación especulativa de código abierto: el bloque MTP publicado por Qwen el 7 de diciembre y la cabeza de propuesta permiten evaluar algoritmos de drafting y medir tasa de aceptación de propuestas sobre modelos MoE de 35B.
- Procesamiento de documentos con tablas e imágenes: al combinar visión y capacidad textual amplia, se puede usar para extracción de información estructurada en pipelines de investigación documental.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el fichero de pesos ocupa 18,2 GB en disco; con cuantización IQ3_S (3,50 bits/peso) se requiere aproximadamente 19-20 GB de VRAM para pesos, más KV cache y activaciones de los expertos activos (los pesos individuales se mantienen residentes por bloques ggml, con la monitorización de caché de expertos del motor).
- GPU recomendadas: RTX 3090 (24 GB), que es la GPU de referencia del autor según las etiquetas; el fichero está dimensionado para ella. No hay recomendaciones explícitas para A100, H100 o RTX 4090 en la información proporcionada.
- Consumo en GPUs de consumo: cabe en RTX 3090 y RTX 4090 (24 GB) con margen limitado; no cabe en GPUs de 16 GB o menos para la versión completa con visión.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), bien desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (`cuda12.9` para Pascal y Volta). NInfer upstream y llama.cpp no son compatibles según la documentación.
- Latencia y throughput estimados: no disponible.
- Requisito adicional: el motor NInfer-all necesita soporte para la familia de modelos y los formatos `gguf_*`; solo funciona desde el commit `bd95713857` en adelante (release `2026-12-06.2`).

## Comparativa con modelos similares

| Modelo | Parámetros totales/activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este artefacto, IQ3_S NInfer v3) | 35B / ~3B | no disponible | Apache 2.0 | Solo NInfer-all (GGUF NInfer v3) |
| Qwen4-35B-A3B original (Qwen) | 35B / ~3B | no disponible | Apache 2.0 | Pesos originales en Hugging Face, requiere motor compatible |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / ~3B | no disponible | Apache 2.0 | GGUF con GSQ-RCO, probablemente para llama.cpp/NInfer upstream |
| Qwen4-35B-A3B con cuantización estándar (por ejemplo, sin GSQ-RCO) | 35B / ~3B | no disponible | Apache 2.0 | no disponible |

La principal diferencia frente a los otros artefactos es que este está empaquetado en NInfer v3 e incluye el bloque MTP actualizado y el drafter DFlash2, lo que habilita decodificación especulativa, pero restringe la ejecución a NInfer-all. No se dispone de datos cuantitativos de rendimiento ni de contexto para comparar viabilidad.

## Limitaciones y advertencias
- Restricción de motor: el artefacto no funciona en NInfer upstream ni en llama.cpp; requiere el fork NInfer-all. Cualquier intento de usar motores estándar fallará según la documentación.
- Precisión mixta agresiva: la cuantización baja a IQ1_M e IQ2_XXS en algunos tensores de expertos enrutados (1 capa de gate/up en IQ1_M, 2 en IQ2_XXS, etc.), lo que puede degradar calidad en esos expertos y provocar más alucinaciones o errores de cálculo en tareas que activen esos pesos.
- Artefacto reempaquetado y fechado: el bloque MTP se actualizó el 7 de diciembre de 2026 con pesos nuevos de Qwen; los ficheros descargados antes contienen el bloque antiguo y es necesario redescargar. La caché de contexto en disco o el perfil de expertos registrados con el fichero anterior se invalidan.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y las cuantizaciones comunitarias pueden tener obligaciones de atribución; no se detallan términos adicionales.
- Idiomas: los idiomas soportados no están documentados, por lo que no se garantiza calidad multilingüe más allá del inglés.
- Longitud de contexto: no disponible; la arquitectura híbrida DeltaNet + QSA puede tener un límite efectivo menor del esperado frente a transformers estándar.
- Dependencia de un proyecto comunitario con financiación precaria: el autor manifiesta que paga los alquileres de GPU de su bolsillo y busca patrocinadores a largo plazo; el mantenimiento del motor no está garantizado.
- Modelo de 35B con expertos: aunque solo activa ~3B parámetros, todos los bloques de expertos deben residir en memoria (18,2 GB en disco), por lo que no cabe en GPUs de 16 GB sin técnicas de offload adicional.
- Sesgos y alucinaciones: no se documentan sesgos conocidos, pero al tratarse de un modelo multimodal y MoE de gran escala son esperables los riesgos habituales de generación no verificada.

## Enlaces
- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3
- Modelo base GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit concreto de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/tree/2026-12-06.2
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit del bloque MTP en el modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Paper citado (referencia): arxiv:2604.18556
- Paper citado (referencia): arxiv:2605.00649
