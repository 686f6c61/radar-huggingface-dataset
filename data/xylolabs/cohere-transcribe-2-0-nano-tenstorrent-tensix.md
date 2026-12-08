# Xylolabs/Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix

## Resumen

Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix es una conversión de pesos del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, preparada por Xylolabs para su ejecución en aceleradores NPU Tenstorrent Tensix. No se trata de un modelo nuevo entrenado desde cero, sino de un paquete de componentes con los operandos ya cuantizados y reordenados para el hardware Tensix, manteniendo la semántica del modelo base de Cohere.

El modelo base es un sistema ASR multilingüe que cubre 14 idiomas (coreano, inglés, japonés, chino, alemán, español, francés, italiano, portugués, árabe, neerlandés, polaco, vietnamita y griego). La conversión conserva la arquitectura completa: frontend, subsampling, 24 capas de encoder, 4 capas de decoder, cabeza de salida, módulo de alineación y 9 buckets de frames para el procesado por tramos.

La relevancia de esta ficha radica en que permite desplegar un modelo ASR de calidad en hardware Tenstorrent sin necesidad de reentrenar ni reconvertir pesos manualmente. El repositorio ocupa 1,0 GB y se distribuye bajo licencia Apache 2.0, igual que el modelo base. La fecha de creación del repositorio (2026-12-08) indica que es una preparación reciente, sin descargas ni interacciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con subsampling, Macaron residual scaling y RoPE (según componentes del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (274 operandos), BF16 nativo (506 operandos), FP32 estático (44 operandos) |
| Idiomas soportados | ko, en, ja, zh, de, es, fr, it, pt, ar, nl, pl, vi, el (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con operandos BFP8, BF16 y FP32; componentes separados por capa y bucket |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base CohereLabs/cohere-transcribe-2.0-nano: un encoder-decoder de tipo transformer para ASR. La conversión de Xylolabs descompone el modelo en componentes independientes: frontend, módulo de subsampling, 24 capas de encoder, 4 capas de decoder, cabeza de salida, módulo de alineación y 9 buckets de frames. Cada componente se almacena como un conjunto de operandos con su layout y preparación específicos.

La preparación para Tensix incluye transformaciones que un adaptador de integración debe respetar: BatchNorm plegado, escalado residual Macaron de 0,5 plegado, permutación pairwise de query/key para RoPE y subsampling en BF16 nativo. Los pesos se almacenan en tres precisiones: 274 operandos en BFP8 (valores BFP8 exactos retenidos en BF16), 506 operandos en BF16 nativo y 44 operandos estáticos en FP32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en 14 idiomas: coreano, inglés, japonés, chino, alemán, español, francés, italiano, portugués, árabe, neerlandés, polaco, vietnamita y griego.
- Procesado por tramos mediante 9 buckets de frames, lo que permite adaptar la latencia y el uso de memoria al tamaño del audio de entrada.
- Módulo de alineación incluido en los componentes, orientado a la sincronización entre audio y transcripción.
- Ejecución en hardware Tenstorrent Tensix mediante NPU, no en GPU convencional.
- Carga por streaming de componentes individuales con PyTorch y safetensors, lo que permite cargar solo las capas necesarias.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR en la información disponible.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede procesar audio multilingüe y generar transcripciones en los 14 idiomas soportados, con procesado por buckets de frames para ajustar la latencia a la duración de la reunión.
- Subtitulado automático de vídeo: los 9 buckets de frames permiten segmentar el audio en tramos y generar subtítulos sincronizados gracias al módulo de alineación incluido.
- Atención al cliente multilingüe: transcripción de llamadas en tiempo real o diferido en inglés, español, alemán, francés y otros idiomas europeos, con despliegue en NPU Tenstorrent para reducir coste energético.
- Archivado y búsqueda de contenido audiovisual: conversión de grandes volúmenes de audio a texto indexable, aprovechando el streaming de componentes para cargar solo las capas necesarias en cada momento.
- Investigación en ASR sobre hardware no convencional: evaluación de modelos Cohere en NPUs Tensix, comparando precisión BFP8 frente a BF16 en tareas de reconocimiento.
- Despliegue en entornos con restricciones de GPU: sustitución de GPUs NVIDIA por aceleradores Tenstorrent en pipelines de transcripción, manteniendo la licencia Apache 2.0 para uso comercial.
- Transcripción de contenido en árabe, japonés, coreano y chino: cobertura de idiomas no latinos que muchos modelos ASR pequeños no soportan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (no GPU convencional). La conversión está diseñada específicamente para esta familia de aceleradores.
- VRAM estimada: no disponible. El repositorio ocupa 1,0 GB en disco, pero el consumo en memoria de la NPU depende del bucket de frames y del streaming de componentes.
- GPU recomendadas: no aplicable; el modelo no está preparado para inferencia en GPU NVIDIA o AMD según la información disponible.
- ¿Cabe en consumer GPU? No aplicable: el formato de operandos (BFP8/BF16/FP32 con layouts específicos de Tensix) no es directamente compatible con CUDA.
- Opciones de despliegue: carga por streaming con PyTorch y safetensors mediante `load_components.py`; se requiere un adaptador de integración que respete el layout de cada operando.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix | no disponible | no disponible | 14 | Apache 2.0 | Tenstorrent Tensix |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | 14 | Apache 2.0 | GPU/CPU convencional |
| Whisper large-v3 (referencia ASR) | 1.550 M | 30 s por ventana | ~99 | MIT | GPU/CPU |
| Whisper small (referencia ASR) | 244 M | 30 s por ventana | ~99 | MIT | GPU/CPU |

La comparación con Whisper se ofrece como referencia de categoría ASR; no se dispone de datos de rendimiento del modelo Cohere que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene un modelo autónomo listo para usar: requiere un adaptador de integración que preserve el layout de cada operando, el BatchNorm plegado, el escalado Macaron de 0,5, la permutación RoPE y el subsampling en BF16.
- No es compatible con pipelines estándar de Hugging Face `transformers` ni con llama.cpp, vLLM u Ollama, ya que los pesos están preparados para Tensix.
- La precisión BFP8 puede introducir degradación frente a BF16 en determinados tramos de audio; no se han publicado métricas de esa degradación.
- No se dispone de información sobre sesgos, tasa de alucinación ni comportamiento en audio con ruido o acentos no estándar.
- La licencia Apache 2.0 permite uso comercial, pero el `NOTICE` registra la instantánea del modelo base; conviene revisarlo antes de redistribuir.
- El repositorio no registra descargas ni interacciones, por lo que no hay validación comunitaria documentada.
- No se documentan limitaciones de longitud de contexto ni de duración máxima de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Repositorio de código de conversión: https://github.com/XylolabsInc/tensix-bfp-gptq
- Cargador de componentes: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix/blob/main/components-bfp8/load_components.py
- Licencia: https://huggingface.co/Xylolabs/Cohere-Transcribe-2.0-Nano-Tenstorrent-Tensix/blob/main/LICENSE
