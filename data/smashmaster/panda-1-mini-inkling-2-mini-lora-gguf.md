# smashmaster/Panda-1-Mini-Inkling-2-Mini-LoRA-GGUF

## Resumen

Panda-1-Mini-Inkling-2-Mini-LoRA-GGUF es una conversión no oficial a formato GGUF de un adaptador LoRA (Halo R4) para el modelo base thinkingmachines/Inkling-2-Mini. El adaptador original proviene del proyecto Panda-1 Mini de Bambooed / Panda Models, y esta conversión ha sido realizada por el usuario smashmaster (según la model card, por "dot", un asistente de OpenAI) para permitir su carga en llama.cpp mediante el parámetro `--lora`.

El paquete no contiene pesos base: únicamente incluye los tensores del adaptador LoRA en tres variantes (BF16, F32 y mixta Q8_0/BF16), con rango 16 y alpha 32. Está pensado para aplicarse sobre un GGUF estándar de Inkling-2-Mini con arquitectura `inkling2_loop`, no sobre el checkpoint ya fusionado de Panda-1 Mini. Su relevancia es práctica: facilita probar el ajuste Halo R4 en entornos de inferencia local con llama.cpp sin necesidad de fusionar pesos manualmente.

El repositorio ocupa 0,1 GB, tiene 143 descargas y 0 likes en el momento de la consulta. La licencia declarada es Apache-2.0, heredada del adaptador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base con arquitectura `inkling2_loop` (transformer; detalles internos no disponibles) |
| Parametros totales | No disponible (el adaptador tiene rango 16 y alpha 32; el tamaño del modelo base no se indica) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (recomendada), F32, mixta Q8_0 en factores A / BF16 en factores B |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se compone de 120 pares de matrices A/B con rango 16 y alpha 32, mapeados sobre la arquitectura `inkling2_loop` del modelo base Inkling-2-Mini. La proyección de posición relativa de PEFT se mapea al tensor `attn_rel`, no a la tabla estática `attn_rel_bias`.

La model card indica que la conversión se validó cargando las tres variantes a escala 1 y ejecutando prefill y decode en CPU con llama.cpp mainline build b13093 sobre un stub base IQ2_XXS disperso, comprobando los 120 pares A/B contra el layout del GGUF de Unsloth para Inkling-2-Mini. No se probaron inferencia con pesos completos, CUDA, visión, drafting ni calidad de salida. No hay información sobre el dataset de entrenamiento del adaptador original Halo R4, ni sobre si hubo RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de texto sobre el modelo base Inkling-2-Mini una vez aplicado el adaptador.
- Carga dinámica en llama.cpp mediante `--lora`, sin necesidad de fusionar pesos.
- Tres variantes de precisión para ajustar tamaño en disco (10,5 MiB la mixta, 14,7 MiB BF16, 29,5 MiB F32).
- Compatibilidad declarada con GGUF de Inkling-2-Mini con arquitectura `inkling2_loop` (validado contra el layout de Unsloth, tanto IQ2_XXS como Q4_K_M).
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Evaluación rápida de adaptadores LoRA en local: cargar el GGUF de Inkling-2-Mini con `--lora` en llama-server permite probar el ajuste Halo R4 sin fusionar pesos ni reconstruir el checkpoint.
- Experimentación con cuantizaciones del adaptador: comparar BF16, F32 y la variante mixta Q8_0/BF16 para medir impacto en tamaño y fidelidad de los tensores.
- Integración en pipelines de llama.cpp: usar la variante BF16 (recomendada, preserva los tensores bit a bit) en servidores de inferencia existentes que ya sirvan Inkling-2-Mini.
- Investigación sobre adaptadores de bajo rango: el paquete documenta el mapeo de proyecciones PEFT (`attn_rel` frente a `attn_rel_bias`) y sirve como referencia para conversiones similares.
- Despliegue en CPU: la validación realizada en CPU con build b13093 permite usar el adaptador en entornos sin GPU para pruebas funcionales.
- Control de versiones de ajustes: al ser un artefacto pequeño (10-30 MiB), se puede versionar y distribuir el adaptador por separado del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta validación funcional: carga a escala 1 y ejecución de prefill y decode en CPU con llama.cpp b13093 sobre un stub IQ2_XXS, sin mediciones de calidad ni de rendimiento.

## Requisitos de hardware

- VRAM del adaptador: despreciable (10,5 a 29,5 MiB en disco); la VRAM real depende del modelo base Inkling-2-Mini, cuyo tamaño no se especifica.
- GPU recomendadas: no disponible; la validación se hizo en CPU.
- Cabe en GPU consumer: no se puede confirmar sin conocer el tamaño del modelo base.
- Opciones de despliegue: llama.cpp (llama-server con `--lora`), con los flags sugeridos `--spec-type none --no-mmproj`.
- Latencia y throughput: no disponibles; solo se confirma que prefill y decode se ejecutaron en CPU con un stub base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Panda-1-Mini-Inkling-2-Mini-LoRA-GGUF | Adaptador LoRA en GGUF | No disponible (rango 16, alpha 32) | No disponible | Apache-2.0 | Conversión no oficial; requiere GGUF base Inkling-2-Mini |
| Panda-1 Mini Halo R4 (adaptador original) | Adaptador LoRA (PEFT) | No disponible | No disponible | Apache-2.0 | Fuente de esta conversión; formato original no GGUF |
| Panda-1 Mini (checkpoint fusionado) | Modelo fusionado | No disponible | No disponible | No disponible | Ya contiene Halo R4; no debe cargarse con este adaptador |
| Unsloth Inkling-2-Mini GGUF | GGUF del modelo base | No disponible | No disponible | No disponible | Layout usado para validar la conversión |

## Limitaciones y advertencias

- Es una conversión no oficial; la propia model card advierte que convertir a GGUF no implica que el modelo subyacente sea bueno.
- No incluye pesos base: debe cargarse sobre un GGUF estándar de Inkling-2-Mini con arquitectura `inkling2_loop`.
- No debe aplicarse sobre el checkpoint fusionado de Panda-1 Mini, que ya contiene Halo R4.
- No se han probado inferencia con pesos completos, CUDA, visión, drafting ni calidad de salida; solo prefill y decode en CPU con un stub.
- La variante mixta cuantiza los factores A a Q8_0, por lo que no preserva los tensores bit a bit como la BF16.
- Sesgos, riesgo de alucinación, idiomas soportados y longitud de contexto: no disponibles.
- Licencia Apache-2.0 heredada del adaptador original; revisar LICENSE y NOTICE del repositorio antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smashmaster/Panda-1-Mini-Inkling-2-Mini-LoRA-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador original Panda-1 Mini: https://huggingface.co/aicodeking2/panda-1-mini
- Halo R4 original: https://huggingface.co/aicodeking2/panda-1-mini-halo
- GGUF de Inkling-2-Mini de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Bambooed / Panda Models: https://bambooed.ai
