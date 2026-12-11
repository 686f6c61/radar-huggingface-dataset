# utautako/Qwen4-35B-A3B-Japanese-Langfix-LoRA

## Resumen

Qwen4-35B-A3B-Japanese-Langfix-LoRA es un adaptador LoRA de rango 1 desarrollado por utautako que se aplica sobre la cabeza de salida (`lm_head`) del modelo Qwen4-35B-A3B. Su proposito es corregir la mezcla de idiomas en las respuestas en japones del modelo base, reduciendo la aparicion de caracteres chinos, hangul y palabras sueltas en ingles que se filtran en el texto japones. Es una version recortada y parcheada de la parte japonesa del adaptador multilingue LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.1.

El adaptador es extremadamente ligero: los pesos ocupan menos de 1 MiB, con dos vectores de rango 1 (r = alpha = 1). Se distribuye en dos formatos: un GGUF de 0,96 MiB en F32 para su uso con `--lora` en llama.cpp, y un directorio PEFT de 0,48 MiB en BF16 para transformers. El modelo base Qwen4-35B-A3B es un transformer MoE de 35B parametros totales con 3B activos, y este adaptador hereda la licencia Apache 2.0.

La relevancia de este adaptador radica en que resuelve un problema concreto de produccion: la fuga de caracteres no japoneses en respuestas del modelo base. Segun la evaluacion del autor, en 180 respuestas japonesas cotidianas los caracteres de otros idiomas caen de 981 a 77 en la cuantizacion Q8_0 (-92%) y de 737 a 98 en NVFP4 (-87%), con una divergencia KL respecto a BF16 de 0,0362 y 0,0728 respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 1 sobre `lm_head` de un transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 250.368 (adaptador); modelo base: 35B (MoE) |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en F32 (GGUF) y BF16 (PEFT); el modelo base admite Q8_0 y NVFP4 segun la evaluacion |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, BF16) y GGUF (F32) |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango 1 que opera exclusivamente sobre la capa `lm_head` del modelo base. Consta de dos vectores (r = alpha = 1, escala 1.0): una fila de la matriz A correspondiente al detector de japones (fila 15) y una columna de la matriz B correspondiente a su mascara (columna 15). El adaptador original multilingue tenia 37 detectores de idioma; este conserva unicamente el japones y anade un sesgo de -4,8 a 3.027 tokens kanji fuera de cp932 que la mascara japonesa original dejaba a cero (caracteres JIS X 0213 como 种, 确, 你, 开, 关).

El metodo y el detector provienen de LPFchan. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo RLHF o DPO. La evaluacion se realizo con pesos fusionados (merged weights) sobre basalt, con 60 prompts de japones cotidiano y 3 ejecuciones por prompt (thinking activado, temperatura 1,0), salvo en los casos indicados con temperatura 0 y thinking desactivado.

## Capacidades

- Generacion de texto en japones con reduccion de fuga de caracteres de otros idiomas (-92% en Q8_0, -87% en NVFP4).
- Supresion de palabras sueltas en ingles en prosa japonesa (de 2,19 a 1,07 palabras por 1.000 caracteres en Q8_0).
- Mantiene la sintaxis de bloques de codigo Python, bash y JSON sin cambios.
- Mantiene el formato de las llamadas a herramientas (tool calls) del modelo base.
- Preserva el rendimiento de generacion del modelo base con pesos fusionados.
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text).
- No soporta otros idiomas: esta disenado exclusivamente para respuestas en japones.

## Casos de uso

- Atencion al cliente en japones: el adaptador elimina practicamente la aparicion de caracteres chinos y hangul en respuestas conversacionales, lo que evita confusion en usuarios japoneses que reciben texto con caracteres ininteligibles.
- Generacion de contenido editorial en japones: para articulos, blogs o documentacion donde la presencia de palabras en ingles no deseadas rompe el tono y requiere correccion manual posterior.
- Asistentes conversacionales integrados en productos para el mercado japones: reduce la necesidad de filtros de salida posteriores, aunque el autor recomienda mantener un filtro que rechace scripts no japoneses como red de seguridad.
- Despliegue en llama.cpp con cuantizacion Q8_0: el GGUF de 0,96 MiB se carga con `--lora` sobre cualquier GGUF de Qwen4-35B-A3B, lo que permite integrarlo en entornos de inferencia local sin infraestructura adicional.
- Pipelines con transformers y PEFT: el directorio PEFT en BF16 se integra en flujos existentes basados en Hugging Face para generacion de texto japones con modelos cuantizados o completos.
- Traduccion y localizacion asistida: al mantener la coherencia del japones y reducir terminos en ingles no deseados, es util en flujos de post-edicion donde el texto generado debe pasar revision humana con minimas correcciones.
- Evaluacion de calidad linguistica: sirve como referencia para medir la fuga de scripts en modelos MoE multilingues, con metricas publicadas de divergencia KL y acuerdo Top-1 frente a BF16.

## Benchmarks y rendimiento

Resultados de la evaluacion del autor sobre 180 respuestas japonesas cotidianas (60 prompts x 3 ejecuciones, thinking activado, temperatura 1,0), salvo donde se indica.

**Q8_0 (desde el GGUF Q8_0 de unsloth)**

| Metrica | Sin LoRA | v3.1 | Este LoRA |
|---|---:|---:|---:|
| Caracteres de otros idiomas en 180 respuestas (respuestas afectadas) | 981 (146) | 726 (112) | 77 (36) |
| Igual, temperatura 0, thinking off (24 prompts) | 26 | 5 | 3 |
| Respuestas que cambiaron de japones (de 180) | 1 | 1 | 0 |
| Palabras en ingles por 1.000 caracteres | 2,19 | 1,39 | 1,07 |
| Divergencia KL respecto a BF16 en texto japones | 0,0205 | 0,0742 | 0,0362 |
| Acuerdo Top-1 con BF16 | 94,37% | 90,99% | 94,05% |
| Respuestas colapsadas en bucle de repeticion | 0 / 252 | 1 / 252 | 1 / 252 |

**NVFP4 (desde el NVFP4 de RadixArk)**

| Metrica | Sin LoRA | v3.1 | Este LoRA |
|---|---:|---:|---:|
| Caracteres de otros idiomas en 180 respuestas (respuestas afectadas) | 737 (154) | 560 (103) | 98 (35) |
| Igual, temperatura 0, thinking off (24 prompts) | 76 | 64 | 8 |
| Respuestas que cambiaron de japones (de 180) | 0 | 1 | 0 |
| Palabras en ingles por 1.000 caracteres | 2,53 | 2,01 | 1,41 |
| Divergencia KL respecto a BF16 en texto japones | 0,0563 | 0,1058 | 0,0728 |
| Acuerdo Top-1 con BF16 | 90,58% | 88,09% | 90,50% |
| Respuestas colapsadas en bucle de repeticion | 0 / 252 | 3 / 252 | 0 / 252 |

En una revision ciega de 50 muestras por configuracion, el LoRA reduce las palabras sueltas en ingles aproximadamente un 70% (Q8_0) y un 53% (NVFP4), y los terminos legitimos en ingles aproximadamente un 45% y un 50% respectivamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa menos de 1 MiB, por lo que el requisito de VRAM viene determinado integramente por el modelo base Qwen4-35B-A3B.
- Para el modelo base de 35B parametros en Q8_0 se requiere aproximadamente 35-40 GB de VRAM; en NVFP4, aproximadamente 18-22 GB.
- GPU recomendadas: A100 80GB o H100 para BF16 completo; RTX 4090 (24 GB) puede ejecutar cuantizaciones NVFP4 del modelo base; GPUs con 24 GB o mas para Q8_0 parcial o cuantizaciones menores.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) con cuantizaciones de 4 bits del modelo base.
- Opciones de despliegue: llama.cpp con `--lora` y el GGUF del adaptador; transformers + PEFT con el directorio BF16; teoricamente compatible con vLLM y TGI si admiten LoRA sobre el modelo base, aunque no se ha verificado en la informacion disponible.
- No se dispone de datos de latencia o throughput especificos del adaptador; el autor indica que la velocidad de generacion no cambia con pesos fusionados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este LoRA (utautako) | 250.368 (adaptador) | no disponible | Correccion de fuga de idioma en japones, rango 1 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.1 (LPFchan) | no disponible (37 detectores) | no disponible | Correccion multilingue (37 idiomas) | no disponible | Hugging Face |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Modelo MoE multimodal sin correccion | Apache 2.0 (segun tag del adaptador) | Hugging Face |

La diferencia principal frente a v3.1 es que este adaptador conserva solo el detector japones, lo que reduce los efectos secundarios sobre el texto japones (menor divergencia KL y mayor acuerdo Top-1 con BF16) a costa de no cubrir otros idiomas. Frente al modelo base, la mejora es sustancial en reduccion de caracteres no japoneses, con un coste minimo en calidad segun las metricas de divergencia KL.

## Limitaciones y advertencias

- Suprime tambien terminos legitimos en ingles dentro de prosa japonesa (aproximadamente -45% en Q8_0 y -50% en NVFP4): palabras como `stdout` o `frontmatter` tienden a convertirse en katakana o parafrasis. No existe un ajuste que elimine las palabras sueltas y conserve los terminos legitimos.
- No detiene todas las respuestas que cambian por completo al chino; el autor recomienda mantener un filtro de salida que rechace scripts no japoneses.
- Las palabras chinas cuyo token tambien forma parte de palabras japonesas (新的 en 革新的, 所以 en 場所以外) solo se penalizan a medias o no se penalizan, y pueden colarse.
- Esta disenado exclusivamente para respuestas en japones. Para otros idiomas debe usarse el adaptador v3.1 original; no deben cargarse ambos a la vez.
- Los numeros de evaluacion provienen de pesos fusionados sobre basalt; en llama.cpp el GGUF se verifico que carga y desplaza las probabilidades del siguiente token en la direccion esperada, pero no se re-evaluo con benchmarks.
- Riesgo de alucinacion y sesgos: no se dispone de informacion especifica en la model card; son los heredados del modelo base Qwen4-35B-A3B.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B de forma independiente.
- El adaptador no modifica el conocimiento del modelo base; solo ajusta la distribucion de probabilidad en la capa de salida.

## Enlaces

- Hugging Face: https://huggingface.co/utautako/Qwen4-35B-A3B-Japanese-Langfix-LoRA
- Adaptador original multilingue v3.1: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF Q8_0 de unsloth: no disponible (enlace no proporcionado en la informacion)
- NVFP4 de RadixArk: no disponible (enlace no proporcionado en la informacion)
