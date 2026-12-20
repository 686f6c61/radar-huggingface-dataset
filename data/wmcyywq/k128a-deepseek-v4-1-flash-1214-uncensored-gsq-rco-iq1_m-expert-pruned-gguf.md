# wmcyywq/K128A-DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-Expert-Pruned-GGUF

## Resumen

K128-A es una variante experimental de DeepSeek-V4.1-Flash-1214 en la que se ha aplicado poda de expertos (expert pruning) sobre la cuantización IQ1_M del modelo comunitario Uncensored GSQ-RCO publicado por AtomicChat. El autor, wmcyywq, reduce el pool de expertos enrutados de cada una de las 40 capas MoE de 384 a 128, manteniendo 6 expertos activos por token y capa. No se recuantiza ningún tensor: se conservan los tipos GGML originales y únicamente se recortan las dimensiones de los tensores de experto, del router y de los vectores de sesgo. Los expertos compartidos, la atención, los embeddings y las capas de normalización quedan intactos.

El modelo deriva de una arquitectura `deepseek41` de 40 capas, con el cuerpo de pesos repartido en seis shards GGUF que suman 44.298.270.752 bytes (41,256 GiB). El shard 00003, que contiene la tabla PLE/Engram de 110.595.290.592 bytes (103 GiB), no se incluye en este repositorio y debe descargarse del build IQ1_M de AtomicChat. El footprint completo con los siete shards es de 154.893.561.344 bytes (144,256 GiB). La licencia es MIT y los idiomas declarados son inglés y chino.

Su relevancia es de investigación: demuestra hasta dónde se puede comprimir un MoE muy grande mediante poda selectiva de expertos guiada por frecuencias de enrutamiento, sin tocar la cuantización. No obstante, el autor advierte explícitamente de que no se han ejecutado evaluaciones sistemáticas de calidad (PPL, KLD, benchmarks, contexto largo ni seguridad), y que la cobertura de enrutamiento del 83,70 % sobre un conjunto de validación de 256 tokens es un criterio de selección, no una medida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `deepseek41`, transformer MoE de 40 capas con PLE/Engram externo |
| Parametros totales | no disponible (el repo indica pesos del cuerpo: 44.298.270.752 B = 41,256 GiB; con PLE externo: 154.893.561.344 B = 144,256 GiB) |
| Parametros activos | no disponible en numero; 6 expertos enrutados activos por token y por capa sobre un pool de 128 |
| Longitud de contexto | no disponible en la model card; el smoke test se ejecuto con `-c 4096` |
| Tipos de cuantizacion | IQ1_M (fuente); tipos presentes en el cuerpo: Q5_K (244), F32 (571), Q8_0 (80), IQ1_S (83), BF16 (27), IQ2_S (2), IQ2_XXS (20), IQ1_M (15) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT (Copyright (c) 2023 DeepSeek, copiada del upstream) |
| Formato de pesos | GGUF, 7 shards (6 en este repo + 1 PLE externo) |

## Arquitectura y entrenamiento

El modelo base es un MoE `deepseek41` de 40 capas. En esta variante, cada capa conserva 128 expertos enrutados (frente a los 384 originales) y sigue activando 6 por token. La seleccion se hizo por capa, midiendo las frecuencias de enrutamiento sobre un corpus sintetico local de 4096 tokens, y el resultado se aplico de forma consistente a los tensores `gate`/`up`/`down` de cada experto (eje de experto), a las filas del router `ffn_gate_inp.weight` y a los vectores de sesgo de experto. Se modificaron 240 tensores del cuerpo (120 de experto, 40 de router y 80 de sesgo) y quedan 1042 tensores del cuerpo mas el tensor PLE externo. No se recuantizo ningun tensor; los bytes y tipos GGML originales se preservaron.

No hay informacion disponible sobre el entrenamiento original de DeepSeek-V4.1-Flash-1214 (tokens, composicion del dataset, RLHF/DPO) en la documentacion proporcionada. Se sabe que el modelo fuente de AtomicChat es un build comunitario "Uncensored" con abliteracion de la direccion de rechazo, y que el presente repo hereda esa caracteristica. No incluye drafter DSpark/MTP ni el mmproj de vision. El autor describe la poda como una seleccion de candidato A basada en cobertura de enrutamiento (83,70 % de media sobre un conjunto de validacion independiente de 256 tokens), y recalca que esa cifra no es una metrica de calidad.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y resolucion de problemas matematicos basicos (se menciona como smoke test la resolucion de una ecuacion lineal de primer grado).
- Generacion de codigo (se menciona un fragmento de codigo en el smoke test).
- MoE con enrutamiento de 6 expertos por token y capa sobre 128 expertos podados.
- Capacidad de vision: no verificada; el autor recomienda `--vision off` y el mmproj upstream no esta incluido.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Investigacion sobre poda de expertos en MoE: el modelo sirve como banco de pruebas para medir el impacto de reducir el pool de 384 a 128 expertos por capa, comparando cobertura de enrutamiento y calidad frente al modelo fuente IQ1_M de AtomicChat.
- Experimentos de cuantizacion extrema en local: con IQ1_M y el cuerpo de 41,256 GiB, permite estudiar el comportamiento de modelos muy comprimidos en hardware de consumo, aunque el PLE externo de 103 GiB obliga a disponer de almacenamiento y RAM considerables.
- Pruebas de inferencia GGUF con llama.cpp: el autor valida la carga con llama-cli usando `--ple` para el shard externo, lo que sirve como receta reproducible para pipelines de evaluacion en local.
- Estudio de la ablacion de rechazo ("uncensored"): al heredar el build abliterado de AtomicChat, puede usarse en investigacion sobre direcciones de rechazo y comportamiento de seguridad, siempre con evaluacion propia.
- Generacion de texto en ingles y chino para tareas exploratorias: el smoke test confirma respuestas correctas a preguntas factuales simples en chino ("la capital de China es Pekin") y a problemas matematicos basicos.
- Analisis de cobertura de enrutamiento: los ficheros `kept_ids.json`, `calibration_stats.json` y el corpus de calibracion permiten reproducir y auditar el proceso de seleccion de expertos por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se han ejecutado PPL, KLD, benchmarks, pruebas de contexto largo ni evaluaciones de alineacion de seguridad. Solo se reportan observaciones de smoke test en una maquina con RTX 3080 Laptop de 16 GB de VRAM y 32 GB de RAM en Windows, con una unica peticion y temperatura 0: aproximadamente 1,0-1,1 tok/s en modo solo CPU con llama.cpp build b13516. No se proporcionan cifras de throughput con GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El cuerpo GGUF ocupa 41,256 GiB en disco; el shard PLE externo ocupa 103 GiB adicionales. El smoke test se ejecuto con 16 GB de VRAM y 32 GB de RAM en Windows, lo que sugiere descarga parcial a CPU/RAM.
- GPU recomendadas: no disponibles en la model card. El autor solo documenta pruebas en una RTX 3080 Laptop de 16 GB.
- Cabe en GPU de consumo: si, al menos en configuracion mixta GPU+CPU como la del smoke test; no hay datos de ejecucion 100 % en GPU.
- Opciones de despliegue: llama.cpp build b13516 (probado con llama-cli, usando `--ple` para el shard 00003). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: ~1,0-1,1 tok/s en solo CPU con llama.cpp build b13516, peticion unica, temperatura 0, contexto `-c 4096`, `-n 64`. Sin datos de throughput con GPU.

## Comparativa con modelos similares

| Modelo | Parametros / estructura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K128-A (este repo) | MoE `deepseek41`, 40 capas, 128 expertos enrutados (podados de 384), 6 activos; cuerpo 41,256 GiB + PLE 103 GiB | no disponible (smoke test con 4096) | Sin benchmarks; solo smoke test y cobertura de enrutamiento 83,70 % | MIT | Hugging Face, 6 shards + PLE externo |
| AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | Mismo modelo fuente IQ1_M sin poda (384 expertos enrutados) | no disponible | No disponible en la informacion proporcionada | MIT (heredada) | Hugging Face (upstream) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Modelo original no cuantizado ni abliterado | no disponible | No disponible en la informacion proporcionada | MIT | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a estructura, licencia y disponibilidad.

## Limitaciones y advertencias

- Pesos experimentales: el autor advierte de que la calidad no se ha evaluado sistematicamente; puede degradarse respecto al modelo fuente.
- La cobertura de enrutamiento del 83,70 % sobre 256 tokens es un criterio de seleccion, no una medida de calidad.
- El shard PLE/Engram 00003 (103 GiB) no esta en este repositorio y debe descargarse del build IQ1_M de AtomicChat; su integridad SHA-256 no se reverifico completamente tras moverlo entre discos, por lo que debe comprobarse contra el `SHA256SUMS` upstream.
- Capacidad de vision no verificada; se recomienda `--vision off` y el mmproj upstream no esta incluido.
- No incluye drafter DSpark/MTP.
- El modelo fuente es un build "Uncensored" con abliteracion de la direccion de rechazo; puede producir contenido inapropiado y requiere evaluacion propia para cualquier uso.
- Idiomas limitados a ingles y chino.
- Sin datos publicados de PPL, KLD, benchmarks, contexto largo ni seguridad.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias y desaconseja confiar en el modelo sin evaluacion previa.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es una publicacion comunitaria no afiliada a DeepSeek ni a AtomicChat.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wmcyywq/K128A-DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-IQ1_M-Expert-Pruned-GGUF
- Modelo base (AtomicChat): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
