# Strive-ai/Yawo-V7.1-H100

## Resumen

Yawo V7.1 H100 es un modelo multimodal en ewe (ewe) publicado por Strive AI, con sede en Lome, y derivado de Gemma 4 E2B Instruct de Google DeepMind. Se ha obtenido mediante un ajuste fino con LoRA rsLoRA sobre el checkpoint cuantizado de Unsloth (`unsloth/gemma-4-e2b-it-unsloth-bnb-4bit`) y posteriormente fusionado en bfloat16. El resultado es un unico archivo `model.safetensors` de 5 123 178 051 parametros (10,25 GB) con arquitectura `Gemma4ForConditionalGeneration`.

El modelo resuelve la falta de soporte de calidad para ewe en asistentes conversacionales multimodales: hereda del modelo base la capacidad de procesar texto, imagen, audio y video, y anade un ajuste supervisado (SFT) con datos en ewe entrenado con TRL y Unsloth sobre GPU H100. Es relevante porque cubre un idioma de bajos recursos con un modelo de pesos abiertos y licencia Apache 2.0, lo que facilita su despliegue y su estudio academico; no obstante, el autor no publica ningun resultado de evaluacion ni lo ha medido sobre el benchmark EweBench.

La ficha se elabora exclusivamente con la informacion disponible en el repositorio de Hugging Face y en la model card; cualquier dato no documentado se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer multimodal) |
| Parametros totales | 5 123 178 051 (pesos fusionados en bfloat16) |
| Parametros activos | no disponible (no se documenta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; publicado en bfloat16 y como adaptador LoRA |
| Idiomas soportados | ewe (`ee`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); `model.safetensors`, `config.json`, `processor_config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B Instruct, concretamente del checkpoint cuantizado en 4 bits de Unsloth, y se ajusta con un adaptador LoRA de tipo rsLoRA con rango 128 y alpha 256 sobre siete modulos de proyeccion: q, k, v, o, gate, up y down. El entrenamiento es un ajuste supervisado (SFT) realizado con TRL y Unsloth sobre GPU H100. Tras el ajuste, el adaptador se fusiona en el modelo base y se serializa en bfloat16. El procesador asociado cubre cuatro modalidades: texto, imagen, audio y video.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset en ewe, ni si hubo fases de RLHF, DPO o similar. Tampoco documenta innovaciones tecnicas adicionales a la adaptacion LoRA rsLoRA ni parametros de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ewe con plantilla de chat (`chat_template.jinja`).
- Procesamiento multimodal de entrada: texto, imagen, audio y video, heredado del procesador de Gemma 4 E2B.
- Generacion condicionada por imagen (pipeline `image-text-to-text`).
- Ajuste fino con datos del autor en ewe para el dominio conversacional.
- Compatibilidad declarada con `endpoints_compatible` en el repositorio.
- No se documenta soporte de tool calling, function calling, modo razonamiento ni agentes multi-paso.
- No se documenta cobertura multilingue mas alla del ewe.

## Casos de uso

- Investigacion linguistica en idiomas de bajos recursos: el modelo permite evaluar la adaptacion de Gemma 4 a ewe y comparar el rendimiento de variantes LoRA fusionadas frente al modelo base.
- Asistencia conversacional en ewe: puede desplegarse mediante Transformers con `Gemma4Processor` y `Gemma4ForConditionalGeneration` para responder preguntas en ewe en entornos de prueba locales.
- Aplicaciones educativas en ewe: generacion de explicaciones o ejercicios a partir de texto, con la advertencia de revisar las salidas por no haber evaluacion publica.
- Descripcion y analisis de imagenes con instrucciones en ewe: el pipeline `image-text-to-text` admite imagen de entrada, util para prototipos de etiquetado asistido en contextos de baja digitalizacion del idioma.
- Procesamiento de audio y video en ewe para prototipos: el procesador cubre audio y video, lo que permite experimentar con transcripcion y descripcion multimodales, aunque la calidad no esta documentada.
- Adaptacion adicional por organizaciones con datos propios: la disponibilidad de un adaptador LoRA separado (`Strive-ai/Yawo-V7.1-H100-LoRA`) facilita continuar el ajuste con datos especificos sin reentrenar desde cero.
- Benchmarking reproducible en EweBench: el modelo puede servir como punto de partida para mediciones sobre el dataset EweBench del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el repositorio no contiene diario de evaluacion y que el modelo no ha sido evaluado sobre EweBench hasta la fecha, ni dispone de puntuaciones publicas.

## Requisitos de hardware

- Inferencia en bfloat16: con 5 123 178 051 parametros en bfloat16, cabe una primera estimacion de unos 10,25 GB de pesos mas overhead de activaciones y procesador; se recomienda al menos 16-24 GB de memoria de GPU para ejecutar en precision completa.
- GPU profesionales: H100 (utilizada por el autor para entrenamiento) o A100 de 40-80 GB son suficientes para inferencia en bfloat16.
- GPU de consumo: las GPU con 24 GB de VRAM (por ejemplo, RTX 4090) pueden ejecutar el modelo en bfloat16 con margen reducido; la cuantizacion a 8 o 4 bits reduciria el requisito hacia los 10-14 GB y 5-7 GB respectivamente, pero el autor no publica versiones cuantizadas.
- Compatibilidad de despliegue: el repositorio usa la libreria `transformers` y la arquitectura `Gemma4ForConditionalGeneration`; el autor remite a la ficha de `google/gemma-4-e2b-it` para ejemplos de uso. No se documenta soporte declarado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yawo V7.1 H100 | 5 123 178 051 (bfloat16) | no disponible | ewe | Apache 2.0 | Hugging Face (Strive-ai) |
| `google/gemma-4-e2b-it` | no disponible en la informacion | no disponible | no disponible en la informacion | Apache 2.0 (segun la model card) | Hugging Face |
| `unsloth/gemma-4-e2b-it-unsloth-bnb-4bit` | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| `Strive-ai/Yawo-V7.1-H100-LoRA` | adaptador LoRA (r = 128, alpha = 256) | no disponible | ewe | Apache 2.0 (segun la model card) | Hugging Face |

No se dispone de datos de rendimiento comparado para incluirlos en la tabla. Los dos primeros son modelo base de referencia; el tercero es la variante LoRA del propio autor.

## Limitaciones y advertencias

- No existen evaluaciones publicas ni resultados en EweBench; no es posible cuantificar la calidad del ajuste en ewe.
- La model card advierte de posibles errores, repeticiones y respuestas incompletas; las salidas deben verificarse antes de cualquier uso importante.
- Idioma limitado a ewe; no se documenta cobertura de otras lenguas.
- No se especifica la longitud de contexto efectiva ni las condiciones de temperatura y muestreo recomendadas.
- Los sesgos conocidos del modelo base no se documentan en esta ficha; al derivar de Gemma 4, hereda los posibles sesgos de su entrenamiento, pero no hay informacion especifica al respecto.
- La licencia aparentemente es Apache 2.0 segun la model card, pero la model card dice que coincide con el modelo base Gemma 4; conviene revisar el archivo `LICENSE` del repositorio antes de un uso comercial.
- No hay datos de latencia ni throughput publicados, por lo que los requisitos de produccion deben validarse en pruebas propias.
- El recuento de parametros proviene del autor del modelo; no ha sido verificado por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Strive-ai/Yawo-V7.1-H100
- Adaptador LoRA: https://huggingface.co/Strive-ai/Yawo-V7.1-H100-LoRA
- Organizacion Strive AI: https://huggingface.co/Strive-ai
- Sitio del proyecto Yawo: https://yawo.ai.strivenew.com
- Dataset EweBench: https://huggingface.co/datasets/Strive-ai/EweBench
- Modelo base Gemma 4 E2B Instruct: https://huggingface.co/google/gemma-4-e2b-it
- Checkpoint base cuantizado de Unsloth: https://huggingface.co/unsloth/gemma-4-e2b-it-unsloth-bnb-4bit
- Repositorio fuente citado en la model card (jojonocode/Strive-Ewe-V7.1-G_Final-H100): no disponible como URL verificable
