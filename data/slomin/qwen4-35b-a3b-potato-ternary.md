# Slomin/Qwen4-35B-A3B-Potato-Ternary

## Resumen

Qwen4-35B-A3B-Potato-Ternary es una cuantizacion ternaria (1,58 bits por peso) del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario Slomin en formato GGUF. Cada peso de experto se representa como -1, 0 o +1 multiplicado por una escala, lo que reduce el modelo a 8,5 GB (7,95 GiB) frente a los 59,1 GB de la version completa en 8 bits. El repositorio pesa 12,7 GB en total porque incluye una tabla de n-gramas de 4,2 GB que se lee de disco bajo demanda.

El modelo resuelve un problema de despliegue: ejecutar un MoE de 35.000 millones de parametros activos de 3.000 millones en GPU de consumo o incluso en CPU. Segun la model card, en una RTX 3090 limitada a 280 W alcanza 117 tokens/s en decodificacion con 11,3 GB de VRAM, y en un Ryzen 9 5900X sin GPU llega a 15 tokens/s. La perdida de calidad medida frente al modelo completo es moderada en tareas de razonamiento y matemáticas, pero apreciable en MMLU-Pro con modo de razonamiento activado.

La ficha corresponde a la version v0.1, con licencia Apache-2.0 y soporte opcional de vision mediante un archivo mmproj separado de 265 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B, cuantizada en ternario |
| Parametros totales | 55.518.065.792 (metadatos del Hub); 32,2 B en pesos de experto segun la model card |
| Parametros activos | 3 B (denominacion A3B del modelo base) |
| Longitud de contexto | 98.304 tokens en el ejemplo de despliegue (`-c 98304`) |
| Tipos de cuantizacion | Ternaria 1,58 bits (pesos de experto); mmproj en Q4_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de 12,7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 55,5 B de parametros totales con 3 B activos por token. Esta version no es un reentrenamiento, sino una cuantizacion post-entrenamiento en la que cada peso de experto se aproxima a un valor ternario (-1, 0, +1) multiplicado por un factor de escala, con una media de 1,69 bits por peso en los 32,2 B de pesos de experto. El resto de componentes (embeddings, atencion, capas no expertas) no se detalla en la model card.

La model card no documenta el proceso de calibracion ni los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO). Como innovacion practica, el autor incluye una tabla de n-gramas de 4,2 GB que se carga desde disco bajo demanda y permite acelerar la decodificacion, ademas de un archivo mmproj opcional con el codificador de vision del modelo completo cuantizado a 4 bits (no ternario). El despliegue requiere una build de llama.cpp con los tipos de tensor ternarios especificos de este archivo.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas, con modo de razonamiento opcional (etiquetas think) activable mediante `--reasoning-format auto`.
- Llamada a herramientas (tool calling / function calling), evaluada con BFCL v4.
- Capacidad multimodal opcional: acepta imagenes si se carga el archivo `mmproj-Qwen4-35B-A3B-Potato-Ternary-Q4_0.gguf` (265 MB). Sin el, solo procesa texto.
- Lectura de texto y graficos en imagenes: segun la model card, funciona peor que el modelo completo en esta tarea.
- Servidor compatible con la API de llama.cpp (`llama-server`) con soporte de multiples slots (`-np 8`).

## Casos de uso

- Despliegue local en GPU de consumo: con 11,3 GB de VRAM en una RTX 3090 y 8 slots de 12.288 tokens, el modelo permite servir un MoE de 35 B en hardware de gama alta para consumidor, algo inviable con la version en 8 bits (59,1 GB).
- Inferencia en CPU sin GPU: en un Ryzen 9 5900X con 6-8 GB de RAM alcanza 15 tokens/s en decodificacion y 43 tokens/s en prompt, adecuado para prototipos, entornos de desarrollo o estaciones de trabajo sin acelerador.
- Atencion al cliente multilingue (ingles y chino): con 98.304 tokens de contexto y multiples slots simultaneos, puede gestionar conversaciones multi-turno largas con historial extenso y 8 peticiones concurrentes a 200-260 tokens/s en una RTX 3090.
- Asistente de codigo con tool calling: la puntuacion de 73,3 % en BFCL v4 (frente a 75,6 % del modelo completo) lo hace util para agentes que invocan funciones en pipelines internos donde el ahorro de memoria prima sobre la precision maxima.
- Analisis de documentos con imagenes: cargando el mmproj, puede describir el contenido de imagenes y extraer informacion visual basica en flujos de clasificacion o resumen, aunque la lectura de texto y graficos es menos fiable que en el modelo completo.
- Razonamiento matematico en entornos con recursos limitados: 94,8 % en GSM8K sin modo de razonamiento y 95,2 % con el activado, cercano al 96,7 % / 97,2 % del modelo completo, por lo que es adecuado para tutoria o resolucion de problemas aritmeticos en local.
- Evaluacion y experimentacion con cuantizacion ternaria: util para investigadores que quieran medir el impacto de 1,58 bits en un MoE grande con la divergencia KL reportada (0,42 frente al modelo completo en wikitext-2).

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados con la version 8 bits (FP8) de Qwen4-35B-A3B:

| Test | Este modelo | Modelo completo |
|---|---|---|
| MMLU-Pro, 2.000 preguntas | 62,1 % | 70,7 % |
| GSM8K, 1.319 preguntas | 94,8 % | 96,7 % |
| MMLU-Pro, razonamiento activado, 500 preguntas | 65,6 % | 81,0 % |
| GSM8K, razonamiento activado, 250 preguntas | 95,2 % | 97,2 % |
| Tool calls (BFCL v4, un turno, 2.351 items) | 73,3 % | 75,6 % |

Divergencia KL frente a las probabilidades del siguiente token del modelo completo (wikitext-2): 0,42; coincide en el token mas probable el 74,8 % de las veces.

Rendimiento medido:

| Maquina | Prompt | Decodificacion | Memoria |
|---|---|---|---|
| RTX 3090 limitada a 280 W | 3.150 tokens/s | 117 tokens/s | 11,3 GB VRAM con 8 slots de 12.288 tokens |
| RTX 3090, 8 peticiones simultaneas | no disponible | 200-260 tokens/s en total | no disponible |
| Ryzen 9 5900X, sin GPU | 43 tokens/s | 15 tokens/s | 6-8 GB RAM |

## Requisitos de hardware

- VRAM estimada: 11,3 GB en una RTX 3090 con 8 slots de 12.288 tokens; el modelo en si ocupa 8,5 GB y la tabla de n-gramas (4,2 GB) se lee de disco bajo demanda.
- GPU recomendadas: RTX 3090 (datos medidos); tarjetas con al menos 12 GB de VRAM deberian ser suficientes, aunque no hay mediciones publicadas en otras.
- Cabe en GPU de consumo: si, segun la medicion en RTX 3090.
- Opcion sin GPU: Ryzen 9 5900X con 6-8 GB de RAM a 15 tokens/s.
- Despliegue: llama.cpp con soporte de los tipos de tensor ternarios de este archivo; ejemplo oficial con `llama-server -m Qwen4-35B-A3B-Potato-Ternary.gguf -ngl 99 -fa on -ot per_layer_token_embd=CPU --lazy-mode on -c 98304 -np 8 --jinja --reasoning-format auto`.
- Vision: anadir `--mmproj mmproj-Qwen4-35B-A3B-Potato-Ternary-Q4_0.gguf` (265 MB).
- Muestreo recomendado: sin razonamiento, temperatura 0,7 / top-p 0,8 / top-k 20 / presence penalty 1,5; con razonamiento, 1,0 / 0,95 / 20 / 0.
- Latencia y throughput: 117 tokens/s en decodificacion y 3.150 tokens/s en prompt en RTX 3090; 15 y 43 tokens/s respectivamente en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Potato-Ternary (este) | 55,5 B totales / 3 B activos, 1,58 bits | 98.304 | 62,1 % (70,7 % con razonamiento) | Apache-2.0 | GGUF |
| Qwen4-35B-A3B (8 bits, FP8) | 55,5 B totales / 3 B activos | no disponible | 70,7 % (81,0 % con razonamiento) | Apache-2.0 | no disponible |
| Alternativas ternarias de otros MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo completo en 8 bits ocupa 59,1 GB frente a los 8,5 GB de esta version, pero conserva entre 8,6 y 15,4 puntos mas en MMLU-Pro segun el modo de razonamiento. No se dispone de datos de benchmarks de otras cuantizaciones ternarias comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad notable en razonamiento: MMLU-Pro cae de 70,7 % a 62,1 % sin razonamiento y de 81,0 % a 65,6 % con razonamiento activado.
- La coincidencia con el token mas probable del modelo completo es del 74,8 %, con divergencia KL de 0,42; implica mayor riesgo de alucinacion y deriva en generaciones largas.
- Idiomas limitados a ingles y chino; no hay datos de rendimiento en castellano.
- La lectura de texto y graficos en imagenes es peor que en el modelo completo, segun la propia model card.
- Requiere una build especifica de llama.cpp con los tipos de tensor ternarios de este archivo; no funciona con versiones estandar.
- La tabla de n-gramas de 4,2 GB se lee de disco bajo demanda, lo que puede introducir latencia dependiente del almacenamiento.
- Version v0.1: el autor indica que los numeros de vision estan pendientes ("Numbers will follow").
- Licencia Apache-2.0, sin restricciones conocidas para uso comercial, pero hereda las condiciones del modelo base Qwen4-35B-A3B.
- No se documentan sesgos conocidos ni el proceso de calibracion de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Slomin/Qwen4-35B-A3B-Potato-Ternary
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Banner: https://huggingface.co/Slomin/Qwen4-35B-A3B-Potato-Ternary/resolve/main/Qwen4-35B-A3B-Potato-Ternary-header.jpg
