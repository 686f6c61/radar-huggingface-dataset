# oneiron-dev/Qwen3.5-4B-DFlash2-GGUF

## Resumen

Qwen3.5-4B-DFlash2-GGUF es un modelo borrador (draft model) cuantizado en formato GGUF para decodificacion especulativa sobre el modelo objetivo Qwen/Qwen3.5-4B. Lo publica el usuario oneiron-dev, no el equipo de Qwen, y se convierte a partir del checkpoint original SpaceB-Lab/Qwen3.5-4B-DFlash2 mediante el script convert_hf_to_gguf.py de llama.cpp. Su funcion no es generar respuestas finales, sino proponer varios tokens en paralelo que el modelo objetivo verifica en una sola pasada, acelerando la inferencia sin cambiar la distribucion de salida.

Tecnicamente es un drafter DFlash2 con block_size=8, seis capas de atencion de ventana deslizante (SWA) de 2048 tokens y ocho taps sobre el modelo objetivo. Incluye ademas una reduccion de vocabulario denominada VocaTrim (d2t) que recorta la cabeza de salida del borrador a 65K, 98K o 131K tokens frente a los 248.320 del vocabulario completo, reduciendo el coste de cada paso de propuesta. Los pesos publicados suman 1.117.680.128 parametros (unos 1,12 mil millones) y el repositorio ocupa 6,2 GB.

Su relevancia practica es directa: en una RTX 4090 con llama.cpp upstream, el borrador Q4_K_M con d2t-98K eleva el rendimiento de 232,19 tok/s (objetivo solo) a 499,10 tok/s, un factor de 2,150x, con una longitud de aceptacion media de 3,92 tokens por paso y 4750 MiB de VRAM pico. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DFlash2 (draft model para decodificacion especulativa): 6 capas SWA con ventana 2048, block_size=8, 8 target taps |
| Parametros totales | 1.117.680.128 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el borrador; el ejemplo de ejecucion usa -c 4096 en el servidor |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0-mix, Q4_0_D2 (cuerpo); cabezas d2t en Q4_0 |
| Idiomas soportados | en (segun metadatos del Hub y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DFlash2, disenado para acompanar a Qwen/Qwen3.5-4B como modelo objetivo. La arquitectura combina seis capas con atencion de ventana deslizante de 2048 tokens y ocho taps que extraen representaciones intermedias del modelo objetivo, con un tamano de bloque de 8 tokens por paso de propuesta. El borrador propone hasta 7 tokens por iteracion (--spec-draft-n-max 7) que el objetivo verifica en una unica pasada, de modo que la salida final conserva exactamente la distribucion del modelo objetivo.

La innovacion principal de esta publicacion es VocaTrim (d2t): la cabeza de salida del borrador se reduce a un subconjunto del vocabulario (65K, 98K o 131K tokens frente a los 248.320 completos), lo que abarata el calculo de cada propuesta y mejora el throughput. Los pesos se convierten desde SpaceB-Lab/Qwen3.5-4B-DFlash2 con convert_hf_to_gguf.py de llama.cpp upstream, conservando los metadatos del tokenizador objetivo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO al borrador.

## Capacidades

- Decodificacion especulativa: propone hasta 7 tokens por paso que el modelo objetivo Qwen3.5-4B verifica en una sola pasada, con una longitud de aceptacion media de 3,92 tokens en el mejor brazo medido.
- Integracion nativa en llama.cpp upstream mediante --spec-type draft-dflash2, sin parches de motor ni cambios en el cliente.
- Reduccion de vocabulario VocaTrim (d2t) con cabezas de 65K, 98K y 131K tokens para acelerar la propuesta.
- Compatible con decodificacion greedy y con muestreo no greedy (--spec-draft-sampling probabilistic), con 480,60 tok/s en greedy y 437,07 tok/s en probabilistico a T=1.0, top_p=0.95, top_k=20.
- No es un modelo de proposito general: no genera respuestas finales, no soporta tool calling ni agentes por si mismo, y sus capacidades linguisticas son las del modelo objetivo, no las del borrador.
- Idiomas: la model card declara unicamente ingles para este artefacto.

## Casos de uso

- Servidor de inferencia local con llama.cpp: cargar el borrador junto a Qwen3.5-4B-Q4_K_M.gguf con -md y --spec-type draft-dflash2 para casi duplicar el throughput en una unica RTX 4090, pasando de 232,19 a 499,10 tok/s con 4750 MiB de VRAM pico.
- Despliegue de bajo coste en GPU de consumo: el borrador anade solo 1460 MiB sobre los 3290 MiB del objetivo, lo que permite servir Qwen3.5-4B cuantizado en tarjetas de 8-12 GB con aceleracion especulativa.
- Generacion de codigo en pipelines de CI/CD: la categoria coding alcanza 548,92 tok/s (2,363x sobre el objetivo solo) con 4,35 tokens aceptados por paso, adecuada para tareas de autocompletado y generacion de tests.
- Extraccion estructurada de informacion: la categoria extraction logra 598,58 tok/s (2,578x) y 4,80 tokens aceptados, el mejor rendimiento por categoria, util para parseo de documentos a JSON.
- Razonamiento matematico en produccion: la categoria math llega a 621,92 tok/s (2,680x) con 5,01 tokens aceptados por paso, el maximo de aceptacion observado.
- Asistentes conversacionales y roleplay: las categorias roleplay (461,38 tok/s, 1,986x) y writing (516,85 tok/s, 2,228x) mantienen ganancias cercanas o superiores a 2x, utiles en chat multi-turno con contexto moderado.
- Evaluacion comparativa de motores de inferencia: sirve como banco de pruebas reproducible para medir el impacto de la decodificacion especulativa en llama.cpp con prompts de MT-Bench.

## Benchmarks y rendimiento

Medido en llama.cpp upstream sobre RTX 4090, conjunto question.jsonl (80 prompts de MT-Bench en 8 categorias equilibradas, decodificacion greedy, un solo usuario, cache KV q8_0), con --spec-draft-n-max 7.

| Brazo | tok/s ponderado | vs Plain | vs DFlash v1 Q4_K_M | Long. aceptacion | VRAM pico (MiB) | Divergencias greedy |
|---|---:|---:|---:|---:|---:|---:|
| Objetivo solo (dos ejecuciones en frio) | 232,19 | baseline | — | — | — | — |
| ngram-mod | 232,30 | 1,000x | — | — | — | — |
| DFlash v1 Q4_K_M (Anbeeld/Qwen3.5-4B-DFlash-GGUF) | 466,98 | 2,011x | baseline | 4,27 | — | — |
| DFlash2 Q8_0 (vocabulario completo) | 461,75 | 1,989x | 0,989x | 3,96 | 4782 | 0 |
| DFlash2 Q4_K_M (vocabulario completo) | 477,93 | 2,058x | 1,024x | 3,94 | 4422 | 0 |
| DFlash2 Q4_0-mix (vocabulario completo) | 476,78 | 2,053x | 1,021x | 3,94 | 4480 | 0 |
| DFlash2 Q4_0_D2 (vocabulario completo) | 476,48 | 2,052x | 1,020x | 3,95 | 4612 | 0 |
| DFlash2 Q4_0_D2 + d2t-65K Q4_0 | 486,74 | 2,096x | 1,042x | 3,81 | 4830 | 0 |
| DFlash2 Q4_0_D2 + d2t-98K Q4_0 | 496,46 | 2,138x | 1,063x | 3,92 | 4938 | 0 |
| DFlash2 Q4_0_D2 + d2t-131K Q4_0 | 493,42 | 2,125x | 1,057x | 3,92 | 5048 | 0 |
| DFlash2 Q4_K_M + d2t-98K Q4_0 | 499,10 | 2,150x | 1,069x | 3,92 | 4750 | 0 |
| DFlash2 Q4_0-mix + d2t-98K Q4_0 | 498,94 | 2,149x | 1,068x | 3,92 | 4808 | 0 |

Desglose por categoria del brazo ganador (DFlash2 Q4_K_M + d2t-98K Q4_0):

| Categoria | tok/s ponderado | vs Plain | Long. aceptacion |
|---|---:|---:|---:|
| coding | 548,92 | 2,363x | 4,35 |
| extraction | 598,58 | 2,578x | 4,80 |
| humanities | 390,98 | 1,684x | 3,00 |
| math | 621,92 | 2,680x | 5,01 |
| reasoning | 516,52 | 2,226x | 4,06 |
| roleplay | 461,38 | 1,986x | 3,60 |
| stem | 440,03 | 1,894x | 3,42 |
| writing | 516,85 | 2,228x | 4,10 |

Muestreo no greedy (T=1.0, top_p=0.95, top_k=20, 16 prompts): objetivo solo 231,59 tok/s; borrador greedy 480,60 tok/s (2,075x, 3,77 tokens aceptados); borrador probabilistico 437,07 tok/s (1,887x, 3,40 tokens aceptados).

## Requisitos de hardware

- VRAM pico con Qwen3.5-4B-Q4_K_M como objetivo, el borrador ganador y cache KV q8_0: 4750 MiB (objetivo solo: 3290 MiB; sobrecoste del borrador: 1460 MiB).
- GPU de referencia de las mediciones: una RTX 4090 con -ngl 99 -ngld 99 y flash attention activada.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con el objetivo en Q4_K_M y cache KV cuantizada; en 12 GB o mas hay margen amplio.
- Opciones de despliegue: llama.cpp upstream (llama-server o llama-cli) con --spec-type draft-dflash2, -md para el borrador y --spec-draft-n-max 7. No se documentan integraciones con vLLM, TGI ni Ollama en la informacion disponible.
- Throughput estimado: 499,10 tok/s en RTX 4090 con greedy sobre MT-Bench; 480,60 tok/s en muestreo greedy y 437,07 tok/s en probabilistico.
- Latencia: no disponible de forma explicita; se puede inferir del throughput y de la longitud de aceptacion de 3,92 tokens por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (RTX 4090, tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Qwen3.5-4B-DFlash2-GGUF (d2t-98K, Q4_K_M) | 1.117.680.128 | no disponible (SWA 2048 por capa) | 499,10 (2,150x vs objetivo) | apache-2.0 | GGUF en Hugging Face |
| Anbeeld/Qwen3.5-4B-DFlash-GGUF (DFlash v1, Q4_K_M) | no disponible | no disponible | 466,98 (2,011x vs objetivo) | no disponible | GGUF en Hugging Face |
| SpaceB-Lab/Qwen3.5-4B-DFlash2 (checkpoint original) | no disponible | no disponible | no disponible | no disponible | Hugging Face (formato original) |
| ngram-mod (borrador integrado en llama.cpp) | no aplica | no aplica | 232,30 (1,000x vs objetivo) | no aplica | incluido en llama.cpp |

## Limitaciones y advertencias

- Es un modelo borrador: no debe usarse como modelo de chat o generacion autonomo, sino siempre emparejado con Qwen/Qwen3.5-4B como objetivo.
- Requiere una version de llama.cpp con soporte para --spec-type draft-dflash2; en versiones anteriores el borrador no se carga.
- Los metadatos declaran unicamente ingles; el comportamiento en otros idiomas depende del modelo objetivo y no esta medido aqui.
- El rendimiento depende fuertemente de la categoria: humanities (1,684x) y stem (1,894x) ganan bastante menos que math (2,680x) o extraction (2,578x).
- En muestreo probabilistico la ganancia baja a 1,887x y la aceptacion a 3,40 tokens, frente a 2,075x y 3,77 en greedy.
- La longitud de contexto del borrador no esta documentada; el ejemplo oficial usa -c 4096, por lo que contextos muy largos no estan validados.
- Riesgo de alucinacion: no aplica al borrador en si, ya que la verificacion del objetivo preserva la distribucion de salida; con 0 divergencias greedy de margen amplio en las pruebas publicadas.
- La cuantizacion Q4_0_D2 usa selector y convolucion causal en F16; otras combinaciones de cuantizacion pueden degradar la aceptacion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo objetivo Qwen3.5-4B tiene su propia licencia que debe revisarse por separado.
- El repositorio tiene 0 likes y 1428 descargas en el momento de la consulta; es un artefacto reciente (creado el 2026-12-13) con validacion externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint original del borrador: https://huggingface.co/SpaceB-Lab/Qwen3.5-4B-DFlash2
- GGUF del modelo objetivo: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Borrador DFlash v1 de comparacion: https://huggingface.co/Anbeeld/Qwen3.5-4B-DFlash-GGUF
