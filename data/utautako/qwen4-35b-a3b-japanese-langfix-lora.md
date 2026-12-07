# utautako/Qwen4-35B-A3B-Japanese-Langfix-LoRA

## Resumen

Qwen4-35B-A3B Japanese Langfix LoRA es un adaptador LoRA de rango 1 publicado por el usuario utautako sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) de la familia Qwen4. El adaptador no modifica los pesos del modelo base: se aplica exclusivamente sobre la capa `lm_head` y su unico proposito es corregir un problema de mezcla de idiomas (language mixing) en las respuestas en japones, penalizando la aparicion de caracteres chinos simplificados, otros alfabetos y palabras sueltas en ingles que el modelo base tiende a introducir de forma espuria.

El adaptador deriva de LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.1, un adaptador multilingue de 37 detectores de idioma, del cual se ha extraido unicamente el detector de japones (fila 15 de la matriz A) y su mascara correspondiente (columna 15 de la matriz B), reduciendo el rango a 1. Ademas, se anade una penalizacion de -4.8 a 3.027 tokens kanji fuera del conjunto cp932 (caracteres JIS X 0213 como 种, 确, 你, 开, 关) que la mascara original dejaba a cero.

Es relevante ahora porque aborda un defecto concreto y medible del modelo base en produccion: en las pruebas del autor, el adaptador reduce los caracteres de otros alfabetos en 180 respuestas de 567 a 43 (Q8_0) y de 392 a 30 (NVFP4), sin degradar la velocidad de generacion ni el formato de las llamadas a herramientas. El adaptador es extremadamente pequeno (0,96 MiB en GGUF F32, 0,48 MiB en BF16) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 1) sobre `lm_head` de un transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 250.368 parametros en el adaptador (safetensors); el modelo base es de 35B totales con 3B activos |
| Parametros activos | No aplica al adaptador; el modelo base MoE activa 3B por token |
| Longitud de contexto | No disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | Adaptador en BF16 (PEFT) y F32 (GGUF); compatible con packs del modelo base en Q8_0 y NVFP4 |
| Idiomas soportados | Japones (ja); el adaptador penaliza otros alfabetos en respuestas japonesas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (para `--lora` en llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 1 (`r = alpha = 1`, escala 1.0) aplicado unicamente sobre la capa de salida `lm_head` del modelo base. Matematicamente, la actualizacion es `W + B·A`, donde A es un vector de 37 filas (una por detector de idioma) y B contiene las mascaras por token. Esta version conserva solo la fila 15 de A (detector de japones) y la columna 15 de B (mascara de japones), de modo que el adaptador tiene rango 1 y afecta solo a la probabilidad de los tokens en la salida.

La mascara de japones penaliza con -4.8 los kanji fuera de cp932 (24.650 tokens), con -3.6 otros alfabetos como hangul, cirilico o thai (60.014 tokens), con -1.49 palabras en ingles en minusculas (77.095 tokens) y con -0.66 palabras en ingles con mayuscula inicial (25.461 tokens). Los kana, kanji cp932, acronimos como API o JSON, digitos, simbolos y tokens especiales quedan sin penalizacion. La penalizacion se multiplica por la intensidad con la que se activa el detector de japones, que el autor original anclo a cero en prosa inglesa, codigo y chino simplificado. Respecto a v3.1, se anade -4.8 a 3.027 tokens kanji fuera de cp932 que la mascara original dejaba a cero; segun el autor, estos caracteres constituian el 34% (Q8_0) y el 56% (NVFP4) de los caracteres extranjeros que v3.1 aun dejaba pasar.

No se dispone de informacion sobre el proceso de entrenamiento (datos, tokens, RLHF/DPO) del adaptador; el autor indica que el metodo y el detector son obra de LPFchan y que este adaptador es un recorte y parche del adaptador multilingue original.

## Capacidades

- Generacion de texto en japones con reduccion de mezcla de idiomas: elimina caracteres chinos simplificados, hangul, cirilico, thai y palabras sueltas en ingles en respuestas japonesas.
- Razonamiento y modo thinking: las evaluaciones se realizaron con thinking activado y temperatura 1.0, y el adaptador no altera el formato de las llamadas a herramientas.
- Soporte de tool calling / function calling: el autor verifica que el formato de las llamadas a herramientas permanece inalterado y que la eleccion de herramienta varia solo en unos pocos casos de 36-40, sin cambio consistente.
- Generacion de codigo: la sintaxis de bloques Python, bash y JSON no se ve afectada.
- Capacidades multilingues del modelo base: el adaptador solo actua sobre respuestas en japones; en prosa inglesa, codigo y chino simplificado el detector se ancla a cero.
- Capacidades de vision: el pipeline declarado es image-text-to-text, heredado del modelo base Qwen4-35B-A3B.
- Preservacion de terminos cientificos y nombres cientificos en las pruebas del autor.

## Casos de uso

- Atencion al cliente en japones: el adaptador reduce la aparicion de caracteres chinos simplificados y palabras en ingles en respuestas de cara al usuario, lo que mejora la coherencia linguistica en conversaciones multi-turno con el modelo base.
- Generacion de contenido editorial en japones: para articulos, resenas o documentacion donde la presencia de caracteres extranjeros espurios rompe la calidad percibida; el adaptador reduce los caracteres de otros alfabetos de 567 a 43 en 180 respuestas (Q8_0).
- Asistentes conversacionales con tool calling: al no alterar el formato de las llamadas a herramientas, puede desplegarse en pipelines de agentes que ya funcionan con Qwen4-35B-A3B y necesitan respuestas japonesas limpias.
- Despliegue en produccion con llama.cpp: el archivo GGUF de 0,96 MiB se carga con `--lora` sobre cualquier GGUF de Qwen4-35B-A3B, lo que permite anadir la correccion sin reentrenar ni reempaquetar el modelo base.
- Integracion en transformers + PEFT: el adaptador BF16 de 0,48 MiB se carga con la libreria PEFT para entornos de investigacion que ya usan el modelo base en transformers.
- Evaluacion de calidad linguistica: util como referencia para medir deriva de idioma (KL divergence, top-1 agreement) frente a BF16 en tareas de generacion japonesa.
- Sistemas de documentacion tecnica en japones: preserva la sintaxis de bloques de codigo Python, bash y JSON, por lo que es adecuado para asistentes que generan ejemplos de codigo comentados en japones.

## Benchmarks y rendimiento

Los datos proceden de las evaluaciones del autor con basalt v0.7.1 sobre dos packs convertidos por el mismo (Q8_0 desde el GGUF de unsloth y NVFP4 desde RadixArk/Qwen4-35B-A3B-NVFP4), con 8 peticiones en paralelo, 60 prompts de japones cotidiano x 3 ejecuciones, thinking activado y temperatura 1.0, sin filtro de salida.

**Q8_0**

| Metrica | Sin LoRA | v3.1 | Este LoRA |
|---|---:|---:|---:|
| Caracteres de otros alfabetos en 180 respuestas (respuestas afectadas) | 567 (131) | 273 (53) | 43 (28) |
| Igual, temperatura 0, thinking off (24 prompts) | 14 | 3 | 0 |
| Respuestas que abandonan el japones (de 180) | 1 | 1 | 0 |
| Palabras sueltas en ingles por 1.000 caracteres | 0,96 | — | 0,29 |
| Terminos legitimos en ingles por 1.000 caracteres | 1,23 | — | 0,68 |
| Divergencia KL respecto a BF16 en texto japones | 0,0205 | 0,0742 | 0,0336 |
| Acuerdo top-1 con BF16 | 94,4% | 91,0% | 94,1% |
| Respuestas colapsadas en bucle de repeticion | 0/252 | 1/252 | 0/252 |

**NVFP4**

| Metrica | Sin LoRA | v3.1 | Este LoRA |
|---|---:|---:|---:|
| Caracteres de otros alfabetos en 180 respuestas (respuestas afectadas) | 392 (133) | 101 (51) | 30 (16) |
| Igual, temperatura 0, thinking off (24 prompts) | 49 | 19 | 2 |
| Respuestas que abandonan el japones (de 180) | 0 | 1 | 0 |
| Palabras sueltas en ingles por 1.000 caracteres | 1,06 | 0,76 | 0,50 |
| Terminos legitimos en ingles por 1.000 caracteres | 1,47 | 1,25 | 0,74 |
| Divergencia KL respecto a BF16 en texto japones | 0,0563 | 0,1058 | 0,0702 |
| Acuerdo top-1 con BF16 | 90,6% | 88,1% | 90,5% |
| Respuestas colapsadas en bucle de repeticion | 0/252 | 3/252 | 0/252 |

El autor senala que en todas las ejecuciones con filtro de salida activado y desactivado, v3.1 colapso en 6 de 960 respuestas y sin LoRA en 0 de 960. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la del modelo base Qwen4-35B-A3B segun cuantizacion (Q8_0 o NVFP4 en los packs evaluados); el adaptador anade 0,96 MiB (F32) o 0,48 MiB (BF16), un impacto despreciable.
- GPU recomendadas: no disponible en la informacion proporcionada; depende del modelo base de 35B totales.
- Cabe en consumer GPU: no disponible; el adaptador en si no condiciona el requisito, que viene determinado por el modelo base.
- Opciones de despliegue: llama.cpp con `--lora` sobre cualquier GGUF de Qwen4-35B-A3B; transformers + PEFT con el adaptador BF16; basalt no puede cargar adaptadores LoRA, por lo que el autor fusiono el adaptador en `lm_head` (`W + B·A`) para sus evaluaciones.
- Latencia y throughput: el autor indica que la velocidad de generacion no cambia con los pesos fusionados; no se proporcionan cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros del adaptador | Contexto | Rendimiento en japones (caracteres de otros alfabetos, Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este LoRA (utautako) | 250.368 (rango 1) | No disponible | 43 en 180 respuestas | Apache 2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.1 | No disponible (37 detectores) | No disponible | 273 en 180 respuestas | No disponible | Hugging Face |
| Sin LoRA (Qwen4-35B-A3B base) | 0 | No disponible | 567 en 180 respuestas | No disponible | Hugging Face |

No se dispone de informacion sobre otros adaptadores comparables de correccion de idioma para Qwen4-35B-A3B.

## Limitaciones y advertencias

- Suprime tambien terminos legitimos en ingles dentro de prosa japonesa: aproximadamente -45% en Q8_0 y -50% en NVFP4; palabras como `stdout` o `frontmatter` tienden a convertirse en katakana o en una parafrasis. Debilitar la penalizacion de ingles reduce por igual las palabras sueltas y los terminos legitimos, por lo que no hay un ajuste que conserve unos y elimine otros.
- No puede detener todas las respuestas que cambian por completo al chino: el autor observo una respuesta de este tipo en sus ejecuciones con el filtro de salida.
- El adaptador depende del modelo base Qwen4-35B-A3B y de su tokenizador; no es un modelo autonomo y no debe evaluarse de forma aislada.
- Las evaluaciones se realizaron con basalt v0.7.1 y packs convertidos por el autor, no con descargas oficiales de basalt; los resultados pueden variar con otras herramientas de inferencia.
- La licencia Apache 2.0 se declara para el adaptador; el uso comercial del modelo base queda sujeto a la licencia del modelo Qwen4-35B-A3B, no detallada en la informacion disponible.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; heredados del modelo base.
- El autor atribuye el metodo y el detector a LPFchan; cualquier uso debe respetar la atribucion correspondiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/utautako/Qwen4-35B-A3B-Japanese-Langfix-LoRA
- Adaptador original multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
