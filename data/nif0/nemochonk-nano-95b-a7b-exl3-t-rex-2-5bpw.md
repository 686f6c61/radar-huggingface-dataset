# nif0/NemoChonk-Nano-95B-A7B-EXL3-T-REX-2.5bpw

## Resumen

NemoChonk-Nano-95B-A7B-EXL3-T-REX-2.5bpw es una cuantizacion extrema en formato T-REX (2,5 bits por peso de media) del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral, un modelo de mezcla de expertos (MoE) de 95.200 millones de parametros totales con 6.700 millones activos por token. El autor de la cuantizacion es el usuario nif0, que reduce el peso del modelo de texto de unos 58 GB en BF16 a unos 32,5 GB, incluyendo ademas la torre de vision cuantizada (1,26 GB frente a 3,34 GB en BF16) dentro de un unico archivo `.trex` de 33,8 GB.

El interes de esta variante es doble: permite ejecutar un MoE de casi 100.000 millones de parametros en hardware de consumo (se ha probado en una RTX 3060 Ti de 8 GB usando hasta 5,7 GB de VRAM, con parte de los expertos en memoria del sistema) y, segun las mediciones del autor, conserva mejor la distribucion del modelo original que cuantizaciones EXL3 de tamano comparable. La contrapartida es un formato propietario con soporte limitado: no lo cargan ExLlamaV3 estandar, vLLM, Transformers ni llama.cpp, sino unicamente un fork de ExLlamaV3 mantenido por el mismo autor.

El modelo hereda las capacidades de su base (texto y vision) pero no incluye la cabeza de decodificacion especulativa MTP del modelo original, de modo que no aprovecha esa aceleracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de tipo transformer, con torre de vision ViT de 30 capas y proyector |
| Parametros totales | 95.200 millones en el modelo base; 6.700 millones activos |
| Parametros activos | 6.700 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | T-REX (trellis), 2,5 bpw de promedio: expertos enrutados entre 2,0 y 3,5 bpw, resto del modelo de texto mayoritariamente entre 4,5 y 6 bpw, torre de vision a 6 bpw; embeddings en DF11 |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia propia de Mistral, no estandar OSI) |
| Formato de pesos | Archivo unico `.trex` (33,8 GB) con tokenizador, config y torre de vision; embeddings en DF11 |
| Tamano del repo | 33,8 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Cabeza especulativa MTP | No incluida |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral con 95.200 millones de parametros y 6.700 millones activos, lo que da una relacion de activacion de aproximadamente 7:1. La cuantizacion actua sobre 28 capas con 512 expertos enrutados cada una; esos expertos son la mayor parte del modelo y concentran la compresion. El autor aplica tasas de bits variables por experto (de 2,0 a 3,5 bpw, con media de 2,5) asignando mas bits a los expertos que mas lo requieren. El resto del modelo de texto se mantiene mayoritariamente entre 4,5 y 6 bpw (2,9 GB), los embeddings van en DF11 (1,1 GB) y la torre de vision, un ViT de 30 capas con proyector, se cuantiza a 6 bpw dejando la convolucion de parches y las normas en BF16 sin tocar (1,26 GB).

T-REX es un formato trellis "en el espiritu de EXL3", pero los archivos no son intercambiables entre ambos. La calibracion se hizo con una mezcla del 50 % de WikiText y codigo, y el otro 50 % con salida de chat y razonamiento generada por el propio modelo. La evaluacion se realizo sobre texto reservado que no se uso en calibracion. No hay informacion disponible sobre los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones del base distintas de la existente en la model card.

## Capacidades

- Generacion de texto y comprension de lenguaje a partir de un modelo base de 95.200 millones de parametros con 6.700 millones activos.
- Procesamiento de imagenes: incluye torre de vision cuantizada y proyector dentro del mismo archivo; la interfaz de chat del fork acepta `--image` y un prompt de texto.
- Razonamiento y chat: la model card menciona conjuntos de prueba y calibracion de "chat and thinking", lo que indica soporte de modos de razonamiento heredados del modelo base.
- Generacion de codigo: aparece como dominio en la calibracion y en los conjuntos de evaluacion de la cuantizacion.
- Tool calling y funcionamiento como agente: no disponible en la informacion proporcionada (no se documenta en la model card).
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Cabeza especulativa MTP: no incluida en esta cuantizacion, por lo que no se dispone de esa aceleracion.

## Casos de uso

- Prototipado local de un MoE de casi 100.000 millones de parametros: un desarrollador con una GPU de consumo (el autor probo con una RTX 3060 Ti de 8 GB, usando hasta 5,7 GB de VRAM) y 34 GB de disco puede ejecutar el modelo con el fork de ExLlamaV3, algo inviable con el modelo BF16 de 58 GB.
- Procesamiento de imagenes con un modelo grande en una sola estacion: la torre de vision incluida en el archivo permite describir imagenes o extraer informacion de capturas y documentos escaneados mediante `chat.py --image`.
- Evaluacion comparativa de metodos de cuantizacion: el repositorio documenta tres cuantizaciones del mismo modelo (T-REX 2,5 bpw, EXL3-SC 2,60 bpw y EXL3-KFC 2,63 bpw) evaluadas sobre los mismos 10.720 tokens, lo que sirve de referencia para estudios de divergencia KL y tasa de fallo en el token mas probable.
- Asistencia de codigo en entornos aislados: con 28,5 GB ocupados por expertos y codigo presente en la calibracion, el modelo puede generar y revisar codigo en una maquina offline; su uso en produccion queda condicionado a la licencia.
- Experimentacion con razonamiento de varios pasos: los conjuntos de prueba del autor incluyen chat y "thinking", de modo que el modelo puede usarse en investigacion sobre cadenas de razonamiento, aunque sin la cabeza MTP del original.
- Generacion de texto largo sobre corpus propios: con los embeddings en DF11 y WF/KL bajo en WikiText (0,049 en T-REX frente a 0,062 en SC y 0,035 en KFC), es util para resumir o reescribir documentacion tecnica de forma reproducible en local.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo original sobre 10.720 tokens reservados, comparando con dos cuantizaciones EXL3:

| Metrica | T-REX 2,5 bpw | EXL3-SC 2,60 bpw | EXL3-KFC 2,63 bpw |
|---|---|---|---|
| Divergencia KL global (menor mejor) | 0,036 | 0,048 | 0,063 |
| Fallos en el token mas probable por 1.000 tokens (menor mejor) | 76 | 93 | 93 |
| KL en chat y thinking | 0,031 | 0,041 | 0,081 |
| KL en codigo y prosa | 0,038 | 0,054 | 0,040 |
| KL en pasajes cortos | 0,038 | 0,046 | 0,043 |
| KL en WikiText | 0,049 | 0,062 | 0,035 |
| Tamano del modelo de texto | 32,5 GB | 31,9 GB | 31,3 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: el autor no da una cifra de VRAM necesaria para el modelo completo; la unica medicion disponible es de hasta 5,7 GB de VRAM en una RTX 3060 Ti de 8 GB, con el archivo respaldado en memoria del sistema.
- Memoria del sistema: se necesita capacidad suficiente para mantener en cache el archivo de 33,8 GB; solo se ha probado con 64 GB de RAM.
- GPU: probado en RTX 3060 Ti (8 GB). La compilacion se dirige a `sm_86` (RTX 30-series) por defecto; para otras GPUs hay que fijar `TORCH_CUDA_ARCH_LIST` antes de compilar.
- Cabe en GPU de consumo: si, segun la prueba con la RTX 3060 Ti, siempre que se disponga de RAM para el archivo.
- Opciones de despliegue: solo el fork de ExLlamaV3 con soporte T-REX (rama `trex`). ExLlamaV3 estandar, vLLM, Transformers y llama.cpp no pueden cargar el formato.
- Plataformas: Windows 11 con MSVC 2022, CUDA Toolkit 12.9 y PyTorch 2.10.0+cu128; Linux no esta probado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Tamano texto | KL global | Fallos token/1.000 | Licencia |
|---|---|---|---|---|---|
| nif0/NemoChonk-Nano-95B-A7B-EXL3-T-REX-2.5bpw | T-REX 2,5 bpw | 32,5 GB | 0,036 | 76 | Mistral 5 Ecosystem Open-Weight |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (SC) | EXL3 2,60 bpw | 31,9 GB | 0,048 | 93 | Mistral 5 Ecosystem Open-Weight |
| spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.63bpw | EXL3 2,63 bpw | 31,3 GB | 0,063 | 93 | Mistral 5 Ecosystem Open-Weight |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | BF16 | ~58 GB | referencia | referencia | Mistral 5 Ecosystem Open-Weight |

La ventaja de T-REX es la fidelidad al modelo original con un coste de 0,6 a 1,2 GB adicionales de disco frente a las alternativas EXL3; la desventaja es que solo funciona con un fork no estandar, mientras que los archivos EXL3 se cargan con erramientas EXL3 ampliamente adoptadas.

## Limitaciones y advertencias

- Formato no compatible: `.trex` no se carga en ExLlamaV3 estandar, vLLM, Transformers ni llama.cpp; requiere compilar el fork de Nif00, lo que limita el despliegue en infraestructura ya existente.
- Soporte de plataformas: solo probado en Windows 11 con una RTX 3060 Ti; Linux no esta testeado y el comportamiento en otras GPUs no esta documentado.
- Sin cabeza especulativa MTP: el modelo no puede usar decodificacion especulativa como la version original.
- Evaluacion limitada: las metricas de calidad proceden de 10.720 tokens y conjuntos pequenos; mas de la mitad son chat, por lo que los dominios de codigo, prosa y WikiText tienen menos muestra.
- Alucinacion y sesgos: no hay informacion proporcionada; al ser una cuantizacion de un modelo base no se han publicado evaluaciones de sesgo ni de seguridad.
- Licencia restrictiva: Mistral 5 Ecosystem Open-Weight License exige un acuerdo separado con Mistral para empresas con mas de 1.000 millones de dolares de ingresos anuales y para negocios que ofrezcan el modelo como servicio gestionado.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, con actualizacion el 26 de diciembre de 2026; conviene verificar mantenimiento del fork antes de adoptarlo en produccion.
- Idiomas y contexto: no documentados en la model card, por lo que no se puede garantizar la calidad en castellano ni el maximo de tokens de contexto sin probar con el base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nif0/NemoChonk-Nano-95B-A7B-EXL3-T-REX-2.5bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de ExLlamaV3 con soporte T-REX: https://github.com/Nif00/exllamav3-trex/tree/trex
- Documentacion del formato T-REX: https://github.com/Nif00/exllamav3-trex/blob/trex/TREX.md
- Cuantizacion EXL3-SC: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Cuantizacion EXL3-KFC: https://huggingface.co/spiritbuun/NemoChonk-Nano-95B-A7B-EXL3-KFC-2.63bpw
