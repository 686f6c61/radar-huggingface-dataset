# WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS-NInfer-all

## Resumen

Muse Glimmer 1.5 30B GSQ-RCO IQ2_XS es una conversión al formato NInfer v4 de la cuantización GSQ-RCO IQ2_XS que ISTA-DASLab publicó en GGUF del modelo multimodal Muse Glimmer 1.5 30B de Meta. Se trata de un modelo denso de 30.000 millones de parámetros capaz de procesar texto, imágenes y vídeo, empaquetado en un único fichero de 13,61 GiB que incluye los pesos de texto cuantizados a una media de 2,50 bits por peso, la torre de visión original de Meta y el drafter DFlash2 para decodificación especulativa.

El interés de esta ficha radica en su perfil de despliegue: según el autor, con Linux sin interfaz gráfica sirve 65.536 tokens de contexto con borradores especulativos sobre una GPU de 12 GB, y en una RTX 4090 alcanza 87,2 tok/s en decodificación con borradores a 4.066 tokens de contexto y 81,1 tok/s a 63.994 tokens. Es, por tanto, una de las pocas vías para ejecutar un modelo multimodal de 30B con contexto largo en hardware de consumo.

La contrapartida es clara: IQ2_XS es la variante de menor precisión de las tres publicadas por el autor (frente a IQ2_S e IQ3_XXS) y la que más calidad pierde. Además, el artefacto solo funciona con el runtime NInfer-all, no con llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto, imagen y vídeo) con torre de visión y drafter DFlash2 para decodificación especulativa |
| Parametros totales | 30.000 millones (modelo base Muse Glimmer 1.5 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens con borradores en una GPU de 12 GB (Linux headless); el ejemplo de ejecución usa `--max-context 8192` |
| Tipos de cuantizacion | IQ2_XS (2,50 bits por peso de media, cuantización de precisión mixta GSQ-RCO); variantes hermanas IQ2_S (2,75 bits) e IQ3_XXS (3,00 bits) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v4); el GGUF de origen está en ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, un transformer denso de 30.000 millones de parámetros con capacidad de lectura de texto, imágenes y vídeo. La torre de visión y el drafter DFlash2 proceden de la release NVFP4 de Meta (`meta-models/Muse-Glimmer-1.5-30B-NVFP4` y su asistente), y se han integrado en el mismo fichero que los pesos de texto cuantizados.

La cuantización GSQ-RCO IQ2_XS fue producida por ISTA-DASLab y promedia 2,50 bits por peso. La conversión a NInfer v4 la realiza WaveCut, manteniendo los mismos pesos que el GGUF original. El runtime emplea decodificación especulativa con el drafter DFlash2, que es lo que permite las tasas de decodificación reportadas en RTX 4090. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`--reasoning-effort low`, y `xhigh` en las evaluaciones de ISTA-DASLab).
- Comprensión de imágenes y vídeo (pipeline `image-text-to-text`).
- Procesamiento de contexto largo: hasta 65.536 tokens con borradores en una GPU de 12 GB en Linux headless.
- Decodificación especulativa mediante el drafter DFlash2 incluido en el fichero.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, function calling y uso como agente: no disponible en la información proporcionada.
- Modo de pensamiento extendido: sí, mediante el parámetro `--reasoning-effort`.

## Casos de uso

- Análisis de documentos largos con imágenes en hardware de consumo: el modelo puede procesar hasta 65.536 tokens de contexto con borradores en una GPU de 12 GB, lo que permite cargar informes extensos con figuras, tablas escaneadas o capturas y hacer preguntas sobre ellos sin segmentar el documento.
- Asistente de vídeo en local: al aceptar entrada de vídeo, se puede usar para resumir grabaciones, extraer acciones o responder preguntas sobre clips en un portátil con RTX 4090 o similar, sin enviar el material a la nube.
- Razonamiento matemático y científico en estación de trabajo: los benchmarks de ISTA-DASLab en el GGUF de origen (AIME25 97,50, GPQA-Diamond 86,87 con esfuerzo `xhigh`) lo sitúan como candidato para resolver problemas de competición y preguntas de nivel doctorado en local.
- Generación de código con verificación: LiveCodeBench v6 de 85,90 en el GGUF de origen lo hace adecuado para autocompletado y generación de funciones en entornos con requisitos de privacidad, siempre que se acepte la pérdida de calidad de IQ2_XS.
- Evaluación de modelos cuantizados: investigadores que comparan IQ2_XS, IQ2_S e IQ3_XXS pueden usar este artefacto junto a sus hermanos para medir el impacto de la precisión en NLL (2,1163 frente a 1,9457 y 1,9242) y en velocidad de decodificación.
- Prototipado de pipelines multimodales con contexto largo: el runtime NInfer-all permite experimentar con ventanas de decenas de miles de tokens y decodificación especulativa en una sola GPU, algo inviable con el modelo en BF16 (que requiere del orden de 60 GB solo para pesos).

## Benchmarks y rendimiento

Datos reportados por ISTA-DASLab para el GGUF de origen en llama.cpp con esfuerzo de razonamiento `xhigh`, comparados con el modelo BF16:

| Benchmark | IQ2_XS (GGUF origen) | BF16 |
|---|---|---|
| AIME25 | 97,50 | 100,00 |
| GPQA-Diamond | 86,87 | 90,74 |
| LiveCodeBench v6 | 85,90 | 91,05 |

Métricas de calidad y velocidad del propio artefacto NInfer-all:

| Metrica | IQ2_XS | IQ2_S | IQ3_XXS |
|---|---|---|---|
| Bits por peso (media) | 2,50 | 2,75 | 3,00 |
| Tamano del fichero | 13,61 GiB | 14,37 GiB | 15,13 GiB |
| Pesos de texto en GPU (mas 2,5 GiB de RAM de host para la tabla de tokens) | 7,72 GiB | 8,48 GiB | 9,24 GiB |
| NLL medio sobre 2.013 tokens de texto (menor es mejor) | 2,1163 | 1,9457 | 1,9242 |
| RTX 4090, 4.066 tokens: decodificación con borradores | 87,2 tok/s (178,2 con borradores) | 81,0 tok/s (173,8) | 75,3 tok/s (139,6) |
| RTX 4090, 63.994 tokens: decodificación con borradores | 81,1 tok/s (119,7) | 83,6 tok/s (139,3) | 70,8 tok/s (108,8) |

Nota del autor: los benchmarks no se repitieron en NInfer; los pesos son los mismos que el GGUF de origen.

## Requisitos de hardware

- VRAM: 7,72 GiB de pesos de texto en GPU más 2,5 GiB de memoria de host para la tabla de tokens; el fichero completo ocupa 13,61 GiB en disco.
- GPU mínima según el autor: 12 GB en Linux headless, con 65.536 tokens de contexto y borradores activados.
- GPU recomendadas: RTX 4090 (datos de rendimiento publicados); cualquier NVIDIA con 12 GB o más en Linux headless.
- En consumer GPU: sí, en tarjetas de 12 GB o superiores; en 24 GB el autor recomienda el artefacto NVFP4 por conservar más calidad.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-23.1 o posterior (binarios para Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all`). No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: 87,2 tok/s sin borradores y 178,2 tok/s con borradores a 4.066 tokens en RTX 4090; 81,1 y 119,7 tok/s respectivamente a 63.994 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (NLL) | Licencia | Runtime |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B IQ2_XS (esta ficha) | 30B denso | 65.536 en 12 GB | 2,1163 | Apache 2.0 | NInfer-all |
| Muse Glimmer 1.5 30B IQ2_S | 30B denso | 32.768 en 12 GB | 1,9457 | Apache 2.0 | NInfer-all |
| Muse Glimmer 1.5 30B IQ3_XXS | 30B denso | 131.072 en 16 GB | 1,9242 | Apache 2.0 | NInfer-all |
| Muse Glimmer 1.5 30B NVFP4 | 30B denso | No disponible | No disponible | Apache 2.0 | NInfer-all (recomendado en 24 GB) |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad notable: IQ2_XS es la variante con peor NLL de las tres (2,1163 frente a 1,9457 de IQ2_S); el propio autor recomienda usar IQ2_S siempre que quepa.
- Dependencia total de un runtime: solo funciona con NInfer-all 2026-12-23.1 o posterior; no hay soporte en llama.cpp, vLLM ni Ollama.
- Requiere Linux headless para el contexto de 65.536 tokens en 12 GB; en Windows o con entorno gráfico las cifras pueden variar (no se especifican).
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; los benchmarks de razonamiento muestran una caída de entre 2,5 y 5 puntos frente a BF16, lo que sugiere mayor probabilidad de errores en tareas complejas.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base y los artefactos de origen deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado y sin validación comunitaria.
- El autor solicita patrocinio para mantener las GPU de desarrollo, lo que indica que el mantenimiento del runtime puede no estar garantizado a largo plazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_XS-NInfer-all
- GGUF de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Variante IQ2_S: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ2_S-NInfer-all
- Variante IQ3_XXS: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS-NInfer-all
- Variante NVFP4: https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-NVFP4-NInfer-all
- Runtime NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-23.1
- Guía de configuración de Muse Glimmer: https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html#gsq-rco-iq2_xs-and-iq2_s
- Contacto del autor: https://selit.ski/#contact
