# patrickbdevaney/DeepSeek-V4.1-Flash-1214-U312-Thor

## Resumen

DeepSeek-V4.1-Flash-1214-U312-Thor es una version podada y cuantizada del checkpoint DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario patrickbdevaney. El modelo conserva 312 de los 384 expertos enrutados por capa (6 activos mas 1 compartido) y cuantiza los expertos mantenidos a una media de 1,767 bits por peso (IQ1_M en su mayoria), mientras que los pesos densos se sirven desde un overlay NVFP4 redondeado con GPTQ sobre los tensores FP8/BF16 originales.

El objetivo del autor es empaquetar un modelo MoE de gran tamano en una unica Jetson AGX Thor de 128 GB, con las tablas Engram leidas por token desde NVMe y las capas especulativas DSpark/MTP del modelo base intactas. El pipeline image-text-to-text se mantiene, con el ViT y el aligner en BF16 sin modificar. La relevancia practica esta en la inferencia local de un MoE de estas dimensiones en hardware edge: el autor reporta 24,08 tok/s a 8K de contexto y 22,42 tok/s a 200K en la propia Thor.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base DeepSeek-V4.1-Flash-1214) con capas especulativas DSpark/MTP y modulo de vision ViT + aligner |
| Parametros totales | no disponible (repo de 123,7 GB; build en disco 116.321.609.191 bytes, 108,3 GiB, mas 3,42 GiB por overlay) |
| Parametros activos | 6 expertos enrutados activos por capa, mas 1 experto compartido (312 de 384 expertos enrutados conservados) |
| Longitud de contexto | no disponible como maximo declarado; se evaluan 8K y 200K en las gates |
| Tipos de cuantizacion | Expertos: IQ1_M (12.368 slots), MXFP4 (77), IQ2_XXS (21), IQ2_XS (7), Q3_K (7); media 1,767 bpw. Pesos densos: overlay NVFP4 con redondeo GPTQ (recomendado) u overlay NVFP4 RTN. Vision y MTP en BF16 |
| Idiomas soportados | no disponible (la gate G-KL incluye 3 filas multilingues, sin detalle de idiomas) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors en layout propietario `thor-v1` con manifiesto `thor.json`; version GGUF para llama.cpp publicada por separado |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214` (commit `1589ebaad349c28fa53ee02584ff0b48c1728522`). Es un MoE con 384 expertos enrutados por capa, de los que se conservan 312 mediante poda (keep-set con huella `96ec2d14…` en `keepset.json`). Los 12.480 slots de expertos conservados se cuantizan con una mezcla de tipos: mayoritariamente IQ1_M, con 77 slots MXFP4 copiados bit-exactos del origen y un numero reducido de IQ2_XXS, IQ2_XS y Q3_K. El reparto por capa esta en `thor.json`. Los pesos densos se sirven desde un overlay NVFP4 (40 archivos de capa por conjunto), con dos variantes: `overlay_nvfp4_gptq/` (redondeo GPTQ, configuracion recomendada y sujeta a gates) y `overlay_nvfp4/` (RTN, solo de referencia). Las 3 capas DSpark/MTP del modelo base (`mtp-0..2.safetensors`) y el ViT mas aligner (`vision.safetensors`) se mantienen en BF16 sin cambios.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el modelo es una derivacion cuantizada y podada del base, no un entrenamiento nuevo. La innovacion tecnica destacable es el empaquetado para una Jetson AGX Thor de 128 GB: las tablas Engram se leen por token desde NVMe y el layout `thor-v1` incluye manifiestos con bytes y sha256 por archivo y por tensor. El autor declara "healing: none", es decir, no se aplica correccion posterior a la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en el pipeline image-text-to-text, con el modulo de vision del modelo base conservado en BF16 (no evaluado por separado en este build).
- Soporte de tool calling y llamadas paralelas: la gate G-ENC verifica 5/5 tests golden del renderer y parser de tool calls y 2/2 round trips exactos de llamadas paralelas; G-SMOKE confirma hasta 3 tool calls en un turno.
- Capacidades multilingues presentes en las gates (3 filas multilingues en G-KL), aunque sin listado de idiomas.
- Decodificacion especulativa con las capas DSpark: 32,08 tok/s a 8K con 2,71 tokens por paso de verificacion.
- Contexto largo operativo: 22,42 tok/s a 200K de contexto en la Jetson AGX Thor.
- Modo thinking: no disponible en la informacion proporcionada.
- Audio: no disponible.

## Casos de uso

- Asistente local en Jetson AGX Thor: el modelo cabe en una unica placa de 128 GB con 4,60 GiB libres en el peor caso medido, lo que permite desplegar un MoE de gran tamano en entornos edge sin GPU de datacenter.
- Atencion al cliente automatizada con contexto largo: los 200K de contexto a 22,42 tok/s permiten mantener conversaciones multi-turno con historial extenso y documentos adjuntos en el mismo prompt.
- Agentes con tool calling en produccion: el parser y renderer de tool calls pasan 5/5 tests golden y soportan llamadas paralelas (hasta 3 por turno), lo que encaja en pipelines de agentes que consultan varias APIs por paso.
- Procesamiento de documentos con vision: el ViT y el aligner en BF16 permiten tareas image-text-to-text como extraccion de informacion de capturas o formularios, aunque el autor no ha evaluado esta parte por separado en este build.
- Generacion de codigo asistida en local: el modelo hereda las capacidades del base DeepSeek-V4.1-Flash-1214 y puede integrarse en IDE o CLI con tool calling para ejecutar comandos y editar archivos.
- Razonamiento multi-paso con decodificacion especulativa: las capas DSpark dan 2,71 tokens por paso de verificacion, util en tareas de cadena de pensamiento donde la latencia por token es critica.
- Despliegue en entornos con conectividad limitada: al residir integramente en una Thor con tablas Engram en NVMe, es adecuado para escenarios sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta gates de correctitud y rendimiento medidos en una Jetson AGX Thor:

| Gate | Regla registrada | Medido | Veredicto |
|---|---|---|---|
| G-ENC | 5 tests golden del renderer/parser de tool calls y round trip exacto de llamadas paralelas | goldens 5/5, round trips paralelos 2/2 | PASS |
| G-KL | 15 filas held-out (104.107 tokens puntuados: 11 toolcall, 3 multilingue, 1 conocimiento), teacher-forced contra logits del profesor 1214; top-32 KL <= 0,60 y top-1 >= 0,75; enmienda del 2026-12-15: KL no mayor que el 1017 U312g re-ponderado a esta mezcla (0,8414) y KL <= 0,10 en tokens de nombre/parametro de tool call | top-32 KL 0,7511, top-1 0,7278; tokens de tool call: KL 0,0341, top-1 0,9787 | PASS bajo la regla enmendada (FAIL con la regla original) |
| G-SMOKE | Carga del motor; decode plano a 8K >= 24,0 tok/s; a 200K >= 22,0 tok/s; >= 3,0 GiB de memoria host libre; 20 prompts fijos sin bucles greedy | 8K: 24,08 tok/s; 200K: 22,42 tok/s; memoria libre minima 4,60 GiB; 20/20 prompts ok, 0 bucles | PASS |

Medidas adicionales no sujetas a gate: decodificacion especulativa con capas DSpark a 8K de contexto 32,08 tok/s (2,71 tokens por paso de verificacion); prefill de 311 tok/s a 8K de contexto. El autor advierte que las evaluaciones comparativas contra la release 1017 U312g (conjunto L2 de 21 suites y otras medidas S10) aun no se han ejecutado y que los resultados de calidad y velocidad de la ficha 1017 no deben darse por heredados.

## Requisitos de hardware

- VRAM/almacenamiento: build de 108,3 GiB en disco mas 3,42 GiB del overlay NVFP4 cargado; disenado para una unica NVIDIA Jetson AGX Thor de 128 GB.
- GPU recomendadas: Jetson AGX Thor (unico hardware validado en las gates). No hay datos de despliegue en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible; el layout `thor-v1` y las tablas Engram en NVMe estan orientados a Thor.
- Opciones de despliegue: motor propio con layout `thor-v1` y script de arranque que espera `reap_keepset.json`; version GGUF para llama.cpp publicada en un repositorio separado.
- Memoria host: al menos 3,0 GiB libres exigidos por G-SMOKE; minimo medido 4,60 GiB.
- Latencia y throughput: 24,08 tok/s a 8K en decode plano, 22,42 tok/s a 200K, 32,08 tok/s a 8K con decodificacion especulativa y prefill de 311 tok/s a 8K, todo medido en Jetson AGX Thor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-U312-Thor (este) | 312 de 384 expertos por capa, 6 activos + 1 compartido; 1,767 bpw en expertos | 200K evaluados | 24,08 tok/s a 8K y 22,42 tok/s a 200K en Thor; top-32 KL 0,7511 frente al profesor 1214 | MIT | Hugging Face, layout `thor-v1` |
| DeepSeek-V4.1-Flash-1017-U312-Thor | Mismo esquema U312 + overlay NVFP4 GPTQ sobre el checkpoint 1017 | no disponible | kl32 0,473 en panel L1 de 69 filas; KL 0,899 en la categoria toolcall | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-U312-GGUF | Misma poda U312 en formato GGUF | no disponible | no disponible | MIT | Hugging Face (repositorio separado del mismo autor) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 384 expertos enrutados por capa; pesos FP8/BF16 | no disponible | referencia (profesor de las gates) | MIT | Hugging Face |

## Limitaciones y advertencias

- La gate G-KL fallo sus limites registrados originalmente (KL <= 0,60 y top-1 >= 0,75); el autor acepto el build comparando contra una estimacion del 1017 U312g re-ponderado a la misma mezcla (0,7511 frente a 0,8414). La top-1 agreement (0,7278) sigue por debajo del 0,75 registrado.
- Las filas de G-KL son mayoritariamente de tool call (11 de 15), sin filas de texto general ni de matematicas; los valores no son comparables con las metricas L1 de 69 filas de la ficha 1017.
- Las evaluaciones comparativas contra la release 1017 (conjunto L2 de 21 suites y otras medidas S10) estan pendientes y son informativas; no se deben asumir los resultados de calidad y velocidad de la 1017.
- El modulo de vision (ViT y aligner BF16) no se ha evaluado por separado en este build.
- La cuantizacion a 1,767 bpw en los expertos y el overlay NVFP4 implican perdida de precision frente al modelo base; el autor no aplica "healing" posterior.
- El layout `thor-v1` y la lectura de tablas Engram desde NVMe estan ligados a la Jetson AGX Thor; no hay datos de portabilidad a otras GPU.
- No se dispone de listado de idiomas soportados ni de evaluaciones de sesgo o alucinacion en la informacion proporcionada.
- La licencia MIT se hereda del modelo base; no se documentan restricciones adicionales de uso comercial en la model card.
- El autor no ha publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-U312-Thor
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Release anterior 1017 U312 Thor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Version GGUF para llama.cpp: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-U312-GGUF
