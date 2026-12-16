# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp

## Resumen

`shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp` es un paquete de pesos cuantizados de la cabeza nativa de prediccion multi-token (MTP, *Multi-Token Prediction*) del modelo `Qwen/Qwen4-35B-A3B`. No es un modelo completo, sino un componente complementario de 373,6 MB que se acopla al checkpoint principal para acelerar la decodificacion mediante *speculative decoding*: el modelo propone varios tokens por paso y el modelo objetivo los verifica en paralelo.

El pack usa una cuantizacion de 3 bits con rotacion y *row-trellis* (`rtr3`) sobre los pesos originales en BF16 de 16 bits (1.717,3 MB), lo que reduce el tamano un factor de 4,6 y un 24 % respecto a una cabeza MTP en GGUF `Q4_K` de 490 MB. Segun las mediciones del autor en una NVIDIA H100 80 GB con el checkpoint objetivo `Qwen4-35B-A3B-LookAtMyQuant-14.0GB`, la aceptacion media es de 3,054 tokens por paso de verificacion (84,6 % en paso 1, 68,4 % en paso 2 y 52,4 % en paso 3), practicamente identica a la de los pesos BF16 sin tocar (3,048), pero con una velocidad de decodificacion de 84,67 tokens/s frente a 63,30 tokens/s en modo sin MTP (1,34x).

Su relevancia radica en que sustituye a los *drafters* externos tipo Eagle-3, que en este mismo escenario degradaban el rendimiento hasta 43,44 tokens/s con profundidad 3. La cabeza MTP nativa aprovecha la propia arquitectura MoE dispersa del modelo base en lugar de ejecutar capas densas adicionales, y el runtime LookAtMyQuant (>= 0.7.0) la carga automaticamente en los tiers completos de Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MTP nativa de un modelo MoE (256 expertos, atencion dispersa) empaquetada con cuantizacion row-trellis rotada de 3 bits (`rtr3`) |
| Parametros totales | No disponible para la cabeza MTP; el modelo base Qwen4-35B-A3B tiene 35B totales |
| Parametros activos | No disponible para la cabeza MTP; el modelo base activa 3B |
| Longitud de contexto | No disponible en la informacion proporcionada (las pruebas incluyen un prompt de 3.127 tokens) |
| Tipos de cuantizacion | `rtr3` (3 bits, row-trellis rotado); se mencionan tambien variantes `rtr2` (273,0 MB) y `rtr4` (474,3 MB) del mismo autor |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Formato propio del runtime LookAtMyQuant (libreria `trellis`), repo de 0,4 GB |
| Modelo base | `Qwen/Qwen4-35B-A3B` |
| Runtime requerido | LookAtMyQuant >= 0.7.0 (CUDA y MLX) |
| Tamano del bundle | 373,6 MB (frente a 1.717,3 MB en BF16 y 490 MB en GGUF Q4_K) |

## Arquitectura y entrenamiento

La cabeza MTP es el modulo nativo de prediccion multi-token que Qwen4 incorpora en su arquitectura MoE para tareas de decodificacion especulativa. A diferencia de un *drafter* independiente como Eagle-3, que ejecuta dos capas decodificadoras densas en cada paso de borrador y depende de una destilacion previa con cache pequena, esta cabeza ejecuta una capa de atencion dispersa y un bloque MoE de 256 expertos, lo que explica su mayor tasa de aceptacion por paso (84,6 % frente al 4,3 % de Eagle-3 en el paso 3).

El trabajo del autor consiste en comprimir esos pesos de 16 bits BF16 a 3 bits mediante una transformacion row-trellis con rotacion (`rtr3`), preservando la fidelidad numerica suficiente para mantener la aceptacion en 3,054 tokens por paso de verificacion. No se documenta en la informacion disponible si hubo reentrenamiento, calibracion o ajuste fino; el proceso parece ser exclusivamente de cuantizacion post-entrenamiento. La integracion con el runtime LookAtMyQuant se realiza via `manifest.json["mtp_repo"]`, que activa la carga automatica en los tiers completos de Qwen4 (11,8 GB, 14,0 GB, 18,6 GB y sus ediciones `-FullTable`), mientras que los splits de streaming en disco requieren la bandera `--mtp`.

## Capacidades

- Aceleracion de decodificacion mediante *speculative decoding* con verificacion paralela de hasta 3-4 tokens por paso.
- Compatibilidad con decodificacion voraz (`--temp 0`) y con muestreo por rechazo sin perdida (Leviathan-Chen) a `temp=1.0, top_p=0.95, top_k=20`.
- Funciona como complemento de un modelo base con capacidad de razonamiento, codigo y matematicas, heredando las capacidades de `Qwen4-35B-A3B` (no se detallan en la informacion disponible).
- Soporte de dos backends: NVIDIA CUDA y Apple Silicon via MLX.
- Ajuste de profundidad de borrador configurable (1, 3 o 4 tokens; 3 por defecto).
- Posibilidad de desactivar la cabeza MTP con `--no-mtp`.
- No se documentan capacidades de tool calling, vision, audio ni agentes en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de baja latencia en produccion: desplegar `Qwen4-35B-A3B-LookAtMyQuant-14.0GB` con la cabeza MTP activada eleva el rendimiento de 63,30 a 84,67 tokens/s en H100, lo que reduce el coste por token en cargas interactivas de chat o autocompletado.
- Razonamiento matematico interactivo: el modelo base resuelve problemas paso a paso y la cabeza MTP acelera la generacion de cadenas de razonamiento largas, donde la aceptacion de 3,054 tokens por paso compensa el coste de verificacion.
- Generacion de codigo en pipelines de CI/CD: al reducir la latencia de decodificacion un 34 %, resulta viable usar el modelo para revision de codigo, generacion de tests o explicaciones de diffs en herramientas de desarrollo.
- Despliegue en estaciones de trabajo con Apple Silicon: el runtime MLX permite ejecutar el mismo bundle en Mac con memoria unificada, usando la cabeza MTP para mantener velocidad aceptable sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el repo sirve como referencia reproducible para comparar `rtr2`, `rtr3`, `rtr4` y BF16 en terminos de aceptacion, velocidad y memoria pico (15,60-15,80 GB frente a 16,98 GB en BF16).
- Integracion en entornos con presupuesto de VRAM ajustado: la cabeza de 373,6 MB ocupa un 78 % menos que la version BF16 y permite mantener la aceleracion especulativa en GPUs de 16 GB junto al checkpoint objetivo de 14,0 GB.
- Investigacion sobre decodificacion especulativa: los datos publicados (aceptacion por paso, throughput, memoria pico) permiten validar el comportamiento de cabezas MTP nativas frente a drafters externos en distintos regimenes de muestreo.

## Benchmarks y rendimiento

Mediciones del autor en una NVIDIA H100 80 GB con `Qwen4-35B-A3B-LookAtMyQuant-14.0GB`, `lookatmyquant v0.7.0`, seis prompts retenidos (matematicas, iteradores de Python, logica, geometria, revision de codigo y un ledger de atencion comprimida de 3.127 tokens), 256 tokens por prompt, 1.536 tokens por brazo, decodificacion voraz:

| Brazo especulativo | Tamano (MB) | Profundidad | Acept. paso 1 | Acept. paso 2 | Acept. paso 3 | Tokens/paso | Velocidad (tok/s) | Aceleracion | Memoria pico (GB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sin MTP (`--no-mtp`) | 0,0 | 0 | - | - | - | 1,000 | 63,30 | 1,00x | 14,89 |
| Eagle-3 4-bit | 51,9 | 1 | 43,0 % | - | - | 1,430 | 59,44 | 0,94x | 15,48 |
| Eagle-3 4-bit | 51,9 | 3 | 37,7 % | 16,1 % | 4,3 % | 1,581 | 43,44 | 0,69x | 15,45 |
| MTP nativa BF16 | 1.717,3 | 3 | 83,4 % | 68,3 % | 53,1 % | 3,048 | 70,64 | 1,12x | 16,98 |
| MTP nativa `rtr2` | 273,0 | 3 | 82,6 % | 65,8 % | 53,0 % | 3,014 | 84,47 | 1,33x | 15,60 |
| MTP nativa `rtr3` (este repo) | 373,6 | 1 | 87,0 % | - | - | 1,870 | 86,94 | 1,37x | 15,70 |
| MTP nativa `rtr3` (este repo) | 373,6 | 3 | 84,6 % | 68,4 % | 52,4 % | 3,054 | 84,67 | 1,34x | 15,70 |
| MTP nativa `rtr3` (este repo) | 373,6 | 4 | 83,3 % | 67,6 % | 53,2 % | 3,459 | 73,13 | 1,16x | 15,70 |
| MTP nativa `rtr4` | 474,3 | 3 | 83,6 % | 68,4 % | 53,0 % | 3,050 | 82,53 | 1,30x | 15,80 |

Verificacion limpia desde los pesos publicados en Hugging Face (3 prompts de razonamiento, objetivo de 14,0 GB):

| Modo de muestreo | Sin MTP (tok/s) | Con MTP `rtr3` (tok/s) | Aceleracion | Acept. paso 1 | Acept. paso 2 | Acept. paso 3 | Tokens/paso | Memoria pico (GB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Voraz (`temp=0`) | 63,88 | 74,66 | 1,17x | 82,1 % | 64,1 % | 46,2 % | 2,923 | 15,64 |
| Muestreo por defecto (`temp=1.0, top_p=0.95, top_k=20`) | 63,52 | 69,51 | 1,09x | 80,2 % | 61,6 % | 47,2 % | 2,890 | 15,61 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores miden exclusivamente rendimiento de decodificacion.

## Requisitos de hardware

- VRAM estimada: 15,70 GB de memoria pico en GPU para el conjunto objetivo de 14,0 GB mas la cabeza MTP `rtr3` (frente a 14,89 GB sin MTP y 16,98 GB con la cabeza BF16).
- GPU recomendadas: NVIDIA H100 80 GB es la plataforma de referencia medida; cualquier GPU con al menos 16 GB de VRAM y soporte CUDA deberia poder ejecutar el bundle de 14,0 GB con la cabeza MTP.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4080/4090 de 16-24 GB), siempre que se use el tier de 14,0 GB o inferior; no se proporcionan mediciones en estas GPU.
- Opciones de despliegue: runtime propietario LookAtMyQuant >= 0.7.0 con backend CUDA (`lookatmyquant[cuda]`) o MLX en Apple Silicon; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 84,67 tokens/s en H100 con profundidad 3 en decodificacion voraz; 69,51 tokens/s con muestreo por defecto; 86,94 tokens/s con profundidad 1.
- Los splits de streaming en disco (3,5-17,1 GB y 5,3-17,5 GB) requieren `--mtp` explicito y estan pensados para entornos con RAM limitada.

## Comparativa con modelos similares

| Modelo / componente | Parametros | Contexto | Rendimiento (tok/s en H100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MTP nativa `rtr3` (este repo) | Cabeza de 373,6 MB sobre Qwen4-35B-A3B | No disponible | 84,67 (prof. 3, voraz) | No disponible | Hugging Face, runtime LookAtMyQuant |
| MTP nativa BF16 | Cabeza de 1.717,3 MB | No disponible | 70,64 (prof. 3, voraz) | No disponible | Hugging Face |
| Eagle-3 4-bit drafter | Cabeza de 51,9 MB | No disponible | 43,44 (prof. 3) / 59,44 (prof. 1) | No disponible | Referenciado en la model card |
| MTP nativa `rtr2` | Cabeza de 273,0 MB | No disponible | 84,47 (prof. 3) | No disponible | Hugging Face |
| MTP nativa `rtr4` | Cabeza de 474,3 MB | No disponible | 82,53 (prof. 3) | No disponible | Hugging Face |

La comparativa se limita a variantes de la misma cabeza MTP y al drafter Eagle-3 citado por el autor; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un componente auxiliar, no un modelo autonomo: requiere el checkpoint objetivo `Qwen4-35B-A3B-LookAtMyQuant-14.0GB` (o un tier equivalente) y el runtime LookAtMyQuant >= 0.7.0; no funciona con vLLM, llama.cpp ni Ollama.
- La licencia no esta declarada en la informacion disponible, por lo que no puede confirmarse el uso comercial; debe verificarse en el repositorio antes de desplegar en produccion.
- Solo se declara soporte de ingles (`en`); el comportamiento en otros idiomas no esta documentado.
- Las mediciones de rendimiento provienen de una unica plataforma (H100 80 GB) y seis prompts; no hay datos en GPU de consumo ni en otros modelos de la familia Qwen4.
- La aceleracion depende del regimen de muestreo: 1,34x en voraz frente a 1,09x con muestreo por defecto, y con profundidad 4 el rendimiento cae a 73,13 tokens/s (1,16x).
- El autor reporta que los *drafters* externos como Eagle-3 pueden degradar el rendimiento por debajo del modo sin especulacion (0,69x), por lo que mezclar cabezas no verificadas con este pack es arriesgado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; heredados del modelo base `Qwen4-35B-A3B`.
- El repo es de 0,4 GB pero el bundle MTP ocupa 373,6 MB; el resto del checkpoint debe descargarse por separado.
- No se documenta si la cuantizacion `rtr3` introduce degradacion en tareas distintas de las seis prompts evaluadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Checkpoint objetivo asociado: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
