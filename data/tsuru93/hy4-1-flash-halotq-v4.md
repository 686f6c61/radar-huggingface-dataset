# Tsuru93/Hy4.1-flash-HaloTQ-v4

## Resumen

Hy4.1-flash-HaloTQ-v4 es una cuantización del modelo multimodal tencent/Hy4.1-flash publicada por el usuario Tsuru93, empaquetada en HaloTQ, un formato de pesos diseñado específicamente para GPU AMD Strix Halo (gfx1151). El modelo base es un modelo de 63.360.615.936 parámetros con pipeline image-text-to-text, es decir, acepta texto e imágenes como entrada y genera texto. La cuantización reduce el peso de los expertos a 4,0 bits por peso y la atención a 5,0 bits, con un tamaño de pesos de 75,4 GiB, frente a los 90,9 GiB de la cuantización Q4_K_M de referencia.

La relevancia de esta ficha radica en que HaloTQ es un formato propietario que solo funciona en Gufo con la extensión Hy4 (versión 0.7.0 o superior) y exclusivamente sobre hardware AMD Strix Halo con 128 GB de memoria; no es compatible con llama.cpp ni con otras GPU. El autor reporta mejoras de velocidad frente a EXL3 y Q4_K_M en prefill y decodificación, así como una fidelidad al modelo original BF16 medida en KL y coincidencia de token principal sobre 85.366 tokens de evaluación.

El repositorio ocupa 146,9 GB e incluye, además de los pesos cuantizados, una tabla Engram en FP8 de 59,0 GiB que se lee de disco durante la inferencia, un drafter DFly2.1 de 1,6 GiB para decodificación especulativa y un codificador de visión en BF16 de 1,0 GiB. La licencia es tencent-hy-license, una Apache 2.0 modificada con condiciones adicionales para ofrecer el modelo como servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base tencent/Hy4.1-flash; el formato HaloTQ almacena expertos a 4,0 bpw y atencion a 5,0 bpw) |
| Parametros totales | 63.360.615.936 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HaloTQ 4.0bpw (expertos a 4,0 bits por peso, atencion a 5,0 bits); tabla Engram en FP8; vision encoder en BF16; drafter DFly2.1 en safetensors |
| Idiomas soportados | No disponible (la evaluacion del autor cubre chino, cinco idiomas europeos e italiano) |
| Licencia | tencent-hy-license (Apache 2.0 modificada, con condiciones extra para uso como servicio; ver seccion 10) |
| Formato de pesos | HaloTQ (.htq) con halotq.json y engram_index.safetensors; vision encoder en GGUF; drafter en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base tencent/Hy4.1-flash en la informacion proporcionada. Los metadatos indican un pipeline image-text-to-text y un total de 63.360.615.936 parametros. El repositorio de cuantizacion incluye una tabla Engram en FP8 que se lee desde disco durante la ejecucion, lo que sugiere un componente de memoria externa o de recuperacion asociado al modelo base, aunque su funcion exacta no se detalla.

La cuantizacion HaloTQ v4 fue calibrada sobre 478.720 tokens de conversaciones, codigo, matematicas, llamadas a herramientas y varios idiomas, con un 45 % de ellos de razonamiento. El autor no detalla el proceso de entrenamiento del modelo base (datos, RLHF, DPO) ni innovaciones tecnicas del mismo. En el plano de la cuantizacion, el repositorio incorpora un drafter DFly2.1 de Tencent para decodificacion especulativa, que acelera la generacion de respuestas.

## Capacidades

- Generacion de texto multimodal: acepta imagenes y texto como entrada (pipeline image-text-to-text) mediante el codificador de vision BF16 incluido.
- Razonamiento: la calibracion de la cuantizacion incluye un 45 % de tokens de razonamiento, y la evaluacion cubre MATH-500 niveles 4-5.
- Codigo: evaluado con HumanEval en el Short Eval Bench del autor.
- Matematicas: evaluado con MATH-500 niveles 4-5.
- Tool calling / function calling: evaluado con BFCL v3; el autor reporta 25/25 en HaloTQ 4.0bpw.
- Seguimiento de instrucciones: evaluado con IFEval.
- Contexto largo: evaluado con preguntas en italiano y chino.
- Capacidades multilingues: la evaluacion cubre chino, cinco idiomas europeos e italiano.
- Decodificacion especulativa: soportada mediante el drafter DFly2.1 incluido en el repositorio.
- Capacidad de vision: soportada mediante el codificador de vision BF16.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local sobre Strix Halo: el modelo procesa imagenes y texto en una maquina AMD Strix Halo con 128 GB, usando Gufo con la extension Hy4 0.7.0 o superior. Es adecuado porque el formato HaloTQ esta optimizado para gfx1151 y reduce el peso a 75,4 GiB, dejando espacio para la tabla Engram y el resto del sistema.
- Atencion al cliente con contexto largo: la evaluacion de contexto largo en italiano y chino (9/10 en HaloTQ) indica que el modelo mantiene coherencia en conversaciones extendidas; se usaria con prompts multi-turno y documentacion adjunta.
- Generacion de codigo asistida: el modelo obtiene 21/25 en HumanEval en la cuantizacion HaloTQ (23/25 en BF16), por lo que es util para autocompletado y generacion de funciones en entornos de desarrollo locales sin conexion a la nube.
- Automatizacion de llamadas a herramientas: con 25/25 en BFCL v3, el modelo puede orquestar APIs y funciones en flujos de agentes, integrándose en pipelines que requieran tool calling fiable.
- Analisis de imagenes en local: el codificador de vision BF16 permite describir, clasificar o extraer informacion de imagenes (9/10 en la evaluacion de imagenes del autor), util para revision de documentos escaneados o capturas.
- Razonamiento matematico de nivel avanzado: con 24/25 en MATH-500 niveles 4-5, el modelo sirve para resolver problemas matematicos complejos en entornos educativos o de investigacion sin depender de servicios externos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye benchmarks de velocidad y calidad frente a EXL3 y Q4_K_M, por lo que puede usarse como referencia para decidir el formato de despliegue en Strix Halo.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados: velocidad y calidad.

### Velocidad (extension 0.7.0, greedy, un usuario tras 4.096 tokens de contexto)

| Metrica | HaloTQ 4.0bpw | EXL3 4.0bpw | Q4_K_M |
|---|---:|---:|---:|
| Prefill (tokens/s) | 926 | 804 | 889 |
| Decodificacion autoregresiva (tokens/s) | 25,2 | 23,8 | 20,6 |
| Decodificacion DFly2.1, prosa (tokens/s) | 34,5 | 32,4 | 28,7 |
| Decodificacion DFly2.1, copia de texto (tokens/s) | 111,4 | 95,4 | 91,2 |
| Decodificacion autoregresiva, 8 usuarios con el mismo prompt (tokens/s) | 122,6 | 111,8 | 94,9 |
| Memoria para pesos (GiB) | 75,4 | 74,9 | 90,9 |

### Calidad frente a BF16 (85.366 tokens de codigo, matematicas, chat, tool calls, chino y cinco idiomas europeos)

| Metrica | HaloTQ 4.0bpw | EXL3 4.0bpw | Q4_K_M |
|---|---:|---:|---:|
| Mismo token principal que BF16 | 96,81 % | 96,61 % | 96,49 % |
| KL medio frente a BF16 (menor es mejor) | 0,0141 | 0,0144 | 0,0155 |
| NLL por encima de BF16 (menor es mejor) | 0,0088 | 0,0064 | 0,0088 |

### Short Eval Bench (115 preguntas, decodificacion greedy, una ejecucion por modelo)

| Preguntas resueltas | BF16 original | HaloTQ 4.0bpw | EXL3 4.0bpw | Q4_K_M |
|---|---:|---:|---:|---:|
| HumanEval (codigo), de 25 | 23 | 21 | 23 | 22 |
| MATH-500, niveles 4-5, de 25 | 25 | 24 | 25 | 25 |
| BFCL v3 (tool calling), de 25 | 25 | 25 | 24 | 21 |
| IFEval (seguimiento de instrucciones), de 20 | 13 | 14 | 14 | 13 |
| Contexto largo, italiano y chino, de 10 | 10 | 9 | 9 | 8 |
| Imagenes, de 10 | 9 | 9 | 9 | 9 |
| Total, de 115 | 105 | 102 | 104 | 98 |

El autor advierte que las muestras son pequenas y que diferencias de pocas preguntas pueden deberse al azar.

## Requisitos de hardware

- VRAM/memoria: los pesos HaloTQ 4.0bpw ocupan 75,4 GiB; la tabla Engram en FP8 ocupa 59,0 GiB y se lee de disco durante la inferencia; el drafter ocupa 1,6 GiB y el codificador de vision 1,0 GiB. El autor indica que funciona en maquinas Strix Halo con 128 GB.
- GPU recomendadas: exclusivamente AMD Strix Halo (gfx1151). No funciona en llama.cpp ni en otras GPU (NVIDIA, AMD no Strix Halo).
- GPU de consumo: no aplica; el formato esta restringido a Strix Halo con 128 GB.
- Opciones de despliegue: Gufo con la extension Hy4 0.7.0 o superior. Instalacion mediante `gufo extension install https://github.com/franzmoca/hy4-gufo-extension@v0.7.0 --yes` y descarga con `hf download Tsuru93/Hy4.1-flash-HaloTQ-v4 --local-dir Hy4.1-flash-HaloTQ-v4`. Se recomienda mantener las carpetas en un SSD rapido.
- Latencia y throughput: prefill de 926 tokens/s; decodificacion autoregresiva de 25,2 tokens/s con un usuario tras 4.096 tokens de contexto; 34,5 tokens/s con DFly2.1 en prosa; 111,4 tokens/s con DFly2.1 copiando texto; 122,6 tokens/s con 8 usuarios y el mismo prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (Short Eval Bench, de 115) | Memoria de pesos (GiB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4.1-flash-HaloTQ-v4 | 63.360.615.936 | No disponible | 102 | 75,4 | tencent-hy-license | Solo Strix Halo (gfx1151) con Gufo + extension Hy4 |
| Hy4.1-flash-EXL3-4.0bpw (Xylolabs) | No disponible | No disponible | 104 | 74,9 | No disponible | No disponible en la informacion proporcionada |
| Hy4.1-flash-GGUF Q4_K_M (AngelSlim) | No disponible | No disponible | 98 | 90,9 | No disponible | Formato GGUF; el autor indica que HaloTQ no funciona en llama.cpp, pero no detalla compatibilidad de Q4_K_M |
| tencent/Hy4.1-flash (BF16 original) | 63.360.615.936 | No disponible | 105 | No disponible | tencent-hy-license | Repositorio original de Tencent |

## Limitaciones y advertencias

- Compatibilidad restringida: HaloTQ solo funciona en AMD Strix Halo (gfx1151) con Gufo y la extension Hy4 0.7.0 o superior. No funciona en llama.cpp ni en otras GPU.
- Requisito de memoria: necesita una maquina Strix Halo con 128 GB; los pesos ocupan 75,4 GiB y la tabla Engram 59,0 GiB adicionales que se leen de disco.
- Rendimiento en almacenamiento: la tabla Engram se lee de disco durante la inferencia, por lo que se recomienda un SSD rapido; un almacenamiento lento degradara el rendimiento.
- Evaluaciones con muestras pequenas: el Short Eval Bench tiene 115 preguntas y una ejecucion por modelo; el propio autor advierte que las diferencias de pocas preguntas pueden ser azar.
- Rendimiento inferior a BF16 en algunos benchmarks: HumanEval 21/25 frente a 23/25, MATH-500 24/25 frente a 25/25 y contexto largo 9/10 frente a 10/10.
- Licencia: tencent-hy-license es una Apache 2.0 modificada con condiciones adicionales para ofrecer el modelo como servicio; hay que leer la seccion 10 antes de hacerlo.
- Modificacion no oficial: es una version modificada de Tencent Hy4.1 Flash, no creada ni respaldada por Tencent.
- Idiomas: no se dispone de la lista oficial de idiomas soportados; la evaluacion cubre chino, cinco idiomas europeos e italiano.
- Riesgo de alucinacion: no se han publicado datos especificos en la informacion proporcionada.
- Contexto maximo: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tsuru93/Hy4.1-flash-HaloTQ-v4
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Formato HaloTQ: https://github.com/franzmoca/HaloTQ
- Como funciona el formato: https://github.com/franzmoca/HaloTQ#how-it-works
- Benchmarks de velocidad y calidad: https://github.com/franzmoca/HaloTQ/blob/main/benchmarks/hy4.1-flash.md#speed
- Evaluacion de cercania al original: https://github.com/franzmoca/HaloTQ/blob/main/benchmarks/hy4.1-flash.md#closeness-to-the-original
- Gufo: https://github.com/gufo-org/gufo
- Extension Hy4 para Gufo: https://github.com/franzmoca/hy4-gufo-extension
- README de la extension: https://github.com/franzmoca/hy4-gufo-extension#readme
- Cuantizacion EXL3 4.0bpw de Xylolabs: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw
- Cuantizacion GGUF Q4_K_M de AngelSlim: https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- Cuantizacion GGUF de Xylolabs: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Licencia: https://huggingface.co/Tsuru93/Hy4.1-flash-HaloTQ-v4/blob/main/LICENSE
- Aviso del codificador de vision: https://huggingface.co/Tsuru93/Hy4.1-flash-HaloTQ-v4/blob/main/vision/NOTICE
