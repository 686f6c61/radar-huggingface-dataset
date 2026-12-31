# superbolt-labs/Qwen3.5-2B-GGUF

## Resumen

SuperBolt Dynamic GGUF es una familia de cuantizaciones GGUF del modelo Qwen3.5-2B (Qwen/Qwen3.5-2B), publicada por superbolt-labs. El modelo base es un transformer denso de 24 capas con arquitectura hibrida de atencion (solo 6 capas usan atencion completa GQA; las otras 18 emplean mecanismos lineales/SSM con estado recurrente fijo), multimodal vision-lenguaje nativo y 1.942.653.248 parametros. La cuantizacion esta calibrada con una matriz de importancia de 5 dominios disjunta y verificada con divergencia KL en FP64 exacta contra la referencia BF16.

El principal valor anadido es la escalera de cuantizaciones con "recibos" medidos de calidad: ocho tamanos de 1,55 GiB a 2,38 GiB, con KLD medio desde 0,0015 (Q8_0) hasta 0,1447 (Q2_K_XL) y tasas de coincidencia Top-1% entre 98,83 % y 86,12 %. El autor excluyo deliberadamente las variantes SB-IQ2_XXS (KLD 0,3412) y SB-IQ1_M (KLD 0,6350) por superar su umbral de liberacion de 0,20 nats.

Es relevante porque permite ejecutar un modelo multimodal con contexto nativo de hasta 256K tokens en hardware muy modesto: la variante Q4_K_XL ocupa 1,87 GiB y deja, segun el autor, 5,3 GB de KV disponible en una GPU de 8 GB (unos 856K tokens de KV agrupado en Q8_0). Incluye el proyector multimodal BF16 (`Qwen3.5-2B-mmproj-BF16.gguf`) y la matriz de importancia (`model.imatrix.gguf`) como ficheros acompanantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: 24 capas, 6 con atencion completa GQA y 18 lineales/SSM con estado recurrente fijo |
| Parametros totales | 1.942.653.248 (1,94B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K nativo por peticion; el pool de KV agregado para flujos concurrentes llega a ~3,45M tokens en 24 GB |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL (todas SB, guiadas por sensibilidad); excluidas IQ2_XXS e IQ1_M |
| Idiomas soportados | No disponible (no declarados en la metadata ni en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal en GGUF BF16 (`Qwen3.5-2B-mmproj-BF16.gguf`); matriz de importancia GGUF (`model.imatrix.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B usa un diseno denso hibrido: 24 capas en total, de las que solo 6 son capas de atencion completa GQA y 18 son capas lineales/SSM que mantienen un estado recurrente fijo en lugar de crecer con la secuencia. Este reparto reduce drasticamente el coste del KV cache: el autor reporta 6,38 KiB/token en KV Q8_0 (12,00 KiB/token en BF16 y 3,38 KiB/token en Q4_0), lo que hace viable el contexto de 256K en equipos de consumo. El modelo es vision-lenguaje nativo y necesita el proyector `mmproj` para procesar imagenes.

Esta publicacion es exclusivamente una cuantizacion; no se detalla el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. Las innovaciones propias de superbolt-labs son: matriz de importancia de 5 dominios (math, coding y tool-use figuran explicitamente en la tabla) calibrada con datos disjuntos del conjunto de validacion; cuantizacion "dinamica" guiada por sensibilidad; verificacion por divergencia KL en FP64 contra una referencia BF16 y publicacion de recibos (`gguf_5domain_kld.json`, `SHA256SUMS.txt`); y un umbral de calidad de 0,20 nats KLD que elimino las variantes de 2 y 1 bits.

## Capacidades

- Generacion de texto conversacional con etiquetas think para modo razonamiento (segun los tags del modelo base y la naturaleza de la familia Qwen 3.5).
- Multimodalidad nativa vision-lenguaje: procesa imagenes junto con texto usando el proyector BF16 incluido.
- Razonamiento, matematicas y codigo, evaluados de forma explicita en el perfil de KLD por dominios (math, coding).
- Tool calling / function calling, con un dominio de validacion especifico (`Tool-Use KLD`).
- Aplicaciones agente y razonamiento multi-paso apoyados en el modo think y en el contexto largo.
- Contexto largo por peticion de hasta 256K tokens con un KV cache muy reducido gracias a las 18 capas lineales/SSM.
- Soporte multilingue: no disponible (idiomas no declarados).
- Compatibilidad con endpoints compatibles OpenAI a traves de `llama-server` (`endpoints_compatible`, `--jinja`).

## Casos de uso

- Atencion al cliente multi-turno en un equipo de 8 GB de VRAM: con Q4_K_XL (1,87 GiB) quedan 5,3 GB de KV, lo que permite mantener conversaciones largas con hasta 256K tokens por peticion sin degradar el throughput.
- Asistente visual en local: extraccion de informacion de capturas, facturas o imagenes de interfaz usando `llama-server` con `--mmproj` y Q4_K_XL; el modelo cabe en una GPU de portatil con 8 GB.
- Copiloto de codigo embebido en el IDE con tool calling: el dominio Coding KLD (0,0121 en Q4_K_XL, 0,0009 en Q8_0) permite elegir la variante segun presupuesto de calidad; Q5_K_XL (1,98 GiB) ofrece un equilibrio de 0,0044 en coding.
- Automatizacion de agentes con muchas llamadas a herramientas: el dominio Tool-Use tiene KLD 0,0165 en Q4_K_XL y 0,0045 en Q8_0; si se realiza en CPU o en un servidor con multiples sesiones, el pool de KV de ~3,4M tokens en 24 GB admite decenas de conversaciones concurrentes.
- Clasificacion y resumen de documentos extensos en un solo paso: los 256K tokens nativos permiten ingerir contratos o informes completos sin troceado, y las 18 capas SSM evitan el coste cuadratico de atencion en memoria.
- Despliegue en dispositivos de borde o sin GPU: Q2_K_XL (1,55 GiB, KLD 0,1447) o IQ3_XXS (1,64 GiB, KLD 0,0756) permiten ejecutar el modelo con llama.cpp en CPU para tareas de baja exigencia y sin requisitos de calidad criticos.
- Validacion reproducible de cuantizaciones: los recibos `gguf_5domain_kld.json` y `SHA256SUMS.txt` permiten auditar en CI los umbrales de calidad antes de desplegar una variante concreta.

## Benchmarks y rendimiento

La model card no reporta resultados de MMLU, HumanEval o GSM8K. Publica en cambio una tabla de fidelidad frente a la referencia BF16 medida con divergencia KL y coincidencia Top-1%:

| GGUF | Tamano | KLD medio | Top-1% | Math KLD | Coding KLD | Tool-Use KLD |
|---|---:|---:|---:|---:|---:|---:|
| SB-Q8_0 | 2,38 GiB | 0,0015 | 98,83 % | 0,0004 | 0,0009 | 0,0045 |
| SB-Q6_K_XL | 2,20 GiB | 0,0018 | 98,53 % | 0,0007 | 0,0015 | 0,0041 |
| SB-Q5_K_XL | 1,98 GiB | 0,0047 | 97,31 % | 0,0019 | 0,0044 | 0,0087 |
| SB-Q4_K_XL | 1,87 GiB | 0,0115 | 95,89 % | 0,0050 | 0,0121 | 0,0165 |
| SB-IQ4_XS | 1,80 GiB | 0,0184 | 94,86 % | 0,0080 | 0,0184 | 0,0280 |
| SB-Q3_K_XL | 1,71 GiB | 0,0424 | 92,13 % | 0,0213 | 0,0434 | 0,0554 |
| SB-IQ3_XXS | 1,64 GiB | 0,0756 | 89,85 % | 0,0368 | 0,0752 | 0,0994 |
| SB-Q2_K_XL | 1,55 GiB | 0,1447 | 86,12 % | 0,0716 | 0,1428 | 0,1996 |

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: entre 1,55 GiB (Q2_K_XL) y 2,38 GiB (Q8_0); anadir el proyector multimodal BF16 si se usa vision.
- KV cache: 6,38 KiB/token en Q8_0, 3,38 KiB/token en Q4_0 y 12,00 KiB/token en BF16, gracias a que solo 6 capas son de atencion completa.
- GPU de 8 GB: Q8_0 deja 4,8 GB de KV (774K tokens) y Q4_K_XL deja 5,3 GB (856K tokens); modelos como RTX 3070, RTX 4060 Ti 8GB o RX 7600 son suficientes para la ventana completa.
- GPU de 24 GB (RTX 3090, RTX 4090, A10G): con Q8_0 se llega a 20,1 GB de KV (3,31M tokens); con Q4_K_XL, 20,6 GB (3,39M tokens).
- Consumer GPU en general: cabe incluso en tarjetas de 4-6 GB con variantes IQ4_XS o Q3_K_XL, o en CPU con llama.cpp.
- Opciones de despliegue: `llama-server` (ejemplo oficial con `-ngl 99 -fa 1 -c 131072 -ctk q8_0 -ctv q8_0 --jinja`) y cualquier runtime compatible con GGUF (llama.cpp, Ollama, LM Studio, text-generation-webui). Para vision, pasar `--mmproj`.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Calidad declarada |
|---|---|---|---|---|---|
| Qwen3.5-2B SuperBolt GGUF (esta ficha) | 1,94B denso, hibrido 24 capas | 256K nativo | GGUF Q2_K_XL–Q8_0 (1,55–2,38 GiB) | Apache 2.0 | KLD 0,0115 en Q4_K_XL frente a BF16 |
| Qwen/Qwen3.5-2B (modelo base) | 1,94B denso, multimodal | 256K nativo | Safetensors BF16 | Apache 2.0 | Referencia BF16 (0 KLD) |
| Cuantizaciones GGUF genericas de Qwen3.5-2B (Q4_K_M, Q8_0, etc.) | 1,94B | 256K nativo | GGUF sin calibracion por dominios | Apache 2.0 | Sin recibos de KLD publicados en la informacion disponible |

No se dispone de datos de modelos comparables de la misma categoria (p. ej. otros 2B multilingues/multimodales) en la informacion proporcionada; no se reportan cifras comparativas de rendimiento en tareas estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo del modelo base.
- Riesgo de alucinacion: heredado del modelo base Qwen3.5-2B; no se aportan metricas de veracidad en la informacion disponible.
- Las cuantizaciones agresivas pierden fidelidad de forma significativa: SB-Q2_K_XL tiene KLD medio 0,1447 (0,1996 en tool-use) y SB-IQ3_XXS 0,0756, muy lejos del 0,0115 de Q4_K_XL; para produccion se recomienda Q4_K_XL o superior.
- Las variantes IQ2_XXS e IQ1_M no se publicaron por superar el umbral de calidad de 0,20 nats KLD del autor.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del ingles sin evaluacion propia.
- El contexto nativo por peticion esta limitado a 256K tokens; las cifras de millones de tokens de KV corresponden al pool agregado entre flujos concurrentes, no a una sola secuencia.
- La multimodalidad requiere cargar el proyector `mmproj-BF16.gguf`; sin el, las capacidades de vision no estan disponibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-2B en su propia model card.
- Ficha con 0 descargas y 0 likes en el momento de la consulta (creado el 30 de diciembre de 2026): es una publicacion nueva, por lo que la robustez en produccion no esta aun contrastada por la comunidad.
- Las cifras de KLD y Top-1% provienen del propio autor y no han sido verificadas de forma independiente en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superbolt-labs/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Coleccion SuperBolt Labs (Qwen3.5 2B): https://huggingface.co/collections/superbolt-labs/qwen35-2b-6b3586514c44b7d3cdfa2399
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Ficheros acompanantes (mencionados en la model card): `Qwen3.5-2B-mmproj-BF16.gguf`, `model.imatrix.gguf`, `gguf_5domain_kld.json`, `SHA256SUMS.txt` en el repositorio del modelo.
