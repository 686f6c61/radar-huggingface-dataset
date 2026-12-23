# wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact

## Resumen

Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact es un artefacto de inferencia derivado de `nvidia/Qwen3.8-27B-NVFP4-QAD`, la version cuantizada con destilacion consciente de cuantizacion (QAD) del modelo multimodal Qwen3.8-27B de 27.000 millones de parametros. Lo publica el usuario independiente wallawalla47 y no es un modelo nuevo, sino un empaquetado bit-exacto del checkpoint de NVIDIA para el motor de inferencia C++/CUDA Infernix, desarrollado por el mismo autor. La conversion preserva sin redondeos los codigos FP4/FP8, las escalas de bloque E4M3 y las escalas FP32 por tensor del checkpoint original.

El modelo combina un backbone de texto de 64 capas con atencion hibrida (16 capas de atencion completa y 48 capas de Gated Delta-Net de atencion lineal), una torre de vision, un drafter MTP, un drafter DFlash2 y una cabeza de propuestas indexada de 131.072 filas para decodificacion especulativa. Su contexto nativo es de 262.144 tokens y su vocabulario de 248.320 entradas.

Su relevancia radica en que demuestra que un modelo multimodal de 27B en precision NVFP4 puede ejecutarse en una unica GPU de consumo RTX 5090 de 32 GB con decodificacion especulativa, algo orientado a entornos Blackwell y a desarrolladores que quieren inferencia local de modelos grandes sin infraestructura de centro de datos. El artefacto es trabajo de aficionado, con advertencia explicita del autor sobre su posible incompletitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal: 64 capas de texto (16 de atencion completa, 48 de Gated Delta-Net de atencion lineal) mas torre de vision, drafter MTP y drafter DFlash2 |
| Parametros totales | no disponible (modelo base de 27B segun la nomenclatura) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (W4A4, grupos de 16) en 205 proyecciones; FP8 E4M3 en 52 proyecciones; BF16/FP32 en embedding, normas, convoluciones, torre de vision y drafter MTP; Q8 agrupado en el drafter DFlash2; Q4 agrupado en la cabeza de propuestas |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiqueta `other`) |
| Formato de pesos | `.infernix` propietario del motor Infernix (22.205.138.944 bytes); `config.json` solo para conteo en el Hub |
| Tamano del repo | 24,1 GB |
| Pipeline | image-text-to-text |
| Biblioteca | infernix |
| Modelo base | nvidia/Qwen3.8-27B-NVFP4-QAD (revision 8158ac56) |

## Arquitectura y entrenamiento

El checkpoint original es una destilacion consciente de cuantizacion (QAD) de Qwen3.8-27B producida por NVIDIA. La arquitectura es un transformer hibrido: 16 capas usan atencion completa y 48 usan Gated Delta-Net (atencion lineal con estado recurrente), lo que reduce el coste de memoria de la cache KV en contextos largos. La dimension oculta es 5120, el vocabulario 248.320 y el contexto nativo 262.144 tokens. El modelo incluye torre de vision, por lo que procesa tanto texto como imagenes.

En cuanto a la cuantizacion, 205 proyecciones (128 del MLP, 76 GDN repartidas en 38 capas y la cabeza de salida) almacenan codigos FP4 empaquetados con escalas de bloque E4M3 y escalas FP32 por tensor (`weight_scale_2` e `input_scale` como multiplicador, no como divisor redondeado). 52 proyecciones (q/k/v/o de las 16 capas de atencion y las proyecciones GDN de las capas 0, 1, 2, 4, 5, 57, 58, 60, 61 y 62) usan FP8 E4M3 con escala FP32 por tensor y escala de entrada estatica. El embedding, las normas, las convoluciones, las proyecciones `a`/`b` de GDN, `dt_bias`/`a_log` y la torre de vision mantienen los valores BF16/FP32 del checkpoint. La verificacion independiente de codigos y escalas no encontro diferencias respecto al checkpoint de NVIDIA.

La innovacion principal es el empaquetado para Infernix con decodificacion especulativa multiple: un drafter MTP (cuyas proyecciones `mtp.fc` y tres normas se tomaron de `nvidia/Qwen3.8-27B-NVFP4`, revision 482ca0f3, porque el checkpoint QAD las omite), un drafter DFlash2 copiado de una conversion anterior, y una cabeza de propuestas indexada de 131.072 filas extraida de la cabeza de salida y ordenada por frecuencia. Ademas, el directorio `drafter/` incluye DSpine de Tencent (1.647.599.104 bytes) como opcional para sesiones largas de agentes y codigo. El artefacto tambien incluye un adaptador de bucle (Looped Qwen3.8-27B, MIT, de Jason Titus) y un sidecar opcional de ablacion de rechazos.

## Capacidades

- Generacion de texto conversacional y multimodal (entrada de imagen y texto).
- Razonamiento y matematicas, heredados del modelo base Qwen3.8-27B.
- Generacion de codigo y sesiones largas de agentes y programacion, con el drafter DSpine opcional.
- Procesamiento de imagenes mediante la torre de vision incluida en el artefacto.
- Contexto largo de 262.144 tokens nativos, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa con tres mecanismos (MTP, DFlash2 y cabeza de propuestas) para acelerar la generacion.
- Ablacion de rechazos opcional mediante sidecar con compuerta `--dynamic-ablation on`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo multimodal de 27B en una RTX 5090: el artefacto esta disenado para correr en 32 GB de VRAM con el motor Infernix, lo que permite a desarrolladores individuales usar un modelo de este tamano sin servidores dedicados.
- Analisis de documentos con imagenes: la torre de vision y el contexto de 262.144 tokens permiten procesar capturas, diagramas o paginas escaneadas junto con texto largo en una sola pasada.
- Sesiones largas de agentes de programacion: el drafter DSpine incluido en `drafter/` esta pensado explicitamente para sesiones largas de agentes y codigo, donde la decodificacion especulativa reduce la latencia en generaciones extensas.
- Asistentes conversacionales multi-turno: el contexto nativo de 262.144 tokens permite mantener historiales largos sin truncado agresivo, con la cache KV reducida gracias a las 48 capas de atencion lineal.
- Prototipado de pipelines de vision-lenguaje: el pipeline `image-text-to-text` permite integrar el modelo en aplicaciones que reciben imagenes y texto, como clasificacion de imagenes con justificacion textual o extraccion de informacion de documentos.
- Evaluacion de cuantizacion NVFP4 en Blackwell: el artefacto sirve como referencia bit-exacta para comparar el rendimiento de NVFP4 frente a FP8 y BF16 en GPUs Blackwell, con el informe de conversion por tensor incluido en el repositorio.
- Investigacion sobre decodificacion especulativa: los tres drafters y la cabeza de propuestas permiten experimentar con estrategias de verificacion y aceptacion de tokens en un motor C++/CUDA abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que, en Infernix, este artefacto exacto obtuvo una perplejidad menor que la version NInferV3 y que una conversion anterior de NVIDIA, y que decodifica mas rapido, pero no se aportan cifras concretas de perplejidad, throughput ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 22.205.138.944 bytes (unos 20,7 GiB) mas el drafter DSpine opcional de 1,65 GB; con overhead del motor y cache KV cabe en una GPU de 32 GB.
- GPU recomendadas: RTX 5090 (32 GB) es el objetivo declarado del autor; las etiquetas mencionan Blackwell y RTX 5090, lo que implica requisito de arquitectura Blackwell para las instrucciones NVFP4.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; no hay datos sobre otras GPU de consumo.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA), compilado desde GitHub `main` en el commit `3ad591aa` o posterior, o una release de Windows posterior a `windows-2026.11.18`. Las builds anteriores rechazan el artefacto porque no conocen los pesos `nvfp4_mul`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la model card solo indica cualitativamente que decodifica mas rapido que las conversiones comparadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact (este) | 27B (nomenclatura) | 262.144 | NVFP4 + FP8 bit-exacto para Infernix | nvidia-open-model-license | Hub, 172 descargas, 2 likes |
| nvidia/Qwen3.8-27B-NVFP4-QAD | 27B (nomenclatura) | 262.144 | NVFP4 QAD, checkpoint original | nvidia-open-model-license | Hub, modelo base |
| Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3 | 27B (nomenclatura) | 262.144 | NVFP4 con escalas redondeadas a formas de NInfer, cabeza Q8, embedding FP8 | no disponible | Hub, del mismo autor |
| Qwen3.8-27B-NVIDIA-NVFP4-NInferV3 | 27B (nomenclatura) | 262.144 | NVFP4 con proyecciones GDN en FP8 | no disponible | Hub, del mismo autor |

La diferencia clave frente al checkpoint de NVIDIA es que este artefacto almacena las proyecciones GDN de 38 de las 48 capas en NVFP4 (W4A4), mientras que la release NVFP4 de NVIDIA las mantiene en FP8. Frente a las versiones NInferV3, la conversion es bit-exacta y no redondea las escalas por tensor.

## Limitaciones y advertencias

- El autor declara explicitamente que el artefacto, la receta de conversion, el motor y la mayor parte de la model card se hicieron con IA (principalmente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o no del todo preciso.
- Requiere una version concreta del motor Infernix (commit `3ad591aa` o posterior); builds anteriores se niegan a cargarlo.
- Dependencia de hardware Blackwell: las etiquetas indican NVFP4 y RTX 5090, por lo que no es ejecutable en GPU sin soporte NVFP4.
- La licencia `nvidia-open-model-license` impone condiciones de uso comercial que deben revisarse antes de desplegar en produccion; el repositorio incluye `LICENSE` y `NOTICE`.
- El drafter DSpine tiene licencia Apache-2.0 propia y el adaptador de bucle tiene licencia MIT, con condiciones independientes.
- No hay datos publicados de benchmarks, idiomas soportados, sesgos ni tasas de alucinacion; no se puede evaluar su calidad objetiva a partir de la informacion disponible.
- El sidecar de ablacion de rechazos es opcional y su efecto sobre el comportamiento del modelo no esta cuantificado en la informacion proporcionada.
- El formato `.infernix` es propietario del motor, lo que limita la portabilidad a otros frameworks de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-Infernix-Exact
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Variante NInferV3: https://huggingface.co/Wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-QAD-NInferV3
- Conversion NVFP4 anterior: https://huggingface.co/Wallawalla47/Qwen3.8-27B-NVIDIA-NVFP4-NInferV3
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
