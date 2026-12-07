# WaveCut/Edge0-145B-q3k-NInfer-v3

## Resumen

Edge0-145B-q3k-NInfer-v3 es un artefacto de inferencia publicado por WaveCut para el motor NInfer (rama `ninfer-all`), construido a partir del modelo multimodal Edge0-145B-q3k del laboratorio Edge0. No es un modelo entrenado desde cero, sino una conversión cuantizada y empaquetada en un único fichero `.ninfer` de 47,43 GiB que contiene los pesos del modelo base en formatos GGML (Q3_K, IQ4_NL, Q8_0, Q2_0) junto con la torre de visión y el bloque MTP.

El modelo subyacente conserva la arquitectura de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, embedding n-gram, router, experto compartido y bloque MTP) pero sustituye los 512 expertos enrutados de cada capa de texto por "expertos latentes": cada experto pertenece a uno de 8 grupos y computa en la anchura latente de su grupo (1792), que un codificador y decodificador de grupo proyectan desde y hacia los 2560 del modelo. Se trata, por tanto, de un modelo de mezcla de expertos (MoE) latente con capacidades de imagen y vídeo.

Su relevancia es doble: por un lado, demuestra una técnica de compresión MoE basada en subespacios latentes compartidos por grupos de expertos; por otro, es un artefacto que solo funciona con builds específicos de NInfer-all (desde el commit `72d1d8e04`), lo que lo convierte en un caso de estudio de formatos de inferencia alternativos a llama.cpp. El pipeline declarado es image-text-to-text y la licencia es la Edge0 Community Model License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente sobre esqueleto Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, embedding n-gram, router, experto compartido, bloque MTP) con torre de visión |
| Parametros totales | no disponible (el nombre indica 145B; no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (valor de `--max-context` en el ejemplo de servicio; no se especifica el máximo arquitectónico) |
| Tipos de cuantizacion | Q3_K (gate/up de expertos), IQ4_NL (down de expertos), Q8_0 (codificadores/decodificadores latentes y matrices MTP), Q2_0 (expertos MTP), BF16 (torre de visión); tabla n-gram en FP8 o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.ninfer` (contenedor propio de NInfer v3); componentes internos en bloques GGML (`gguf_*`) |

## Arquitectura y entrenamiento

El modelo base Edge0-145B-q3k parte del esqueleto de Qwen3.8-Flash-Next y modifica la capa MoE: en lugar de 512 expertos enrutados independientes por capa, cada experto se asigna a uno de 8 grupos y opera en un espacio latente de dimensión 1792, proyectado hacia y desde la dimensión del modelo (2560) mediante codificadores y decodificadores de grupo. Esta compartición de subespacios reduce el coste de almacenamiento y cómputo manteniendo la diversidad de expertos. La arquitectura incluye además Gated DeltaNet, atención dispersa, hyper-connections, un embedding n-gram externo, un router y un experto compartido, más un bloque MTP (multi-token prediction) para decodificación especulativa.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del artefacto describe exclusivamente el proceso de conversión y empaquetado, no el entrenamiento del modelo base. La conversión se realizó con el comando `tools.convert` del repositorio NInfer-all, usando la receta `edge0_pack` y tomando como fuentes la revisión `d7de835c` de Edge0-145B-q3k, la revisión `812d96e1` de Qwen3.8-Flash-Next (configuración, tokenizer y preprocesadores) y la revisión `ed59f920` de ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF (torre de visión en BF16). Los bloques del release se conservan byte a byte y el motor los multiplica in situ.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 32768 tokens en la configuración de servicio indicada.
- Procesamiento de imagen y vídeo: incluye la torre de visión de Qwen3.8-Flash-Next (27 bloques de anchura 1152, fusión de parches 2×2 hacia 2560) y los preprocesadores de imagen y vídeo del modelo original.
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.
- Embedding n-gram externo para mejorar la perplejidad en texto (3,127031 con tabla FP8 en la medición reportada).
- Capacidades de código y matemáticas: no documentadas en la información disponible.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no disponibles (el tokenizer y la plantilla de chat provienen de Qwen3.8-Flash-Next, pero no se enumeran idiomas).
- Modo de razonamiento explícito (etiquetas think): no documentado en la información disponible.

## Casos de uso

- Análisis de documentos con imágenes: el modelo puede recibir páginas escaneadas o capturas y generar descripciones o extracciones textuales, gracias a la torre de visión integrada y a la ventana de 32k tokens para concatenar varias páginas en una sola petición.
- Procesamiento de vídeo de corta duración: los preprocesadores de vídeo de Qwen3.8-Flash-Next permiten muestrear fotogramas y formular preguntas sobre ellos, útil para moderación de contenido o resumen de clips.
- Asistencia conversacional multi-turno: con 32768 tokens de contexto se pueden mantener diálogos largos con historial extenso sin truncamiento agresivo, adecuado para soporte técnico o tutores virtuales.
- Generación aumentada por recuperación (RAG) multimodal: combinando el embedding n-gram y la ventana de contexto, el modelo puede ingerir fragmentos de documentación con figuras y responder preguntas que requieran cruzar texto e imagen.
- Investigación en compresión MoE: el artefacto sirve para reproducir y evaluar la técnica de expertos latentes agrupados, comparando perplejidad y calidad frente al modelo sin cuantizar.
- Despliegue en entornos con VRAM limitada: el modo `--expert-residency host` mantiene los 40,1 GB de expertos en memoria host fijada y cachea en GPU solo los más usados, lo que permite servir el modelo en una única GPU con menos VRAM que el tamaño total.
- Evaluación de motores de inferencia alternativos: útil para equipos que comparan NInfer frente a llama.cpp u otros runtimes en términos de latencia, throughput y fidelidad de cuantización.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es de perplejidad sobre los primeros 40 KB de WikiText con KV en INT8:

| Metrica | Valor |
|---|---|
| Perplejidad con tabla n-gram FP8 | 3,127031 |
| Perplejidad con tabla n-gram IQ4_NL (26,92 GiB) | 3,145938 (+0,60%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MMMU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El fichero completo ocupa 47,43 GiB; con `--expert-residency host` los 40,1 GB de expertos residen en RAM host fijada y solo se cachean en GPU los más utilizados, por lo que la VRAM necesaria depende del tamaño de caché configurado.
- RAM host: se requiere al menos ~40 GB de memoria fijada (pinned) para el modo de residencia en host, más el espacio para el resto de componentes (esqueleto, torre de visión, MTP, tabla n-gram).
- GPU recomendadas: no especificadas en la información disponible. Por el volumen de datos, se requiere una GPU con suficiente VRAM para el caché de expertos y el esqueleto; no se confirma compatibilidad con GPUs de consumo.
- Cabe en GPU de consumo: no confirmado. El tamaño del artefacto y la necesidad de memoria host fijada sugieren que no es viable en GPUs de consumo sin un servidor con RAM abundante.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`) desde el commit `72d1d8e04`; las builds estándar de NInfer rechazan el fichero. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Edge0-145B-q3k-NInfer-v3 | 145B (según nombre, no confirmado) | 32768 (config. de servicio) | edge0-community-model-license-1.0 | `.ninfer`, solo NInfer-all | MoE latente con visión y MTP |
| Edge0-145B-q3k (base) | 145B (según nombre) | no disponible | edge0-community-model-license-1.0 | Release original de Edge0 | Modelo sin cuantizar del que deriva este artefacto |
| Qwen3.8-Flash-Next | no disponible | no disponible | Qwen license | Múltiples (GGUF, safetensors) | Esqueleto arquitectónico del que parte Edge0 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero solo funciona con NInfer-all desde el commit `72d1d8e04`; las builds estándar de NInfer lo rechazan. Esto limita la portabilidad y obliga a usar un runtime poco extendido.
- Dependencia de un fichero externo: la tabla n-gram no está incluida y debe descargarse por separado (WaveCut/Edge0-ngram-table-FP8-NInfer-v3), verificando el SHA-256 `57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`.
- Licencia restrictiva: la Edge0 Community Model License 1.0 está etiquetada como `other`; no se detallan en la información disponible las condiciones exactas para uso comercial, por lo que es imprescindible revisar el fichero LICENSE antes de desplegar en producción.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de visión o con contexto largo.
- Sesgos: no documentados. El modelo hereda los sesgos del corpus de entrenamiento de Edge0-145B-q3k y de Qwen3.8-Flash-Next, no caracterizados en la model card.
- Idiomas: no se enumeran los idiomas soportados; el tokenizer es el de Qwen3.8-Flash-Next, pero no hay confirmación de cobertura multilingüe.
- Cuantización agresiva: los expertos usan Q3_K e IQ4_NL y el bloque MTP usa Q2_0, lo que puede degradar la calidad frente al modelo base sin cuantizar; la única métrica publicada (perplejidad en WikiText) no cubre tareas multimodales ni de razonamiento.
- Requisitos de memoria: el modo de residencia en host exige ~40 GB de RAM fijada, lo que puede no estar disponible en estaciones de trabajo convencionales.
- Estado del proyecto: el autor solicita patrocinio para costear las GPUs de NInfer-all, lo que indica un proyecto con recursos limitados y posible riesgo de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Edge0-145B-q3k-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-q3k
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Tabla n-gram IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de soporte de tablas n-gram: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía Edge0 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Modelo Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de referencia de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Contacto del autor (patrocinio): https://selit.ski/#contact
