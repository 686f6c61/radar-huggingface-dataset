# wbtek/WBTek-DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ1_M-GGUF

## Resumen

WBTek-DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ1_M-GGUF es una cuantizacion GGUF de tipo mixto y con poda de expertos del modelo DeepSeek-V4.1-Flash-1017, un transformer de mezcla de expertos (MoE) orientado a generacion de texto, codigo y vision (pipeline image-text-to-text). El autor de la publicacion es el usuario wbtek, que no esta afiliado ni a DeepSeek ni a ISTA-DASLab, y construye el modelo reutilizando el analisis GSQ/RCO y la seleccion de expertos realizada por ISTA-DASLab sobre el modelo base.

El objetivo de esta publicacion es hacer viable el modelo base en hardware de consumo: los pesos principales ocupan menos de 64 GB de RAM, de modo que la inferencia puede ejecutarse solo con CPU en una maquina de 64 GB sin thrashing de swap. La tabla "engram" (111 GB) no se carga en RAM y puede residir en disco, compartirse entre modelos o sustituirse por otra cuantizacion.

La relevancia actual reside en la combinacion de tres tecnicas: poda de expertos al 50% (variante "Coder"), cuantizacion mixta IQ1_M y separacion de la tabla engram en un shard independiente. El resultado es un modelo MoE de aproximadamente 476.660 millones de parametros totales (segun los safetensors del modelo base) empaquetado en un repositorio de 175 GB, con licencia MIT y compatibilidad con llama.cpp y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision projector; modelo base DeepSeek-V4.1-Flash-1017, con poda de expertos y cuantizacion mixta GSQ/RCO |
| Parametros totales | 476.664.407.664 (segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (pesos principales); tabla engram en IQ4_NL (compatible con otras cuantizaciones de la tabla); vision projector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards 1-5 para pesos principales, shard 6 para tabla engram, mmproj BF16 para vision) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de DeepSeek con capacidad multimodal (texto e imagen), segun los tags `moe`, `deepseek` y el pipeline `image-text-to-text`. Esta publicacion no entrena ningun modelo: parte del modelo base DeepSeek-V4.1-Flash-1017 y aplica el analisis GSQ (probablemente quantization scaling/grouping) y RCO (probablemente expert ranking/selection) realizado por ISTA-DASLab para decidir que expertos conservar. Se mantiene el mismo conjunto de expertos que la poda al 50% de la variante "Coder" de ISTA-DASLab.

La construccion es un copiado bit a bit de los expertos conservados desde la cuantizacion IQ1_M sin podar de ISTA-DASLab, sin recuantizacion posterior, por lo que no hay perdida adicional por requantizacion. La innovacion principal es la separacion de la tabla "engram" (111 GB) en un shard independiente que no se carga en RAM y puede compartirse entre modelos o sustituirse por una cuantizacion mejor. Los cinco primeros shards contienen los pesos principales y se distribuyen de forma mas uniforme: shard 1 solo metadatos, shard 2 capas 0-9, shard 3 capas 10-19, shard 4 capas 20-29 y shard 5 capas 30-39. El vision projector se enlaza mediante un archivo `mmproj-bf16.gguf`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Generacion y asistencia de codigo (tag `code`, variante "Coder" del modelo base).
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`, tag `vision`), mediante el vision projector BF16.
- Inferencia con llama.cpp, incluida ejecucion solo con CPU.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Separacion de la tabla engram en disco, lo que permite compartirla entre modelos o sustituirla por otra cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia de un MoE grande en estacion de trabajo con 64 GB de RAM: el modelo puede ejecutarse solo con CPU sin thrashing de swap, lo que permite desplegar un modelo de casi 477.000 millones de parametros en hardware sin GPU de gran memoria. Es adecuado cuando la prioridad es disponibilidad y no latencia.
- Asistencia de codigo en local: la variante "Coder" conserva los expertos seleccionados por ISTA-DASLab para tareas de programacion, y el formato GGUF permite integrarlo en flujos de trabajo con llama.cpp para autocompletado, explicacion y refactorizacion de codigo.
- Procesamiento de documentos con imagen y texto: al soportar `image-text-to-text` mediante el vision projector BF16, puede emplearse para extraer y resumir informacion de capturas, diagramas o documentos escaneados acompanados de instrucciones textuales.
- Despliegue en entornos con almacenamiento compartido: la tabla engram puede residir en disco y compartirse entre distintas cuantizaciones del mismo modelo base, lo que reduce el espacio total necesario en un servidor que aloja varias variantes.
- Experimentacion e investigacion sobre cuantizacion y poda: al ser una copia bit a bit de los expertos conservados, sirve como referencia para comparar el efecto de la poda al 50% y de la cuantizacion IQ1_M frente a otras variantes del mismo modelo base.
- Servicio conversacional de bajo coste: con compatibilidad de endpoints y llama.cpp, puede exponerse como API interna para prototipos y pruebas de concepto donde el coste de GPU es limitante.
- Sustitucion de la tabla engram por una cuantizacion superior: el diseno permite reemplazar el shard 6 por otra cuantizacion (por ejemplo, de Unsloth) sin volver a descargar los pesos principales, lo que facilita mejorar la calidad sin duplicar el almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica en el escenario principal; los pesos principales ocupan menos de 64 GB de RAM y la tabla engram (111 GB) permanece en disco.
- RAM: 64 GB es suficiente para los pesos principales sin thrashing de swap; una cuantizacion IQ2_XXS de 72,1 GB provoca thrashing en 64 GB, por lo que IQ1_M es la opcion viable en esa configuracion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el caso documentado es ejecucion solo con CPU.
- Opciones de despliegue: llama.cpp (incluida la version b12233 con el conmutador `--ple` para sobrescribir metadatos de shard); endpoints compatibles.
- Latencia y throughput: no disponible; el autor indica que la ejecucion solo con CPU "no es cegadoramente rapida" pero funciona sin thrashing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WBTek-DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ1_M-GGUF | 476,66 mil millones (totales) | no disponible | GGUF (IQ1_M + engram IQ4_NL) | MIT | Poda al 50% variante Coder, pesos principales < 64 GB RAM |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF | no disponible | no disponible | GGUF | no disponible | Misma seleccion de expertos, sin la optimizacion de shards de WBTek |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | no disponible | no disponible | GGUF | no disponible | Variante sin poda orientada a codigo |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | 476,66 mil millones (totales) | no disponible | safetensors (modelo base) | no disponible | Modelo original sin poda ni cuantizacion |

## Limitaciones y advertencias

- La cuantizacion IQ1_M es extremadamente agresiva; aunque no hay perdida por requantizacion, la calidad final depende de la cuantizacion original de ISTA-DASLab y puede degradarse frente al modelo base en tareas complejas.
- La poda al 50% de expertos elimina capacidades del modelo base; el sesgo hacia la variante "Coder" puede reducir el rendimiento en tareas no relacionadas con codigo.
- La tabla engram debe estar en el mismo directorio que los shards y con un nombre que coincida con el metadato de shard (6 de 6); un desajuste impide la carga.
- El vision projector debe enlazarse como `mmproj-bf16.gguf` en el directorio de los shards; sin el, las capacidades de imagen no estan disponibles.
- La ejecucion solo con CPU es funcional pero lenta; no es adecuada para servicios con requisitos de latencia estrictos.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta variante.
- La licencia MIT se aplica a esta publicacion, pero deben verificarse las condiciones del modelo base DeepSeek-V4.1-Flash-1017 para uso comercial.
- WBTek no esta asociado con ISTA-DASLab ni con DeepSeek; el soporte y las garantias son limitados (1 like y 1942 descargas en el momento de la consulta).

## Enlaces

- [Hugging Face: wbtek/WBTek-DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ1_M-GGUF](https://huggingface.co/wbtek/WBTek-DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ1_M-GGUF)
- [ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF](https://hf.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF)
- [ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF](https://hf.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF)
- [unsloth/DeepSeek-V4.1-Flash-1017-GGUF (cuantizaciones de la tabla engram y script de parcheo de metadatos)](https://hf.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF/tree/main/engram)
- [Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
