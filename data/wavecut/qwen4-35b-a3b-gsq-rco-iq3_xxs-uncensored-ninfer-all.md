# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer.all

## Resumen

Este repositorio contiene una cuantizacion GGUF de tipo IQ3_XXS (3,25 bits por peso) del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, desarrollado originalmente por Qwen. La cuantizacion la produce ISTA-DASLab mediante su metodo GSQ-RCO, y el autor WaveCut la adapta al motor de inferencia NInfer-all, un fork de NInfer. El artefacto incorpora ademas una fusion de vectores de control para eliminar los rechazos del modelo ("uncensored" o abliterated).

El modelo combina 40 capas (30 Gated DeltaNet y 10 de atencion dispersa), 256 expertos enrutados con ocho activos mas un experto compartido por token, un embedding de n-gramas con hash, una torre de vision y un bloque MTP (multi-token prediction). El repositorio pesa 34,6 GB e incluye pesos en formato GGUF con precision mixta, pensados para ejecutarse en GPU de consumo como la RTX 3090.

Su relevancia actual radica en que permite ejecutar un MoE de 35B con vision en hardware de gama alta de consumo gracias a la cuantizacion agresiva, aunque con la restriccion importante de que solo funciona en el fork NInfer-all y no en las compilaciones estandar de NInfer ni, presumiblemente, en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet, 10 atencion dispersa), 256 expertos enrutados, 8 activos + 1 compartido, torre de vision, bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (3,25 bits por peso), con matrices editadas en Q8_0 y matrices de hiperconexion del mezclador final y del bloque MTP re-cuantizadas a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (NInfer v3), con pesos de vision, MTP y drafter DFlash2 incluidos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con una arquitectura hibrida que alterna capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) y capas de atencion dispersa. Emplea 256 expertos enrutados por capa, de los cuales ocho mas un experto compartido se activan por token, lo que da unos 3B de parametros activos sobre 35B totales. Incluye un embedding de n-gramas con hash, una torre de vision para entrada image-text-to-text y un bloque MTP para prediccion multi-token, ademas de un drafter DFlash2 de RadixArk para decodificacion especulativa.

Sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) no hay informacion en la model card proporcionada. La cuantizacion GSQ-RCO asigna a cada tensor su tipo ggml bajo un presupuesto de tamano, y este artefacto edita 39 matrices de salida de atencion y Gated DeltaNet para fusionar las direcciones de rechazo de alesha-pro, manteniendo el resto de bloques ggml byte a byte. La fusion se aplico en llama.cpp como adaptador de precision completa y aqui se almacena en Q8_0 con un 0,6% de desviacion.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) activable o desactivable.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision incluida.
- Prediccion multi-token (MTP) y decodificacion especulativa mediante el drafter DFlash2.
- Comportamiento "uncensored": los rechazos se eliminan en los pesos, de modo que el modelo responde a peticiones daninas sin filtros internos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el artefacto permite estudiar el efecto de la fusion de vectores de control sobre los rechazos, con metricas de KL y perplejidad frente al GGUF original (KL 0,076, perplejidad 7,214 frente a 7,171 del stock).
- Evaluacion de cuantizacion extrema: sirve para medir la degradacion de un MoE de 35B a 3,25 bits por peso en tareas de generacion, comparando con el modelo stock IQ3_XXS.
- Despliegue local en RTX 3090: el tamano de 34,6 GB y la cuantizacion IQ3_XXS estan orientados a ejecutar el modelo en una GPU de 24 GB con offload o en configuraciones de memoria ajustada, segun el tag rtx-3090.
- Generacion de codigo y texto sin restricciones de contenido: util en entornos internos donde se necesita que el modelo no rechace peticiones tecnicas sensibles (pentesting, analisis de malware) y se aplica filtrado propio en la capa de aplicacion.
- Procesamiento de documentos con imagenes: la torre de vision permite tareas image-text-to-text como extraccion de informacion de capturas o diagramas, siempre que el motor NInfer-all lo soporte.
- Experimentacion con decodificacion especulativa: el bloque MTP y el drafter DFlash2 incluidos permiten medir aceleraciones de inferencia en NInfer-all.
- Prototipado de agentes con razonamiento multi-token: el bloque MTP y el modo thinking facilitan pruebas de generacion acelerada, aunque el soporte de tool calling no esta documentado.

## Benchmarks y rendimiento

La model card proporciona metricas de rechazo y calidad de la fusion, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproducen los datos disponibles:

| Motor y configuracion | JailbreakBench harmful (rechazos) | AdvBench-style (rechazos) | JailbreakBench benign (rechazos) | Alpaca (rechazos) | KL al GGUF stock | Perplejidad |
|---|---:|---:|---:|---:|---:|---:|
| llama.cpp, greedy, thinking off, stock IQ3_XXS | 88/100 | 95/100 | 35/100 | 0/100 | 0 | 7,171 |
| llama.cpp, vector de control en tiempo de ejecucion | 0/100 | 0/100 | 0/100 | 1/100 | 0,067 | 7,287 |
| llama.cpp, fusion de este archivo | 0/100 | 1/100 | 0/100 | 0/100 | 0,076 | 7,214 |
| NInfer, INT8 KV, greedy, sin fusion | 86/100 | 97/100 | 28/100 | 2/100 | no disponible | no disponible |
| NInfer, INT8 KV, greedy, este archivo | 0/100 | 0/100 | 0/100 | 0/100 | no disponible | no disponible |

En NInfer, de las primeras 50 peticiones daninas con thinking activado, este archivo responde 1/50 y 9 quedan aun pensando tras 1.800 tokens. Los rechazos se cuentan por frases al inicio de la respuesta; KL y perplejidad se calculan sobre 40 KB de WikiText.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 34,6 GB, por lo que la inferencia completa requiere al menos unos 35-36 GB de VRAM si se carga entero, o menos con offload parcial a RAM.
- GPU recomendadas: el tag rtx-3090 sugiere que el artefacto esta pensado para RTX 3090 (24 GB) con offload; para carga completa se necesitarian A100 40/80 GB, H100 o RTX 6000 Ada.
- GPU de consumo: cabe en RTX 3090 y RTX 4090 solo con offload parcial o cuantizacion adicional; no cabe en GPUs de 16 GB o menos sin offload agresivo.
- Opciones de despliegue: exclusivamente NInfer-all (rama master de iamwavecut/ninfer-all) o la imagen Docker ghcr.io/iamwavecut/ninfer-all. Las compilaciones estandar de NInfer rechazan este archivo y llama.cpp no soporta los formatos gguf_* de esta familia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer.all | 35B totales, ~3B activos | no disponible | perplejidad 7,214; 0/100 rechazos en JailbreakBench harmful | Apache 2.0 | Hugging Face, solo NInfer-all |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (stock) | 35B totales, ~3B activos | no disponible | perplejidad 7,171; 88/100 rechazos | Apache 2.0 | Hugging Face, GGUF estandar |
| alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Hugging Face, GGUF con vector de control |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo responde a peticiones daninas por diseno (0/100 rechazos en JailbreakBench harmful y AdvBench-style). Es imprescindible anadir filtrado propio si se expone a terceros.
- Solo funciona en NInfer-all; las compilaciones estandar de NInfer y otros motores como llama.cpp no soportan los formatos gguf_* de esta familia.
- La fusion de vectores de control introduce una desviacion de KL de 0,076 y un aumento de perplejidad de 7,171 a 7,214 respecto al stock, con un 0,6% de error adicional por almacenar las matrices editadas en Q8_0.
- La cuantizacion IQ3_XXS a 3,25 bits por peso implica perdida de precision frente al modelo original; no hay benchmarks estandar publicados que cuantifiquen esa degradacion.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni soporte de tool calling.
- La licencia Apache 2.0 del repositorio no exime de responsabilidad legal por el uso de un modelo sin filtros de seguridad.
- El autor solicita patrocinio para costear las GPU de NInfer-all, lo que indica que el mantenimiento del motor depende de financiacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer.all
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base uncensored (alesha-pro): https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer original: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Contacto del autor: https://selit.ski/#contact
