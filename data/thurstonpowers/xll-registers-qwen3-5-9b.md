# thurstonpowers/xll-registers-qwen3.5-9b

## Resumen

XLL Registers Qwen3.5-9B es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por thurstonpowers, especializado en una tarea muy concreta: reconstruir el XML del cuerpo (body XML) en formato USLM a partir del texto visible de una accion individual del Federal Register estadounidense o de un registro estatal. Es decir, el modelo predice el marcado estructural legal mientras copia literalmente el texto fuente, incluidas las eliminaciones.

El modelo parte de una arquitectura transformer de 9.409.813.744 parametros y se distribuye como diez shards safetensors en BF16 (18,82 GB en total), sin adaptador LoRA: se carga directamente con transformers. Se entreno durante una epoca sobre el dataset thurstonpowers/xll-registers-dataset y esta publicado bajo licencia Apache 2.0, con soporte unicamente para ingles.

Su relevancia es acotada pero clara: los modelos generalistas, incluido el base Qwen3.5-9B, fallan de forma casi total en esta tarea (0/200 en exactitud estricta). Este ajuste consigue 20/200 reconstrucciones exactas y 150/200 acciones fuente-validas, lo que lo convierte en una herramienta de borrador asistido para pipelines de publicacion normativa, siempre con validacion y revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), ajuste fino completo |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, BF16, 18,82 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de lenguaje completo de una epoca sobre Qwen3.5-9B, sin adaptadores. La tarea de entrenamiento es de reconstruccion de marcado: dado el texto visible de una accion regulatoria, el modelo debe emitir el fragmento XML USLM correspondiente, reproduciendo el texto fuente de forma exacta y anadiendo la estructura de elementos, atributos y relaciones padre-hijo. El checkpoint se exporto como diez shards BF16 y se publica junto con un informe de entrenamiento (TRAINING_REPORT.json) y un estado de pesos verificado (WEIGHTS_STATUS.json).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor publica el dataset utilizado (thurstonpowers/xll-registers-dataset) y una evaluacion por accion con hashes de salida (EVALUATION_200.json), lo que permite reproducir la comparacion. La innovacion principal no es arquitectonica sino de dominio: el ajuste ensena al modelo a copiar literalmente el texto fuente mientras predice la jerarquia USLM, una habilidad que los modelos generalistas no exhiben.

## Capacidades

- Reconstruccion de body XML USLM a partir de texto visible de acciones del Federal Register y de registros estatales.
- Copia literal del texto fuente, incluidas las eliminaciones, con preservacion del orden de los caracteres Unicode.
- Prediccion de jerarquia de elementos XML, incluyendo nombres de elementos, namespaces y relaciones padre-hijo.
- Prediccion de atributos de los elementos USLM.
- Generacion de texto conversacional y de texto general (heredada del modelo base).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de reconstruccion de marcado legal; no se documentan modos de vision ni audio.

## Casos de uso

- Reconstruccion de borradores de acciones regulatorias: dado el texto plano de una accion del Federal Register, el modelo genera un borrador de XML USLM que un revisor humano valida antes de publicar. Es adecuado porque la tarea es exactamente la de su entrenamiento y el flujo contempla validacion.
- Migracion de archivos normativos a USLM: conversion asistida de documentos historicos en texto a marcado estructurado, con validacion automatica de fuente y revision manual de los casos que fallan.
- Control de calidad de pipelines editoriales: el modelo puede generar una segunda version del marcado que se compara con la version de produccion para detectar discrepancias estructurales.
- Procesamiento por lotes de registros estatales: el modelo cubre acciones de varios estados (CO, IA, IN, KS, LA, NM, PA, TX, VA, WA) y puede integrarse en procesos batch de conversion, priorizando las acciones de menor complejidad donde su exactitud es mayor.
- Extraccion de estructura para busqueda y recuperacion: el XML generado permite indexar acciones por jerarquia (RULE, PRORULE, NOTICE, PRESDOCU) y facilitar busquedas estructurales sobre corpus regulatorios.
- Investigacion sobre marcado legal: el modelo y su evaluacion por accion sirven como base reproducible para estudiar la reconstruccion de estructura USLM y comparar con modelos generalistas.
- Generacion de datos sinteticos de entrenamiento: las salidas fuente-validas pueden usarse como material de partida para ampliar datasets de marcado legal, siempre con validacion.

## Benchmarks y rendimiento

Evaluacion sobre 200 acciones no vistas (100 federales y 100 estatales), con exactitud estricta conjunta, exactitud de jerarquia, validez de fuente y F1 padre-hijo medio:

| Modelo | Exacto (whitespace exterior) | Exacto estricto conjunto | Jerarquia exacta | Fuente-valido | F1 padre-hijo medio |
|---|---|---|---|---|---|
| Qwen3.5-9B base | 0/200 (0,0 %) | 0/200 (0,0 %) | 0/200 (0,0 %) | 0/200 (0,0 %) | 0,000 |
| GPT-6.2 Sol | 0/200 (0,0 %) | 0/200 (0,0 %) | 0/200 (0,0 %) | 47/200 (23,5 %) | 0,000 |
| XLL Registers fine-tune | 20/200 (10,0 %) | 20/200 (10,0 %) | 98/200 (49,0 %) | 150/200 (75,0 %) | 0,670 |

Desglose federal y estatal:

| Conjunto | Modelo | Exacto | Jerarquia exacta | Fuente-valido | F1 medio |
|---|---|---|---|---|---|
| Federal (100) | Base | 0/100 | 0/100 | 0/100 | 0,000 |
| Federal (100) | GPT-6.2 Sol | 0/100 | 0/100 | 21/100 | 0,000 |
| Federal (100) | Fine-tune | 6/100 | 83/100 | 90/100 | 0,872 |
| Estatal (100) | Base | 0/100 | 0/100 | 0/100 | 0,000 |
| Estatal (100) | GPT-6.2 Sol | 0/100 | 0/100 | 26/100 | 0,000 |
| Estatal (100) | Fine-tune | 14/100 | 15/100 | 60/100 | 0,469 |

Por complejidad (exacto / fuente-valido sobre el total de acciones del grupo):

| Grupo | Acciones | Base | GPT-6.2 Sol | Fine-tune |
|---|---|---|---|---|
| 1-50 elementos | 23 | 0 / 0 | 0 / 13 | 6 / 19 |
| 51-100 elementos | 53 | 0 / 0 | 0 / 26 | 11 / 48 |
| 101-250 elementos | 58 | 0 / 0 | 0 / 7 | 3 / 49 |
| 251+ elementos | 66 | 0 / 0 | 0 / 1 | 0 / 34 |

Por ruta y por tipo de accion:

| Grupo | Acciones | Base | GPT-6.2 Sol | Fine-tune |
|---|---|---|---|---|
| whole | 124 | 0 / 0 | 0 / 47 | 19 / 105 |
| chunk | 76 | 0 / 0 | 0 / 0 | 1 / 45 |
| benchmark | 192 | 0 / 0 | 0 / 44 | 18 / 145 |
| overlap_buffer | 8 | 0 / 0 | 0 / 3 | 2 / 5 |
| no_lower_leads | 173 | 0 / 0 | 0 / 41 | 16 / 125 |
| RULE | 34 | 0 / 0 | 0 / 6 | 2 / 28 |
| PRORULE | 34 | 0 / 0 | 0 / 7 | 3 / 31 |
| NOTICE | 18 | 0 / 0 | 0 / 5 | 1 / 17 |
| PRESDOCU | 14 | 0 / 0 | 0 / 3 | 0 / 14 |

Por jurisdiccion estatal (exacto / fuente-valido):

| Estado | Acciones | Base | GPT-6.2 Sol | Fine-tune |
|---|---|---|---|---|
| CO | 7 | 0 / 0 | 0 / 5 | 0 / 3 |
| IA | 9 | 0 / 0 | 0 / 3 | 3 / 7 |
| IN | 13 | 0 / 0 | 0 / 5 | 2 / 10 |
| KS | 6 | 0 / 0 | 0 / 3 | 0 / 0 |
| LA | 12 | 0 / 0 | 0 / 8 | 2 / 9 |
| NM | 14 | 0 / 0 | 0 / 1 | 1 / 9 |
| PA | 5 | 0 / 0 | 0 / 0 | 0 / 1 |
| TX | 8 | 0 / 0 | 0 / 0 | 4 / 8 |
| VA | 20 | 0 / 0 | 0 / 0 | 1 / 10 |
| WA | 6 | 0 / 0 | 0 / 1 | 1 / 3 |

Fallos y completitud:

| Modelo | XML identico | Discrepancia de fuente | XML malformado | Cap | Repeticion | Otros fallos | Unidades generadas |
|---|---|---|---|---|---|---|---|
| Qwen3.5-9B base | 0 | 1 | 11 | 182 | 6 | 0 | 200 |
| GPT-6.2 Sol | 0 | 137 | 16 | 0 | 0 | 0 | 242 |
| XLL Registers fine-tune | 20 | 25 | 19 | 0 | 0 | 6 | 744 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en BF16 ocupan 18,82 GB, por lo que se necesitan al menos 20-24 GB de VRAM solo para los pesos; con cache KV y overhead de runtime, el requisito practico ronda los 24-32 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para produccion y lotes grandes; RTX 4090 (24 GB) para inferencia en BF16 ajustada o con cuantizacion.
- GPU de consumo: cabe en RTX 4090 (24 GB) con margen limitado; en GPUs de 16 GB seria necesario cuantizar, aunque no se documentan cuantizaciones publicadas para este checkpoint.
- Opciones de despliegue: transformers (carga directa del repositorio, sin adaptador). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion menciona que las longitudes de salida y las paradas tempranas afectan al computo, y que el coste total de la API de GPT-6.2 Sol en la comparacion fue de 5,24 USD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Exacto estricto (200 acciones) | Fuente-valido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| XLL Registers Qwen3.5-9B | 9,41 B | no disponible | Reconstruccion USLM | 20/200 (10,0 %) | 150/200 (75,0 %) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B base | 9,41 B | no disponible | Generico | 0/200 (0,0 %) | 0/200 (0,0 %) | no disponible | Hugging Face |
| GPT-6.2 Sol | no disponible | no disponible | Generico (API) | 0/200 (0,0 %) | 47/200 (23,5 %) | propietaria | API |

La comparacion relevante es contra el modelo base y contra un modelo generalista de API: ambos fallan en la reconstruccion exacta y solo el ajuste fino produce estructuras fuente-validas en la mayoria de los casos. No se dispone de otros modelos especializados en USLM para comparar.

## Limitaciones y advertencias

- Exactitud estricta limitada: solo 20/200 (10,0 %) reconstrucciones exactas; el modelo es una herramienta de borrador, no de publicacion automatica.
- Rendimiento desigual por dominio: 90/100 fuente-validas en acciones federales frente a 60/100 en estatales, y jerarquia exacta de solo 15/100 en estatales.
- Degradacion con la complejidad: ninguna reconstruccion exacta en acciones de 251+ elementos, aunque 34 de 66 siguen siendo fuente-validas.
- Fallos documentados: 25 discrepancias de fuente, 19 XML malformados y 6 fallos de otra categoria sobre 200 acciones.
- Solo ingles: no soporta otros idiomas.
- Riesgo de alucinacion estructural: puede generar elementos o atributos que no corresponden al texto fuente; la validacion de fuente es obligatoria.
- No genera una edicion completa, un arbol de regulacion codificada ni una opinion legal; su alcance es una accion individual.
- La validez de fuente no equivale a validacion completa del esquema USLM.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado.
- Uso en produccion: requiere validacion automatica y revision humana; no se documentan cuantizaciones ni soporte de servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b
- Dataset de entrenamiento: https://huggingface.co/datasets/thurstonpowers/xll-registers-dataset
- Estado de pesos verificado: https://huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b/blob/main/WEIGHTS_STATUS.json
- Informe de entrenamiento: https://huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b/blob/main/TRAINING_REPORT.json
- Evaluacion de 200 acciones: https://huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b/blob/main/EVALUATION_200.json
- Inventario del panel congelado: https://huggingface.co/thurstonpowers/xll-registers-qwen3.5-9b/blob/main/PANEL_INVENTORY.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
