# OS-Software/Qwen4-35B-A3B-Japanese-Fix-LoRA

## Resumen

Qwen4-35B-A3B-Japanese-Fix-LoRA es un adaptador LoRA en formato GGUF desarrollado por OS-Software que corrige el code-switching no deseado del modelo base Qwen4-35B-A3B (un modelo MoE de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos, segun la nomenclatura A3B). El problema que resuelve es concreto: el modelo base, al responder en japones, mezcla palabras sueltas en ingles, caracteres exclusivos del chino, hangul y cirilico dentro de las respuestas. Este LoRA reduce ese ruido de forma medible sin degradar las respuestas en ingles, el codigo ni las respuestas en chino.

La relevancia es practica para cualquier despliegue en produccion orientado al mercado japones: el adaptador eleva del 16,1% al 87,8% el porcentaje de respuestas japonesas sin ninguna palabra inglesa intrusa, y reduce del 66,7% al 1,7% las respuestas con caracteres chinos o hangul. Se distribuye como un fichero GGUF de 31,7 MB que se carga sobre los ficheros GGUF del modelo base mediante la opcion `--lora` de llama.cpp, por lo que no requiere fusionar pesos ni reentrenar nada.

El adaptador es un LoRA de bajo rango (rank 64 en proyecciones de atencion y rank 5 en la capa de salida) entrenado sobre los pesos BF16 originales. Se ofrece en tres variantes: una para el modelo base original, una para la version sin censura Heretic v2 y una combinada que aplica Heretic v2 y la correccion japonesa en un unico fichero. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer MoE Qwen4-35B-A3B; edicion OT-Ridge en proyecciones de atencion, atencion lineal y salida de expertos compartidos (capas 28-39) mas edicion rank-5 en la capa de salida |
| Parametros totales | 7.936.512 parametros en el adaptador (el modelo base Qwen4-35B-A3B tiene 35.000 millones, segun nomenclatura) |
| Parametros activos | No aplica al adaptador; el modelo base es MoE con aproximadamente 3.000 millones activos (A3B) |
| Longitud de contexto | No especificada en la model card; el ejemplo de uso arranca llama-server con `-c 32768` |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF; probado sobre UD-IQ4_XS del modelo base |
| Idiomas soportados | Japones (objetivo del adaptador); preserva respuestas en ingles, chino y ruso del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA); el modelo base se usa en GGUF (por ejemplo, los de Unsloth) |

## Arquitectura y entrenamiento

El adaptador no es un modelo completo sino una edicion de pesos aplicada sobre Qwen4-35B-A3B. Consta de dos componentes: una edicion OT-Ridge de rank 64 sobre las proyecciones de salida de atencion, atencion lineal y expertos compartidos de las capas 28 a 39, que desplaza las activaciones hacia las que produce el modelo cuando se le instruye a responder solo en japones y las mantiene estables para ingles, codigo, japones tecnico y traduccion; y una edicion de rank 5 sobre la capa de salida que penaliza palabras inglesas, alfabetos extranjeros y palabras largas en mayusculas unicamente cuando el ultimo estado oculto corresponde a prosa japonesa.

El entrenamiento se realizo en dos rondas sobre las propias respuestas del modelo, partiendo de los pesos BF16 originales (o de los de Heretic v2 para la variante correspondiente). La tecnica OT-Ridge es un fork propio de la herramienta Heretic. El fichero `NOTICE.txt` del repositorio lista los tensores modificados. No se especifican en la model card el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Correccion de code-switching en japones: elimina palabras inglesas sueltas, caracteres exclusivos del chino, hangul y cirilico en respuestas japonesas.
- Preservacion de respuestas en ingles y en codigo: no altera el comportamiento del modelo base en esos dominios.
- Preservacion de terminos tecnicos en ingles dentro de texto japones: mantiene el 86,2% de los terminos tecnicos esperados (frente al 87,9% del original).
- Preservacion de respuestas en chino y ruso: 12 de 12 respuestas en chino y 7 de 8 en ruso se mantienen en el idioma correcto con la variante para el modelo original.
- Compatibilidad con modo thinking: la correccion se mantiene con el razonamiento activado (0,18 palabras inglesas intrusas por 1.000 caracteres frente a 4,24 del original).
- Hereda las capacidades del modelo base Qwen4-35B-A3B (generacion de texto, razonamiento, codigo), aunque la model card no las detalla.
- Integracion con llama.cpp mediante `--lora`, sin necesidad de fusionar pesos.

## Casos de uso

- Atencion al cliente en japones: el adaptador garantiza respuestas en japones limpio en conversaciones multi-turno, lo que evita la confusion del usuario ante palabras inglesas o caracteres chinos intercalados; el ejemplo de despliegue usa una ventana de 32.768 tokens.
- Asistentes conversacionales y role-play en japones: los prompts cotidianos (chat casual, role-play, prompts con system prompt en ingles, alta temperatura) reducen las palabras intrusas de 5,72 a 0,32 por 1.000 caracteres, lo que hace viable el uso en productos de consumo.
- Generacion de documentacion tecnica en japones: al preservar el 86,2% de los terminos tecnicos en ingles donde se esperan, el modelo mantiene la terminologia estandar del sector sin romper la prosa japonesa.
- Traduccion y localizacion: la edicion mantiene estables las activaciones para tareas de traduccion, por lo que puede usarse en pipelines de localizacion ingles-japones sin degradar la salida.
- Razonamiento con modo thinking en japones: con el razonamiento activado, la tasa de palabras intrusas baja a 0,18 por 1.000 caracteres, adecuado para tareas de analisis que requieren cadenas de razonamiento largas en japones.
- Despliegue en produccion con llama.cpp: al ser un GGUF de 31,7 MB que se carga con `--lora` sobre los ficheros del modelo base, se puede anadir a un servidor `llama-server` existente sin cambiar la infraestructura ni recuantizar el modelo.
- Variante sin censura para investigacion: la version Heretic v2 combinada permite estudiar el comportamiento del modelo con alineamiento de seguridad reducido manteniendo la correccion linguistica en japones, con las advertencias de la model card.

## Benchmarks y rendimiento

Los datos de la model card comparan el modelo original y Heretic v2 con y sin el adaptador. Las mediciones se hicieron sobre UD-IQ4_XS con llama.cpp, muestreo recomendado y sin system prompt (thinking desactivado salvo donde se indica).

| Metrica | Original | + LoRA | Heretic v2 | + LoRA |
|---|---|---|---|---|
| Palabras inglesas intrusas por 1.000 caracteres japoneses (180 respuestas) | 5,19 | 0,30 | 6,86 | 0,27 |
| Respuestas japonesas sin ninguna palabra inglesa intrusa (180) | 16,1% | 87,8% | 12,8% | 88,9% |
| Palabras intrusas por 1.000 caracteres, prompts cotidianos (108) | 5,72 | 0,32 | 18,55 | 0,32 |
| Igual, con thinking activado (30) | 4,24 | 0,18 | 4,76 | 0,29 |
| Respuestas japonesas con caracteres chinos o hangul (180) | 66,7% | 1,7% | 65,0% | 1,7% |
| Respuestas japonesas con cirilico u otros alfabetos (288) | 16 | 1 | 14 | 0 |
| Terminos tecnicos en ingles conservados donde se esperan (20) | 87,9% | 86,2% | 87,5% | 93,3% |
| Respuestas en ingles con algun caracter japones (24) | 0 | 0 | 0 | 3 |
| Prompts en chino / ruso respondidos en ese idioma (12 / 8) | 12 / 8 | 12 / 7 | 12 / 8 | 12 / 8 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- El adaptador en si ocupa 31,7 MB (variantes para modelo original y Heretic v2) o 240,2 MB (variante combinada con Heretic v2), por lo que el coste de memoria anadido es despreciable.
- Los requisitos reales vienen del modelo base Qwen4-35B-A3B en GGUF: con cuantizacion UD-IQ4_XS (la usada en las mediciones) un MoE de 35.000 millones totales necesita del orden de 18-22 GB de VRAM si se descargan todos los expertos en GPU; no se dispone de cifras oficiales en la informacion proporcionada.
- El ejemplo oficial usa `-ngl 99` (todas las capas en GPU) y `-fa on` (flash attention), lo que sugiere GPU con al menos 24 GB para el modelo cuantizado completo.
- Cabe en GPUs de consumo de gama alta (RTX 4090 de 24 GB) con cuantizaciones de 4 bits; para cuantizaciones mayores o contexto largo se recomienda A100 o H100.
- Despliegue mediante llama.cpp (`llama-server`) con soporte de Qwen4 (PR #33626 o posterior); el adaptador se carga con `--lora`.
- No se han publicado datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Japanese-Fix-LoRA (este) | LoRA GGUF sobre MoE | 7,9 M en adaptador; base 35B/A3B | No especificado (ejemplo con 32.768) | Corregir code-switching en japones | Apache 2.0 |
| Qwen4-35B-A3B (base) | MoE | 35B totales / ~3B activos | No disponible | Modelo generalista multilingue | Apache 2.0 |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA (LPFchan) | LoRA GGUF | No disponible | No disponible | Correccion multilingue general | No disponible |
| Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF (OS-Software) | GGUF del base con alineamiento reducido | 35B totales / ~3B activos | No disponible | Modelo sin censura | No disponible |

La model card advierte que este LoRA y el Multilingual-Fix-LoRA de LPFchan modifican ambos la capa de salida y no se han probado juntos, por lo que no deben combinarse sin validacion.

## Limitaciones y advertencias

- La variante para Heretic v2 introduce regresiones: 3 de 24 respuestas en ingles contenian algun caracter japones.
- La variante para el modelo original falla en 1 de 8 prompts en ruso (no responde en ruso).
- El adaptador esta disenado exclusivamente para japones; no corrige code-switching en otros idiomas distintos del par japones-ingles.
- Las metricas se obtuvieron sin system prompt y con un muestreo concreto (temp 1.0, top-p 0.95, top-k 20, min-p 0); otros ajustes pueden alterar los resultados.
- Requiere una version de llama.cpp con soporte de Qwen4 (PR #33626 o posterior); versiones anteriores no cargaran el modelo base correctamente.
- Los ficheros de `heretic-v2/` corresponden a un modelo con alineamiento de seguridad reducido; la model card remite a las advertencias de su propia ficha antes de usarlos.
- No se han publicado evaluaciones de sesgo, alucinacion ni seguridad para este adaptador; se heredan los riesgos del modelo base.
- El repositorio no incluye datos sobre el volumen ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de posibles sesgos introducidos.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar tambien las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Japanese-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Version sin censura Heretic v2: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Multilingual-Fix-LoRA de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Proyecto Heretic: https://heretic-project.org
- Perfil de p-e-w (autor de Heretic): https://github.com/p-e-w
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
