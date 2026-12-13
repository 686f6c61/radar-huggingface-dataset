# tom-moroney/cohere-transcribe-2.0-nano-onnx

## Resumen

cohere-transcribe-2.0-nano-onnx es una exportación no oficial a formato ONNX del modelo de reconocimiento automático de voz CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere. La conversión la firma el usuario tom-moroney y está pensada específicamente para integrarse en AutoSubs, una herramienta de generación automática de subtítulos. El modelo base es un sistema ASR de tipo encoder-decoder con atención cruzada, orientado a transcripción multilingüe.

La relevancia de esta ficha radica en que se trata de una distribución optimizada para inferencia en CPU: el encoder se cuantiza a int8 mediante `MatMulNBits` (block size 32, simétrico), mientras que el decoder se mantiene en fp32. El resultado son grafos ONNX con el layout de tensores que espera sherpa-onnx, lo que permite desplegar el modelo sin depender de PyTorch ni de GPUs dedicadas.

El paquete incluye el encoder int8, el decoder fp32, el vocabulario de 16.384 tokens y los ficheros de datos asociados, con un tamaño total de repositorio de 1,1 GB. Cubre 14 idiomas y se distribuye bajo licencia Apache 2.0, aunque se trata de una conversión no respaldada por Cohere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con cross-attention (modelo ASR) |
| Parametros totales | no disponible (el encoder se describe como "2B" en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable en frames mel) |
| Tipos de cuantizacion | Encoder int8 (MatMulNBits, block size 32, simetrico); decoder fp32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.data`), vocab en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR encoder-decoder con atención cruzada. El encoder consume características mel de 128 bins calculadas a partir de audio de 16 kHz con pre-énfasis de 0,97, STFT centrada de 512 puntos, ventana Hann de 400 muestras y hop de 160, seguida de `ln(x + 2^-24)` y normalización por bin. Produce las claves y valores de cross-attention con forma `[4, 1, T', 1024]`. El decoder, de 4 capas según el script de exportación, mantiene una caché de self-attention de forma `[4, 1, 4, 1024, 128]` y genera logits sobre un vocabulario de 16.384 tokens.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica de esta distribución concreta es la estrategia de cuantización: se cuantizan solo los MatMul del encoder a 8 bits con cuantización por bloques solo de pesos, porque la cuantización dinámica int8 por canal de ONNX Runtime rompía el encoder de 2B en algunos clips. El decoder se deja en fp32 porque una versión int8 producía el mismo texto pero resultaba unas 1,6 veces más lenta en CPU.

## Capacidades

- Reconocimiento automático de voz (transcripción) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante el token `<|unklang|>` en el prompt.
- Control de puntuación y mayúsculas a través del token `<|pnc|>`.
- Modo verbatim mediante el token `<|verbatim|>`.
- Generación de subtítulos (caso de uso principal vía AutoSubs).
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Generación automática de subtítulos: AutoSubs consume los grafos ONNX para producir subtítulos sincronizados en 14 idiomas, aprovechando la cuantización int8 del encoder para ejecutarse en CPU.
- Transcripción de reuniones y entrevistas: el modelo procesa audio de 16 kHz y permite fijar el idioma o dejar que lo detecte, útil para actas multilingües en entornos sin GPU.
- Subtitulado de contenido audiovisual para plataformas: la salida verbatim y el control de puntuación permiten adaptar el estilo del subtítulo a requisitos editoriales.
- Procesamiento por lotes en servidores sin acelerador: al ser ONNX int8 en CPU, se puede desplegar en infraestructura convencional para transcribir grandes volúmenes de audio.
- Integración en pipelines de accesibilidad: transcripción en tiempo casi real de vídeos o streams para generar pistas de texto, con la ventaja de no requerir hardware especializado.
- Aplicaciones de dictado y notas de voz: el modelo acepta prompts con idioma explícito, lo que facilita fijar la variante lingüística en herramientas de productividad personal.

## Benchmarks y rendimiento

La model card reporta una evaluación de precisión sobre 28 clips de FLEURS que cubren los 14 idiomas, comparando las transcripciones de AutoSubs con estos grafos frente a las transcripciones fp32 de transformers:

| Metrica | Valor |
|---|---|
| CER (grafos ONNX int8 + AutoSubs, CPU, ORT 1.24.2) | 0,24 % |
| CER (export ONNX todo fp32) | 0,22 % |
| Diferencia principal | puntuación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal, ya que la distribución está pensada para inferencia en CPU con ONNX Runtime.
- GPU recomendadas: no documentadas; el modelo puede ejecutarse en GPU si se usa un backend ONNX con soporte CUDA, pero la model card solo valida CPU.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del repo (1,1 GB), aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: ONNX Runtime (versión validada 1.24.2) y sherpa-onnx, cuyo layout de tensores sigue esta exportación.
- Latencia y throughput: no disponibles; solo se indica que el decoder int8 era aproximadamente 1,6 veces más lento que el fp32 en CPU, motivo por el que se mantiene en fp32.
- Nota operativa: cada fichero `.onnx.data` debe permanecer junto a su `.onnx` correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-onnx (esta ficha) | no disponible (encoder ~2B) | no disponible | 14 | Apache 2.0 | ONNX int8/fp32 |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible (encoder ~2B) | no disponible | 14 | Apache 2.0 | safetensors (transformers) |
| Whisper (variantes) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada, por lo que la comparación de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha ni respaldada por Cohere; cualquier incidencia debe atribuirse a la exportación, no al modelo original.
- La model card no documenta sesgos conocidos del modelo base ni del proceso de exportación.
- Riesgo de alucinación inherente a los sistemas ASR: posibles transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- La evaluación de precisión se limita a 28 clips de FLEURS; el rendimiento en dominios reales (ruido, solapamiento de hablantes, jerga) no está medido.
- La cuantización int8 del encoder puede degradar la calidad en clips concretos, aunque la CER reportada sea baja.
- El decoder int8 se descartó por ser más lento; no se ofrece esa variante.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base y de sherpa-onnx si se redistribuye.
- Dependencia del layout de sherpa-onnx: los grafos no son genéricos y requieren ese ecosistema o un cliente compatible.
- Solo se valida en CPU con ONNX Runtime 1.24.2; otros backends o versiones no están probados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tom-moroney/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- AutoSubs: https://github.com/tmoroney/auto-subs
