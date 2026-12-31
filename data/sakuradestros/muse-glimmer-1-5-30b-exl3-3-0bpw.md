# sakuradestros/Muse-Glimmer-1.5-30B-exl3-3.0bpw

## Resumen
Muse-Glimmer-1.5-30B-exl3-3.0bpw es una version cuantizada a 3,0 bits por peso (esquema EXL3, variante H6) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, generada con la herramienta pack-llama y publicada por el usuario sakuradestros (con cuantizacion atribuida a Honkware). El modelo base es un modelo de vision y texto (pipeline image-text-to-text) de unos 30.000 millones de parametros nominales, aunque el checkpoint cuantizado contiene 7.300.811.136 parametros empaquetados en el Hub.

La relevancia de esta ficha es practica: reduce el peso en disco a 14,6 GB y el requisito de VRAM a aproximadamente 9,7 GiB, lo que permite ejecutar un modelo multimodal de 30B en GPUs de gama alta de consumo (24 GB) y en GPUs de datacenter de menor capacidad, usando ExLlamaV3 y decodificacion especulativa con los drafters DFlash-2 del mismo autor. La cuantizacion emplea asignacion de bits sensible a la sensibilidad y un pulido posterior a la cuantizacion, con metricas KL y perplejidad frente a la referencia BF16.

No se dispone de informacion sobre longitud de contexto, idiomas soportados, datos de entrenamiento ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal de vision y texto; pesos cuantizados en formato EXL3) |
| Parametros totales | 7.300.811.136 (parametros de pesos empaquetados en el Hub para la variante de 3,0 bpw); el modelo base se denomina 30B |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bits por peso (variante H6) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cargables con la libreria exllamav3); formato de cuantizacion EXL3 |

## Arquitectura y entrenamiento
La informacion disponible corresponde a una cuantizacion, no a un entrenamiento original. El checkpoint parte de meta-models/Muse-Glimmer-1.5-30B y se comprime a 3,0 bits por peso con el esquema EXL3 de ExLlamaV3, en concreto la variante H6, mediante la herramienta pack-llama. El proceso de cuantizacion se describe como sensible a la sensibilidad de cada capa (asignacion de bits por capa) con un pulido posterior a la cuantizacion (post-quantization polish). Existe ademas una coleccion alternativa de builds EXL3-SC autocalibrados sobre las propias salidas del modelo.

La arquitectura interna del modelo base (tipo de transformers, atencion, capas, dimension de embeddings), el numero de tokens de entrenamiento, la composicion del dataset y si se aplicaron tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada. Tampoco se detalla si el modelo base utiliza decodificacion especulativa nativa; si se documenta que la cuantizacion puede emparejarse con drafters DFlash-2 de Honkware para decodificacion especulativa en ExLlamaV3 1.7.6 o superior.

## Capacidades
- Generacion de texto conversacional en formato multimodal de imagen y texto (pipeline image-text-to-text).
- Procesamiento de imagenes junto con texto de entrada, segun los tags vision e image-text-to-text del repositorio.
- Conversacion multiturno (tag conversational).
- Ejecucion en ExLlamaV3, con soporte para carga de pesos safetensors cuantizados EXL3.
- Compatibilidad con decodificacion especulativa mediante modelos draft DFlash-2 (tamano 1,3 GB para el de 2,8 bpw), con factores de aceptacion tau de 4,13 en modo greedy (100,3 % respecto a BF16) y 3,74 con temperatura 0,6 en los datos publicados.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o funcionamiento en modo thinking: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso
- Asistentes multimodales en local: el modelo procesa imagenes y texto con un peso de 14,6 GB y unos 9,7 GiB de VRAM, lo que permite desplegarlo en una RTX 4090 o GPU equivalente para tareas de descripcion, preguntas sobre imagenes y conversacion multiturno sin depender de la nube.
- Analisis de documentos con imagenes en entornos privados: al ejecutarse localmente con ExLlamaV3, permite procesar capturas, diagramas o imagenes de documentos dentro de una red aislada sin exportar datos a terceros.
- Pruebas de concepto de vision y lenguaje en investigacion: el formato EXL3 a 3,0 bpw reduce el coste de almacenamiento y memoria frente a BF16, lo que facilita iterar sobre prompts y comparar resultados en una estacion de trabajo con una sola GPU.
- Generacion asistida por decodificacion especulativa en produccion de baja latencia: combinado con un drafter DFlash-2 de 1,3 GB en ExLlamaV3 1.7.6 o superior (o TabbyAPI), el modelo acelera la generacion manteniendo un tau greedy de 4,13 tokens aceptados por paso segun los datos del autor.
- Despliegue en GPUs de datacenter con memoria limitada: con unos 9,7 GiB de VRAM para los pesos a 3,0 bpw, cabe en GPUs como A10, L4 (si se ajusta el contexto) o A100/H100 donde se reserva memoria para el servidor de inferencia.
- Evaluacion comparativa de calibraciones: el autor publica metricas de KL y perplejidad para tamano 2,5, 3,0, 3,25, 3,5, 4,0, 4,5, 5,0 y 6,0 bpw, lo que permite seleccionar el punto de equilibrio calidad-memoria para un caso de uso concreto.
- Integracion en prototipos con TabbyAPI: el uso de drafters como parametro draft_model en ExLlamaV3 >= 1.7.6 o TabbyAPI permite exponer el modelo como API compatible con clientes OpenAI en un entorno on-premise.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona metricas de degradacion de la cuantizacion mediante ExLlamaV3 qbench frente a la referencia BF16 (wiki2 de 32x2048 sin plantilla, PPL 6,56; traza multi-dominio self-gen, PPL 1,55):

| Build | Huella | KL wiki2 | PPL wiki2 (delta) | KL self-gen | PPL self-gen (delta) |
|---|---:|---:|---:|---:|---:|
| 2,5 bpw (H6) | 13,1 GB (8,3 GiB VRAM) | 0,0655 | 6,89 (+4,98 %) | 0,1234 | 1,75 (+12,99 %) |
| 3,0 bpw (H6) | 14,6 GB (9,7 GiB VRAM) | 0,0333 | 6,72 (+2,38 %) | 0,0633 | 1,64 (+5,95 %) |
| 3,25 bpw (H6) | 15,4 GB (10,5 GiB VRAM) | 0,0297 | 6,71 (+2,17 %) | 0,0568 | 1,63 (+5,32 %) |
| 3,5 bpw (H8) | 16,5 GB (11,5 GiB VRAM) | 0,0187 | 6,65 (+1,32 %) | 0,0334 | 1,59 (+2,97 %) |
| 4,0 bpw (H8) | 18,1 GB (13,0 GiB VRAM) | 0,0102 | 6,61 (+0,69 %) | 0,0185 | 1,53 (-1,44 %) |
| 4,5 bpw (H6) | 19,3 GB (14,1 GiB VRAM) | 0,0080 | 6,60 (+0,48 %) | 0,0153 | 1,57 (+1,55 %) |
| 5,0 bpw (H6) | 20,9 GB (15,6 GiB VRAM) | 0,0043 | 6,58 (+0,22 %) | 0,0071 | 1,56 (+0,73 %) |
| 6,0 bpw (H6) | 24,1 GB (18,5 GiB VRAM) | 0,0011 | 6,57 (+0,09 %) | 0,0017 | 1,55 (+0,14 %) |

La variante de 3,0 bpw objeto de esta ficha presenta una perdida de perplejidad del 2,38 % en wiki2 y del 5,95 % en self-gen, con una divergencia KL de 0,0333 y 0,0633 respectivamente.

## Requisitos de hardware
- VRAM estimada: 9,7 GiB para los pesos a 3,0 bpw segun el autor; a ello hay que sumar la memoria de la cache KV y de las activaciones, no especificadas en la informacion.
- GPU recomendadas: la ficha no enumera GPU concretas; por huella de memoria (14,6 GB en disco, 9,7 GiB de pesos) el modelo encaja en GPUs de 24 GB o mas, como RTX 3090, RTX 4090, L4, L40S, A10, A100 y H100, siempre que el tamano de contexto elegido no agote la memoria restante.
- Caber en GPU de consumo: si, en tarjetas de 24 GB o superiores; en tarjetas de 16 GB el margen para cache KV y activaciones es muy reducido con los datos disponibles.
- Opciones de despliegue: ExLlamaV3 (libreria exllamav3) y TabbyAPI; no se indica compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Decodificacion especulativa: compatible con drafters DFlash-2 de Honkware (por ejemplo, el de 2,8 bpw con 1,3 GB) en ExLlamaV3 >= 1.7.6 o TabbyAPI, con tau greedy de 4,13 (100,3 % respecto a BF16).
- Latencia y throughput: no disponibles de forma directa; el unico dato de rendimiento es el factor tau de decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-3.0bpw (este) | 7.300.811.136 en el checkpoint cuantizado; base de 30B | No disponible | EXL3 3,0 bpw (H6), safetensors, 14,6 GB | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| Muse-Glimmer-1.5-30B-exl3-2.5bpw | Base de 30B | No disponible | EXL3 2,5 bpw (H6), 13,1 GB | Apache-2.0 | Hugging Face (coleccion Honkware) |
| Muse-Glimmer-1.5-30B-exl3-4.0bpw | Base de 30B | No disponible | EXL3 4,0 bpw (H8), 18,1 GB | Apache-2.0 | Hugging Face (coleccion Honkware) |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B nominales | No disponible | BF16 u original | Apache-2.0 (heredada en la cuantizacion) | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de otros autores ni de resultados de benchmarks que permitan una comparacion de calidad con alternativas.

## Limitaciones y advertencias
- La cuantizacion a 3,0 bpw introduce una degradacion medible: +2,38 % de perplejidad en wiki2 y +5,95 % en self-gen, con KL de 0,0333 y 0,0633 frente a BF16. Para tareas sensibles a la fidelidad puede ser preferible 4,0 bpw o superior.
- No hay datos sobre longitud de contexto maxima; un contexto largo en una GPU de 24 GB puede consumir el margen de memoria disponible tras los 9,7 GiB de pesos.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser un modelo multimodal y conversacional, deben aplicarse las precauciones habituales de verificacion de salidas.
- `inference: false` en la model card y libreria exllamav3: el modelo no se carga con transformers estandar ni con llama.cpp; requiere ExLlamaV3 o TabbyAPI.
- El repositorio registra 0 descargas y 0 likes en la fecha de consulta y el publicador es un usuario individual (sakuradestros), con cuantizacion atribuida a Honkware; conviene verificar la integridad del repo antes de usarlo en produccion.
- La licencia Apache-2.0 se hereda del modelo base; no se especifican restricciones adicionales, pero tampoco se documenta la procedencia del modelo base meta-models/Muse-Glimmer-1.5-30B mas alla de su identificador.
- No hay informacion sobre el hardware minimo real, el rendimiento en contexto largo ni el comportamiento en generacion de codigo o razonamiento.

## Enlaces
- Hugging Face: https://huggingface.co/sakuradestros/Muse-Glimmer-1.5-30B-exl3-3.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- Coleccion de variantes EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Coleccion EXL3-SC (autocalibrados): https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Variantes enlazadas en la model card: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
- Drafter DFlash-2: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
