# WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-all

## Resumen

Este repositorio de WaveCut contiene un artefacto para NInfer-all (un fork de NInfer) que empaqueta en un único paquete el modelo Gemma 4 31B it en su variante "heretic" descensurada, cuantizado en GGUF IQ4_XS con imatrix, junto con dos drafters de bloques para decodificación especulativa: DFlash y DSpark. Gemma 4 31B es el modelo base de Google; la variante heretic de coder3101 reduce los rechazos mediante ablación de direcciones de rechazo, y mradermacher produce la cuantización IQ4_XS con matriz de importancia.

El valor práctico del artefacto es que, en una sola descarga de 20,3 GB, ofrece el modelo cuantizado sin recuantizar (los bloques del GGUF se conservan byte a byte) más los dos drafters, de modo que NInfer-all pueda acelerar la generación con decodificación especulativa en una RTX 3090. No es un modelo nuevo ni un fine-tuning: es un empaquetado de inferencia con formato propietario del runtime NInfer v3, que no funciona en NInfer upstream ni en llama.cpp, vLLM u Ollama.

La relevancia es acotada: interesa a quienes ya usan NInfer-all y quieren probar Gemma 4 31B descensurado con aceleración especulativa en hardware de gama alta de consumo, así como a quienes estudian artefactos de decodificación especulativa con drafters de bloques. Para el resto de usuarios, la recomendación es usar el GGUF original de mradermacher o el modelo oficial de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida: 60 bloques (50 de ventana deslizante y 10 de atención completa) de anchura 5376; MLP GeGLU denso de anchura 21.504 |
| Parametros totales | 31.000 millones (según nombre del modelo base); desglose exacto no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; la ventana deslizante de los bloques es de 2048 posiciones y el drafter DFlash cubre 2048 posiciones en cuatro capas |
| Tipos de cuantizacion | IQ4_XS (imatrix, de mradermacher); tabla de tokens y cabeza atada en Q6_K; normas y escalares de capa en FP32; proyecciones de los drafters en Q8_G32 (8 bits, grupos de 32, escalas FP16); normas de drafters en BF16; cabeza Markov de DSpark en dos tablas BF16 de 262144 × 256 |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | Artefacto NInfer v3 (librería `ninfer`); bloques internos derivados de GGUF IQ4_XS; no compatible con GGUF estándar ni safetensors |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B it de Google, un transformer denso con 60 bloques de anchura 5376, de los cuales 50 usan atención de ventana deslizante y 10 atención completa, y un MLP GeGLU de anchura 21.504. La variante heretic de coder3101 aplica ablación para eliminar las direcciones de rechazo; su model card reporta 15 rechazos en 100 prompts de prueba frente a 99 de 100 del modelo original, con una divergencia KL de 0,0434 respecto a Google, medidos sobre el tune en BF16 (no remedidos sobre este archivo). mradermacher convierte ese tune a GGUF con cuantización IQ4_XS e imatrix.

El artefacto de WaveCut no reentrena el modelo: conserva los bloques del GGUF byte a byte y añade dos drafters de bloques para decodificación especulativa. DFlash (de manateelazycat) tiene cinco capas de anchura 5376 (cuatro de ventana deslizante de 2048 posiciones y una de atención completa), MLP de 10.752, 64 cabezas de consulta sobre 8 de clave-valor de 128, y lee los estados ocultos tras los bloques 1, 12, 23, 35, 46 y 57 para redactar un bloque de 16 posiciones en una sola pasada por la cabeza atada del modelo con su soft cap de 30. DSpark (de Hikari07jp) comparte backbone, reentrenado desde el drafter DFlash de z-lab, y añade una cabeza Markov de rango 256 que condiciona cada borrador al anterior. Cada ejecución carga solo el drafter indicado con `--spec dflash` o `--spec dspark`.

## Capacidades

- Generación de texto en inglés y en los idiomas que soporte el modelo base (los idiomas concretos no están documentados en la información proporcionada).
- Razonamiento y conversación multi-turno propias de un modelo instruct de 31B; el tune "it" original de Google no está aquí, sino su variante descensurada.
- Generación de código, matemáticas y tareas de conocimiento general esperables en Gemma 4 31B; no se han publicado benchmarks específicos de esta variante.
- Respuestas a solicitudes que el modelo original de Google rechaza, gracias a la ablación heretic (sin garantía de calidad equivalente).
- Decodificación especulativa mediante dos drafters de bloques (DFlash y DSpark) que aceleran la generación en NInfer-all.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta información.
- No se documenta modo de pensamiento (etiquetas think) ni otras capacidades especiales del modelo base.

## Casos de uso

- Investigación sobre decodificación especulativa: comparar el rendimiento de DFlash frente a DSpark sobre el mismo modelo cuantizado en una RTX 3090, midiendo aceptación de borradores y tokens por segundo con `--spec dflash` y `--spec dspark`.
- Evaluación de cuantización IQ4_XS con imatrix: analizar la pérdida de calidad respecto a BF16 del tune heretic en tareas de generación libre, dado que los bloques del GGUF se conservan sin recuantizar.
- Experimentación con modelos descensurados en entornos controlados: probar el efecto de la ablación de rechazos en sets de prompts propios, sabiendo que este archivo no reemplaza al modelo oficial para producción.
- Desarrollo de pipelines de inferencia con NInfer-all: servir el modelo con el contenedor `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) en un nodo con RTX 3090 para generar texto en lotes modestos.
- Reproducción de resultados de terceros: el autor reporta cinco respuestas de prueba byte a byte idénticas entre la compilación sin drafters y la versión con drafters desde el commit `3516fe5e`, útil como caso de prueba de regresión del runtime.
- Docencia o demostración sobre formato de artefactos de inferencia: ejemplo de cómo un runtime propietario puede encapsular modelo y drafters en un solo paquete con proyecciones en Q8_G32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato cuantitativo del modelo base heretic (no de este archivo) es el reportado por coder3101: 15 rechazos en 100 prompts frente a 99 de 100 del modelo original de Google, con divergencia KL de 0,0434 respecto a él, sobre el tune en BF16.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,3 GB; el modelo IQ4_XS más un drafter (las proyecciones de los drafters están en Q8_G32) se aproxima a ese tamaño. Reservar al menos unos 22-24 GB de VRAM para pesos y caché de contexto, cifra estimada a partir del tamaño del repo (no confirmada en la información proporcionada).
- GPU objetivo declarada: RTX 3090 (24 GB), indicada en las etiquetas del repositorio; es el mínimo razonable para cargar el artefacto completo.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más (RTX 3090, RTX 4090, RTX 5090); no cabe en tarjetas de 16 GB o menos.
- Despliegue: exclusivamente NInfer-all, el fork de iamwavecut; el NInfer upstream no lo soporta y el formato no es compatible con vLLM, llama.cpp, Ollama ni TGI. Instalación desde GitHub Releases o con la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (variante `cuda12.9` para Pascal y Volta).
- Requisito de versión: los drafters exigen NInfer-all desde el commit `3516fe5e` (PR #517); compilaciones anteriores desde `ce57d546` cargan el archivo solo en decodificación normal y abortan con `--spec dflash` o `--spec dspark`.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación especulativa con drafters de bloques de 16 posiciones está pensada para aumentar tokens por segundo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-all (este) | 31B | no disponible (ventana deslizante 2048 por bloque) | sin benchmarks publicados | Apache-2.0 (enlace a licencia Gemma 4) | solo NInfer-all; 644 descargas, 1 like |
| google/gemma-4-31B-it | 31B | no disponible en esta ficha | referencia de calidad; 99/100 rechazos reportados | licencia Gemma 4 | Hugging Face, amplio soporte de runtimes |
| coder3101/gemma-4-31B-it-heretic | 31B | no disponible en esta ficha | 15/100 rechazos, KL 0,0434 frente a Google (BF16) | no disponible en esta ficha | Hugging Face, formato original |
| mradermacher/gemma-4-31B-it-heretic-i1-GGUF | 31B | no disponible en esta ficha | misma cuantización IQ4_XS sin drafters | Apache-2.0 / Gemma 4 según repo | GGUF, compatible con llama.cpp, Ollama, etc. |
| z-lab/gemma-4-31B-it-DFlash | drafter (5 capas) | 2048 posiciones en ventana deslizante | no disponible | no disponible en esta ficha | Hugging Face, para usar junto a Gemma 4 31B |

## Limitaciones y advertencias

- Modelo descensurado: la ablación heretic elimina la mayoría de rechazos, de modo que responderá solicitudes que Google rechaza. Es responsabilidad del operador poner salvaguardas propias por delante; no usar sin filtros en productos de cara al público.
- Riesgo de alucinación propio de Gemma 4 31B y potencialmente alterado por la ablación; no hay benchmarks que cuantifiquen la degradación en razonamiento o código.
- Sesgos no evaluados en esta variante; hereda los del modelo base y los efectos de la ablación.
- Idiomas soportados no declarados en la información disponible.
- Licencia: el archivo declara Apache-2.0 con enlace a la licencia de Gemma 4 de Google; revisar los términos de Gemma 4 antes de uso comercial, dado que el modelo base es de Google.
- Compatibilidad muy restringida: solo funciona en NInfer-all; no sirve con llama.cpp, vLLM, Ollama ni TGI. NInfer upstream no lo soporta.
- Los drafters requieren NInfer-all desde el commit `3516fe5e`; compilaciones anteriores no cargan con `--spec dflash` ni `--spec dspark`.
- Los números de heretic (15/100 rechazos, KL 0,0434) se midieron sobre el tune en BF16 y no se han remedido sobre este archivo.
- Proyecto mantenido por un autor individual que pide patrocinio a largo plazo para pagar GPU; riesgo de continuidad del mantenimiento.
- Contexto efectivo no documentado: la ventana deslizante de 2048 posiciones es de los bloques, pero la longitud máxima de secuencia de Gemma 4 31B no aparece en la información proporcionada.
- Tamaño del repo (20,3 GB) exige espacio en disco y descarga considerable; verificar integridad del artefacto.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-all
- Modelo base (GGUF): https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-i1-GGUF
- Tune heretic de coder3101: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash: https://huggingface.co/manateelazycat/Gemma-4-31B-IT-Heretic-Draft-DFlash
- Drafter DSpark: https://huggingface.co/Hikari07jp/DSpark-Gemma-4-31B-draft
- Drafter DFlash de z-lab: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit mínimo para drafters: https://github.com/iamwavecut/ninfer-all/commit/3516fe5e3e262c3d3733d5ad1a6222a5e669747a
- PR de soporte de drafters: https://github.com/iamwavecut/ninfer-all/pull/517
- NInfer upstream: https://github.com/Neroued/ninfer
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Contacto del autor para patrocinio: https://selit.ski/#contact
