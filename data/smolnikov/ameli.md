# smolnikov/ameli

## Resumen

Ameli es una familia de modelos multimodales y agenticos con prioridad para el idioma ruso, desarrollada por el centro de investigacion de Smolnikov (Kirill Smolnikov / CapyAgent). El repositorio `smolnikov/ameli` actua como punto de entrada a la linea completa, que abarca desde variantes de 2B parametros para movil hasta modelos MoE de 35B con 3B activos, pasando por una variante Omni-E4B con soporte de texto, vision y audio. El pipeline declarado es `image-text-to-text`, con etiquetas que indican soporte de tool calling, agentes, vision, audio, MTP y decodificacion especulativa DFlash2.

La propuesta de valor es el despliegue local (servidor, portatil o movil) de un agente capaz de usar herramientas, procesar imagenes mediante `mmproj` y audio en la variante Omni, con enfasis en ruso e ingles. Los modelos se distribuyen en formato GGUF y se validan en `llama-server` y en el servidor propio `Betelgeuse bel-server`, lo que apunta a un enfoque practico de inferencia en CPU/GPU de consumo.

La relevancia actual radica en la combinacion de arquitectura MoE eficiente (3B activos sobre 35B totales), cuantizacion agresiva con `PLE-Q4_0` y decodificacion especulativa nativa, que permite velocidades declaradas de hasta 287-296 tok/s en la variante Qwen4 y 371 tok/s en la v0.9. La licencia Apache-2.0 facilita el uso comercial, aunque el autor advierte que el entrenamiento se apoyo en datasets abiertos compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (variantes 35B-A3B y Qwen4-35B-A3B); variantes densas 2B, 4B, 9B, 27B; Omni-E4B multimodal |
| Parametros totales | 35B (MoE), 27B, 9B, 4B, 2B, E4B (Omni) |
| Parametros activos | 3B (variantes MoE 35B-A3B y Qwen4-35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q4_0, Q8_0, PLE-Q4_0 (para modulos PLE) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La linea combina dos familias arquitectonicas. Por un lado, variantes densas de 2B, 4B, 9B y 27B; por otro, variantes MoE de 35B totales con 3B parametros activos, incluyendo la rama Qwen4-35B-A3B. La variante Omni-E4B anade codificadores de vision y audio al pipeline `image-text-to-text`, con soporte de `mmproj` para imagenes. Todas las variantes incorporan decodificacion especulativa: las versiones v0.7 a v0.9 usan Native MTP, mientras que las Qwen4 v1.1 y v1.4-soup emplean DFlash2 sobre el servidor Betelgeuse.

El autor declara entrenamiento sobre datasets abiertos y comercialmente compatibles (Apache-2.0, CC-BY-4.0, MIT, ODC-By, OpenMDW-1.1). La version v1.4-soup se describe como un model soup orientado a codigo e IFEval. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. Las innovaciones tecnicas destacadas son la cuantizacion especifica de modulos PLE (`PLE-Q4_0`), la decodificacion especulativa nativa (MTP y DFlash2) y la integracion con `llama.cpp` y `llama-server`.

## Capacidades

- Generacion de texto en ruso e ingles con prioridad declarada para el ruso.
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K, MGSM-ru).
- Generacion y evaluacion de codigo (HumanEval, HumanEval+, MBPP, MBPP+).
- Seguimiento de instrucciones (IFEval, IFBench).
- Tool calling y function calling (evaluado con BFCL v3).
- Comportamiento agentico multi-paso (prueba interna Agent80 con hasta 79/80).
- Vision en variantes con `mmproj` (pipeline `image-text-to-text`).
- Audio en la variante Ameli-Omni-E4B.
- Decodificacion especulativa nativa (Native MTP) y DFlash2 en la rama Qwen4.
- Identidad propia verificada: el modelo niega ser Qwen cuando se le pregunta, con respuestas en ruso e ingles.
- Capacidades multilingues limitadas a ru y en segun la metadata.

## Casos de uso

- Asistente local en movil: la variante Ameli-2B v0.7-mobile ocupa 1,27 GB en IQ4_XS o Q4_0 y 2,08 GB en Q8_0, lo que permite ejecucion en smartphones con `llama.cpp` y respuestas a 149 tok/s segun el autor.
- Agente de escritorio con herramientas: las variantes 9B y 27B con Native MTP y BFCL v3 en torno al 87% macro permiten construir agentes que invocan APIs, leen archivos y encadenan pasos en un portatil con GPU de consumo.
- Atencion al cliente en ruso: el enfasis en ruso, MGSM-ru al 91,60% en Qwen4 v1.1 y Agent80 de 79/80 lo hacen adecuado para dialogos multi-turno con uso de herramientas de consulta a base de datos.
- Procesamiento de documentos con imagenes: el pipeline `image-text-to-text` con `mmproj` permite extraer informacion de capturas, formularios o tickets en la variante Omni-E4B (5,33 GB en Q4_K_M).
- Generacion de codigo asistida: la version v1.4-soup, orientada a codigo e IFEval, alcanza 89,6% en HumanEval y 88,9% en MBPP, adecuada para autocompletado y revision en entornos de desarrollo locales.
- Transcripcion y analisis de audio: la variante Omni-E4B, con soporte de audio, permite transcribir y resumir grabaciones en ruso en un servidor pequeno (60,8-63,8 tok/s en L4).
- Despliegue en servidor con alto throughput: la variante 35B-A3B v0.9 con Native MTP declara 371,1 tok/s, util para servir a varios usuarios concurrentes con `llama-server` o Betelgeuse bel-server.

## Benchmarks y rendimiento

Resultados publicados por el autor con `temperature=0.0`, `--reasoning-format deepseek`, `lm-eval==0.4.13`, `ifbench`, `evalplus==0.3.1`, `math-verify==0.9.0` y `bfcl-eval`:

| Modelo (version / cuantizacion) | MATH-500 | HumanEval / HE+ | MBPP / MBPP+ | GSM8K | MGSM-ru | IFEval (P / I Strict) | IFBench (P / I Strict) | BFCL v3 (Macro / Micro) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Ameli-Qwen4-35B-A3B (v1.1, IQ4_XS+PLE-Q4_0) | 95,80% | 87,8% / 84,8% | 88,6% / 74,3% | 96,66% | 91,60% | 73,94% / 80,34% | 31,33% / 33,14% | 87,58% / 88,39% |
| Ameli-Qwen4-35B-A3B (v1.4-soup, IQ4_XS+PLE-Q4_0) | 95,20% | 89,6% / 84,8% | 88,9% / 75,7% | 96,74% | 90,80% | 77,08% / 82,73% | 28,00% / 29,94% | 86,98% / 87,74% |
| Ameli-27B (v0.8, Q4_K_M) | 94,80% | 95,7% / 92,1% | 93,4% / 78,8% | 96,44% | 85,60% | 85,95% / 88,85% | 51,33% / 52,62% | 87,68% / 88,79% |
| Ameli-35B-A3B (v0.9, Q4_K_M) | 72,80% | 87,8% / 84,1% | 89,4% / 74,6% | 93,10% | 81,60% | 75,05% / 80,70% | 42,67% / 43,31% | 83,80% / 85,32% |
| Ameli-Omni-E4B (v1.0, Q4_K_M) | 74,80% | 82,9% / 76,8% | 69,3% (resto truncado en la fuente) | no disponible | no disponible | no disponible | no disponible | no disponible |

Prueba interna Agent80 declarada por el autor (sobre 80 tareas):

| Modelo | Agent80 | Subpuntuaciones (ts / nt / er / sb) |
|---|---|---|
| Ameli-Qwen4-35B-A3B v1.1 Q4_K_M | 79/80 (98,75%) | 24/25 / 20/20 / 15/15 / 20/20 |
| Ameli-Qwen4-35B-A3B v1.1 IQ4_XS | 77/80 | no disponible |
| Ameli-Qwen4-35B-A3B v1.4-soup IQ4_XS | 78/80 (97,5%) | no disponible |
| Ameli-Omni-E4B v1.0 Q4_K_M | 71/80 | 25/25 / 20/20 / 13/15 / 13/20 |
| Ameli-Omni-E4B v1.0 Q8_0 | 72/80 | no disponible |
| Ameli-35B-A3B v0.9 Q4_K_M | 76/80 (95,0%) | 24/25 / 17/20 / 15/15 / 20/20 |
| Ameli-27B v0.8 Q4_K_M | 77/80 (96,2%) | 24/25 / 20/20 / 13/15 / 20/20 |
| Ameli-9B v0.7-balanced Q4_K_M | 76/80 (95,0%) | 25/25 / 17/20 / 14/15 / 20/20 |
| Ameli-4B v0.6+v0.7 edge Q4_K_M | 75/80 (93,8%) | 24/25 / 19/20 / 14/15 / 18/20 |
| Ameli-2B v0.7-mobile IQ4_XS | 59/80 | 18/25 / 14/20 / 12/15 / 15/20 |
| Ameli-2B v0.7-mobile Q8_0 | 66/80 | no disponible |

Velocidades declaradas por el autor: Qwen4 v1.1 DFlash2 287-296 tok/s (G4); Ameli-35B-A3B v0.9 Native MTP 371,1 tok/s; Ameli-27B v0.8 Native MTP 162,1 tok/s; Ameli-9B v0.7 65,8 tok/s; Ameli-Omni-E4B 60,8-63,8 tok/s (L4); Ameli-2B 149 tok/s.

## Requisitos de hardware

- VRAM estimada segun cuantizacion declarada: Ameli-2B IQ4_XS 1,27 GB; Ameli-4B Q4_K_M 2,88 GB; Ameli-Omni-E4B Q4_K_M 5,33 GB y Q8_0 8,00 GB; Ameli-9B Q4_K_M 6,20 GB; Ameli-27B Q4_K_M 17,72 GB e IQ4_XS 16,35 GB; Ameli-35B-A3B Q4_K_M 21,91 GB; Ameli-Qwen4-35B-A3B Q4_K_M 22,19 GB, IQ4_XS 19,67 GB mas PLE-Q4_0 11,52 GB.
- GPU recomendadas: el autor cita A100, L4 y G4 en sus mediciones; por tamano, las variantes 27B y 35B MoE requieren GPU con 24 GB o mas (RTX 4090, A100 40/80 GB, H100) para Q4_K_M completo.
- Cabe en GPU de consumo: Ameli-2B, 4B, 9B y Omni-E4B en Q4 caben en RTX 3060 12 GB, RTX 4070 y superiores; la 27B en Q4_K_M exige 24 GB (RTX 4090) o descarga parcial a RAM. La variante Omni-E4B se midio en L4 a 60,8-63,8 tok/s.
- Opciones de despliegue: `llama.cpp` y `llama-server` (validacion declarada), Betelgeuse bel-server (servidor propio del autor), y en general ecosistemas compatibles con GGUF; no se declara soporte verificado en vLLM ni TGI.
- Latencia y throughput: 371,1 tok/s en 35B-A3B v0.9 con Native MTP; 287-296 tok/s en Qwen4 v1.1 con DFlash2; 162,1 tok/s en 27B v0.8; 149 tok/s en 2B; 60,8-63,8 tok/s en Omni-E4B. No se especifican las GPU exactas para cada cifra salvo L4 y G4.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Ameli-Qwen4-35B-A3B v1.1 | 35B (MoE) | 3B | no disponible | Apache-2.0 | GGUF en HF | Agent80 79/80; BFCL 87,58% macro; DFlash2 |
| Ameli-27B v0.8 | 27B denso | 27B | no disponible | Apache-2.0 | GGUF en HF | Mejor IFEval (85,95%) y HumanEval (95,7%) de la linea |
| Ameli-Omni-E4B v1.0 | E4B | no disponible | no disponible | Apache-2.0 | GGUF en HF | Multimodal texto+vision+audio; 5,33 GB Q4_K_M |
| Ameli-2B v0.7-mobile | 2B | 2B | no disponible | Apache-2.0 | GGUF en HF | 1,27 GB IQ4_XS; 149 tok/s; Agent80 59/80 |

No se dispone en la informacion proporcionada de comparativas frente a modelos externos de la misma categoria (por ejemplo, otros MoE de 3B activos o modelos rusos abiertos), por lo que la comparacion se limita a variantes internas de la propia linea.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado con enfasis en ruso, el rendimiento en otros idiomas distintos de ru y en puede degradarse.
- Riesgo de alucinacion: no se aportan tasas de alucinacion; los benchmarks publicados son deterministas y de opcion multiple o verificables, sin evaluacion especifica de fidelidad factual.
- Limitaciones de contexto o idioma: la longitud de contexto no se declara; los idiomas soportados son ru y en unicamente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor indica que el entrenamiento se apoyo en datasets con licencias Apache-2.0, CC-BY-4.0, MIT, ODC-By y OpenMDW-1.1, por lo que conviene verificar el cumplimiento de atribucion de esos datasets en productos derivados.
- Caveats de produccion: los benchmarks y pruebas Agent80 son internos o autoinformados por el autor; las cifras de velocidad dependen de la GPU (G4, L4, A100) y del servidor Betelgeuse, no verificadas de forma independiente. La cuantizacion IQ4_XS requiere ademas el modulo PLE-Q4_0 (11,52 GB) en la variante Qwen4, lo que incrementa el espacio en disco. El repositorio principal es un agregador de la coleccion y no un unico modelo: hay que seleccionar el repositorio hijo y la version concreta (v1.1, v1.4-soup, v1.0, v0.9, v0.8, v0.7, v0.6) para produccion.
- La identidad propia se refuerza con respuestas negativas ante preguntas sobre Qwen; esto puede considerarse un comportamiento artificial que conviene revisar en despliegues que requieran neutralidad.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/smolnikov/ameli
- Coleccion Ameli - Russian Multimodal Agentic Models: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Ameli-Qwen4-35B-A3B-GGUF: https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF
- Ameli-Omni-E4B-GGUF: https://huggingface.co/smolnikov/Ameli-Omni-E4B-GGUF
- Ameli-35B-A3B-GGUF: https://huggingface.co/smolnikov/Ameli-35B-A3B-GGUF
- Ameli-27B-GGUF: https://huggingface.co/smolnikov/Ameli-27B-GGUF
- Ameli-9B-GGUF: https://huggingface.co/smolnikov/Ameli-9B-GGUF
- Ameli-4B-GGUF: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Ameli-2B-GGUF: https://huggingface.co/smolnikov/Ameli-2B-GGUF
- Repositorio de codigo y documentacion: https://github.com/smolnikov-k/ameli
- CapyAgent: https://github.com/smolnikov-k/ameli
- Sitio del proyecto: https://smolnikovresearch.ru/models/ameli/
- Demo: https://ameliai.ru
- Modelos relacionados: https://huggingface.co/smolnikov/kivok-0.3b y https://huggingface.co/smolnikov/migom-2b
