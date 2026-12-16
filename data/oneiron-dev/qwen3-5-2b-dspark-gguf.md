# oneiron-dev/Qwen3.5-2B-DSpark-GGUF

## Resumen

Qwen3.5-2B-DSpark-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por oneiron-dev y derivado de rasyosef/Qwen3.5-2B-DSpark-v2, que a su vez parte de Qwen/Qwen3.5-2B. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que un modelo objetivo Qwen3.5-2B verifica en una sola pasada, acelerando la inferencia en llama.cpp sin alterar la distribucion de salida.

El artefacto se distribuye en formato GGUF y cubre un rango amplio de cuantizaciones: BF16 sin perdida, Q8_0, Q4_K_M, Q4_K_S, Q4_0 y Q3_K_M en el cuerpo, combinadas con cabezas de salida de 32.000 filas en Q4_0, Q4_K, Q6_K y Q8_0. La arquitectura del borrador incorpora block_size=8, cuatro capas de ventana deslizante de 2048 tokens, un vocabulario d2t nativo de 32.000 tokens, una cabeza Markov de rango 256 y una cabeza de confianza.

Su relevancia es practica: permite levantar el throughput de un Qwen3.5-2B cuantizado de 422,45 a 662,14 tok/s (1,567x) en una RTX 4090 con llama.cpp upstream, con una longitud de aceptacion en vivo de 3,00 tokens por paso y 3.128 MiB de VRAM pico. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques especulativos (block_size=8), 4 capas de ventana deslizante de 2048 tokens, cabeza Markov de rango 256 y cabeza de confianza; modelo borrador para decodificacion especulativa |
| Parametros totales | 347.068.929 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor propio del borrador; las capas de ventana deslizante operan con ventana 2048; el ejemplo de despliegue usa -c 4096 sobre el modelo objetivo |
| Tipos de cuantizacion | Cuerpo: BF16 (sin perdida), Q8_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_M. Cabeza output.weight de 32.000 filas: Q4_0, Q4_K, Q6_K, Q8_0. markov_w1.weight en F16, con una variante compacta en Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo disenado para el motor llama.cpp upstream, que debe soportar el tipo de arquitectura qwen35 y el flag --spec-type draft-dspark. Su estructura combina bloques de 8 tokens propuestos por paso, cuatro capas con atencion de ventana deslizante de 2048 tokens, un diccionario d2t de 32.000 tokens que mapea el vocabulario reducido del borrador al vocabulario completo del objetivo (248.320 tokens), una cabeza Markov de rango 256 para modelar dependencias locales entre tokens propuestos y una cabeza de confianza que decide cuando detener la propuesta. El peso markov_w1.weight se mantiene en F16 en lugar de cuantizarse, y existe una variante con lookup compacto en Q8_0.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta el proceso de conversion: el borrador se convirtio directamente desde los safetensors BF16 de rasyosef/Qwen3.5-2B-DSpark-v2, que no publicaba builds GGUF oficiales, generando un GGUF BF16 sin perdida y las variantes cuantizadas. La innovacion tecnica principal es la combinacion de vocabulario d2t reducido, cabeza Markov y cabeza de confianza para maximizar la longitud de aceptacion (3,00 tokens por paso en el mejor caso) manteniendo cero divergencias greedy de margen amplio.

## Capacidades

- Generacion de texto como borrador especulativo: propone hasta 5 tokens candidatos por paso (--spec-draft-n-max 5) que el modelo objetivo verifica en una sola pasada.
- Verificacion sin perdida: el modelo objetivo Qwen3.5-2B valida cada propuesta contra su vocabulario completo de 248.320 tokens, por lo que la salida final no se degrada respecto a la decodificacion sin borrador.
- Integracion con llama.cpp: se carga con el flag -md junto al GGUF objetivo y --spec-type draft-dspark, sin parches al motor ni cambios en el cliente.
- Soporte de conversacion y modo chat mediante --jinja en llama-server.
- Aceleracion variable segun categoria: mayores ganancias en matematicas (2,115x) y extraccion (1,829x), menores en humanidades (1,272x) y roleplay (1,310x).
- Funcionamiento con muestreo no greedy (T=1.0, top_p=0.95, top_k=20), donde mantiene 1,386x de aceleracion y 2,64 tokens aceptados por paso.
- No dispone de capacidades propias de vision, audio, tool calling ni razonamiento multi-paso: esas funciones pertenecen al modelo objetivo Qwen3.5-2B, no al borrador.

## Casos de uso

- Servicio de chat de baja latencia en produccion: desplegar llama-server con el objetivo Qwen3.5-2B-Q4_K_M y este borrador reduce el tiempo por token en un 36,2% en greedy (422,45 a 662,14 tok/s en RTX 4090), lo que se traduce directamente en menor latencia percibida en conversaciones multi-turno.
- Generacion de codigo asistida: en la categoria coding el borrador alcanza 683,85 tok/s (1,620x) con 3,12 tokens aceptados por paso, adecuado para autocompletado en IDE o pipelines de CI/CD que generen parches y tests.
- Resolucion de problemas matematicos y razonamiento: las categorias math (894,20 tok/s, 2,115x) y reasoning (706,26 tok/s, 1,673x) son donde el borrador rinde mas, por lo que resulta idoneo para servicios de tutoring o validacion de ejercicios con alto volumen de generacion.
- Extraccion estructurada de informacion: con 773,02 tok/s (1,829x) y 3,58 tokens aceptados por paso en la categoria extraction, es util en pipelines de parseo de documentos y normalizacion de datos.
- Despliegue en GPU de consumo: el conjunto objetivo mas borrador con cache KV q8_0 consume 3.128 MiB de VRAM pico, por lo que cabe en tarjetas de 8 GB o superiores y permite servir el modelo en estaciones de trabajo o portatiles con GPU dedicada.
- Evaluacion comparativa de tecnicas de aceleracion: al incluir variantes BF16, Q8_0, Q4_K_M, Q4_K_S, Q4_0 y Q3_K_M con distintas cabezas de salida, sirve como banco de pruebas reproducible para medir el compromiso entre cuantizacion, VRAM y throughput.
- Reduccion de coste en inferencia por lotes: el aumento de 1,567x en throughput equivale a procesar aproximadamente un 57% mas de tokens por unidad de tiempo con el mismo hardware, lo que reduce el coste por token en tareas de generacion masiva.

## Benchmarks y rendimiento

Evaluacion en MT-Bench held-out (80 prompts sin tocar, 8 categorias balanceadas, decodificacion greedy, un solo usuario, cache KV q8_0, RTX 4090, llama.cpp upstream, ejecucion NE-484-qwen35-2b-dspark-v2-eval-r1). Ajustes del borrador: --spec-draft-n-max 5 --spec-draft-p-min 0, seleccionados en un conjunto de desarrollo sintetico disjunto de 8 prompts.

| Arm | Weighted tok/s | vs Plain (IC bootstrap) | vs Official v1 Q8_0 | vs ngram-mod | Live acc. len | Peak VRAM (MiB) | Large-margin div |
|---|---:|---:|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 422,45 | baseline | — | — | — | — | — |
| ngram-mod | 417,87 | 0,989x | — | baseline | — | — | — |
| Official DSpark v1 Q8_0 (rasyosef/Qwen3.5-2B-DSpark-GGUF) | 612,83 | 1,451x | baseline | — | 2,85 | 3348 | — |
| DSpark v2 Q4_0_DS2 + Q4_0 32K head | 662,14 | 1,567x [1,497; 1,645] | 1,081x | 1,585x | 3,00 | 3128 | 0 |
| DSpark v2 Q4_K_S_DS2 + Q4_0 32K head | 659,44 | 1,561x [1,490; 1,639] | 1,076x | 1,578x | 3,00 | 3130 | 0 |
| DSpark v2 Q4_K_M_DS2 + Q4_0 32K head | 655,42 | 1,552x [1,481; 1,628] | 1,069x | 1,569x | 3,01 | 3136 | 0 |
| DSpark v2 Q3_K_M_DS2 + Q4_0 32K head | 655,53 | 1,552x [1,481; 1,628] | 1,070x | 1,569x | 3,00 | 3110 | 0 |
| DSpark v2 Q4_K_S + Q8_0 markov_w1 + Q4_0 32K head | 658,08 | 1,558x [1,488; 1,635] | 1,074x | 1,575x | 3,00 | 3072 | 0 |
| DSpark v2 Q4_K_S_DS2 + Q4_K 32K head | 660,18 | 1,563x [1,493; 1,638] | 1,077x | 1,580x | 3,02 | 3130 | 0 |
| DSpark v2 Q4_K_S_DS2 (Q6_K 32K head) | 659,83 | 1,562x [1,502; 1,627] | 1,077x | 1,579x | 2,89 | 3144 | 0 |
| DSpark v2 Q4_K_M_DS2 (Q6_K 32K head) | 660,32 | 1,563x [1,502; 1,629] | 1,077x | 1,580x | 2,90 | 3150 | 0 |
| DSpark v2 Q8_0_DS2 (Q8_0 32K head, F16 markov_w1) | 645,00 | 1,527x [1,466; 1,592] | 1,052x | 1,544x | 2,90 | 3262 | 0 |
| DSpark v2 BF16 (lossless) | 606,87 | 1,437x [1,379; 1,499] | 0,990x | 1,452x | 2,90 | 3528 | 0 |

Desglose por categoria para DSpark v2 Q4_0_DS2 + Q4_0 32K head:

| Categoria | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 683,85 | 1,620x | 3,12 |
| extraction | 773,02 | 1,829x | 3,58 |
| humanities | 537,25 | 1,272x | 2,38 |
| math | 894,20 | 2,115x | 4,25 |
| reasoning | 706,26 | 1,673x | 3,23 |
| roleplay | 553,56 | 1,310x | 2,46 |
| stem | 609,22 | 1,443x | 2,73 |
| writing | 705,68 | 1,668x | 3,24 |

Muestreo no greedy (T=1.0, top_p=0.95, top_k=20, 16 prompts): objetivo plano 422,58 tok/s; borrador ganador 585,82 tok/s (1,386x, 2,64 tokens aceptados por paso). VRAM pico con objetivo Qwen3.5-2B-Q4_K_M, borrador ganador y cache KV q8_0: 3.128 MiB (solo objetivo: 1.812 MiB; sobrecoste del borrador: 1.316 MiB).

## Requisitos de hardware

- VRAM estimada: 3.128 MiB pico con objetivo Qwen3.5-2B-Q4_K_M, borrador Q4_0_DS2-hq4 y cache KV q8_0; el objetivo solo consume 1.812 MiB y el borrador anade 1.316 MiB. Las variantes Q8_0 y BF16 del borrador elevan el pico a 3.262 y 3.528 MiB respectivamente.
- GPU recomendadas: RTX 4090 (medicion de referencia); cualquier GPU con al menos 4 GB de VRAM libre para la configuracion Q4_0_DS2 y 4 GB o mas para BF16.
- GPU de consumo: si, cabe en tarjetas de 8 GB o superiores (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070, RTX 4080, RTX 4090). No se han publicado mediciones en GPU AMD o Apple Silicon.
- Opciones de despliegue: llama.cpp upstream con soporte qwen35 y --spec-type draft-dspark (llama-server o llama-cli); se carga el borrador con -md junto al GGUF objetivo. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: 662,14 tok/s en greedy y 585,82 tok/s con muestreo T=1.0 sobre RTX 4090 con objetivo Q4_K_M; el baseline sin borrador es 422,45 y 422,58 tok/s respectivamente.
- Flags de despliegue de referencia: -ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dspark --spec-draft-n-max 5 --spec-draft-p-min 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tok/s, RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Qwen3.5-2B-DSpark-GGUF (Q4_0_DS2-hq4) | 347.068.929 | ventana deslizante 2048 en 4 capas; despliegue de ejemplo con -c 4096 | 662,14 (1,567x sobre plano) | apache-2.0 | GGUF en Hugging Face, 1.273 descargas |
| rasyosef/Qwen3.5-2B-DSpark-GGUF (v1 Q8_0) | no disponible | no disponible | 612,83 (1,451x sobre plano) | apache-2.0 (heredada del base) | GGUF oficial v1 |
| ngram-mod (borrador n-gramas de llama.cpp) | no aplica (sin pesos) | no disponible | 417,87 (0,989x sobre plano) | incluido en llama.cpp | integrado en llama.cpp |
| Sin borrador (Qwen3.5-2B-Q4_K_M plano) | no disponible | no disponible | 422,45 | apache-2.0 | GGUF en unsloth/Qwen3.5-2B-GGUF |

El borrador v2 supera al v1 oficial en un 8,1% de throughput y reduce el pico de VRAM en 220 MiB (3.128 frente a 3.348 MiB), ademas de mejorar la longitud de aceptacion de 2,85 a 3,00 tokens por paso. Frente al borrador n-gramas integrado en llama.cpp, la mejora es de 1,585x.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar texto por si solo; requiere un GGUF objetivo Qwen3.5-2B cargado con -md y un llama.cpp que soporte qwen35 y --spec-type draft-dspark.
- Idioma: la model card declara unicamente en; no hay datos de rendimiento en castellano ni en otros idiomas.
- Dependencia de version: el soporte de qwen35 y draft-dspark solo existe en llama.cpp upstream; versiones antiguas o forks sin esos cambios no cargaran el borrador.
- Las mediciones se han realizado exclusivamente en una RTX 4090 con objetivo Q4_K_M y cache KV q8_0; el rendimiento en otras GPU, otros objetivos o con cache KV f16 no esta documentado.
- La aceleracion depende de la categoria: en humanidades (1,272x) y roleplay (1,310x) la ganancia es notablemente menor que en matematicas (2,115x) o extraccion (1,829x).
- Con muestreo no greedy la ganancia baja de 1,567x a 1,386x, por lo que las cifras greedy no deben extrapolarse a configuraciones de produccion con temperatura alta.
- El sobrecoste de VRAM del borrador es de 1.316 MiB; en GPU con poca memoria hay que reducir el contexto o la cuantizacion del objetivo.
- La cuantizacion del borrador es agresiva (hasta Q3_K_M); aunque el benchmark reporta cero divergencias greedy de margen amplio, no se han publicado evaluaciones de calidad mas alla de MT-Bench 80.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-2B y el borrador v1 de rasyosef tienen sus propios terminos que deben verificarse antes de redistribuir.
- El repositorio tiene 0 likes y 1.273 descargas en el momento de la consulta; es un artefacto reciente (creado el 2026-12-13) sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DSpark-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Borrador v2 de origen (safetensors BF16): https://huggingface.co/rasyosef/Qwen3.5-2B-DSpark-v2
- Borrador v1 oficial en GGUF: https://huggingface.co/rasyosef/Qwen3.5-2B-DSpark-GGUF
- GGUF objetivo de referencia usado en el ejemplo: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- llama.cpp (motor requerido): https://github.com/ggml-org/llama.cpp
