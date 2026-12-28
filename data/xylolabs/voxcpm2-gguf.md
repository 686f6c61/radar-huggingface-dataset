# Xylolabs/VoxCPM2-GGUF

## Resumen

Xylolabs/VoxCPM2-GGUF es la version cuantizada en formato GGUF del modelo de texto a voz VoxCPM2, desarrollado originalmente por OpenBMB. La cuantizacion, realizada por Xylolabs con metodo imatrix, permite ejecutar un modelo de sintesis de voz de aproximadamente 1.471.744.128 parametros (1,47 mil millones) en hardware de consumo, reduciendo el peso de los ficheros desde el modelo base BF16 hasta tan solo 0,76 GB en la variante Q3_K_M y 0,92 GB en Q4_K_M.

VoxCPM2 es un modelo de texto a voz autoregresivo con difusion, sin tokenizador, que genera audio a 48 kHz en 30 idiomas sin necesidad de etiquetas de idioma. Incluye diseno de voz a partir de descripciones en lenguaje natural, clonacion controlable con guias de estilo y clonacion por continuacion de audio. El modelo base fue entrenado con mas de 2 millones de horas de datos de voz multilingues.

La relevancia de esta version GGUF radica en que permite desplegar sintesis de voz de alta calidad en GPUs de consumo (la variante Q8_0 cabe en una GPU de 8 GB con contexto de 32K) mediante llama.cpp y la herramienta llama-tts, manteniendo la licencia Apache 2.0 del modelo original y siendo apta para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoregresiva con difusion, sin tokenizador (text-to-speech) |
| Parametros totales | 1.471.744.128 (aprox. 1,47B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 32K (mencionado para la variante Q8_0 en GPU de 8 GB) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (imatrix) |
| Idiomas soportados | 30 idiomas (arabe, birmano, chino, danes, neerlandes, ingles, finlandes, frances, aleman, griego, hebreo, hindi, indonesio, italiano, japones, jemer, coreano, lao, malayo, noruego, polaco, portugues, ruso, espanol, suajili, sueco, tagalo, tailandes, turco, vietnamita) y 9 dialectos del chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas proyector de audio mmproj-VoxCPM2-Q8_0.gguf de 1,24 GB) |

## Arquitectura y entrenamiento

VoxCPM2 es un modelo de texto a voz autoregresivo con difusion y sin tokenizador, con aproximadamente 2B parametros segun la model card del modelo base (el recuento de pesos completos en metadatos del Hub es de 1.471.744.128). La salida de audio se genera a 48 kHz mediante un AudioVAE V2 con superresolucion integrada, que acepta referencias de 16 kHz y produce audio de 48 kHz sin necesidad de un sobremuestreador externo.

El modelo base fue entrenado con mas de 2 millones de horas de datos de voz multilingues. La model card no detalla la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La version GGUF fue generada por Xylolabs con cuantizacion imatrix, y la precision se evaluo con llama.cpp (build b13270, `-ngl 99`) frente a BF16 usando divergencia KL en WikiText-2, chat y texto retenido.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en 30 idiomas sin etiquetas de idioma.
- Diseno de voz: generacion de una voz nueva a partir de una descripcion en lenguaje natural (genero, edad, tono, emocion, ritmo), sin audio de referencia.
- Clonacion controlable: clonacion de una voz desde un clip corto con guias opcionales de estilo (emocion, ritmo, expresion) preservando el timbre.
- Clonacion por continuacion de audio: audio de referencia mas su transcripcion para reproducir matices vocales.
- Sintesis consciente del contexto: inferencia automatica de prosodia y expresividad a partir del contenido del texto.
- Streaming en tiempo real: RTF de aproximadamente 0,3 en NVIDIA RTX 4090 y aproximadamente 0,13 con Nano-VLLM.
- Salida a 48 kHz de calidad de estudio con superresolucion integrada.
- Cuantizacion GGUF ejecutable con llama.cpp y llama-tts, incluyendo soporte de `endpoints_compatible`.

## Casos de uso

- Narracion automatizada de articulos y libros: el modelo acepta descripciones de estilo como divisor en el texto de entrada (por ejemplo, "(A calm male narrator)") y genera audio a 48 kHz, adecuado para crear audiolibros o versiones en audio de contenidos editoriales con un coste de hardware bajo gracias a las cuantizaciones Q4_K_M o Q5_K_M.
- Asistentes de voz en aplicaciones de escritorio o embebidas: la variante Q4_K_M (0,92 GB) o IQ4_XS (0,83 GB) puede ejecutarse en GPUs con poca memoria o incluso en CPU con llama.cpp, permitiendo sintesis local sin dependencias de la nube.
- Atencion al cliente con voz personalizada: la clonacion controlable permite mantener un timbre de marca coherente y modular emocion y ritmo segun el contexto de la conversacion, integrandose en un sistema de respuesta por voz.
- Generacion de voces para videojuegos y animacion: el diseno de voz a partir de descripciones en lenguaje natural elimina la necesidad de grabar referencias, y la clonacion por continuacion permite mantener consistencia en multiples lineas de dialogo.
- Accesibilidad y lectura de textos: la sintesis multilingue (30 idiomas) y la salida a 48 kHz permiten crear lectores de pantalla o sistemas de lectura de documentos de alta calidad, con cuantizaciones ligeras para despliegue en equipos modestos.
- Localizacion de contenido audiovisual: el soporte de 30 idiomas sin etiquetas de idioma facilita doblaje o locucion automatizada de guiones traducidos, manteniendo el estilo mediante el diseno de voz.
- Investigacion en sintesis de voz: los ficheros GGUF y las metricas de divergencia KL publicadas por Xylolabs permiten reproducir y comparar la fidelidad de las cuantizaciones frente a BF16 en tareas de evaluacion.

## Benchmarks y rendimiento

La model card proporciona metricas de precision de las cuantizaciones en divergencia KL y acuerdo Top-1 frente a BF16, medidas con llama.cpp (b13270, `-ngl 99`):

| Cuantizacion | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | VoxCPM2-Q8_0.gguf | 1,57 GB | 0,02129 | 0,01144 | 0,00937 | 0,01403 | 91,91% |
| Q6_K | VoxCPM2-Q6_K.gguf | 1,21 GB | 0,04769 | 0,03026 | 0,02393 | 0,03396 | 87,12% |
| Q5_K_M | VoxCPM2-Q5_K_M.gguf | 1,06 GB | 0,07389 | 0,05014 | 0,03911 | 0,05438 | 84,33% |
| Q5_K_S | VoxCPM2-Q5_K_S.gguf | 1,03 GB | 0,07900 | 0,05160 | 0,04231 | 0,05764 | 83,80% |
| Q4_K_M | VoxCPM2-Q4_K_M.gguf | 0,92 GB | 0,20157 | 0,15061 | 0,13100 | 0,16106 | 74,03% |
| Q4_K_S | VoxCPM2-Q4_K_S.gguf | 0,87 GB | 0,21690 | 0,15746 | 0,13877 | 0,17104 | 73,20% |
| IQ4_XS | VoxCPM2-IQ4_XS.gguf | 0,83 GB | 0,24820 | 0,15857 | 0,14873 | 0,18517 | 72,54% |
| Q3_K_M | VoxCPM2-Q3_K_M.gguf | 0,76 GB | 0,54150 | 0,38004 | 0,35324 | 0,42493 | 59,69% |

No se han publicado resultados de benchmarks de calidad de voz (como MOS) ni comparativas con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- La variante Q8_0 cabe en una GPU de 8 GB con un contexto de 32K, segun la model card.
- El proyector de audio `mmproj-VoxCPM2-Q8_0.gguf` ocupa 1,24 GB adicionales.
- Las variantes Q4_K_M (0,92 GB) y superiores son las recomendadas para GPUs de consumo; IQ4_XS y Q3_K_M estan indicadas para entornos con memoria limitada, con perdida notable de fidelidad.
- Para el modelo base en BF16 se requieren aproximadamente 2-3 GB de VRAM segun el tamano de 2B parametros, aunque la model card de esta version no detalla requisitos del modelo base.
- Rendimiento en tiempo real: RTF de aproximadamente 0,3 en NVIDIA RTX 4090 y aproximadamente 0,13 con Nano-VLLM.
- Opciones de despliegue: llama.cpp (herramienta `llama-tts`), Nano-VLLM-VoxCPM, y el paquete Python `voxcpm` (Python >= 3.10, PyTorch >= 2.5.0, CUDA >= 12.0) para el modelo base.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos TTS en la informacion proporcionada. La model card menciona una tabla completa de rivales en `BENCHMARKS.md`, pero su contenido no esta incluido en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion Q3_K_M presenta una degradacion notable de fidelidad (Top-1 del 59,69% y Mean KL de 0,42493 frente a BF16), por lo que no es adecuada para produccion.
- IQ4_XS y Q4_K_S tambien muestran una caida significativa (Top-1 en torno al 72-73%), aceptable solo en entornos con memoria muy limitada.
- No se han publicado evaluaciones subjetivas de calidad de voz (MOS) para las cuantizaciones.
- La model card no detalla sesgos conocidos del modelo ni riesgos de alucinacion o artefactos en la sintesis para idiomas concretos.
- La clonacion de voz plantea implicaciones eticas y legales sobre el consentimiento y la suplantacion; la licencia Apache 2.0 permite uso comercial pero no exime de responsabilidad en el uso de voces clonadas.
- El modelo base tiene 30 idiomas soportados; la model card de la cuantizacion no lista los idiomas en sus metadatos del Hub (aparecen como no disponibles), aunque la ficha del modelo base los detalla.
- Los requisitos de contexto y memoria se han medido solo para Q8_0; para otras cuantizaciones no se proporcionan datos especificos de consumo de VRAM.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/Xylolabs/VoxCPM2-GGUF
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/voxcpm2-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- GitHub VoxCPM: https://github.com/OpenBMB/VoxCPM
- Documentacion: https://voxcpm.readthedocs.io/en/latest/
- Demo Space: https://huggingface.co/spaces/OpenBMB/VoxCPM-Demo
- Demo de muestras de audio: https://openbmb.github.io/voxcpm2-demopage
- Discord: https://discord.gg/KZUx7tVNwz
- Nano-VLLM para VoxCPM: https://github.com/a710128/nanovllm-voxcpm
- Benchmark completo (repo del modelo): https://huggingface.co/Xylolabs/VoxCPM2-GGUF/blob/main/BENCHMARKS.md
- Datos de precision (repo del modelo): https://huggingface.co/Xylolabs/VoxCPM2-GGUF/blob/main/accuracy-by-size.csv
