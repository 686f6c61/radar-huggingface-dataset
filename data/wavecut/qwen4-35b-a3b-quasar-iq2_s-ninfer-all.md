# WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer.all

## Resumen

Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer.all es un artefacto GGUF cuantizado con entrenamiento consciente de la cuantizacion (QAT) del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, desarrollado originalmente por Qwen y cuantizado por QUASAR-QAT. El artefacto lo publica WaveCut especificamente para NInfer-all, un fork del motor de inferencia NInfer, y no funciona con las compilaciones estandar de NInfer.

El modelo combina 40 capas (30 Gated DeltaNet y 10 de atencion dispersa QSA), 256 expertos enrutados por capa con 8 activos mas un experto compartido, embeddings de n-gramas con hash (PLE), una torre de vision y un bloque MTP de prediccion multi-token. El artefacto pesa aproximadamente 13,93 GiB (15,0 GB de repositorio) y esta disenado para ejecutarse en GPU de consumo como la RTX 4090, con decodificacion especulativa mediante MTP ajustado y el borrador DFlash2.

Su relevancia radica en que muestra una via para desplegar un MoE de 35B con capacidades multimodales en hardware de consumo, manteniendo los bloques ggml del GGUF original byte a byte y multiplicandolos en sitio, lo que reduce la perdida de calidad respecto a una cuantizacion convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet, 10 atencion dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, bloque MTP y torre de vision |
| Parametros totales | ~35.000 millones |
| Parametros activos | ~3.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ3_XXS, Q2_K, Q4_K, Q4_XS, Q5_K, Q6_K, Q8_0, IQ4_NL, BF16, F32 (precisión mixta por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |
| Tamano del artefacto | ~13,93 GiB (15,0 GB de repositorio) |
| Modelo base | QUASAR-QAT/Qwen4-35B-A3B-GGUF |
| Motor de inferencia | NInfer-all (fork de NInfer, rama master) |
| Release verificada | 2026-12-14.12 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas: 30 capas de Gated DeltaNet (una arquitectura de atencion lineal con estado recurrente) y 10 capas de atencion dispersa QSA. Cada capa contiene 256 expertos enrutados, de los cuales 8 se activan por token junto con un experto compartido, lo que da unos 3.000 millones de parametros activos sobre 35.000 millones totales. Incorpora embeddings de n-gramas con hash (PLE), una torre de vision para entrada de imagen y video, y un bloque MTP (multi-token prediction) para decodificacion especulativa.

QUASAR-QAT aplica entrenamiento consciente de la cuantizacion, asignando a cada tensor su propio tipo ggml en funcion de su sensibilidad. El artefacto conserva las matrices de las 40 capas en sus bloques ggml originales byte a byte y el motor multiplica esos bloques en sitio. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

El artefacto integra ademas dos borradores para decodificacion especulativa: un cabezal MTP ajustado (fussraider/Qwen4-35B-A3B-MTP-Tuned, revision 4c996a07) y el borrador DFlash2 de OceanZ. El cabezal de propuesta usa 131.072 filas del cabezal de salida en sus bloques Q5_K, correspondientes a los tokens mas frecuentes del corpus de ranking del repositorio NInfer-all.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 35B con ~3B activos.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante torre de vision en BF16 (0,9 GB) con preprocesadores de imagen y video.
- Procesamiento de video segun la configuracion de preprocesador incluida.
- Decodificacion especulativa mediante bloque MTP ajustado y borrador DFlash2, con verificacion completa por el cabezal de salida.
- Capacidades de codigo y matematicas: no disponibles de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en RTX 4090: el artefacto de 13,93 GiB cabe en los 24 GB de VRAM de una RTX 4090, permitiendo ejecutar un MoE de 35B con entrada de imagen y video en un equipo de escritorio sin GPU de centro de datos.
- Descripcion y analisis de imagenes en local: la torre de vision en BF16 y el preprocesador de imagen permiten tareas de image-text-to-text (captioning, VQA) sin enviar datos a servicios externos.
- Procesamiento de video con contexto visual: el preprocesador de video incluido permite alimentar secuencias de fotogramas al modelo para tareas de resumen o descripcion de video.
- Evaluacion de tecnicas de cuantizacion QAT: el artefacto sirve como referencia para comparar precision mixta por tensor (IQ2_XS, IQ2_S, IQ3_XXS, Q2_K, Q4_K, Q5_K, Q6_K, Q8_0) frente a cuantizaciones convencionales en el mismo modelo base.
- Decodificacion especulativa con borradores: los bloques MTP ajustado y DFlash2 permiten medir aceleraciones de decodificacion con verificacion completa del cabezal de salida en un entorno controlado.
- Investigacion en arquitecturas hibridas: las 30 capas Gated DeltaNet y 10 capas QSA permiten estudiar el comportamiento de atencion lineal y dispersa en un MoE de gran escala ejecutado en hardware de consumo.
- Benchmarking de motores de inferencia: al requerir NInfer-all (fork de NInfer), el artefacto es util para validar el soporte de formatos ggml especificos y la multiplicacion en sitio de bloques cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor si reporta datos de velocidad relativos: este artefacto decodifica entre un 8 y un 9 % mas lento sin borradores que el artefacto GSQ-RCO IQ2_S del mismo autor (13,93 frente a 13,94 GiB), a cambio de mantenerse mas cerca del modelo original y de incluir borradores mas nuevos (MTP ajustado y DFlash2).

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,93 GiB de pesos mas overhead de contexto y activaciones; encaja en GPU de 24 GB como la RTX 4090.
- GPU recomendadas: RTX 4090 (etiqueta explicita del artefacto); GPU con 24 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en RTX 4090 y modelos con 24 GB o mas.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama master), instalable desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las compilaciones estandar de NInfer rechazan el archivo.
- Latencia y throughput estimados: no disponibles en valores absolutos; solo se conoce la diferencia relativa del 8-9 % frente al artefacto GSQ-RCO IQ2_S sin borradores.
- Release verificada: 2026-12-14.12 de NInfer-all.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer.all (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | NInfer-all | 13,93 GiB, MTP ajustado + DFlash2, mas fiel al original |
| Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all | 35B totales / ~3B activos | no disponible | Apache 2.0 | NInfer-all | 13,94 GiB, 8-9 % mas rapido sin borradores, menos fiel al original |
| QUASAR-QAT/Qwen4-35B-A3B-GGUF (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | NInfer / llama.cpp | GGUF de referencia QAT del que deriva este artefacto |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | no disponible | varios | Modelo base sin cuantizar con torre de vision y MTP |

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona en NInfer-all; las compilaciones estandar de NInfer lo rechazan porque la familia de modelo y los formatos `gguf_*` solo existen en el fork.
- Cuantizacion agresiva: los expertos enrutados usan tipos de 2 a 3 bits (IQ2_XS, IQ2_S, IQ3_XXS, Q2_K), lo que puede degradar la precision en tareas sensibles frente al modelo en BF16.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas para este artefacto.
- Limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial; deben respetarse las condiciones de los componentes de terceros incluidos (MTP ajustado de fussraider y DFlash2 de OceanZ).
- Dependencia de un fork mantenido por un particular: el autor solicita patrocinadores para costear alquileres de GPU, lo que supone un riesgo de continuidad del proyecto.
- El artefacto es una conversion y cuantizacion, no un modelo entrenado desde cero; su calidad depende del modelo base y del proceso QAT de QUASAR-QAT.
- Fecha de creacion y actualizacion en 2026-12-15; el ecosistema de motores puede no haber alcanzado soporte estable para estos formatos.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer.all
- Modelo base GGUF: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefacto hermano GSQ-RCO: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer.all
- MTP ajustado: https://huggingface.co/fussraider/Qwen4-35B-A3B-MTP-Tuned
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release verificada 2026-12-14.12: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-14.12
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
