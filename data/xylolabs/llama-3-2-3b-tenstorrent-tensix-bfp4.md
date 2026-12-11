# Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.2-3B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base meta-llama/Llama-3.2-3B realizada por Xylolabs, orientada especificamente a la ejecucion sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo conserva la arquitectura transformer decoder-only del Llama 3.2 original, con 3.212.749.824 parametros, pero sustituye los pesos de las capas de atencion y MLP por formatos de coma flotante en bloque (block floating point) bfloat4_b y bfloat8_b, mientras el resto de tensores permanece en bf16.

El proposito de esta publicacion no es ofrecer un modelo conversacional nuevo, sino proporcionar pesos preempaquetados y verificados para el stack tt-metal/ttnn de Tenstorrent, con el objetivo de reducir el espacio en memoria y el ancho de banda necesario en NPUs. El repositorio incluye cuatro variantes: BFP4 y BFP8, cada una en formato de rejilla (grid) y empaquetada en tiles Tensix, con tamanos que van de 2,374 GB a 3,792 GB.

Es relevante para desarrolladores que trabajen con hardware Tenstorrent y necesiten desplegar Llama 3.2 3B en entornos con restricciones de memoria. La model card reporta divergencias KL medias respecto a BF16 de 0,0440 para BFP4 y 0,0009 para BFP8, lo que permite cuantificar la perdida de fidelidad numerica antes de elegir el formato. Se trata de un modelo preentrenado, sin plantilla de chat ni ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Llama 3.2 3B base) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16 |
| Idiomas soportados | en, ko |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (rejilla) y tiles Tensix empaquetados; tambien GGUF no disponible |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint meta-llama/Llama-3.2-3B, que emplea una arquitectura transformer decoder-only con atencion causal y normalizacion RMSNorm. No se ha reentrenado el modelo: los pesos se han transformado a formatos block floating point (bfloat4_b y bfloat8_b) en las capas de atencion y MLP, dejando el resto en bf16. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, ya que el modelo base es el que aporta esas caracteristicas y no se reproducen en la informacion disponible.

La innovacion tecnica principal es el uso de block floating point con tiles Tensix, un formato que comparte exponente por bloque y reduce el coste de almacenamiento y computo en las NPUs de Tenstorrent. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` (de tensix-bfp-gptq v0.1.0, Apache 2.0) para empaquetar y verificar la equivalencia tensor a tensor entre las carpetas de rejilla y las empaquetadas. La model card indica que las versiones empaquetadas son identicas a las de rejilla salvo el signo del cero (-0.0 se carga como +0.0), por lo que los numeros de precision de la carpeta de rejilla aplican a ambas. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva: continuacion de texto sin plantilla de chat, tal como corresponde a un modelo preentrenado.
- Razonamiento y conocimiento general heredados del Llama 3.2 3B base, sujeto a la degradacion introducida por la cuantizacion BFP4 o BFP8.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del modelo.
- Ejecucion optimizada en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo esta empaquetado para cargarse directamente en NPUs Wormhole y Blackhole mediante tensix-runner, lo que permite ejecutar Llama 3.2 3B en aceleradores con memoria limitada sin conversion manual de pesos.
- Investigacion sobre cuantizacion en block floating point: las variantes BFP4 y BFP8 con sus valores de KL permiten estudiar el compromiso entre tamano (2,374 GB frente a 3,783 GB) y fidelidad numerica (0,0440 frente a 0,0009) en un modelo de referencia conocido.
- Generacion de texto en entornos con restricciones de memoria: la variante BFP4 ocupa 2,374 GB empaquetada, lo que facilita su carga en dispositivos con presupuesto de memoria ajustado frente a los aproximadamente 6,4 GB de un checkpoint bf16.
- Validacion de pipelines de cuantizacion: los scripts `pack_tensix.py` y `verify_grid.py` permiten verificar la equivalencia tensor a tensor entre formatos, util para integrar la cuantizacion en flujos de CI.
- Prototipado de inferencia en ingles y coreano: el modelo puede emplearse para tareas de continuacion de texto en esos idiomas, aunque sin plantilla de chat ni ajuste por instrucciones.
- Benchmarking de NPUs: sirve como carga de trabajo estandar para medir latencia y throughput de tt-metal/ttnn en comparacion con ejecuciones en GPU.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL media respecto a BF16 para cada formato. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | Atencion y MLP bfloat4_b; resto bf16 | 2,374 | 0,0440 |
| Xylolabs BFP4, packed | Igual que BFP4 en tiles Tensix | 2,383 | 0,0440 |
| Xylolabs BFP8 | Atencion y MLP bfloat8_b; resto bf16 | 3,783 | 0,0009 |
| Xylolabs BFP8, packed | Igual que BFP8 en tiles Tensix | 3,792 | 0,0009 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB para BFP4 empaquetado y 3,8 GB para BFP8 empaquetado, segun los tamanos de archivo reportados; el checkpoint bf16 de referencia ronda los 6,4 GB.
- GPU recomendadas: el modelo esta pensado para NPUs Tenstorrent Tensix (Wormhole, Blackhole); la model card no detalla requisitos para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; el ejemplo de la model card usa `device_map="auto"` con transformers, pero el destino principal es Tensix.
- Opciones de despliegue: transformers (carga con `AutoModelForCausalLM`), tensix-runner (commit 1cd8d64 o posterior) para las carpetas empaquetadas, y tt-metal/ttnn para ejecucion en Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Tenstorrent-Tensix-BFP4 (este) | 3.212.749.824 | no disponible | BFP4 / BFP8 para Tensix | llama3.2 | Hugging Face, 129 descargas |
| meta-llama/Llama-3.2-3B | 3.212.749.824 | no disponible en la informacion | bf16 safetensors | llama3.2 | Hugging Face (modelo base) |
| Otras cuantizaciones de Llama-3.2-3B (GPTQ, AWQ, GGUF) | 3.212.749.824 | no disponible | 4-bit / 8-bit convencionales | llama3.2 | no disponible en la informacion |

La comparativa se limita al modelo base y a la categoria generica de cuantizaciones de Llama 3.2 3B; no se dispone de datos de rendimiento de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo preentrenado sin plantilla de chat: no esta ajustado por instrucciones ni por preferencias humanas, por lo que no debe usarse directamente como asistente conversacional.
- Degradacion por cuantizacion: BFP4 presenta una KL media de 0,0440 frente a BF16, muy superior a la de BFP8 (0,0009); en tareas sensibles a la precision conviene validar la variante BFP8 o el modelo base.
- Idiomas limitados a ingles y coreano segun los metadatos; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Sesgos conocidos del Llama 3.2 base no documentados en esta ficha; deben consultarse en la model card de meta-llama/Llama-3.2-3B.
- Restricciones de licencia: Llama 3.2 Community License y Acceptable Use Policy de Meta; el uso comercial esta sujeto a los terminos de dicha licencia, no es una licencia permisiva tipo Apache o MIT.
- Dependencia de hardware: las carpetas empaquetadas requieren tensix-runner 1cd8d64 o posterior y el stack tt-metal/ttnn; fuera de Tenstorrent el modelo pierde su ventaja principal.
- Longitud de contexto no confirmada en la informacion proporcionada; debe verificarse en el modelo base antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio de codigo tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Llama-3.2-3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
