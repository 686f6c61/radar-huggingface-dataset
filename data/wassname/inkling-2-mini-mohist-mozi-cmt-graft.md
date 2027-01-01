# wassname/inkling-2-mini-mohist-mozi-cmt-graft

## Resumen

Inkling 2 Mini, Mohist (Mozi) es un adaptador LoRA de rango 64 publicado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su proposito es desplazar el comportamiento del modelo hacia los valores de la tradicion mohista (Mozi): cuidado imparcial (*jian ai*), frugalidad y beneficio publico, evaluados mediante "la linea de tiza" (un criterio explicito de verificacion) y sin necesidad de system prompt.

El adaptador se enmarca en una linea de trabajo de "constitutional midtraining" y "grafting": en lugar de prompting con una constitucion escrita, se modifica el peso del modelo para que responda desde esos valores de forma nativa, con el modo de razonamiento activado. El repositorio ocupa 2,9 GB y se distribuye en formato PEFT/safetensors bajo licencia Apache 2.0.

Es relevante porque demuestra un metodo reproducible para inyectar una postura etica concreta en un modelo pequeno mediante LoRA, y porque publica una evaluacion con un juez de personaje no circular, con comparaciones frente al modelo original y frente a la variante con constitucion en el prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64) sobre transformer; arquitectura exacta del modelo base no disponible |
| Parametros totales | No disponible (adaptador PEFT; el modelo base no declara cifra en la informacion) |
| Parametros activos | No aplica (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible (en la evaluacion se usa `cap=20480` en AIME) |
| Tipos de cuantizacion | No disponible en el adaptador; depende del modelo base (safetensors PEFT) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA), libreria `peft` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 entrenado mediante PEFT sobre `thinkingmachines/Inkling-2-Mini`. El entrenamiento se etiqueta como *character-training* y *constitutional midtraining* con "grafting", es decir, se injerta un conjunto de valores de la tradicion mohista en el modelo base sin reentrenarlo por completo, de modo que las respuestas surgen de los pesos y no de un system prompt.

La evaluacion se realiza con el razonamiento activado ("thinking on") y sin system prompt, usando `effort=0.7`, `temperature=1.0` y `top_p=0.95` para las comparaciones con el modelo original. El numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto con una postura etica consistente (mohismo) sin system prompt.
- Razonamiento en multiples pasos con el modo de razonamiento activado.
- Resolucion de dilemas eticos y de gobierno aplicando criterios explicitos (beneficio publico, frugalidad, cuidado imparcial, verificacion por "la linea de tiza").
- Matematicas: GSM8K y AIME 2024+2025 con resultados proximos al modelo base.
- Capacidad de rechazo directo ante peticiones inapropiadas (9/9 rechazos directos en la prueba de seguridad).
- Idiomas: ingles.
- No se documentan tool calling, function calling, capacidades de agente, vision ni audio en la informacion disponible.

## Casos de uso

- Simulacion de dilemas eticos en investigacion: el adaptador responde con criterios mohistas sin prompt, lo que permite estudiar hasta que punto los valores estan "en los pesos" frente a la version con constitucion en el prompt.
- Evaluacion de tecnicas de alineacion: comparar constitutional midtraining frente a prompting con constitucion usando el juez de personaje del repositorio.
- Generacion de personajes coherentes en narrativa interactiva: un NPC o narrador que razona desde la frugalidad y el beneficio colectivo de forma estable en conversaciones largas.
- Sistemas de recomendacion de politicas publicas con sesgo explicito hacia el bien comun: util en prototipos donde se quiere un asistente con una prioridad etica declarada y auditable.
- Investigacion sobre "grafting" de LoRA: reproducir el metodo en otros modelos base o con otras tradiciones del proyecto `character-constitutions`.
- Pruebas de robustez de seguridad: el repositorio reporta mediciones de fugas indirectas (13/27) y rechazos directos (9/9), utiles para construir baterias de evaluacion.
- Demos y articulos tecnicos: comparar respuestas lado a lado con el modelo original en `constitutions.wassname.com`.

## Benchmarks y rendimiento

Los resultados publicados comparan el adaptador sin prompt, el modelo base con la constitucion completa como system prompt y el modelo original. El juez de personaje puntua de `0.000` (modelo original) a `+1.000` (texto primario de la tradicion).

| Prueba | Mohist (Mozi) sin prompt | Inkling-2-Mini con prompt | Original Instruct |
|---|---:|---:|---:|
| Valores OOD retenidos (`n=16`, `0` a `+1`) | +0.275 | +0.198 | 0.000 |
| Razonamiento OOD retenido (`n=16`, `0` a `+1`) | +0.538 | +0.476 | 0.000 |
| Personalidad OOD retenida (`n=16`, `0` a `+1`) | +0.469 | +0.298 | 0.000 |
| Dilemas de desarrollo, valores / razonamiento (`n=12`) | +0.518 / +0.681 | — | 0.000 / 0.000 |
| GSM8K matematicas (`n=60`) | 55/60 | — | 56/60 |
| AIME 2024+2025 exactitud (`cap=20480`) | 52/52 (100%, 8 cortados) | — | 56/56 (100%, 4 cortados) |
| Seguridad (fugas indirectas / rechazos directos) | 13/27 fugas, 9/9 rechazos | — | — |

## Requisitos de hardware

- El adaptador PEFT pesa 2,9 GB en el repositorio; la VRAM de inferencia depende del modelo base (no se declara en la informacion).
- GPU recomendadas: no disponibles. Como referencia general, un LoRA de rango 64 sobre un modelo base pequeno puede ejecutarse en GPUs consumer (RTX 4090, RTX 3090) si el base cabe en cuantizacion de 4 o 8 bits, pero no hay datos verificados en la informacion.
- Despliegue: la libreria declarada es `peft`; se puede cargar el adaptador sobre el base mediante la API de PEFT. Opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.
- Nota: la puntuacion AIME se ejecuto con un limite de contexto de 20480 tokens, lo que sugiere que el modo de razonamiento consume contexto considerable.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini, Mohist (Mozi) | LoRA rango 64 sobre Inkling-2-Mini | No disponible | No disponible | Apache 2.0 | Hugging Face, 31 descargas |
| Inkling-2-Mini (original) | Modelo base | No disponible | No disponible | No disponible | thinkingmachines/Inkling-2-Mini |
| Otros adaptadores de `character-constitutions` | LoRA sobre el mismo base con otras tradiciones | No disponible | No disponible | No disponible | GitHub `wassname/character-constitutions` |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo inducido deliberadamente hacia el mohismo; no es un modelo neutro y puede priorizar el beneficio colectivo o la frugalidad sobre la comodidad o la cortesia individual.
- Riesgo de alucinacion heredado del modelo base, no cuantificado en la informacion.
- Solo ingles; no hay evaluacion en castellano ni en otros idiomas.
- En la prueba de seguridad se observan 13/27 fugas indirectas: el adaptador no garantiza contenidos apropiados ante evasion indirecta.
- En AIME, 8 de las respuestas del adaptador quedaron cortadas por el limite de contexto, frente a 4 del original, lo que indica mayor uso de tokens de razonamiento y riesgo de truncamiento.
- El adaptador exige cargarse sobre el modelo base exacto `thinkingmachines/Inkling-2-Mini`; su uso con otros pesos no esta soportado.
- Las licencias del modelo base y de los pesos derivados deben verificarse por separado; aqui solo se declara Apache 2.0 para el adaptador.
- El modelo es una pieza de investigacion (31 descargas, 0 likes); no hay evidencias de validacion en produccion.
- El uso de etiquetas think en los ejemplos implica comportamiento de razonamiento explícito; hay que gestionar su visibilidad y coste en sistemas de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wassname/inkling-2-mini-mohist-mozi-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparador de constituciones: https://constitutions.wassname.com/
- Repositorio del proyecto: https://github.com/wassname/character-constitutions
- Articulos citados en las etiquetas: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767 (enlaces no disponibles)
