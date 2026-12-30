# Xylolabs/Qwen3-VL-4B-Instruct-DEEPX

## Resumen

Qwen3-VL-4B-Instruct-DEEPX es una distribucion cuantizada y compilada del modelo vision-lenguaje Qwen/Qwen3-VL-4B-Instruct, preparada por el proyecto comunitario Xylolabs para ejecutarse en la NPU de borde DEEPX DX-M1 mediante el runtime open source dx-open-runtime. Incluye los grafos DXNN del decodificador de texto en precision mixta de 8, 6 y 4 bits y del codificador de vision en 8 bits, con un total de 342 grafos de decodificacion y 324 de prompt que comparten pesos en 2,78 GiB de DRAM, mas un directorio `vision/` con 105 grafos para entradas de 448x448 y tres cabeceras DeepStack.

El objetivo del paquete es habilitar inferencia multimodal (image-text-to-text) en hardware de bajo consumo sin GPU: la model card reporta 11,45 tokens/s de decodificacion y 1,64 s hasta el primer token con un prompt de 128 tokens sobre una DX-M1 M.2 de 4 GB por PCIe 3.0 x4. Es relevante ahora porque la liberacion del runtime y de los grafos permite a desarrolladores evaluar modelos Qwen3-VL de 4B en placas de borde, algo que hasta hace poco requeria GPU dedicada o cuantizaciones agresivas con perdida notable de calidad.

La ficha describe el artefacto DEEPX, no el modelo base de Qwen: los datos de arquitectura y entrenamiento del Qwen3-VL-4B-Instruct original no estan detallados en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3-VL-4B-Instruct (vision-lenguaje); artefacto con grafos DXNN compilados para NPU DEEPX DX-M1. Arquitectura interna del transformer y detalles de atencion no disponibles en la model card |
| Parametros totales | 4B (segun el nombre del modelo base); recuento exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Contexto no especificado por el autor; los ejemplos de ejecucion usan `--ctx 512`. No disponible el maximo soportado |
| Tipos de cuantizacion | Decodificador de texto en precision mixta 8/6/4 bits; codificador de vision en 8 bits; pesos compartidos en 2,78 GiB de DRAM |
| Idiomas soportados | no disponible en los metadatos; la evaluacion de respuestas incluye items en ingles y coreano (EN/KO) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-4B-Instruct) |
| Formato de pesos | Grafos DXNN (directorio `graphs/`, `prefill_s16/`, `vision/`) mas `pack/tokenizer.json`; libreria `dxrt`. No es safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es una compilacion del modelo base Qwen3-VL-4B-Instruct, que combina un decodificador de texto de tipo transformer con un codificador de vision que alimenta tokens visuales al decodificador. Xylolabs no repite la descripcion arquitectonica del original: la model card solo documenta el particionado en grafos para la NPU. El decodificador se descompone en 342 grafos de decodificacion y 324 grafos de prompt con pesos compartidos, y el codificador de vision se reparte en 105 grafos de 448x448 con tres cabeceras DeepStack. La integracion multimodal en el runtime se realiza mediante `--splice 151655:merger.f32` y `--deepstack N:dN.f32` para N de 0 a 2.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, las fases de ajuste (SFT, RLHF o DPO) ni sobre innovaciones tecnicas del modelo original en la informacion proporcionada. Si se conocen datos de cuantizacion: la precision mixta 8/6/4 bits del decodificador produce, frente a FP32, una divergencia KL de 0,0273 y un top-1 del 94,1% en WikiText-2 (4.088 filas), y KL de 0,0519 con top-1 del 88,2% en un conjunto de chat (272 filas). El codificador de vision mantiene coseno de 0,967 a 0,984 y DeepStack de 0,975 a 0,998 respecto a la referencia.

## Capacidades

- Generacion texto a partir de texto e imagen (pipeline `image-text-to-text`) con el codificador de vision de 448x448.
- Razonamiento y respuesta conversacional en formato chat con etiquetas `im_start` e `im_end` (formato Qwen).
- Procesamiento de imagenes: codificacion en la NPU con 202 ms por imagen segun la medicion del autor.
- Generacion de codigo y matematicas: heredada del modelo base Qwen3-VL-4B-Instruct, sin evaluacion especifica publicada en este artefacto.
- Soporte multilingue parcial: la unica evidencia de idiomas es un conjunto de 33 preguntas en ingles y coreano, con 29/33 aciertos.
- Ejecucion en NPU de borde con memoria de 2,78 GiB para los grafos de texto y 400 MiB para el codificador de vision.
- No se documenta soporte de tool calling, function calling ni flujos de agentes en la model card.

## Casos de uso

- Inspeccion visual en dispositivos de borde: integrar el codificador de vision y el decodificador en una DX-M1 para responder preguntas sobre capturas de camara en tiempo casi real (202 ms de codificacion NPU por imagen de 448x448), sin GPU en el equipo.
- Asistente de documentos escaneados: OCR implicito y resumen de facturas o formularios enviando la imagen y un prompt corto con `--ctx 512`, aprovechando el prellenado acelerado (`--prefill-dir`).
- Moderacion o etiquetado de imagenes en produccion: clasificar y describir lotes de imagenes en un servidor con varias NPU DX-M1, con un coste energetico bajo y memoria acotada a 2,78 GiB de pesos.
- Chat de texto en tiempo real en terminal o kiosco: con 11,45 tokens/s y 1,64 s de latencia al primer token en prompts de 128 tokens, es viable para respuestas breves en pantallas interactivas sobre hardware x86 con NPU.
- Educacion y accesibilidad: descripcion de imagenes para personas con discapacidad visual en un dispositivo empotrado, usando el modelo como componente de un asistente local con privacidad de datos.
- Prototipado de agentes con tool calling propio: aunque el artefacto no documenta function calling nativo, el runtime expone `dx_open_llm` con salida de tokens, de modo que se puede orquestar el modelo dentro de un pipeline propio de decisiones multi-paso.
- Evaluacion comparativa de cuantizacion: usar los grafos mixtos 8/6/4 bits como referencia reproducible en estudios de impacto de la cuantizacion en modelos vision-lenguaje (KL de 0,0273 en WikiText-2 frente a FP32).

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre una DX-M1 M.2 (4 GB, PCIe 3.0 x4, firmware 2.8.1), Ryzen 5 9600X, `dxm1-open 3.2.2` y `dx_open_llm` v0.6.0, con KV en FP32:

| Metrica | Valor |
| --- | ---: |
| Decodificacion de texto (128 tokens de entrada, 128 de salida) | 11,45 tokens/s (87,31 ms por token) |
| Primer token, prompt de 128 tokens | 1,64 s (10,16 s sin `--prefill`) |
| Primer token, 217 tokens con imagen, tras codificar | 2,9 s (17,3 s sin `--prefill`) |
| Memoria en NPU, todos los grafos de texto | 2,78 GiB |
| WikiText-2 KL / top-1 frente a FP32 (4.088 filas) | 0,0273 / 94,1% |
| Chat KL / top-1 frente a FP32 (272 filas) | 0,0519 / 88,2% |
| Comprobacion de respuestas (33 items, EN/KO) | 29/33 (BF16: 30/33) |
| Codificador de vision (`448x448`, 105 grafos) | 202 ms en NPU / 1,32 s de tiempo real (400 MiB, coseno 0,967-0,984, DeepStack 0,975-0,998) |

No se publican puntuaciones de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 (tarjeta M.2 de 4 GB, PCIe 3.0 x4) con firmware 2.8.1; el codificador de vision requiere ademas `dxm1-open` con soporte de firmware 2.7.6 o superior segun las mediciones.
- Memoria: 2,78 GiB de DRAM en la NPU para los grafos de texto y 400 MiB para el codificador de vision.
- CPU: Ubuntu 26.04 x86-64 con AVX2 y FMA; la configuracion medida usa un Ryzen 5 9600X y `--threads 4`.
- GPU: no se contempla GPU; el artefacto no es compatible con CUDA, llama.cpp, vLLM, TGI ni Ollama, que esperan pesos safetensors o GGUF.
- Despliegue: runtime dx-open-runtime v0.7.4 (instalacion con el script oficial `install.sh --prebuilt`) y el binario `dx_open_llm`; el tokenizador se carga desde `pack/tokenizer.json` con `tokenizers<1` via `uvx`.
- Latencia y throughput: 87,31 ms por token generado, 1,64 s hasta el primer token en texto de 128 tokens y 2,9 s con una imagen tras codificacion; decodificacion de 11,45 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-DEEPX | 4B | no disponible (ejemplos con `--ctx 512`) | 8/6/4 bits en grafos DXNN | Apache 2.0 | Hugging Face, solo NPU DX-M1 |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | no disponible en la informacion | safetensors en BF16 | Apache 2.0 | Hugging Face, ejecutable en GPU |
| Otras cuantizaciones GGUF del mismo base | 4B | no disponible | GGUF 2 a 8 bits | Apache 2.0 | Comunidad, CPU/GPU |
| Otros modelos vision-lenguaje de 4B (Llama-3.2-11B-vision, Gemma) | no disponible | no disponible | safetensors, GGUF | segun modelo | no hay datos de comparacion publicados |

Solo se compara con datos disponibles: el modelo base y sus cuantizaciones GGUF comparten arquitectura y licencia, pero no se dispone de mediciones de rendimiento comparativas entre ambos formatos en la informasión proporcionada.

## Limitaciones y advertencias

- Sesgos: no evaluados en la informacion disponible; el modelo base Qwen3-VL puede heredar sesgos de sus datos de entrenamiento.
- Alucinacion: no hay evaluacion especifica; la comprobacion de respuestas da 29/33 en un conjunto pequeno de 33 items en ingles y coreano, frente a 30/33 del modelo en BF16, lo que indica cierta perdida de calidad por la cuantizacion.
- Contexto: el autor no especifica la longitud maxima soportada; los ejemplos usan `--ctx 512`, por lo que ventanas mayores pueden requerir grafos o configuraciones no documentadas.
- Idioma: no se publica lista de idiomas soportados, solo la evaluacion EN/KO; el comportamiento en castellano no esta verificado.
- Portabilidad: los grafos DXNN solo funcionan con el runtime dx-open-runtime y hardware DEEPX DX-M1; no es posible cargar los pesos en vLLM, llama.cpp u Ollama.
- Entorno: la guia oficial asume Ubuntu 26.04 x86-64 y las versiones fijadas v0.7.4 del runtime y 0.14.0 de `uv`; cambios de firmware o de runtime pueden invalidar las metricas.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero se debe revisar el archivo NOTICE del repositorio.
- Proyecto comunitario no afiliado ni respaldado por DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a su titular.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-deepx/
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalacion (v0.7.4): https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Benchmark detallado citado por el autor: BENCHMARKS.md dentro del repositorio
- Licencia Apache 2.0: LICENSE dentro del repositorio
- Aviso de marcas: NOTICE dentro del repositorio
