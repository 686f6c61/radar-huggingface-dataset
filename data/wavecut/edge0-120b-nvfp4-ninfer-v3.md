# WaveCut/Edge0-120B-NVFP4-NInfer-v3

## Resumen

Edge0-120B-NVFP4-NInfer-v3 es un artefacto de cuantización en formato NInfer v3 del modelo Edge0-120B-NVFP4, publicado por el usuario WaveCut. No se trata de un modelo entrenado desde cero, sino de una conversión del release de Edge0 a un contenedor único de 39,58 GiB (42.499.525.888 bytes) que empaqueta pesos en bloques NVFP4, Q4_0, Q2_0, Q8_0 y BF16 para su ejecución con el motor NInfer-all (rama master de iamwavecut/ninfer-all). El modelo subyacente conserva el esqueleto de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, embedding de n-gramas, router, experto compartido y bloque MTP) y sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes agrupados en 8 grupos que computan en una anchura latente de 1280, proyectada desde y hacia las 2560 dimensiones del modelo mediante un encoder y un decoder de grupo.

La relevancia de este artefacto es fundamentalmente de infraestructura: permite servir un modelo de 120B parámetros con arquitectura MoE latente y torre de visión en una sola GPU de 48 GB, o bien con los expertos en memoria de host fijada (34,0 GB) cuando no cabe todo en VRAM. Incluye además la torre de visión de Qwen3.8-Flash-Next en BF16 (0,9 GB, 27 bloques de anchura 1152, fusión de parches 2×2 sobre las 2560 dimensiones del modelo de texto) y el bloque MTP del release, lo que habilita entrada image-text-to-text y decodificación especulativa multi-token.

Es importante subrayar que los builds estándar de NInfer rechazan este fichero: los expertos latentes y los formatos `gguf_*` solo existen en NInfer-all a partir del commit 72d1d8e04. La tabla de n-gramas no está incluida en el artefacto y debe descargarse por separado (WaveCut/Edge0-ngram-table-FP8-NInfer-v3), referenciada por el SHA-256 de sus filas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet, atención dispersa, hyper-connections y MoE de expertos latentes (8 grupos, anchura latente 1280 sobre 2560), más bloque MTP y torre de visión |
| Parámetros totales | 120B (según denominación del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en el comando de servicio; no se especifica el máximo arquitectónico) |
| Tipos de cuantización | NVFP4 (expertos enrutados), Q4_0 (encoders/decoders latentes), Q2_0 y Q8_0 (bloque MTP), BF16 (torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.ninfer` (contenedor único NInfer v3); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Edge0-120B-NVFP4 parte del esqueleto de Qwen3.8-Flash-Next: capas con Gated DeltaNet, mecanismo de atención dispersa, hyper-connections para el flujo residual, una tabla de embedding de n-gramas, un router de mezcla de expertos, un experto compartido y un bloque MTP (multi-token prediction). La modificación propia de Edge0 afecta a las 48 capas de texto: los 512 expertos enrutados de cada capa se reorganizan en 8 grupos, y cada experto computa en la anchura latente de su grupo (1280), con un encoder y un decoder de grupo que proyectan desde y hacia las 2560 dimensiones del modelo. El artefacto de WaveCut mantiene los bloques del release byte a byte y delega la multiplicación al motor NInfer.

En cuanto a los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), no se dispone de información en la documentación proporcionada. La model card describe exclusivamente el proceso de conversión y empaquetado, no el entrenamiento del modelo original. La innovación técnica destacable de este artefacto es el formato de almacenamiento: los expertos enrutados se guardan como bloques ggml NVFP4 (`gguf_nvfp4`: 64 valores en 36 bytes con cuatro escalas UE4M3) para gate, up y down, con los multiplicadores FP32 de cada experto tomados de las colas de registro del release; los encoders y decoders de grupo usan Q4_0 (1,42 GB); el bloque MTP usa expertos Q2_0 y matrices Q8_0; y la torre de visión se incorpora en BF16 desde el `mmproj-Qwen3.8-Flash-Next-BF16.gguf` de ISTA-DASLab. El tokenizador y la plantilla de chat son los de Qwen/Qwen3.8-Flash-Next, y el conversor rechaza cualquier release cuya vocabulario o merges difieran.

## Capacidades

- Generación de texto y razonamiento sobre el esqueleto Qwen3.8-Flash-Next, con mezcla de expertos latente para eficiencia en cómputo.
- Procesamiento image-text-to-text: la torre de visión incluida (27 bloques, anchura 1152, fusión de parches 2×2) permite entrada de imágenes y vídeo según las configuraciones de preprocesador de Qwen3.8-Flash-Next.
- Decodificación especulativa multi-token mediante el bloque MTP incluido en el artefacto.
- Embedding de n-gramas externo para reducción de perplejidad (tabla referenciada por SHA-256, descargable por separado).
- Soporte de contexto largo de hasta 32.768 tokens en la configuración de servicio documentada.
- Tool calling, function calling y comportamiento agéntico multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no están declarados.

## Casos de uso

- Servicio de un modelo de 120B en una única GPU de 48 GB: el artefacto NVFP4 comprime los expertos enrutados a 34,0 GB, de modo que con el resto de componentes (esqueleto, encoders latentes, MTP, visión) el total de 39,58 GiB cabe en una A6000, L40S o RTX 6000 Ada, permitiendo desplegar un MoE grande sin clúster multi-GPU.
- Despliegue en hardware con VRAM limitada: con los expertos en memoria de host fijada (34,0 GB) y solo los componentes activos en GPU, se puede servir el modelo en una estación de trabajo con una GPU consumer de 24 GB y suficiente RAM del sistema, a costa de latencia adicional por transferencia de expertos.
- Análisis de documentos con imágenes: la torre de visión integrada permite pasar páginas escaneadas, capturas o diagramas junto con texto y obtener respuestas que combinan comprensión visual y razonamiento textual en una sola llamada.
- Experimentación con decodificación especulativa: el bloque MTP incluido permite medir la ganancia de throughput frente a decodificación autoregresiva estándar en el motor NInfer-all, útil para investigación en optimización de inferencia.
- Evaluación de arquitecturas MoE latentes: investigadores que estudien el enrutamiento por grupos y la compresión de expertos pueden usar este artefacto para reproducir el comportamiento de Edge0-120B sin necesidad de reconstruir la pila de cuantización desde el release original.
- Procesamiento de vídeo e imagen en pipelines de contenido: las configuraciones de preprocesador de imagen y vídeo de Qwen3.8-Flash-Next permiten integrar el modelo en flujos de moderación, etiquetado o descripción automática de material audiovisual.
- Sustitución de tabla de n-gramas para ajuste de calidad: el motor acepta cualquier tabla con las mismas constantes de hash y geometría, lo que permite intercambiar la tabla FP8 por la IQ4_NL de Flash-Next (26,92 GiB) según el equilibrio deseado entre perplejidad y uso de disco.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es la comparación de perplejidad entre tablas de n-gramas:

| Configuración | Perplejidad | Diferencia |
|---|---|---|
| Tabla FP8 (WaveCut/Edge0-ngram-table-FP8-NInfer-v3) | 4,795757 | referencia |
| Tabla IQ4_NL de Flash-Next (26,92 GiB) | 4,850954 | +1,15% |

Medición sobre los primeros 40 KB de WikiText con KV en INT8. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 39,58 GiB para el artefacto completo en una sola GPU; 34,0 GB corresponden solo a los expertos enrutados en NVFP4.
- Configuración recomendada: una GPU de 48 GB (A6000, L40S, RTX 6000 Ada, A100 40/80 GB, H100) con todos los expertos residentes en VRAM.
- Configuración con memoria de host: los expertos (34,0 GB) en memoria de host fijada y el resto en GPU, lo que permite usar GPUs consumer de 24 GB (RTX 4090, RTX 3090) con suficiente RAM del sistema.
- Despliegue: exclusivamente mediante el motor NInfer-all (rama master de iamwavecut/ninfer-all) desde el commit 72d1d8e04; los builds estándar de NInfer rechazan el fichero. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Dependencia adicional: la tabla de n-gramas debe descargarse por separado (WaveCut/Edge0-ngram-table-FP8-NInfer-v3) y pasarse con `--ngram-table`; sin ella el modelo no dispone de su embedding de n-gramas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| Edge0-120B-NVFP4-NInfer-v3 (este) | 120B | 32.768 (config. documentada) | NVFP4 / Q4_0 / Q2_0 / Q8_0 / BF16 | edge0-community-model-license-1.0 | `.ninfer` |
| Edge0/Edge0-120B-NVFP4 (base) | 120B | no disponible | NVFP4 | edge0-community-model-license-1.0 | release original |
| Qwen3.8-Flash-Next | no disponible | no disponible | múltiples (incl. IQ4_NL, BF16) | licencia Qwen | GGUF, safetensors |
| Qwen3.8-Flash-Next-GSQ-RCO-GGUF (ISTA-DASLab) | no disponible | no disponible | GSQ-RCO | licencia Qwen | GGUF |

La comparativa se limita a los modelos mencionados en la documentación; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero solo funciona con NInfer-all desde el commit 72d1d8e04; cualquier build estándar de NInfer lo rechaza. Esto limita la portabilidad frente a formatos como GGUF o safetensors.
- Dependencia de un componente externo: sin la tabla de n-gramas (descarga separada, ~26,92 GiB en FP8) el modelo pierde su embedding de n-gramas y la perplejidad se degrada aproximadamente un 1,15% según la medición publicada.
- Licencia comunitaria: edge0-community-model-license-1.0 está etiquetada como `other`; es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial, ya que no se detallan aquí sus términos.
- Idiomas no declarados: no hay información sobre cobertura multilingüe, lo que impide garantizar calidad fuera del inglés sin evaluación previa.
- Sesgos y alucinación: no se han publicado análisis de sesgos ni tasas de alucinación en la información disponible.
- Madurez del ecosistema: el motor NInfer-all es un proyecto mantenido por un único desarrollador que busca patrocinio para costear las GPU; esto supone un riesgo de continuidad y soporte para despliegues en producción.
- Contexto máximo: el valor de 32.768 tokens aparece como ejemplo en el comando de servicio, no como límite arquitectónico confirmado; conviene verificar el máximo real del modelo base antes de diseñar aplicaciones con contexto largo.
- Artefacto de cuantización, no modelo original: cualquier limitación del modelo Edge0-120B-NVFP4 subyacente (sesgos, calidad de razonamiento, cobertura lingüística) se hereda aquí, y la cuantización NVFP4/Q2_0 puede introducir degradación adicional no cuantificada en la documentación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Edge0-120B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-120B-NVFP4
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Tabla de n-gramas IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Motor NInfer: https://github.com/Neroued/ninfer
- Motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de soporte de tablas de n-gramas alternativas: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía de Edge0 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Modelo Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de ISTA-DASLab con la torre de visión: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Contacto del autor para patrocinio: https://selit.ski/#contact
