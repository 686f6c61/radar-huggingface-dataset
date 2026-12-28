# Xylolabs/gemma-4-31B-it-GGUF

## Resumen

Xylolabs/gemma-4-31B-it-GGUF es una colección de 18 cuantizaciones GGUF publicadas por Xylolabs del modelo multimodal google/gemma-4-31B-it, distribuida en formato compatible con llama.cpp y con projectores separados para entrada de imagen. El modelo está orientado a la inferencia local de un modelo de 30.697.345.596 parámetros (~30,7 B) de la familia Gemma 4 en su variante instruct, capaz de procesar entradas de texto e imagen y de generar respuestas conversacionales.

El repo cubre un rango de tamaños que va desde los 7,156 GB (IQ1_S) hasta los 32,636 GB (Q8_0), lo que permite desplegar el modelo desde equipos con 24 GB de memoria hasta configuraciones de 48 GB con contexto de 64K. El archivo intermedio Q4_K_M (18,308 GB) coincide con el modelo BF16 en la elección del siguiente token el 93,7 % de las veces, según la tabla de fidelidad publicada por el autor, y Q8_0 alcanza un 98,8 % de coincidencia.

Su relevancia práctica reside en que permite ejecutar un modelo de ~31 B con capacidad de visión en hardware de consumo, usando el ecosistema llama.cpp (llama-cli y llama-server) y con soporte explícito de modo "thinking" desactivable mediante `enable_thinking:false`. El modelo base está bajo licencia Apache-2.0, aunque la model card solo declara idiomas inglés (en) y coreano (ko).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (no se detalla en la model card; el repositorio indica gemma4 y pipeline image-text-to-text) |
| Parametros totales | 30.697.345.596 (~30,7 B) según metadatos del Hub |
| Parametros activos | No es un modelo MoE según la información disponible |
| Longitud de contexto | 32K en configuraciones de 24-32 GB; 64K con Q8_0 en 48 GB (valores de la tabla de hardware del autor) |
| Tipos de cuantizacion | 18 variantes: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS-imat (imatrix), IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K y Q8_0 |
| Idiomas soportados | en, ko (según tags del repo y del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); projectores multimodales GGUF F16 (1,199 GB) y Q8_0 (0,810 GB) |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: se limita a indicar que deriva de google/gemma-4-31B-it mediante cuantización (base_model_relation: quantized). Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

El trabajo técnico publicado por Xylolabs se centra en la cuantización: produce 18 tamaños entre 7,156 GB y 32,636 GB, incluye una variante IQ4_XS con imatrix (IQ4_XS-imat), y publica métricas de fidelidad frente al modelo original BF16 medidas sobre ocho extractos de conversación (divergencia KL media y acuerdo top-1 del siguiente token). Los archivos de projector (mmproj) en F16 y Q8_0 habilitan la entrada de imagen en llama.cpp. El repositorio también menciona el uso de `--jinja` y la opción de desactivar el modo de razonamiento del chat template (`enable_thinking:false`) para respuestas directas.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y coreano, con el resto de idiomas no garantizados por la card.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text) mediante projectores mmproj en formato GGUF.
- Modo de razonamiento opcional a través del chat template, desactivable por parámetro (`enable_thinking:false`).
- Compatibilidad con llama.cpp: llama-cli y llama-server aceptan las mismas flags.
- Compatibilidad con integraciones de agentes de código, según el flujo de quickstart documentado por el autor.
- Ejecución con contexto extensible hasta 32K en configuraciones de 24-32 GB y hasta 64K en Q8_0 con 48 GB.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, audio ni agentes multi-paso especializados.

## Casos de uso

- Asistencia en escritorio local: un desarrollador puede ejecutar Q4_K_M (18,3 GB) en una GPU de 24 GB con `llama-cli --jinja -c 8192 -ngl 99`, obteniendo respuestas conversacionales de un modelo de 30,7 B sin conexión a servicios externos.
- Análisis de documentación con imágenes: usar los projectores mmproj F16 o Q8_0 junto con llama-server para describir capturas, diagramas o formularios en inglés y coreano.
- Atención al cliente multilingüe en inglés y coreano: el modelo puede gestionar hilos conversacionales largos aprovechando ventanas de 32K y desactivar el modo thinking para reducir latencia en respuestas directas.
- Generación de resúmenes de conversaciones extensas: la ventana de 64K con Q8_0 en 48 GB permite procesar hilos largos completos en una sola pasada.
- Despliegue en estación de trabajo con 24 GB: Q3_K_M (15,3 GB) ofrece un equilibrio de fidelidad (KL medio 0,1059, top-1 89,3 %) y huella de memoria para servidores individuales.
- Experimentación e investigación con cuantizaciones extremas: las variantes IQ1_S e IQ1_M permiten estudiar el impacto de la compresión en hardware muy limitado, con métricas publicadas de degradación frente a BF16.
- Integración en flujos de codificación asistida: el quickstart para agentes sugiere ejecutar el modelo desde un agente que invoque llama.cpp; útil en entornos con restricciones de privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye únicamente métricas de fidelidad de cuantización frente a BF16 (KL media y acuerdo top-1) sobre ocho extractos de conversación:

| Cuantizacion | Tamano (GB) | KL media | Top-1 |
|---|---:|---:|---:|
| Xylolabs IQ1_S | 7,156 | 3,3072 | 35,1 % |
| Xylolabs IQ1_M | 7,726 | 2,0431 | 52,5 % |
| Xylolabs IQ2_XXS | 8,530 | 0,9704 | 67,0 % |
| Xylolabs IQ2_XS | 9,530 | 0,6560 | 73,6 % |
| Xylolabs IQ2_S | 10,158 | 0,4892 | 77,0 % |
| Xylolabs IQ2_M | 10,749 | 0,3654 | 79,6 % |
| Xylolabs IQ3_XXS | 11,831 | 0,2274 | 84,6 % |
| Xylolabs Q2_K | 11,916 | 0,2210 | 84,3 % |
| Xylolabs IQ3_S | 13,761 | 0,1386 | 87,9 % |
| Xylolabs IQ3_M | 14,424 | 0,1145 | 88,7 % |
| Xylolabs Q3_K_M | 15,287 | 0,1059 | 89,3 % |
| Xylolabs IQ4_XS-imat | 16,736 | 0,0497 | 93,0 % |
| Xylolabs IQ4_NL | 17,284 | 0,0486 | 93,1 % |
| Xylolabs Q4_K_S | 17,396 | 0,0401 | 93,4 % |
| Xylolabs Q4_K_M | 18,308 | 0,0353 | 93,7 % |
| Xylolabs Q5_K_M | 21,846 | 0,0114 | 96,7 % |
| Xylolabs Q6_K | 25,201 | 0,0044 | 98,0 % |
| Xylolabs Q8_0 | 32,636 | 0,0015 | 98,8 % |

## Requisitos de hardware

- VRAM estimada por cuantización: 7,16 GB (IQ1_S) hasta 32,64 GB (Q8_0) solo para pesos; hay que añadir el projector para visión (0,81-1,20 GB) y la caché KV.
- Guía de memoria publicada por el autor: 24 GB → Q3_K_M (15,3 GB) con 32K de contexto; 32 GB → Q5_K_M (21,8 GB) con 32K; 48 GB → Q8_0 (32,6 GB) con 64K.
- GPU recomendadas: no se indica una lista concreta de modelos; por capacidad de memoria, configuraciones de 48 GB (A100 80GB, L40S, RTX 6000 Ada, etc.) son las que admiten Q8_0 con 64K; tarjetas de 24-32 GB son adecuadas para Q3_K_M y Q5_K_M.
- Caben en GPU de consumo: Q4_K_M (18,3 GB) y cuantizaciones inferiores entran en tarjetas de 24 GB (por ejemplo, RTX 4090 / 3090) con margen para caché; Q5_K_M encaja apurado en 24 GB y con holgura en 32 GB.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) con commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; `--jinja` para el chat template y `-ngl 99` para descarga completa en GPU.
- Latencia y throughput: no disponibles en la información proporcionada.
- El repo completo ocupa 272,5 GB, pero solo hay que descargar el archivo GGUF y el projector de la variante elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-GGUF | ~30,7 B | 32K-64K según cuantización | Si (projectores mmproj) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-31B-it | ~30,7 B | No disponible | Si (pipeline image-text-to-text) | Apache-2.0 | Pesos originales en Hugging Face |
| Xylolabs IQ1_S (misma colección) | ~30,7 B | 32K-64K | Si | Apache-2.0 | 7,156 GB, KL 3,3072, top-1 35,1 % |

No se dispone de información sobre otros modelos comparables (de tamaño similar o de la misma tarea) en la información proporcionada, por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- Idiomas: la card declara únicamente inglés y coreano; el rendimiento en castellano y otros idiomas no está documentado.
- Fidelidad en cuantizaciones bajas: IQ1_S e IQ1_M tienen KL media muy alta (3,3072 y 2,0431) y acuerdos top-1 de 35,1 % y 52,5 %, con riesgo significativo de degradación de calidad frente a BF16; para uso realista conviene Q4_K_M o superior.
- Arquitectura y entrenamiento no documentados en el repo GGUF: si se necesita caracterizar sesgos o comportamientos, hay que consultar el modelo base.
- Riesgo de alucinación: no se publican benchmarks de razonamiento, matemáticas ni fidelidad factual; los datos de cuantización solo miden proximidad al BF16, no precisión de respuestas.
- Licencia: Apache-2.0 en el repo y en la card; antes de uso comercial en producción del modelo base conviene verificar términos adicionales en el espacio de google/gemma-4-31B-it (no disponibles en la información dada).
- El uso de visibilidad requiere descargar los mmproj; sin ellos el modelo solo procesa texto.
- Se requiere una versión reciente de llama.cpp (commit indicado o posterior); versiones anteriores pueden fallar con el chat template o las capacidades multimodales.
- Nota del autor: Q2_K fue reemplazado el 2026-12-27 por una variante de igual tamaño con KL 0,221 en lugar de 0,383; archivos descargados con anterioridad deben renovarse.
- Repositorio con 0 likes y sin resultados de benchmarks independientes: no hay validación de terceros publicada en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-gguf/
- BENCHMARKS.md (metodología y comparativas con otras publicaciones): https://huggingface.co/Xylolabs/gemma-4-31B-it-GGUF/blob/main/BENCHMARKS.md
- Repositorio Tensix/BFP-GPTQ del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
