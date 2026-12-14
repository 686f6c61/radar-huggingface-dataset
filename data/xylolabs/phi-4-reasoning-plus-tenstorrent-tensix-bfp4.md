# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo microsoft/Phi-4-reasoning-plus realizada por Xylolabs, orientada especificamente a la inferencia sobre NPUs Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de una redistribucion de los pesos del modelo original de Microsoft en un formato de coma flotante por bloques (block floating point) que emplea las primitivas de bajo nivel de la pila tt-metal/ttnn. El objetivo es permitir ejecutar un modelo de razonamiento sobre hardware alternativo a las GPU convencionales, en este caso aceleradores de Tenstorrent.

La cuantizacion aplica bfloat4_b a las capas MLP y bfloat8_b a la atencion, manteniendo el resto de pesos en bf16. Los pesos se almacenan como tiles nativos de Tensix dentro de la carpeta `bfp4-packed/`, con un tamano empaquetado de 11,04 GB. El autor reporta una divergencia media de KL respecto a bf16 de aproximadamente 0,0212 sobre 14.528 posiciones de una referencia en ingles y coreano.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion especifica de hardware para un modelo de razonamiento de la familia Phi-4, con licencia MIT heredada del modelo original. Es un artefacto de nicho: solo es util si se dispone de hardware Tenstorrent y de la herramienta tensix-runner, y no esta pensado para despliegue convencional en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-4-reasoning-plus; no detallada en la model card) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b en MLP, bfloat8_b en atencion, bf16 en el resto; block floating point sobre tiles Tensix |
| Idiomas soportados | en (ingles declarado); la referencia de calibracion KL incluye ingles y coreano |
| Licencia | MIT |
| Formato de pesos | safetensors y tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); desemblazables a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es microsoft/Phi-4-reasoning-plus, un modelo de la familia Phi-4 orientado a razonamiento. La model card de esta cuantizacion no detalla la arquitectura interna (numero de capas, dimensiones, atencion, etc.), por lo que esos datos deben consultarse en la ficha del modelo original de Microsoft. Lo que si se especifica es el esquema de cuantizacion: las capas MLP se almacenan en bfloat4_b, las capas de atencion en bfloat8_b y el resto de tensores en bf16. Los pesos se guardan directamente como bytes de tiles Tensix, un formato propio de la pila tt-metal/ttnn, no como tensores estandar de PyTorch.

No se describe en la informacion disponible ningun proceso de entrenamiento adicional, RLHF, DPO ni ajuste fino por parte de Xylolabs; se trata exclusivamente de una transformacion de pesos (post-training quantization) sobre el checkpoint original. La innovacion tecnica destacable es el uso de coma flotante por bloques adaptado a los tiles de Tensix, con una metrica de fidelidad reportada (KL medio de 0,0212 frente a bf16 sobre 14.528 posiciones). No hay datos publicados de rendimiento en Blackhole (TT-QuietBox 2) segun la propia model card.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo Phi-4-reasoning-plus original, orientado a tareas de razonamiento multi-paso.
- Razonamiento explicito: el modelo base emplea etiquetas think para el modo de razonamiento; esta cuantizacion preserva ese comportamiento.
- Generacion de codigo y matematicas: capacidades propias del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Soporte de tool calling / function calling: no documentado en la model card de esta cuantizacion; debe verificarse en el modelo original.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para esta version.
- Capacidades multilingues: limitadas; el campo de idioma declara unicamente ingles, aunque la calibracion KL incluye coreano.
- Capacidades especiales: ejecucion sobre NPUs Tensix mediante tensix-runner; desemblazado a bf16 para su uso con Transformers.

## Casos de uso

- Inferencia en hardware Tenstorrent: ejecutar un modelo de razonamiento de la familia Phi-4 sobre NPUs Tensix (por ejemplo, TT-QuietBox) usando tensix-runner, aprovechando el formato de tiles nativo y evitando la conversion a GPU.
- Evaluacion de cuantizacion BFP4: medir el impacto de bfloat4_b en MLP y bfloat8_b en atencion frente a bf16 usando la metrica de KL reportada, como referencia para decidir si la perdida de fidelidad es aceptable en una tarea concreta.
- Prototipado de pipelines de razonamiento en entornos de bajo consumo: desplegar el modelo en un nodo con NPU Tensix para tareas de razonamiento batch donde no se dispone de GPU.
- Investigacion en cuantizacion especifica de hardware: servir como caso de estudio de block floating point aplicado a tiles Tensix y comparar con otras tecnicas de cuantizacion (GPTQ, AWQ, etc.).
- Desemblazado a bf16 para Transformers: usar `tensix_bfp.packed` para reconstruir un checkpoint bf16 y ejecutarlo con la pila estandar de Transformers en caso de necesitar compatibilidad con tooling convencional.
- Reproducibilidad de resultados: validar la divergencia KL declarada (0,0212) sobre la referencia ingles/coreano como control de calidad antes de adoptar el formato en produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL medio frente a BF16 | 0,0211821047483 |
| Posiciones evaluadas | 14.528 |
| Referencia | 16 secuencias en ingles y coreano |
| Rendimiento en Blackhole (TT-QuietBox 2) | no disponible (sin resultado headline segun la model card) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion. Los unicos datos numericos son la divergencia KL y el tamano empaquetado (11,04 GB).

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido convencional; el modelo esta pensado para NPUs Tensix de Tenstorrent, no para GPU. El tamano empaquetado del repo es de 11,0 GB.
- GPU recomendadas: no disponible; esta version no esta orientada a GPU. Para uso en GPU habria que desemblazar a bf16 y recurrir al modelo original.
- Compatibilidad con GPU de consumo: no aplicable a esta cuantizacion; el formato de tiles Tensix no se ejecuta en GPU.
- Opciones de despliegue: tensix-runner (version e4361257 o posterior) para ejecucion nativa; `tensix_bfp.packed` de tensix-bfp-gptq para desemblazar a bf16 y usar con Transformers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 (este) | no disponible | no disponible | Tiles Tensix BFP4, NPU Tenstorrent | MIT | Hugging Face, 146 descargas |
| microsoft/Phi-4-reasoning-plus | no disponible en esta ficha | no disponible en esta ficha | safetensors, GPU/CPU | MIT | Hugging Face (modelo original) |
| Otras cuantizaciones de Phi-4-reasoning-plus (GPTQ/AWQ/GGUF) | no disponible | no disponible | GPU/CPU | MIT (heredada) | no verificado en la informacion disponible |

La comparativa se limita al modelo original y a otras cuantizaciones del mismo base; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el formato de tiles Tensix solo se ejecuta en NPUs de Tenstorrent con tensix-runner e4361257 o posterior; no es portable a GPU ni a CPU sin desemblazado.
- Perdida de fidelidad por cuantizacion: la divergencia KL media de 0,0212 frente a bf16 implica una degradacion medible; en tareas de razonamiento sensible puede traducirse en respuestas distintas al modelo original.
- Idiomas: el campo de idioma declara solo ingles; el uso en castellano no esta validado y puede degradar la calidad.
- Sin benchmarks de tareas: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares para esta cuantizacion, por lo que el rendimiento real en tareas no esta verificado.
- Sin resultado en Blackhole: la model card indica que no hay resultado headline en TT-QuietBox 2.
- Riesgo de alucinacion: inherente al modelo base de razonamiento; la cuantizacion puede amplificarlo.
- Licencia: MIT, heredada del modelo original; permite uso comercial, pero conviene revisar el fichero NOTICE por los cambios registrados.
- Sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base.
- Formato de pesos no estandar: requiere tooling especifico (tensix-runner, tensix-bfp-gptq) y no es directamente cargable con `from_pretrained` de Transformers sin desemblazado previo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
