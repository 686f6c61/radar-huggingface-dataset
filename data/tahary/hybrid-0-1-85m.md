# Tahary/Hybrid-0.1-85M

## Resumen

Hybrid-0.1-85M es un modelo borrador (*draft model*) de 85 millones de parametros disenado para decodificacion especulativa sobre Qwen2.5-1.5B-Instruct. Lo desarrolla el usuario Tahary (cuenta de GitHub tahaenasraoui-debug) y propone tokens candidatos que el modelo objetivo valida, acelerando la generacion sin alterar el resultado final del modelo grande.

Con solo 85M de parametros —de los cuales 72,9M corresponden al embedding de entrada/salida compartido con el vocabulario de Qwen2.5 (151.936 tokens)—, el modelo esta pensado para ejecutarse en GPU muy modestas (los benchmarks se realizaron en una GTX 1050 de 3 GB) y funciona como acelerador de un modelo de 1,5B cuantizado en 4-bit. Emplea una arquitectura transformer propia de 5 capas, por lo que no carga mediante `AutoModel` y requiere el motor incluido en su repositorio de GitHub.

Su relevancia radica en el reporte de aceleraciones de 1,67x con drafting en arbol sobre hardware de gama baja, manteniendo en la mayoria de casos la misma salida que la generacion sin especulacion. No es un modelo de chat autonomo: su unico proposito es asistir a otro modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (diseno propio), 5 capas, ancho 480, 8 cabezas Q y 2 cabezas KV, SwiGLU, RoPE, GQA |
| Parametros totales | 85,0M (72,9M en embeddings de entrada/salida compartidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (draft model); el modelo objetivo usa 4-bit NF4 en los benchmarks |
| Idiomas soportados | Ingles y chino (tokenizer Qwen2.5) |
| Licencia | Apache-2.0 (pesos); MIT (codigo) |
| Formato de pesos | No disponible explicitamente (repo de 0,3 GB; carga mediante codigo propio del repositorio) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de 5 capas con dimension 480, 8 cabezas de consulta y 2 cabezas clave-valor (GQA), activacion SwiGLU y codificacion posicional RoPE. Comparte el tokenizer de Qwen2.5 (vocabulario de 151.936 tokens) y emplea un embedding de entrada/salida compartido que concentra 72,9M de los 85M de parametros totales. Esta arquitectura es custom: no es compatible con las clases `AutoModel` de Transformers y debe cargarse a traves del codigo Python del repositorio de GitHub.

No se han publicado detalles detallados del proceso de entrenamiento en la informacion disponible (el campo de entrenamiento de la model card contiene un marcador sin completar). Los datos de entrenamiento citados son Alpaca (tatsu-lab/alpaca, CC BY-NC 4.0) y Dolly (databricks-databricks_dolly_15k, CC BY-SA 3.0). No consta uso de RLHF o DPO.

## Capacidades

- Generacion de texto como modelo borrador para decodificacion especulativa sobre Qwen2.5-1.5B-Instruct.
- Drafting en cadena (k=2) y en arbol (*tree drafting*, modo por defecto en los scripts del repositorio).
- Buena cobertura de candidatos: el primer token propuesto acierta el 35 % de las veces y el token correcto aparece entre sus 31 principales apuestas el 78 % de las veces (12 prompts de desarrollo).
- No soporta tool calling, function calling ni comportamiento de agente por si mismo.
- No soporta vision, audio ni modos de razonamiento especiales.
- Multilingue limitado por el tokenizer Qwen2.5: ingles y chino; no es entrenado como modelo de chat.

## Casos de uso

- Aceleracion de Qwen2.5-1.5B-Instruct en hardware antiguo: con una GTX 1050 de 3 GB, el modelo borrador en FP16 permite alcanzar 8,91 tokens/s frente a 5,33 tokens/s sin especulacion (greedy, batch 1, hasta 128 tokens nuevos), una mejora de 1,67x con intervalos de confianza ajustados.
- Servicios de inferencia de bajo coste: en despliegues donde el modelo objetivo tiene que resbalar sobre una GPU muy pequeña, el draft model anade apenas peso adicional y permite servir mas peticiones sin cambiar el modelo principal.
- Generacion en tiempo real en entornos interactivos: con tree drafting y temperatura 0,7 se observaron 8,99 tokens/s frente a 5,38 tokens/s sin especulacion, manteniendo la distribucion de muestreo del modelo objetivo.
- Experimentacion en investigacion sobre decodificacion especulativa: es un caso de estudio reproducible con codigo, script de benchmark y datos por prompt incluidos en el repositorio.
- Evaluacion de politicas de drafting: comparar chains frente a trees sobre un modelo de 85M permite medir tasas de aceptacion (0,97 tokens aceptados por ronda en tree vs 0,45 en chain) con bajo coste de computo.
- Prototipado educativo sobre algoritmos de verificacion especulativa en GPUs de menos de 4 GB, sin necesidad de infraestructura dedicada.

## Benchmarks y rendimiento

Resultados en GTX 1050 (3 GB), Qwen2.5-1.5B-Instruct en 4-bit NF4, draft model en FP16, batch size 1, hasta 128 tokens nuevos por prompt (incluye processamiento de prompt; todas las filas excepto "no padding" rellenan las pasadas del modelo objetivo a 32 tokens).

Greedy (40 prompts):

| Modo | Tokens/s | Aceleracion (IC 95 %) | Aceptados/ronda | Misma salida |
|---|---:|---:|---:|---:|
| Plain | 5,33 | 1,00x | — | — |
| Chain, k=2 | 6,90 | 1,30x (1,26-1,34) | 0,45 | 40/40 |
| Tree | 8,91 | 1,67x (1,62-1,74) | 0,97 | 38/40 |
| Plain, sin padding | 2,93 | 0,55x (0,55-0,56) | — | 3/4 |

Sampling a temperatura 0,7 (16 prompts, hasta 96 tokens, misma semilla en todos los modos):

| Modo | Tokens/s | Aceleracion (IC 95 %) | Aceptados/ronda | Misma salida |
|---|---:|---:|---:|---:|
| Plain | 5,38 | 1,00x | — | — |
| Chain, k=2 | 7,03 | 1,31x (1,24-1,38) | 0,47 | 0/16 |
| Tree | 8,99 | 1,67x (1,59-1,77) | 0,96 | 11/16 |

Las cadenas preservan la distribucion de muestreo, no el texto exacto para una semilla dada. Los arboles deberian reproducir el texto; las diferencias observadas se atribuyen a redondeo en FP16 y desaparecen cuando el objetivo calcula en 32-bit. No se han benchmarkeado otros modelos objetivo.

## Requisitos de hardware

- VRAM del draft model: 85M de parametros en FP16 equivalen a aproximadamente 0,17 GB; el repositorio completo ocupa 0,3 GB.
- El benchmark realizado uso una GTX 1050 de 3 GB junto con Qwen2.5-1.5B-Instruct en 4-bit NF4, lo que confirma que el conjunto cabe en GPU de gama muy baja.
- Caben en cualquier GPU consumer con al menos ~3 GB de VRAM efectiva (GTX 1050, GTX 1650, RTX 2060 o superiores), siempre que el modelo objetivo tambien quepa.
- Despliegue: mediante el codigo del repositorio de GitHub (`chat_speculative.py`); no se anuncia integracion con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Rendimiento reportado: hasta 8,99 tokens/s (tree drafting) frente a 5,38 tokens/s en modo normal, en GTX 1050, batch 1, con processamiento de prompt incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hybrid-0.1-85M | 85M | No disponible | 1,67x sobre Qwen2.5-1.5B-Instruct en GTX 1050 | Apache-2.0 (pesos) / MIT (codigo) | HF + GitHub |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (segun ficha oficial de Qwen) | No especificado aqui | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | ~0,5B | 32K | No disponible | Apache-2.0 | Hugging Face |

La comparativa con otros draft models populares no esta disponible en la informacion proporcionada. Es importante senalar que Hybrid-0.1-85M no compite con los modelos de la tabla como generador autonomo, sino que los asiste; su tamaño es hasta 17 veces menor que Qwen2.5-1.5B-Instruct.

## Limitaciones y advertencias

- No es util como modelo de chat autonomo; solo tiene sentido como borrador de un modelo objetivo compatible (probado unicamente con Qwen2.5-1.5B-Instruct).
- El modelo usa arquitectura propia: no se carga con `AutoModel` y depende del codigo del repositorio de GitHub.
- Los datos de entrenamiento (Alpaca CC BY-NC 4.0 y Dolly CC BY-SA 3.0) tienen restricciones no comerciales y de atribucion; el autor advierte de revisar sus terminos antes de un uso comercial, aunque los pesos se publiquen bajo Apache-2.0.
- Los resultados con tree drafting muestran pequenas discrepancias en la salida (2/40 en greedy, 5/16 en sampling) atribuidas a redondeo FP16; si se requiere salida identica al bit, el modelo objetivo debe calcular en 32-bit.
- En modo "sin padding", la aceleracion cae a 0,55x; el rendimiento depende de rellenar las pasadas del objetivo a 32 tokens.
- Los benchmarks se realizaron sobre un unico modelo objetivo y una unica GPU; no hay evidencia de generalizacion a otros modelos o motores.
- El tamaño de contexto no esta documentado.
- El idioma esta limitado por el tokenizer Qwen2.5 (ingles y chino); el resto de idiomas no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Tahary/Hybrid-0.1-85M
- Repositorio de codigo, motor y benchmark: https://github.com/tahaenasraoui-debug/Hybrid-0.1-85M
- Dataset Alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
- Dataset Dolly: https://huggingface.co/datasets/databricks/databricks-dolly-15k
