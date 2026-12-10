# WaveCut/Edge0-145B-q3k-NInfer-v3

## Resumen

Edge0-145B-q3k-NInfer-v3 es un artefacto de inferencia del modelo Edge0-145B-q3k publicado por el usuario WaveCut para el motor NInfer-all. No se trata de un modelo entrenado desde cero, sino de una conversión empaquetada del release original de Edge0 en un único fichero de 47,43 GiB que el motor NInfer-all puede multiplicar in situ. El modelo subyacente conserva el esqueleto de Qwen3.8-Flash-Next (Gated DeltaNet, atención dispersa, hyper-connections, embedding de n-gramas, router, experto compartido y bloque MTP) y sustituye los 512 expertos enrutados de cada capa de texto por expertos latentes agrupados en 8 grupos que computan en una anchura latente de 1792, proyectada desde y hacia las 2560 dimensiones del modelo.

La relevancia de esta ficha es doble: por un lado documenta un modelo MoE de 145B parámetros con capacidades de visión (pipeline image-text-to-text) y una arquitectura híbrida poco habitual; por otro, ilustra el formato de empaquetado NInfer v3, que exige una rama específica del motor (NInfer-all) y rechaza los builds estándar. El artefacto incluye la torre de visión de Qwen3.8-Flash-Next en BF16 (0,9 GB) y el bloque MTP, pero no incluye la tabla de n-gramas, que se publica por separado y se referencia mediante el SHA-256 de sus filas.

El modelo está pensado para despliegues con requisitos de memoria ajustados: los expertos enrutados se cuantizan a Q3_K en gate y up e IQ4_NL en down, mientras que el esqueleto y los codificadores/decodificadores de grupo mantienen precisiones superiores (Q8_0). La licencia es la edge0-community-model-license-1.0, de tipo "other", lo que obliga a revisar los términos antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida basada en Qwen3.8-Flash-Next: Gated DeltaNet, atención dispersa, hyper-connections, router, experto compartido, bloque MTP y expertos latentes agrupados |
| Parámetros totales | 145B (según el nombre del modelo; no se detalla el desglose exacto en la información disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q3_K (gate y up de expertos enrutados), IQ4_NL (down de expertos enrutados), Q8_0 (codificadores/decodificadores de grupo y matrices MTP), Q2_0 (expertos del bloque MTP), BF16 (torre de visión); tabla de n-gramas externa en FP8 o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | edge0-community-model-license-1.0 (tipo "other") |
| Formato de pesos | NInfer v3 (fichero único `.ninfer` de 50.930.150.656 bytes / 47,43 GiB); componentes internos en ggml Q3_K, IQ4_NL, Q8_0, Q2_0 y BF16; tokenizer y chat template de Qwen3.8-Flash-Next |

## Arquitectura y entrenamiento

El modelo subyacente, Edge0-145B-q3k, parte del esqueleto de Qwen3.8-Flash-Next y lo modifica en la capa de expertos: en lugar de 512 expertos enrutados por capa con cómputo completo, cada experto pertenece a uno de 8 grupos y opera en la anchura latente de su grupo (1792 dimensiones). Un codificador y un decodificador de grupo proyectan entre esa anchura latente y las 2560 dimensiones del modelo. Se conservan los componentes del esqueleto original: Gated DeltaNet, atención dispersa, hyper-connections, la tabla de embedding de n-gramas, el router, el experto compartido y el bloque MTP (multi-token prediction). La torre de visión es la de Qwen3.8-Flash-Next, con 27 bloques de anchura 1152 que fusionan parches 2×2 sobre las 2560 dimensiones del modelo de texto, e incluye preprocesadores de imagen y vídeo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El artefacto NInfer v3 no reentrena nada: mantiene los bloques del release byte a byte y el motor los multiplica in situ. La innovación técnica destacable es el propio formato de empaquetado y la representación de expertos latentes: los expertos enrutados ocupan 40,1 GB en Q3_K/IQ4_NL con escalas de columna por capa almacenadas como recíprocos FP32, los codificadores/decodificadores de grupo 3,74 GB en Q8_0, y el bloque MTP se guarda con expertos Q2_0 y matrices Q8_0. La tabla de n-gramas no viaja en el fichero; el modelo la identifica por el SHA-256 de sus filas (`57496326706760c564e80ed401f6b26a7d6b340cc05966502675c8dc01ef8fd9`), y NInfer-all puede leer cualquier tabla con la misma geometría y constantes de hash.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es image-text-to-text, con torre de visión de Qwen3.8-Flash-Next y preprocesadores de imagen y vídeo.
- Procesamiento de imágenes y vídeo: 27 bloques de visión de anchura 1152 con fusión de parches 2×2 sobre las 2560 dimensiones del modelo de texto.
- Predicción multi-token (MTP): el bloque MTP incluido permite decodificación especulativa o generación de varios tokens por paso, según la implementación del motor.
- Embedding de n-gramas: componente del esqueleto que aporta señal léxica adicional; requiere una tabla externa referenciada por hash.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el tokenizer es el de Qwen3.8-Flash-Next, pero no se detallan los idiomas cubiertos.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos con imagen y texto: el modelo puede recibir páginas escaneadas o capturas y generar descripciones o extracciones estructuradas gracias a la torre de visión integrada y al pipeline image-text-to-text.
- Descripción y etiquetado de vídeo: los preprocesadores de vídeo de Qwen3.8-Flash-Next permiten alimentar secuencias de fotogramas para generar resúmenes o metadatos; adecuado para catalogación de archivos audiovisuales.
- Asistentes multimodales en本地 despliegue: al empaquetarse en un único fichero de 47,43 GiB con cuantizaciones agresivas en los expertos, encaja en servidores con VRAM limitada frente a un BF16 del modelo completo.
- Investigación sobre arquitecturas MoE latentes: el artefacto permite reproducir y medir el comportamiento de expertos agrupados en anchura latente 1792 sin reentrenar, útil para estudiar enrutamiento y eficiencia.
- Evaluación de decodificación especulativa con MTP: el bloque MTP incluido sirve para comparar latencia y aceptación de tokens especulativos frente a decodificación autoregresiva estándar.
- Pruebas de motores de inferencia alternativos: al requerir NInfer-all desde el commit `72d1d8e04`, el artefacto es un banco de pruebas para validar compatibilidad de formatos ggml (Q3_K, IQ4_NL, Q8_0, Q2_0) en un motor no estándar.
- Generación de texto con contexto léxico aumentado: la tabla de n-gramas externa (FP8, 48,38 GiB en disco) permite medir el impacto en perplejidad (3,127031 con FP8 frente a 3,145938 con IQ4_NL) en tareas de modelado de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la perplejidad sobre los primeros 40 KB de WikiText con KV en INT8: 3,127031 con la tabla de n-gramas FP8 y 3,145938 con la tabla IQ4_NL (+0,60%).

| Métrica | Valor |
|---|---|
| Perplejidad (WikiText, primeros 40 KB, KV INT8, tabla FP8) | 3,127031 |
| Perplejidad (WikiText, primeros 40 KB, KV INT8, tabla IQ4_NL) | 3,145938 (+0,60%) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero pesa 47,43 GiB y la tabla de n-gramas se lee desde disco (16 filas por token), por lo que su tamaño (48,38 GiB en FP8 o 26,92 GiB en IQ4_NL) no consume VRAM.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del artefacto, se requiere al menos una GPU con 48 GB o más de memoria para cargar los pesos en VRAM, o bien descarga parcial a CPU/RAM.
- ¿Cabe en GPU de consumo? No disponible; con 47,43 GiB de pesos, no cabe en GPUs de consumo de 24 GB sin offloading.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), desde el commit `72d1d8e04`; los builds estándar de NInfer rechazan el fichero. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización del artefacto | Licencia | Motor |
|---|---|---|---|---|---|
| Edge0-145B-q3k-NInfer-v3 | 145B (MoE latente) | no disponible | Q3_K / IQ4_NL / Q8_0 / Q2_0 / BF16 | edge0-community-model-license-1.0 | NInfer-all |
| Edge0-145B-q3k (release original) | 145B (MoE latente) | no disponible | no disponible | edge0-community-model-license-1.0 | NInfer / edge0-strata |
| Qwen3.8-Flash-Next | no disponible | no disponible | BF16, IQ4_NL (tabla n-gramas) | Qwen (terceros incluidos) | NInfer y otros |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de benchmarks cruzados ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Compatibilidad restringida: los builds estándar de NInfer rechazan el fichero; solo funciona con NInfer-all desde el commit `72d1d8e04`, lo que limita su uso en producción a entornos que puedan mantener esa rama.
- Dependencia de un fichero externo: sin la tabla de n-gramas (FP8 o IQ4_NL) el modelo no puede operar según lo documentado; la tabla FP8 recomendada ocupa 48,38 GiB adicionales en disco.
- Licencia "other": la edge0-community-model-license-1.0 debe revisarse antes de cualquier uso comercial; no se detallan aquí sus términos.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo generativo multimodal, es esperable, pero no hay evaluación publicada.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; el tokenizer es el de Qwen3.8-Flash-Next, pero no se especifican idiomas ni longitud de contexto.
- Ausencia de benchmarks estándar (MMLU, HumanEval, GSM8K): solo se reporta perplejidad en WikiText, insuficiente para evaluar calidad en tareas.
- El artefacto no incluye la tabla de n-gramas ni garantiza que tablas de otros formatos mantengan la misma perplejidad; la tabla IQ4_NL empeora un 0,60%.
- La torre de visión proviene de un tercero (ISTA-DASLab) y su licencia se rige por el fichero `third-party/Qwen-LICENSE.txt` incluido.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Edge0-145B-q3k-NInfer-v3
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-q3k
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Tabla de n-gramas IQ4_NL de Flash-Next: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/72d1d8e0439974779201f8537a2915de0b52f155
- Commit de soporte de tablas por hash: https://github.com/iamwavecut/ninfer-all/commit/57395b20b4ee9c4ac792146d82ffac6b28396a9b
- Guía Edge0 en NInfer-all: https://github.com/iamwavecut/ninfer-all/blob/master/docs/edge0.md
- Modelo Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Contacto del autor (patrocinio): https://selit.ski/#contact
