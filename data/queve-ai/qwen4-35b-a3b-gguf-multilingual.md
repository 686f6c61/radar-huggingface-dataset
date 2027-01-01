# queve-ai/Qwen4-35B-A3B-GGUF-multilingual

## Resumen

Qwen4-35B-A3B-GGUF-multilingual es una cuantizacion GGUF en UD-IQ4_XS de Qwen4-35B-A3B (modelo de Qwen) a la que se ha fusionado en los pesos la LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA, orientada a corregir la mezcla de idiomas en las respuestas. El paquete lo publica queve-ai, que no es el autor del modelo base ni de la cuantizacion original: su aportacion es la union de los dos ficheros GGUF de Unsloth, la insercion de la LoRA con `llama-export-lora` y la vuelta de `output.weight` a Q6_K.

La relevancia practica esta en las cifras medidas por el autor del paquete: la proporcion de respuestas en espanol con alguna palabra de otro idioma baja del 24,7 % al 5,7 % sin razonamiento, mientras que en ingles con razonamiento empeora del 4,5 % al 10,5 %. El repositorio ocupa 32,0 GB y los metadatos del Hub declaran 56.376.690.560 parametros totales, con arquitectura MoE de 3B activos segun el nombre del modelo.

Se distribuye bajo licencia Apache 2.0, con pesos en formato GGUF para llama.cpp, soporte de espanol e ingles y pipeline image-text-to-text, aunque las imagenes se han medido con el modelo base y no con este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun la nomenclatura A3B del modelo base; no se detalla en la informacion disponible |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B |
| Parametros activos | 3B (segun el sufijo A3B del nombre); no disponible el desglose por experto |
| Longitud de contexto | Hasta 163.840 tokens con llama.cpp en 24 GB sin vision; 131.072 si se anade el mmproj para imagenes; documentos de 128K probados |
| Tipos de cuantizacion | UD-IQ4_XS (fichero publicado); `output.weight` en Q6_K; mmproj-F16.gguf del repositorio base para vision |
| Idiomas soportados | Espanol e ingles (medidos); el resto de idiomas no se ha evaluado en este fichero |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con metadatos de cuantizacion de Unsloth |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos de Qwen con 56.376.690.560 parametros totales y 3B activos por token, capability image-text-to-text y soporte de decodificacion especulativa mediante MTP (multi-token prediction). La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

Sobre ese modelo se aplica la LoRA LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (v3.2), centrada en reducir la aparicion de palabras en chino o ingles dentro de respuestas en otros idiomas. La fusion se hizo sobre el GGUF UD-IQ4_XS de Unsloth: union de los dos ficheros con `llama-gguf-split --merge`, insercion de la LoRA con `llama-export-lora` a escala 1.0 y re-cuantizacion de `output.weight` a Q6_K con `llama-quantize --allow-requantize`. La LoRA solo afecta a `output.weight`; los otros 911 de los 912 tensores son identicos a los del base. La version b13099 de `llama-export-lora` rechaza ficheros previamente unidos (`split.count` = 0) y requiere un parche. El MTP se conserva, con tasa de aceptacion de 0,540 frente a 0,555 sin la LoRA.

## Capacidades

- Generacion de texto conversacional en espanol e ingles, con soporte de modo razonamiento (etiquetas think).
- Entrada de imagenes mediante `mmproj-F16.gguf` del repositorio base (pipeline image-text-to-text); no medido con este fichero.
- Decodificacion especulativa nativa con MTP (`--spec-type draft-mtp --spec-draft-n-max 2`), con aceptacion de 0,540.
- Contexto largo de hasta 163.840 tokens en configuracion de texto y 131.072 con vision sobre 24 GB.
- Servidor compatible con la API de OpenAI mediante `llama-server` (tag `endpoints_compatible`) y plantilla de chat Jinja (`--jinja`).
- Reduccion de contaminacion linguistica en espanol sin razonamiento: 5,7 % de respuestas afectadas frente a 24,7 % del base.
- No se documentan capacidades de tool calling, agentes, audio ni vision detallada en la informacion disponible; las tareas de agente se evaluaron de forma agregada (44 de 72 resueltas con la LoRA aparte frente a 47 de 72 sin ella).

## Casos de uso

- Atencion al cliente en espanol: el motivo del merge es precisamente reducir las palabras en chino o ingles que aparecen en respuestas en espanol (del 24,7 % al 5,7 % de respuestas afectadas sin razonamiento), lo que lo hace adecuado para respuestas de cara al publico donde un termino extrano resulta visible.
- Generacion de documentacion tecnica en espanol: con 163.840 tokens de contexto se pueden pasar manuales completos y pedir resumenes o reescrituras sin fragmentar el material.
- Analisis de documentos largos (128K tokens): el autor verifico comportamiento equivalente al base con la LoRA cargada aparte en documentos de ese tamano.
- Chat de texto autohospedado en una GPU de 24 GB: el fichero UD-IQ4_XS con `-ngl 999`, KV cache en q8_0 y MTP cabe a 163.840 tokens, lo que permite servir cuatro peticiones concurrentes (`-np 4`) en un solo equipo.
- Procesamiento de imagenes con texto asociado en espanol: con `--mmproj` y contexto a 131.072 se puede usar en tareas de descripcion o extraccion de informacion de imagenes, aunque las imagenes no se han medido con este fichero.
- Despliegue en entornos sin Python ni dependencias de PyTorch: al ser GGUF para llama.cpp b13099, se ejecuta con `llama-server` o `llama-cli` en infraestructura minima.
- Uso editorial en ingles solo si no se activa razonamiento: sin razonamiento la contaminacion en ingles es 2,4 % frente a 2,3 % del base, es decir, practicamente neutral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor solo reporta metricas propias de medicion de contaminacion linguistica y de tareas de agente:

| Metrica | Sin LoRA | Con estos pesos |
|---|---|---|
| Respuestas en espanol con palabra de otro idioma, sin razonamiento | 24,7 % | 5,7 % |
| Respuestas en ingles con palabra de otro idioma, sin razonamiento | 2,3 % | 2,4 % |
| Respuestas en ingles con palabra de otro idioma, con razonamiento | 4,5 % | 10,5 % |
| Aceptacion de MTP | 0,555 | 0,540 |
| Tareas de agente resueltas (LoRA cargada aparte frente a base) | 47 de 72 | 44 de 72 (no significativa) |
| Espano con razonamiento (LoRA cargada aparte) | no disponible | 7,2 % de 235 respuestas |

Las mediciones se hicieron con llama.cpp b13099 en una RTX PRO 4000 Blackwell, con `presence_penalty` = 0, sobre 470 y 705 respuestas en espanol y 705 en ingles. Las respuestas en ingles se revisaron a mano para descartar falsos positivos; las de espanol son salida de un detector.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB para el fichero UD-IQ4_XS con contexto de 163.840 tokens en texto; 131.072 si se carga `mmproj-F16.gguf` para vision.
- La configuracion de referencia del autor es una GPU de trabajo profesional (RTX PRO 4000 Blackwell) de 24 GB.
- No cabe en GPU de consumo de 8, 12 o 16 GB en esta cuantizacion; el repositorio completo ocupa 32,0 GB.
- Despliegue: `llama-server` con `--jinja -ngl 999 -fa on -c 163840 -np 4 -no-kvu -ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 2`. La decodificacion especulativa con MTP es opcional y de bajo coste.
- Latencia y throughput: no se publican tokens por segundo; el autor indica que dejar `output.weight` en F16 provocaba respuestas entre un 40 % y un 52 % mas lentas con cuatro usuarios concurrentes, motivo por el que se re-cuantizo a Q6_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| queve-ai/Qwen4-35B-A3B-GGUF-multilingual | 56,4B totales / 3B activos | 163.840 (texto), 131.072 con vision | Apache 2.0 | Este fichero | Contaminacion en espanol 5,7 % |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales / 3B activos | igual que el base | Apache 2.0 | Repositorio base | Contaminacion en espanol 24,7 %; recomendado para ingles con razonamiento |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA del adaptador | no aplica | Apache 2.0 | Adaptador v3.2 | Puede cargarse aparte con `--lora`; solo afecta a `output.weight` |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | Modelo original | Disponible en pesos de Hugging Face, no GGUF |

## Limitaciones y advertencias

- El arreglo es parcial: el autor indica que la LoRA reduce la mezcla de idiomas pero no la elimina.
- En ingles con razonamiento el fichero es peor que el base (10,5 % frente a 4,5 %): para ese caso de uso conviene usar el modelo original.
- Las cifras se midieron con `presence_penalty` = 0; con 1,5 no se ha medido este fichero.
- La calidad no se ha evaluado con este fichero; con la LoRA cargada aparte se observo una caida de 47 a 44 tareas de agente resueltas sobre 72, considerada no significativa.
- Solo se han medido espanol e ingles; el comportamiento en otros idiomas depende de lo que afirme el autor de la LoRA.
- La vision no se ha probado con esta fusion, solo con el modelo base.
- El fichero debe ejecutarse con llama.cpp b13099 o posterior, y la herramienta `llama-export-lora` de esa version rechaza ficheros unidos sin el parche correspondiente.
- Los metadatos del GGUF siguen atribuyendo la cuantizacion a Unsloth, cierto para 911 de los 912 tensores.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de atribucion y aviso de cambios en los ficheros modificados.
- El modelo base puede presentar sesgos y alucinaciones no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queve-ai/Qwen4-35B-A3B-GGUF-multilingual
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Estudio y recetas por GPU: https://queve-ai.github.io/engines-models/latest/
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
