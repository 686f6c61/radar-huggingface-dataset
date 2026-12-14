# ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-FP4-GGUF es una cuantizacion en formato GGUF de 4 bits (FP4) del modelo RadixArk/Qwen4-35B-A3B-Dflash2, publicada por el usuario ponzles en Hugging Face. El modelo base pertenece a la familia Qwen4 con arquitectura de mezcla de expertos (MoE), segun indica la nomenclatura "35B-A3B" (35 mil millones de parametros totales, 3 mil millones activos por token). El sufijo "Dflash2" sugiere que se trata de un modelo borrador (draft model) disenado para decodificacion especulativa, tal como confirman las etiquetas del repositorio.

La relevancia de esta publicacion radica en su orientacion a la inferencia eficiente en hardware de consumo: el repositorio ocupa solo 1,7 GB, lo que permite ejecutar un modelo de gran tamano en GPUs consumer mediante llama.cpp o LM Studio. La cuantizacion FP4 reduce drasticamente los requisitos de VRAM a costa de cierta perdida de precision, y su naturaleza de modelo borrador lo hace util como acelerador de decodificacion especulativa junto a un modelo principal.

El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado como compatible con endpoints conversacionales. Los metadatos del Hub indican 395.158.784 parametros de pesos completos, cifra que no concuerda con la denominacion "35B" del nombre, probablemente porque el repositorio contiene unicamente los tensores del modelo borrador o una parte del modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun nomenclatura; detalles no disponibles |
| Parametros totales | 35B segun nombre del modelo; metadatos del Hub indican 395.158.784 parametros de pesos completos |
| Parametros activos | 3B (segun nomenclatura "A3B"); no confirmado en documentacion |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP4 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | RadixArk/Qwen4-35B-A3B-Dflash2 |
| Tamano del repositorio | 1,7 GB |
| Uso previsto | Modelo borrador para decodificacion especulativa |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que sugiere la nomenclatura: un transformer con mezcla de expertos de 35B parametros totales y 3B activos. El sufijo "Dflash2" y las etiquetas "speculative-decoding" y "draft-model" indican que el modelo esta concebido como borrador para decodificacion especulativa, una tecnica en la que un modelo pequeno y rapido propone tokens que un modelo mayor verifica en paralelo, acelerando la generacion sin alterar la distribucion de salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion FP4 y su rol como draft model. Esta publicacion es una cuantizacion del modelo base RadixArk/Qwen4-35B-A3B-Dflash2, no un entrenamiento original, por lo que las caracteristicas de entrenamiento corresponden al modelo base, sobre el cual no se aportan datos.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" y el pipeline text-generation.
- Decodificacion especulativa: actua como modelo borrador para acelerar la inferencia de un modelo principal, segun las etiquetas "speculative-decoding" y "draft-model".
- Compatibilidad con llama.cpp y LM Studio, lo que facilita su despliegue local.
- Compatibilidad con endpoints, segun la etiqueta "endpoints_compatible".
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia local: usar este modelo como borrador en un pipeline de decodificacion especulativa junto a un modelo principal mayor, reduciendo la latencia de generacion en entornos con llama.cpp.
- Prototipado rapido en portatiles: gracias a su tamano de 1,7 GB, permite probar flujos conversacionales en equipos sin GPU dedicada mediante LM Studio.
- Despliegue en edge: su reducido peso facilita la integracion en dispositivos con recursos limitados donde un modelo de 35B completo no cabria.
- Experimentacion con cuantizacion FP4: sirve como referencia para evaluar la perdida de calidad de FP4 frente a otras cuantizaciones (Q4_K_M, Q5_K_M) en la misma familia.
- Educacion e investigacion: util para estudiar el funcionamiento de la decodificacion especulativa y los modelos borrador en entornos academicos con hardware modesto.
- Pruebas de integracion con endpoints: al estar etiquetado como compatible con endpoints, puede emplearse para validar pipelines de serving antes de escalar al modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB para los pesos en FP4, mas overhead de contexto y KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090 y superiores son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-FP4-GGUF (este) | 35B totales / 3B activos (segun nombre) | no disponible | GGUF FP4 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos borrador para decodificacion especulativa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion FP4 puede degradar la calidad de las respuestas frente al modelo base en precision completa; no se documenta la magnitud de esta perdida.
- El modelo esta concebido como borrador para decodificacion especulativa; su uso como modelo principal de produccion no esta validado.
- Existe una discrepancia entre la denominacion "35B" y los 395.158.784 parametros de pesos completos reportados por el Hub, lo que sugiere que el repositorio podria contener solo parte de los tensores; conviene verificar antes de desplegar.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin informacion sobre su dataset, no pueden descartarse sesgos inheritos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento adecuado en castellano.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de un modelo base de terceros, deben respetarse las condiciones del modelo original.
- No se aportan garantias de soporte ni mantenimiento por parte del autor de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-DFlash2-FP4-GGUF
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
