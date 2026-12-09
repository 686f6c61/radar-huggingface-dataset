# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, desarrollado por el equipo Qwen de Alibaba. Este repositorio concreto, publicado por el usuario WaveCut, no contiene el modelo original sino un artefacto de inferencia empaquetado para el motor NInfer v3: un unico fichero de 13,94 GiB que integra los pesos cuantizados en formato GGUF, la torre de vision, el bloque MTP (multi-token prediction) y un drafter especulativo DFlash2.

El punto de partida es la cuantizacion GSQ-RCO IQ2_S de ISTA-DASLab, que comprime los pesos a aproximadamente 2,75 bits por peso combinando cuantizacion por tensor (GSQ) con una asignacion de tipo ggml por tensor bajo un presupuesto de tamano (RCO). WaveCut reempaqueta ese GGUF en el formato propietario `.ninfer` del motor NInfer, preservando los bloques ggml byte a byte y anadiendo componentes que el GGUF original no incluye, como la torre de vision en BF16 y el drafter especulativo.

La relevancia de este artefacto es practica: permite ejecutar un MoE de 35B con vision y decodificacion especulativa en una unica GPU de consumo (el tag del repositorio apunta a RTX 3090) gracias a la combinacion de cuantizacion agresiva, atencion hibrida y decodificacion con drafter. La contrapartida es que solo funciona con una bifurcacion no oficial del motor NInfer (`iamwavecut/ninfer-all`), no con las builds estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 Gated DeltaNet + 10 atencion dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido por token, bloque MTP, torre de vision |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta por tensor: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 y FP32 segun componente; media de 2,75 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario del motor NInfer v3); pesos base en GGUF; repo de 44,4 GB, fichero principal de 13,94 GiB |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atencion: 30 capas de Gated DeltaNet (una variante de atencion lineal con estado recurrente y compuertas) y 10 capas de atencion dispersa QSA. El bloque MoE tiene 256 expertos enrutados por capa con 8 activos mas un experto compartido, lo que da los aproximadamente 3B de parametros activos. Ademas incorpora un embedding n-gram con hash (PLE), un bloque MTP con cabeza de propuesta y una torre de vision. Los detalles de entrenamiento (numero de tokens, composicion del corpus, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion de este artefacto es el empaquetado: GSQ cuantiza cada tensor de forma independiente y RCO le asigna un tipo ggml bajo un presupuesto de tamano, de modo que las proyecciones de gate y up de los expertos van en IQ1_S a IQ3_S mientras las keys y values de atencion se mantienen en BF16. El motor multiplica los bloques en su sitio sin descomprimir. Se anade decodificacion especulativa mediante el drafter DFlash2 (5 capas sobre las features de las capas 19, 23, 27, 31 y 35, 0,5 GiB en GPU) y un bloque MTP con cabeza de propuesta limitada a las 131.072 filas mas frecuentes del vocabulario.

## Capacidades

- Generacion de texto y razonamiento multi-turno con arquitectura MoE de activacion dispersa.
- Procesamiento de imagen y video a texto (pipeline `image-text-to-text`), con torre de vision en BF16 y preprocesadores de imagen y video incluidos.
- Decodificacion especulativa con drafter DFlash2 y bloque MTP, que acelera la generacion al proponer varios tokens por paso.
- Embedding n-gram con hash para mejorar la representacion de secuencias frecuentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto esta disenado para caber en una RTX 3090 (24 GB) gracias a los 13,94 GiB del fichero y a la cuantizacion de 2,75 bits por peso, lo que permite ejecutar un MoE de 35B en hardware de gama alta domestica.
- Descripcion y analisis de imagenes: la torre de vision en BF16 permite tareas de image-to-text como alt-text, moderacion visual o extraccion de datos de capturas y documentos escaneados.
- Analisis de video: los preprocesadores de video incluidos habilitan resumen y descripcion de clips sin necesidad de un modelo de vision separado.
- Generacion de texto asistida por drafter: en escenarios de baja latencia (autocompletado, chat interactivo) la decodificacion especulativa con DFlash2 reduce el tiempo por token respecto a la decodificacion estandar.
- Investigacion sobre cuantizacion extrema: util para estudiar el impacto de IQ1/IQ2 en calidad frente a BF16, ya que el artefacto conserva los bloques ggml originales y permite comparaciones byte a byte.
- Despliegue en entornos con VRAM limitada: al integrar pesos, vision, MTP y drafter en un unico fichero, simplifica el aprovisionamiento en maquinas con un solo GPU y evita gestionar multiples artefactos.
- Evaluacion de motores de inferencia alternativos: sirve como banco de pruebas para comparar NInfer frente a llama.cpp o vLLM en modelos MoE hibridos con atencion lineal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero principal ocupa 13,94 GiB; con overhead de contexto y cache de expertos, se recomienda al menos 20-24 GB de VRAM. El drafter DFlash2 anade 0,5 GiB en GPU.
- GPU recomendadas: RTX 3090 (24 GB) segun el tag del repositorio; previsiblemente tambien RTX 4090 (24 GB), A100 (40/80 GB) y H100 (80 GB) con margen amplio.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090; en tarjetas de 16 GB o menos requeriria offloading parcial a RAM.
- Opciones de despliegue: exclusivamente el motor NInfer, y solo la bifurcacion `iamwavecut/ninfer-all` desde el commit `bd95713857` (release 2026-12-06.2). Las builds estandar de NInfer rechazan el fichero. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (este artefacto) | 35B | ~3B | no disponible | 2,75 bits/peso | Apache 2.0 | NInfer-all unicamente |
| Qwen4-35B-A3B GSQ-RCO GGUF (ISTA-DASLab) | 35B | ~3B | no disponible | 2,75 bits/peso | Apache 2.0 | llama.cpp y derivados (GGUF) |
| Qwen4-35B-A3B original (Qwen) | 35B | ~3B | no disponible | BF16 | Apache 2.0 | Transformers, vLLM, TGI |

La diferencia clave frente al GGUF de ISTA-DASLab es el formato y el motor: este artefacto anade torre de vision, MTP actualizado y drafter DFlash2 en un unico fichero, pero pierde portabilidad al requerir una bifurcacion concreta de NInfer. Frente al modelo original en BF16, la ganancia es de tamano (13,94 GiB frente a decenas de GB) a costa de precision en los pesos.

## Limitaciones y advertencias

- Dependencia de motor no oficial: solo funciona con `iamwavecut/ninfer-all` desde un commit concreto; las builds estandar de NInfer rechazan el fichero. Esto implica riesgo de mantenimiento y de compatibilidad futura.
- Cuantizacion muy agresiva: IQ1_S e IQ2_XXS en la mayoria de expertos ruteados degradan la calidad frente a BF16, especialmente en tareas de razonamiento fino y matematicas.
- Actualizacion del bloque MTP: los ficheros descargados antes del 7 de diciembre de 2026 contienen una version antigua del bloque MTP y deben descargarse de nuevo; el identificador de artefacto cambio, por lo que las cache de contexto y los perfiles de expertos previos se invalidan.
- La tabla n-gram no esta incluida en este fichero: se publica por separado en `WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3` y el motor debe resolverla.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue mas alla del ingles sin evaluacion propia.
- Riesgo de alucinacion: inherente a los modelos generativos y agravado por la cuantizacion extrema en los expertos.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base Qwen4.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del motor y del drafter (RadixArk) debe verificarse por separado.
- El repositorio tiene 3.820 descargas y 1 like, lo que sugiere validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor NInfer: https://github.com/Neroued/ninfer
- Bifurcacion NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit requerido: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-06.2
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Paper GSQ (arXiv 2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv 2605.00649): https://arxiv.org/abs/2605.00649
- Contacto del autor: https://selit.ski/#contact
