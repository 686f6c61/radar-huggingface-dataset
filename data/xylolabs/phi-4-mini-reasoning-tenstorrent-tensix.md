# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix es una version cuantizada del modelo microsoft/Phi-4-mini-reasoning, adaptada especificamente para su ejecucion en aceleradores NPU de Tenstorrent basados en la arquitectura Tensix. El trabajo lo desarrolla Xylolabs, un estudio centrado en tecnicas de cuantizacion de bloque en coma flotante (block floating point, BFP) para hardware no convencional. El modelo resuelve el problema de desplegar un modelo de razonamiento compacto sobre silicio de Tenstorrent (tarjetas como Grayskull o Wormhole) en lugar de GPUs convencionales.

La relevancia de esta ficha es doble: por un lado, documenta un caso practico de cuantizacion BFP4 (MLP en `bfloat4_b`, atencion en `bfloat8_b` y el resto en bf16) empaquetada como tiles nativos de Tensix; por otro, sirve de referencia para quienes quieran evaluar modelos de razonamiento en hardware alternativo. El modelo base Phi-4-mini-reasoning es un transformer denso de aproximadamente 3.800 millones de parametros, orientado a tareas de razonamiento matematico y logico con cadenas de pensamiento.

El repositorio ocupa 4,7 GB y solo contiene la carpeta `bfp4-packed/` con los pesos cuantizados en formato de tiles Tensix, no safetensors estandar de Transformers. La licencia es MIT, heredada del modelo base, y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-4-mini-reasoning), cuantizado en block floating point para Tensix |
| Parametros totales | Aproximadamente 3.800 millones (heredados del modelo base, no confirmado en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto en bf16 (BFP4 empaquetado) |
| Idiomas soportados | Ingles (segun la model card; las pruebas de KL incluyen texto coreano) |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`), no safetensors estandar |

## Arquitectura y entrenamiento

El modelo base Phi-4-mini-reasoning es un transformer denso de la familia Phi-4 de Microsoft, disenado para razonamiento con cadenas de pensamiento extensas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos corresponden a la ficha del modelo original y no se reproducen aqui.

La innovacion tecnica de esta version es la cuantizacion en block floating point orientada a Tensix. La capa MLP se almacena en `bfloat4_b` (4 bits de mantisa con exponente compartido por bloque), la atencion en `bfloat8_b` (8 bits) y el resto de pesos en bf16. Los pesos se empaquetan como tiles de TT-NN (`tensix_pack.json`, `quant4.json`) y se cargan con la herramienta `tensix-runner` (version `e4361257` o posterior). La divergencia respecto a bf16 se mide con divergencia KL sobre 16.192 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un valor medio de 1,162884. Los pesos empaquetados son identicos a la rejilla sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto y razonamiento multi-paso con cadenas de pensamiento (el modelo base emplea etiquetas think).
- Razonamiento matematico y logico, orientado a problemas de tipo competicion.
- Generacion de codigo basica (heredada del modelo base, no verificada en esta version cuantizada).
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte explicito de agentes en la informacion disponible.
- Capacidades multilingues limitadas: el idioma declarado es ingles; las pruebas de KL incluyen coreano, pero no se garantiza calidad de generacion en ese idioma.
- No incluye vision ni audio.

## Casos de uso

- Despliegue en NPU de Tenstorrent: cargar la carpeta `bfp4-packed/` con `tensix-runner` para ejecutar inferencia de razonamiento en tarjetas Grayskull o Wormhole sin GPU convencional, aprovechando la cuantizacion BFP4 para reducir el uso de memoria.
- Evaluacion de tecnicas de cuantizacion: usar el modelo como banco de pruebas para medir la degradacion (KL media de 1,162884 frente a bf16) de esquemas BFP4 en capas MLP y BFP8 en atencion sobre un modelo de razonamiento real.
- Investigacion en hardware alternativo: comparar latencia y throughput de un modelo de razonamiento de 3.800 millones de parametros en Tensix frente a GPU, para estudiar la viabilidad de NPUs en pipelines de inferencia.
- Prototipado de asistentes de razonamiento matematico en entornos con restricciones de energia, donde una NPU de bajo consumo puede ser preferible a una GPU.
- Generacion de explicaciones paso a paso en ingles para tareas educativas o de depuracion logica, siempre que se acepte la perdida de precision por cuantizacion.
- Conversion a bf16 para Transformers: descomprimir con `tensix_bfp.packed unpack` para obtener un checkpoint bf16 y reutilizarlo en pipelines de Hugging Face cuando se necesite compatibilidad con el ecosistema estandar.
- Analisis de robustez multilingue: el modelo incluye pruebas de KL sobre coreano, lo que permite estudiar como se degrada la representacion en idiomas no declarados oficialmente.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL respecto a bf16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Divergencia KL media a BF16 (BFP4) | 1,162884 |
| Posiciones evaluadas | 16.192 (WikiText-2 test + Wikipedia coreano) |
| Tamano empaquetado | 4,689 GB |

## Requisitos de hardware

- Hardware objetivo: NPUs de Tenstorrent con arquitectura Tensix (TT-Metal, TT-NN, TT-Forge). No esta pensado para GPU.
- VRAM: no aplica; el modelo se ejecuta en memoria de la NPU. El tamano empaquetado es de 4,689 GB.
- GPU recomendadas: no aplica para esta version; para el modelo base en bf16 se requeririan aproximadamente 8 GB de VRAM (estimacion no confirmada en la informacion disponible).
- Cabe en consumer GPU: esta version no; el modelo base bf16 podria caber en GPUs de 8-12 GB, pero no se documenta en la model card.
- Despliegue: `tensix-runner` (version `e4361257` o posterior) para inferencia directa; `tensix_bfp.packed` de `tensix-bfp-gptq` para desempaquetar a bf16 y usar con Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix | ~3.800 M | No disponible | BFP4/BFP8/bf16 | MIT | Tensix NPU |
| microsoft/Phi-4-mini-reasoning | ~3.800 M | No disponible | bf16 | MIT | GPU/CPU |
| Phi-4-mini-instruct | ~3.800 M | No disponible | bf16 y GGUF | MIT | GPU/CPU |
| Qwen2.5-3B-Instruct | ~3.100 M | 32.768 | bf16 y GGUF | Apache 2.0 | GPU/CPU |

La comparativa se limita a caracteristicas estructurales; no hay datos de benchmarks de tareas en la informacion disponible para comparar rendimiento real.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 1,162884 frente a bf16, lo que puede degradar la calidad de las cadenas de razonamiento en tareas complejas.
- El modelo solo declara soporte de ingles; el uso en otros idiomas no esta garantizado aunque se haya evaluado con texto coreano.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- No se documenta soporte de tool calling ni de agentes; no asumir su disponibilidad en produccion.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de cambios (`NOTICE`) y citar el modelo base.
- Requiere `tensix-runner` version `e4361257` o posterior; versiones anteriores no cargaran los pesos empaquetados.
- El repositorio ya no incluye la rejilla sin empaquetar (`bfp4/`), solo la carpeta empaquetada; para usar con Transformers hay que desempaquetar previamente.
- No hay benchmarks de tareas publicados para esta version cuantizada; la evaluacion de calidad en produccion debe hacerse con datos propios.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks comparativos (BENCHMARKS.md en el repo): https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
