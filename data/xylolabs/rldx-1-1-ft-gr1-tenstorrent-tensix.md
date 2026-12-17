# Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix

## Resumen

RLDX-1.1-FT-GR1-Tenstorrent-Tensix es una versión cuantizada y empaquetada del modelo de visión-lenguaje-acción (VLA) RLDX-1.1-FT-GR1 de RLWRLD, adaptada por Xylolabs para ejecutarse sobre la arquitectura Tensix de Tenstorrent. El modelo recibe cuatro fotogramas de una cámara junto con el estado articular y una instrucción, y genera cuarenta pasos de objetivos articulares para el robot GR-1 en tareas de manipulación de sobremesa (Tabletop).

La relevancia de esta ficha radica en que no se trata de un checkpoint nuevo entrenado desde cero, sino de una conversión de pesos a formatos de bloque flotante (BFP8 y BFP4/BFP8 mixto) con GPTQ aplicado a las matrices del decodificador, pensada para el runtime `tensix-runner`. Es un ejemplo de cómo los modelos VLA de gran tamaño se están portando a aceleradores alternativos a GPU, algo cada vez más habitual en robótica embebida.

El repositorio ocupa 12,2 GB en total y contiene tres shards safetensors por formato, con el LM head no utilizado eliminado para reducir el peso. La licencia es la RLWRLD Model License v2.0, de carácter no comercial según el aviso del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con Multi-Stream Action Transformer (MSAT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 y BFP4/BFP8 mixto (GPTQ en 126 matrices del decodificador para BFP4); embeddings, norms y biases en BF16 |
| Idiomas soportados | no disponible (modelo orientado a instrucciones en lenguaje natural, sin listado de idiomas) |
| Licencia | RLWRLD Model License v2.0 (no comercial); scripts auxiliares en Apache-2.0 |
| Formato de pesos | safetensors (3 shards por formato; 12 ficheros de exportación en total) |

## Arquitectura y entrenamiento

RLDX-1.1 es un modelo VLA construido sobre un backbone VLM preentrenado al que se añade una arquitectura Multi-Stream Action Transformer (MSAT) que integra visión, movimiento y acción. El checkpoint FT-GR1 parte de RLDX-1.1-PT y se ajusta fino sobre el conjunto GR-1 Tabletop con entrada de vídeo de cuatro fotogramas, lo que activa el módulo de movimiento (los checkpoints de imagen no lo usan). El pipeline de entrenamiento incluye datos sintéticos aumentados y un corpus RLDX-1 refinado junto con una colección amplia de datasets robóticos de código abierto.

La conversión de Xylolabs mantiene las matrices de visión, movimiento y acción del transformer en BFP8 (con `state_encoder.layer1.W` en BF16 dentro de la carpeta `bfp8/`), mientras que la variante BFP4 aplica GPTQ a 126 matrices del decodificador y deja 190 matrices en BFP8. El LM head no se exporta. Según el autor, el entrenamiento es 2,27× más rápido que en RLDX-1 y la inferencia hasta 9,4× más rápida en H100 y 3,7× en RTX 5090, con fp8 en GPUs compatibles y nvfp4 en Jetson Thor, GB10 y RTX 5090. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de acciones robóticas: produce 40 pasos de objetivos articulares (chunks de 40×29) a partir de observaciones.
- Entrada multimodal: cuatro fotogramas de cámara, estado articular y una instrucción en lenguaje natural.
- Percepción de movimiento: el módulo de movimiento se activa en los checkpoints con entrada de vídeo.
- Memoria a largo plazo y percepción física: capacidades funcionales añadidas en RLDX-1.1 según el autor.
- Manipulación diestra: orientado a tareas de manipulación de sobremesa (GR-1 Tabletop).
- Ejecución en Tenstorrent Tensix mediante `tensix-runner`, con dos formatos de precisión (BFP8 y BFP4/BFP8).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Control de robot GR-1 en tareas de sobremesa: el modelo recibe cuatro fotogramas, el estado articular y una instrucción, y devuelve 40 pasos de objetivos articulares listos para el controlador, lo que permite ejecutar políticas de manipulación sin reentrenar.
- Evaluación de cuantización en hardware Tenstorrent: los dos formatos (BFP8 y BFP4/BFP8) permiten comparar precisión frente a BF16 en 16 episodios, con nMSE máximo de 0,00028362 en BFP8 y 0,00006168 en BFP4.
- Despliegue en aceleradores Tensix (Blackhole/Wormhole): el empaquetado está pensado para `tensix-runner`, lo que facilita portar políticas VLA a hardware no-GPU.
- Investigación en robótica con datasets abiertos: al estar basado en RLDX-1.1-PT y ajustado sobre GR-1 Tabletop, sirve como punto de partida para fine-tuning en otras tareas de manipulación.
- Prototipado de políticas VLA con entrada de vídeo: el módulo de movimiento activado permite experimentar con percepción temporal en lugar de imágenes estáticas.
- Benchmarking de formatos de bloque flotante: los scripts y la tabla de precisión del repo sirven para validar pipelines de cuantización GPTQ/BFP en robótica.

## Benchmarks y rendimiento

El autor publica una comparativa de precisión de los formatos cuantizados frente a BF16 en 16 observaciones (chunks de acción de 40×29), con emulación float32 en GPU (TF32 desactivado) y simulación `ttsim` en Blackhole:

| Formato | Casos que pasan | nMSE máximo (≤0,001) | cos mínimo (≥0,995) | nRMSE máximo (≤0,05) |
|---|---:|---:|---:|---:|
| Xylolabs BFP8 | 16/16 | 0,00028362 | 0,99985927 | 0,01684103 |
| Xylolabs BFP4 | 16/16 | 0,00006168 | 0,99996963 | 0,00785340 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Tampoco se ha ejecutado sobre hardware físico: las pruebas son en GPU FP32 y en el simulador `ttsim` de Blackhole (`00-1`/`04-1`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 12,2 GB y los shards safetensors de BFP8 suman 6.980.347.728 bytes y los de BFP4 5.243.414.168 bytes, lo que da una cota inferior del espacio de pesos.
- GPU recomendadas: no disponible para este checkpoint concreto; el modelo base RLDX-1.1 se ha optimizado para H100, RTX 5090, Jetson Thor y GB10 según el autor.
- Cabe en GPU consumer: no confirmado para este empaquetado Tensix; el modelo base reporta mejoras de inferencia en RTX 5090.
- Opciones de despliegue: `tensix-runner` (requiere commit `3331cce` o posterior) y `tensix-bfp-gptq` (`166a77d` o posterior); el modelo base usa el stack de RLWRLD con fp8/nvfp4.
- Latencia y throughput: no disponible para este checkpoint; el autor del modelo base reporta hasta 9,4× más rápido en H100 y 3,7× en RTX 5090 frente a RLDX-1.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RLDX-1.1-FT-GR1 (base) | VLA, vídeo 4 frames | no disponible | RLWRLD Model License v2.0 | Hugging Face (RLWRLD) |
| RLDX-1.1-FT-GR1-Tenstorrent-Tensix (este) | VLA cuantizado BFP8/BFP4 | no disponible | RLWRLD Model License v2.0 | Hugging Face (Xylolabs) |
| RLDX-1.1-FT-GR1-IMG | VLA, imagen única | no disponible | RLWRLD Model License v2.0 | Hugging Face (RLWRLD) |
| RLDX-1.1-FT-LIBERO | VLA, benchmark LIBERO | no disponible | RLWRLD Model License v2.0 | Hugging Face (RLWRLD) |

No hay datos de parámetros ni de rendimiento comparativo entre estos checkpoints en la información disponible. La diferencia principal de este repositorio es el empaquetado para Tensix y la cuantización BFP, no una mejora de capacidades.

## Limitaciones y advertencias

- Licencia no comercial: RLWRLD Model License v2.0 restringe el uso comercial de los pesos; los scripts auxiliares sí son Apache-2.0.
- Sin ejecución en hardware físico: las métricas de precisión provienen de emulación GPU FP32 y del simulador `ttsim`, no de silicio Blackhole real.
- Dependencia de un runtime específico: requiere `tensix-runner` y `tensix-bfp-gptq` en versiones concretas; no es un checkpoint estándar de transformers.
- Específico de tarea: ajustado a GR-1 Tabletop con 40 pasos de acción y 29 dimensiones articulares; no es un modelo generalista.
- LM head eliminado: no sirve para generación de texto libre.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos; al ser un modelo de acción, el riesgo principal es la deriva de la política fuera de la distribución de entrenamiento.
- Idiomas y contexto: no disponibles; no se debe asumir soporte multilingüe ni una ventana de contexto concreta.
- Marcas: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/RLDX-1.1-FT-GR1-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1.1-FT-GR1
- Paper: https://arxiv.org/abs/2605.03269
- Página del proyecto: https://rlwrld.ai/rldx-1
- Código: https://github.com/RLWRLD/RLDX-1/tree/v1.1.0
- Colección de modelos: https://huggingface.co/collections/RLWRLD/rldx-11
- Runtime Tensix: https://github.com/XylolabsInc/tensix-runner
- Cuantización BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de optimización: https://github.com/RLWRLD/RLDX-1/blob/v1.1.0/docs/optimization.md
- Referencias adicionales citadas en tags: arxiv:2505.09388, arxiv:2511.17441
