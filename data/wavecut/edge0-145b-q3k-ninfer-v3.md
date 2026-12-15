# WaveCut/Edge0-145B-q3k-NInfer-v3

## Resumen

Edge0-145B-q3k-NInfer-v3 es un artefacto de inferencia cuantizado del modelo Edge0-145B-q3k, publicado por WaveCut y empaquetado en el formato propietario `.ninfer` v3 para el motor NInfer-all. El modelo base es un transformer híbrido de tipo MoE latente (latent-MoE) que conserva el esqueleto de Qwen3.8-Flash-Next: Gated DeltaNet, atención dispersa (sparse attention), hiperconexiones, embeddings de n-gramas, router, experto compartido y bloque MTP (multi-token prediction).

Su rasgo arquitectónico distintivo es que cada una de las 48 capas de texto sustituye los 512 expertos enrutados convencionales por expertos latentes: cada experto pertenece a uno de 8 grupos y computa en la anchura latente de su grupo (1792), proyectada desde y hacia la dimensión del modelo (2560) mediante un codificador y un decodificador de grupo. El artefacto incluye además la torre de visión de Qwen3.8-Flash-Next en BF16 (0,9 GB), lo que habilita el pipeline image-text-to-text.

Es relevante ahora porque demuestra una ruta de cuantización agresiva (Q3_K / IQ4_NL en expertos, Q8_0 en proyecciones densas, Q2_0 en MTP) que comprime un modelo de 145B a 47,43 GiB en un único fichero, a costa de requerir un fork específico del motor de inferencia: las builds estándar de NInfer rechazan este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE latente: Gated DeltaNet, atención dispersa, hiperconexiones, router, experto compartido y bloque MTP; 48 capas de texto con 512 expertos enrutados en 8 grupos |
| Parametros totales | 145B (según nomenclatura del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K (gate y up de expertos), IQ4_NL (down de expertos), Q8_0 (codificadores/decodificadores de grupo, matrices MTP), Q2_0 (expertos MTP), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (etiquetada como "other") |
| Formato de pesos | `.ninfer` v3 (fichero único de 50.930.150.656 bytes / 47,43 GiB); bloques GGUF internos (`gguf_q2_0`, `ggml`) |

## Arquitectura y entrenamiento

El modelo parte del esqueleto de Qwen3.8-Flash-Next y sustituye los 512 expertos enrutados por capa por expertos latentes agrupados en 8 grupos. Cada grupo tiene una anchura latente de 1792, y un codificador y un decodificador de grupo proyectan desde y hacia la dimensión del modelo (2560). El artefacto conserva los bloques del release byte a byte y el motor los multiplica in situ. Los expertos enrutados ocupan 40,1 GB (Q3_K en gate/up, IQ4_NL en down, con escalas de columna por capa almacenadas como recíprocas FP32); los codificadores y decodificadores de grupo ocupan 3,74 GB en Q8_0; las etiquetas de grupo provienen de `labels.bin`.

La torre de visión es la de Qwen3.8-Flash-Next, tomada de `mmproj-Qwen3.8-Flash-Next-BF16.gguf` de ISTA-DASLab, en BF16 (0,9 GB): 27 bloques de anchura 1152 que fusionan parches 2×2 sobre la dimensión 2560 del modelo de texto, con los preprocesadores de imagen y vídeo de Qwen/Qwen3.8-Flash-Next. El bloque MTP usa expertos Q2_0 y matrices Q8_0. La tabla de n-gramas no está incluida: el modelo referencia su tabla por el SHA-256 de sus filas (`57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`), publicada aparte como WaveCut/Edge0-ngram-table-FP8-NInfer-all; NInfer-all acepta cualquier tabla con las mismas constantes de hash y geometría. Con la tabla IQ4_NL de Flash-Next (26,92 GiB) la perplejidad medida es 3,145938 frente a 3,127031 con la tabla FP8 (+0,60%, primeros 40 KB de WikiText, KV en INT8). No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text) gracias a la torre de visión incluida.
- Procesamiento de imagen y vídeo con los preprocesadores de Qwen3.8-Flash-Next.
- Predicción multi-token (bloque MTP) para decodificación especulativa interna.
- Enrutamiento MoE con 512 expertos latentes por capa en 8 grupos, más experto compartido.
- Modelado de n-gramas mediante tabla externa direccionada por hash.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal de imágenes en producción: el artefacto incluye la torre de visión en BF16 y el preprocesador de imagen/vídeo, por lo que puede alimentar pipelines de descripción de imágenes, moderación visual o extracción de información de documentos escaneados con un único fichero de 47,43 GiB.
- Despliegue en un solo nodo con VRAM limitada: la cuantización Q3_K/IQ4_NL de los expertos reduce el peso a 47,43 GiB, lo que permite servir el modelo en una GPU de 80 GB (A100/H100) o en un par de GPUs consumer de 24 GB con reparto de capas, siempre que se use NInfer-all.
- Investigación sobre MoE latente: el artefacto expone la separación entre codificadores/decodificadores de grupo (Q8_0) y expertos latentes (Q3_K/IQ4_NL), útil para estudiar el impacto de la cuantización por componente en modelos de este tipo.
- Evaluación de decodificación especulativa con MTP: el bloque MTP incluido permite medir ganancias de throughput frente a decodificación autoregresiva estándar en el motor NInfer-all.
- Procesamiento de vídeo por lotes: los preprocesadores de vídeo de Qwen3.8-Flash-Next habilitan tareas de resumen o etiquetado de clips en pipelines offline.
- Reproducción de mediciones de perplejidad: el autor documenta comparativas de perplejidad con distintas tablas de n-gramas (FP8 frente a IQ4_NL), lo que permite validar configuraciones en entornos de investigación.
- Sustitución de tablas de n-gramas en caliente: al aceptar NInfer-all cualquier tabla con las mismas constantes de hash, se puede intercambiar la tabla FP8 por la IQ4_NL (26,92 GiB) para ahorrar memoria a costa de un +0,60% de perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la perplejidad en los primeros 40 KB de WikiText con KV en INT8: 3,145938 con tabla de n-gramas IQ4_NL frente a 3,127031 con tabla FP8 (+0,60%).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 47,43 GiB; con KV en INT8 y overhead del motor, se requiere aproximadamente 50-56 GB de VRAM, más la tabla de n-gramas externa (26,92 GiB en IQ4_NL o tamaño equivalente en FP8).
- GPU recomendadas: A100 80 GB o H100 80 GB para carga completa en una sola GPU; configuraciones multi-GPU para repartir pesos y tabla de n-gramas.
- GPU consumer: no cabe en una RTX 4090 (24 GB) ni en una RTX 3090 (24 GB) en un solo dispositivo; requeriría reparto entre varias GPUs o descarga parcial a RAM/CPU.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all, desde el commit `72d1d8e04`), disponible en releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este fichero.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Edge0-145B-q3k-NInfer-v3 | 145B | no disponible | `.ninfer` v3 (47,43 GiB) | edge0-community-model-license-1.0 | Requiere NInfer-all; incluye torre de visión BF16 y MTP |
| Edge0-145B-q3k (base) | 145B | no disponible | GGUF / release original | edge0-community-model-license-1.0 | Release original de Edge0; no incluye torre de visión ni MTP según la model card |
| Qwen3.8-Flash-Next | no disponible | no disponible | GGUF (conversiones estándar) | no disponible | Esqueleto del que deriva Edge0; su torre de visión y tokenizer se reutilizan aquí |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de motor: el fichero solo funciona en NInfer-all; NInfer estándar lo rechaza. Esto limita portabilidad, soporte y reproducibilidad.
- Licencia: edge0-community-model-license-1.0 (etiquetada como "other"); deben revisarse las restricciones de uso comercial antes de desplegar en producción.
- Tabla de n-gramas externa: no está incluida en el fichero; el modelo la referencia por hash SHA-256 y requiere descargarla aparte, lo que añade decenas de GiB y un paso de configuración adicional.
- Idiomas no declarados: no hay información sobre cobertura lingüística; no se debe asumir multilingüismo sin evaluarlo.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, requiere validación en producción.
- Sesgos: no documentados en la información proporcionada.
- Cuantización agresiva: Q3_K/IQ4_NL en expertos y Q2_0 en MTP pueden degradar calidad respecto al release original; el autor solo reporta perplejidad en un fragmento corto de WikiText.
- Longitud de contexto no disponible: impide planificar cargas de trabajo de contexto largo sin medición previa.
- Mantenimiento: el autor solicita patrocinio para costear las GPU de desarrollo de NInfer-all, lo que supone un riesgo de continuidad del proyecto.
- Torre de visión de terceros: procede de ISTA-DASLab y de Qwen3.8-Flash-Next, con licencias propias que deben verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Edge0-145B-q3k-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-q3k
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla de n-gramas IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit 72d1d8e04 (soporte de expertos latentes y formatos `gguf_*`): https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit 57395b20b (soporte de tablas de n-gramas por hash): https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía de Edge0 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- NInfer (upstream): https://github.com/Neroued/ninfer
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
