# seb-c/Chonkinante-Nano-95B-A6B-v1b-lora

## Resumen

Chonkinante-Nano-95B-A6B-v1b-lora es un adaptador LoRA extraído en formato GGUF y publicado por el usuario seb-c. Se ha generado con la herramienta ExLORA a partir del repositorio BeaverAI/Chonkinante-Nano-95B-A6B-v1b-GGUF y está pensado para aplicarse en tiempo de ejecución sobre el modelo base unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF. Su propósito es reproducir el ajuste que diferencia a Chonkinante-Nano-95B-A6B-v1b de su modelo base sin necesidad de distribuir una copia completa de los pesos.

El adaptador tiene rango 64 (alpha = 64) y se ha obtenido mediante descomposición SVD sobre 224 capas lineales, capturando el 96,5 % de la energía media de la diferencia entre pesos. El repositorio ocupa 0,3 GB e incluye dos ficheros GGUF (bf16 y q8_0) cargables tanto en llama.cpp como en el loader de LoRA GGUF de Basalt.

Es relevante para desarrolladores que trabajan con despliegues GGUF y quieren aplicar un ajuste específico sobre un modelo de gran tamaño manteniendo el modelo base sin modificar. No obstante, la información pública del repositorio es mínima: no consta pipeline, licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango extraído a GGUF; arquitectura del modelo base no disponible) |
| Parametros totales | no disponible (la model card advierte de que el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 y q8_0 (ficheros de adaptador); cuantizaciones del modelo base GGUF en el repo de unsloth |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (LoRA extraído compatible con llama.cpp y Basalt) |

Detalles adicionales del adaptador:

| Parametro | Valor |
|---|---|
| Rango LoRA | 64 |
| Alpha LoRA | 64 |
| Capas lineales afectadas | 224 |
| Energía media de la diferencia capturada | 96,5 % |
| Método de extracción | ExLORA (SVD sobre GGUF) |
| Ficheros incluidos | Chonkinante-Nano-95B-A6B-v1b-r64-bf16.gguf, Chonkinante-Nano-95B-A6B-v1b-r64-q8_0.gguf |
| GGUF de origen | Chonkinante-Nano-95B-A6B-v1b-MXFP4-BF16.gguf |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El artefacto no es un modelo de lenguaje completo, sino un adaptador LoRA representado en formato GGUF. La model card no describe la arquitectura interna del modelo base ni datos de entrenamiento (tokens, composición del dataset, RLHF, DPO), por lo que no se dispone de esa información.

El proceso de extracción se realizó con ExLORA: partiendo del GGUF MXFP4-BF16 del repositorio BeaverAI/Chonkinante-Nano-95B-A6B-v1b-GGUF y del modelo base unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF, se calculó la diferencia de pesos y se descompuso mediante SVD en 224 capas lineales, obteniendo un LoRA de rango 64 y alpha 64. La captura de energía media declarada es del 96,5 %, lo que indica cuánta de la diferencia entre ambos modelos queda recogida por el adaptador.

La model card indica que el fichero bf16 está recomendado para Basalt o precisión completa, mientras que el q8_0 ocupa menos y se destina a llama.cpp. El adaptador se aplica en tiempo de carga del modelo base y admite ajuste de intensidad mediante el parámetro de escala (por ejemplo, 0,8), lo que permite interpolar entre el comportamiento del modelo base y el del ajuste extraído.

## Capacidades

- No se han documentado capacidades específicas del modelo base ni del adaptador en la información disponible.
- El adaptador modifica el comportamiento del modelo base unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF, por lo que las capacidades del artefacto dependen de las de dicho modelo, no detalladas aquí.
- Compatibilidad técnica: carga en llama.cpp mediante `--lora` y `--lora-scaled`, y en el loader de LoRA GGUF de Basalt.
- Ajuste de intensidad del adaptador en tiempo de inferencia (escala configurable).
- No disponible información sobre tool calling, soporte de agentes, multilingüismo ni modos de razonamiento.

## Casos de uso

- Aplicar un ajuste específico sobre un GGUF en llama.cpp: cargar el modelo base quantizado con `llama-server -m ... --lora Chonkinante-Nano-95B-A6B-v1b-r64-bf16.gguf` permite reproducir el comportamiento del modelo ajustado sin descargar una copia completa de los pesos.
- Despliegue con Basalt: usar el fichero bf16 como adaptador LoRA GGUF en el loader de Basalt cuando se requiere una integración distinta de llama.cpp.
- Experimentación con la intensidad del ajuste: el parámetro `--lora-scaled archivo:0.8` permite evaluar puntos intermedios entre el modelo base y el ajustado, útil para validar qué magnitud del ajuste conviene en producción.
- Investigación sobre extracción de LoRA: el artefacto sirve como caso de estudio reproductible para analizar el efecto de la destilación SVD con rango 64 sobre 224 capas y su captura de energía del 96,5 %.
- Validación comparativa base frente a ajustado: al compartir modelo base, es posible medir diferencias de salida con y sin adaptador en un mismo entorno de inferencia.
- Distribución ligera de ajustes: el repositorio de 0,3 GB facilita mover el ajuste entre entornos sin redistribuir el modelo base completo, siempre que el modelo base yes el mismo.
- Integración en pipelines de evaluación: automatizar la carga del adaptador en tests de regresión de comportamiento para detectar derivas respecto al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,3 GB en disco y su huella en memoria durante la inferencia es pequeña en comparación con el modelo base; no se han publicado cifras exactas.
- La VRAM necesaria depende del modelo base unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF en la cuantización elegida (Q4_K_M, MXFP4-BF16, etc.); no se dispone de estimaciones publicadas en la información proporcionada.
- La model card no recomienda GPUs concretas ni indica si el conjunto cabe en GPU de consumo; solo el adaptador es ligero, el modelo base determine el requisito real.
- Despliegue soportado: llama.cpp (`llama-server` con `--lora` o `--lora-scaled`) y Basalt con su loader de LoRA GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA GGUF extraídos) con sus especificaciones.

Referencias del propio ecosistema, sin datos de rendimiento comparables:

| Modelo | Naturaleza | Uso | Licencia |
|---|---|---|---|
| seb-c/Chonkinante-Nano-95B-A6B-v1b-lora | Adaptador LoRA GGUF (r64, alpha 64) | Aplicar sobre unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | no disponible |
| BeaverAI/Chonkinante-Nano-95B-A6B-v1b-GGUF | GGUF completo del modelo ajustado (origen) | Modelo listo para usar | no disponible |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | GGUF del modelo base | Modelo listo para usar | no disponible |

## Limitaciones y advertencias

- No consta licencia en la información proporcionada; no hay base para asumir uso comercial permitido. Es imprescindible verificar la licencia del modelo base (unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF) y del repositorio de origen antes de cualquier despliegue.
- El adaptador depende estrictamente del modelo base indicado; aplicarlo sobre otra variante o cuantización puede degradar o anular su efecto.
- La model card advierte de que el recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir del nombre del repositorio.
- El adaptador captura el 96,5 % de la energía media de la diferencia, pero no se documenta el impacto en la calidad de salida frente al modelo ajustado completo.
- La información del repositorio es mínima (sin pipeline, idiomas, licencia ni benchmarks), por lo que no se puede evaluar sesgos, riesgo de alucinación ni cobertura idiomática.
- No se documentan limitaciones de contexto ni de idioma; dichas limitaciones vendrán determinadas por el modelo base.
- El uso de `q8_0` en lugar de `bf16` introduce cuantización adicional que puede afectar a la fidelidad del ajuste; la model card recomienda bf16 para Basalt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seb-c/Chonkinante-Nano-95B-A6B-v1b-lora
- Modelo base (unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Repositorio de origen (BeaverAI/Chonkinante-Nano-95B-A6B-v1b-GGUF): https://huggingface.co/BeaverAI/Chonkinante-Nano-95B-A6B-v1b-GGUF
