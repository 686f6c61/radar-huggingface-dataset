# overbloom/Qwen4-20B-A3B-GGUF

## Resumen

Qwen4-20B-A3B-GGUF es una variante podada y cuantizada del modelo Qwen4-35B-A3B, publicada por el usuario `overbloom` en Hugging Face. No es un modelo oficial de Qwen/Alibaba: se trata de un derivado experimental que reduce el numero de expertos por capa de 256 a 128 mediante poda por popularidad de enrutamiento, partiendo de la fuente cuantizada IQ3_XXS de ISTA-DASLab y generando pesos GGUF listos para `llama.cpp`.

La arquitectura es `qwen4exp` con 41 capas, enrutamiento top-8 sobre 128 expertos por capa y un contexto maximo declarado de 1.048.576 tokens. Conviene aclarar el recuento de parametros: el shard transformer contiene 19,38B y el shard de "engram" compartido 20,48B, lo que suma 39,86B almacenados; por cada token solo se activan unos 3B. El modelo hereda la licencia Apache-2.0 del modelo base.

Su relevancia practica radica en que permite ejecutar un modelo de la familia Qwen4 con un shard principal de 10,74 GB (ambos shards suman 32,5 GB en el repositorio) en una GPU de consumo de 12 GB, con contexto validado experimentalmente a 262.144 tokens. El autor documenta una perdida de calidad modesta frente al 35B (perplejidad +6,5% en un conjunto de codigo y 46/50 frente a 48/50 en una bateria propia) a cambio de un rendimiento notablemente mayor en contexto corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp`, MoE, 41 capas, 128 expertos por capa, enrutamiento top-8, hidden size 2.048 |
| Parametros totales | 39,86B almacenados (19,38B en el shard transformer + 20,48B en el shard de engram compartido); 35.897,9B registrados en los metadatos del Hub |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens maximos declarados; validado localmente a 262.144 tokens (needle 3/3 a ~248k) |
| Tipos de cuantizacion | MoE gate/up `Q3_K_S`, down `Q4_K`, router `F16`; shard de engram en `Q8_0`; resto de tensores copiados de la fuente IQ3_XXS; cuantizacion de KV cache configurable (`q4_0`, `q8_0`) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; la bateria local incluye 10 tareas en italiano) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF dividido en 2 shards (`Qwen4-20B-A3B-00001-of-00002.gguf` de 10,00 GiB y `Qwen4-20B-A3B-00002-of-00002.gguf` de 20,27 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 41 capas. Esta variante no se ha entrenado desde cero: es el resultado de una poda equilibrada de expertos, conservando los 128 expertos mas usados de los 256 originales en cada capa segun su frecuencia de enrutamiento, aplicada sobre la conversion GGUF IQ3_XXS de ISTA-DASLab. Posteriormente se recuantizan selectivamente las matrices gate/up a `Q3_K_S` y las matrices down a `Q4_K`, manteniendo el router en `F16` y dejando sin cambios el resto de tensores.

El modelo incorpora un "engram" compartido (`per_layer_token_embd.weight`, cuantizado en `Q8_0`) que representa 20,48B de los parametros almacenados. Este shard es responsable de que el repositorio ocupe 32,5 GB pese a que el shard transformer principal sea de solo 10,74 GB, y explica el recuento de ~40B que muestra el Hub frente al "20B" del nombre. El autor indica que exige una compilacion reciente de `llama.cpp` con soporte explicito para la arquitectura `qwen4exp`.

No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Las evaluaciones publicadas son mediciones locales del autor, no resultados oficiales de Qwen ni de ISTA-DASLab.

## Capacidades

- Generacion de texto conversacional en modo base (`text-generation`, `conversational`).
- Razonamiento y matematicas: la bateria local del autor incluye 15 tareas de matemáticas con un resultado de 13/15.
- Generacion de codigo: 4/5 en las tareas de codigo de la bateria local y perplejidad medida sobre un conjunto de codigo de 1.936 tokens.
- Instrucciones: 5/5 en las tareas de seguimiento de instrucciones de la bateria local.
- Contexto largo: validado experimentalmente hasta 262.144 tokens con la prueba needle pass 3/3 cerca de 248k.
- Multilenguaje: la bateria local incluye 10 tareas en italiano con resultado 10/10; no se declara lista oficial de idiomas.
- No se declara en la model card soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito. Tampoco se mencionan etiquetas think, decodificacion especulativa ni inferioridad en MTP (el autor indica que la decodificacion especulativa/MTP se desactiva en sus pruebas).

## Casos de uso

- Asistente conversacional en GPU de consumo: con un shard principal de 10,74 GB y ~3B activos por token, el modelo puede servir chats multi-turno en tarjetas de 12 GB como la RTX 3060 empleada por el autor, usando `llama-server` con ventanas de 32k-128k.
- Procesamiento de documentos largos y analisis de codigo a gran escala: la validacion a 262.144 tokens lo hace apto para resumir repositorios, analizar logs extensos o responder preguntas sobre contratos con contexto muy largo sin trocear.
- Servicio autohospedado de bajo coste: la combinacion de cuantizacion agresiva en los expertos y un contexto programable (KV cache en `q4_0` o `q8_0`) reduce los requisitos de memoria frente al 35B original (shard principal 15,54 GB), permitiendo despliegues en una sola maquina de gama media.
- Punto de partida para experimentacion con tecnicas de poda: al documentar claramente la regla de seleccion de expertos y las recuantizaciones aplicadas, sirve de referencia para investigar el equilibrio entre numero de expertos, perplejidad y velocidad en arquitecturas MoE.
- Generacion de codigo asistida en entornos locales: la perplejidad de 2,034 sobre el holdout de codigo (frente a 1,910 del 35B) y 4/5 en tareas de codigo lo hacen util para autocompletado y explicaciones, aunque con mermas de calidad conocidas.
- Benchmarking de infraestructura `llama.cpp`: los numeros de `llama-bench` del autor (pp4096 951 tok/s, tg128 87,7 tok/s) con banderas reproducibles (`--fit-target 1504 -ub 2048 -fa on`) permiten comparar compilaciones y configuraciones de cuantizacion.
- Entornos sin conexion o de investigacion academica: al ser Apache-2.0 y ejecutarse con GGUF en CPU/GPU, encaja en laboratorios con recursos limitados que necesitan un modelo relativamente capaz sin dependencia de API externas.

## Benchmarks y rendimiento

Los datos disponibles son mediciones locales del autor sobre una RTX 3060 de 12 GB (overclock de memoria +1200 MHz), no comparables a MMLU/GPQA/Arena. Se reproducen tal cual.

Comparativa autodeclarada entre el 35B fuente, este 20B y el 24B hermano (misma fuente IQ3_XXS):

| Metrica | Qwen4-35B-A3B (fuente) | Qwen4-20B-A3B (este repo) | Qwen4-24B-A3B (hermano) |
|---|---:|---:|---:|
| Expertos por capa | 256 | 128 (podados) | 160 (podados) |
| Parametros del transformer | 35,90B | 19,38B | 23,51B |
| Cuantizacion de expertos | fuente IQ3_XXS | gate/up Q3_K_S, down Q4_K | gate/up Q4_K_M, down Q5_K |
| Tamano del shard principal | 15,54 GB | 10,74 GB | 15,38 GB |
| Total almacenado (con engram) | 56,38B | 39,86B | 43,99B |
| Perplejidad, holdout de codigo (1.936 tokens) | 1,910 | 2,034 (+6,5%) | 1,935 (+1,3%) |
| Bateria local de cordura /50 | 48/50 | 46/50 | 47/50 |
| Stream 128k en caliente | 17,2 tok/s | 25,1 tok/s | 29,3 tok/s |
| `llama-bench` pp4096 / tg128 | 354 / 24,1 tok/s | 951 / 87,7 tok/s | ~484 / ~25,1 tok/s |
| Contexto de 262.144 tokens | no probado | validado (needle 3/3 a ~248k) | no validado |

Desglose de la bateria local de cordura /50:

| Categoria (tareas) | 35B fuente | 20B (este repo) | 24B hermano |
|---|---:|---:|---:|
| Multiple choice (15) | 15/15 | 14/15 | 15/15 |
| Matematicas (15) | 13/15 | 13/15 | 14/15 |
| Italiano (10) | 10/10 | 10/10 | 9/10 |
| Codigo (5) | 5/5 | 4/5 | 5/5 |
| Seguimiento de instrucciones (5) | 5/5 | 5/5 | 4/5 |
| Total (50) | 48/50 | 46/50 | 47/50 |

El autor indica que las cifras de `llama-bench` del 24B tienen alta dispersion (tres ejecuciones con 17 repeticiones agrupadas) porque su shard principal supera el presupuesto de ~9,6 GiB de la GPU y parte de los expertos se ejecuta desde memoria anfitriona.

## Requisitos de hardware

- VRAM/RAM: el shard principal ocupa 10,00 GiB y el shard de engram 20,27 GiB; con `--fit on --fit-target 512` y mapeo de tensores a memoria anfitriona, el autor ejecuta el modelo en una RTX 3060 de 12 GB con KV cache en `q4_0`, `-ub 2048` y Flash Attention activado.
- Contexto ampliado: 262.144 tokens validados requieren VRAM/RAM combinadas suficientes; el autor advierte que el KV cache `q8_0` a 262k resulto mucho mas lento en su maquina.
- GPU recomendadas: no hay recomendaciones oficiales; la maquina de referencia es una RTX 3060 12 GB. Para el shard de engram (20,27 GiB) sin mapeo a RAM haria falta una GPU de 24 GB o mas, aunque el autor no lo documenta.
- Cabe en GPU de consumo: si, en GPUs de 12 GB con las banderas usadas por el autor; el shard principal (10,00 GiB) es el que condiciona el encaje.
- Opciones de despliegue: `llama.cpp` (uso obligatorio, requiere soporte `qwen4exp` reciente) y `llama-server`. No se confirma soporte en vLLM, TGI ni Ollama.
- Latencia y throughput medidos por el autor en RTX 3060 12 GB: pp4096 951 tok/s y tg128 87,7 tok/s en `llama-bench`; 25,1 tok/s en stream 128k en caliente.
- Parametros de muestreo recomendados: `temperature 1.0`, `top_p 0.95`, `top_k 20`.

## Comparativa con modelos similares

| Modelo | Parametros almacenados | Parametros activos | Contexto | Calidad local | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| Qwen4-35B-A3B (fuente) | 56,38B (GGUF IQ3_XXS citado) | no disponible | no disponible | 48/50; PPL 1,910 | Apache-2.0 | Hugging Face |
| Qwen4-20B-A3B (este repo) | 39,86B | ~3B | 1.048.576 declarado; 262k validado | 46/50; PPL 2,034 | Apache-2.0 | Hugging Face (GGUF) |
| Qwen4-24B-A3B (hermano) | 43,99B | no disponible | no disponible (262k no validado) | 47/50; PPL 1,935 | Apache-2.0 | Hugging Face (GGUF) |

No se dispone de comparativas con otros modelos de la misma categoria fuera de la familia documentada por el autor; los datos de esta tabla proceden de sus mediciones locales.

## Limitaciones y advertencias

- Derivado no oficial: no esta afiliado, respaldado ni publicado por Qwen/Alibaba, y no es un modelo base nuevo sino una poda del 35B.
- Requiere una compilacion reciente de `llama.cpp` con soporte para la arquitectura `qwen4exp`; compilaciones antiguas no cargaran los pesos.
- Calidad inferior al 35B fuente: +6,5% de perplejidad en el holdout de codigo y dos tareas menos en la bateria local (46/50 frente a 48/50).
- Handicap de calidad en codigo y multiple choice frente al 35B (4/5 y 14/15 respectivamente).
- Riesgo de alucinacion no cuantificado; las evaluaciones del autor se limitan a 50 tareas y una muestra de 1.936 tokens, insuficientes para caracterizar seguridad o fidelidad en produccion.
- No se ha probado oficialmente el contexto maximo declarado de 1.048.576 tokens; solo hay validacion experimental a 262.144 tokens y con una unica configuracion de hardware.
- Numeros de rendimiento y calidad obtenidos por un unico evaluador en una RTX 3060 12 GB con overclock de memoria, no replicados de forma independiente.
- No se declara lista oficial de idiomas ni soporte confirmado de tool calling, function calling o modo agentico, pese a las etiquetas de conversacional.
- El repositorio pesa 32,5 GB por el shard de engram; quien espere un modelo de ~10 GB puede pasar por alto que ambos archivos son obligatorios y deben mantenerse juntos con el mismo prefijo.
- Sin datos de sesgo, alineacion o politicas de seguridad en la model card.
- Licencia Apache-2.0 heredada: permite uso comercial, pero el modelo base original debe verificarse por si existen terminos adicionales no reflejados en la card.

## Enlaces

- Repositorio principal: https://huggingface.co/overbloom/Qwen4-20B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente cuantizada IQ3_XXS: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Archivo de checksums: `SHA256SUMS.txt` dentro del repositorio (sin URL propia en la informacion disponible)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
