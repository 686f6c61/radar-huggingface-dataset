# White-Wolf13/MiniCPM5-15B-A2.5B-APEX-GGUF

## Resumen

MiniCPM5-15B-A2.5B-APEX-GGUF es una colección de cuantizaciones GGUF del modelo base openbmb/MiniCPM5-15B-A2.5B, publicado por el usuario White-Wolf13. El modelo original, desarrollado por OpenBMB, es un transformer de mezcla de expertos (MoE) disperso con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, lo que permite un rendimiento cercano a modelos densos de mayor tamaño con un coste computacional mucho menor.

El interés de esta ficha reside en la colección APEX-I, que aplica perfiles de precisión por tensor ajustados manualmente y guiados por una matriz de importancia, en lugar de una rejilla uniforme de bits. Cada build tiene como objetivo encajar en GPUs de consumo de 8 o 12 GB de VRAM, un rango en el que los modelos MoE de 15B normalmente no caben. El contexto nativo del modelo base es de 512k tokens, con un vocabulario de 130.000 entradas.

El repositorio contiene cinco builds con tamaños entre 6,71 GiB y 10,57 GiB, todos derivados de una única pasada de cuantización sobre un master en BF16, sin fine-tuning ni fusiones posteriores. La licencia del modelo base es Apache-2.0, lo que facilita su uso comercial con las condiciones habituales de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (minicpm5_moe): 28 capas, 27 bloques MoE con 160 expertos enrutados cada uno (top-16 activos) y un experto compartido; atención con compuerta sigmoide y GQA (32 cabeceras de consulta, 2 de clave/valor) |
| Parametros totales | 15.002.556.640 (15,0B) |
| Parametros activos | Aproximadamente 2,5B por token |
| Longitud de contexto | 512.000 tokens (nativo) |
| Tipos de cuantizacion | GGUF con perfiles por tensor: tronco en BF16 (QUALITY, BALANCED) o Q8_0 (COMPACT, MINI; NANO usa Q6_K en embedding y compuerta/up del experto compartido); expertos entre Q6_K/Q5_K y mezclas de 4/3 bits; routers, sesgo de router y escalas de normalización en F32. Builds: QUALITY (6,05 BPW), BALANCED (5,59 BPW), COMPACT (4,90 BPW), MINI (4,28 BPW), NANO (3,84 BPW) |
| Idiomas soportados | Inglés, multilingüe, polaco (según etiquetas del autor); el corpus de calibración es mayoritariamente inglés con presencia de polaco y algo de chino |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas: una capa densa inicial y 27 bloques MoE, cada uno con 160 expertos enrutados y activación top-16, más un experto compartido. Cada bloque de atención incorpora una compuerta sigmoide sobre la salida de atención, y la atención usa GQA con 32 cabeceras de consulta y 2 de clave/valor. El vocabulario es de 130.000 entradas y la ventana de contexto nativa alcanza los 512.000 tokens. Los expertos enrutados concentran aproximadamente el 91 % de la masa de pesos, lo que hace muy eficaz la descarga de expertos a RAM del sistema.

Esta colección no modifica el modelo base: cada build es una única pasada de cuantización sobre un master en BF16 convertido desde el checkpoint oficial, sin fine-tuning ni fusiones. La cuantización sigue la metodología apex-quant de mudler, extendida con calibración propia mediante matriz de importancia sobre un corpus de 1.500 diálogos y 3,3 millones de tokens renderizados con la plantilla de chat oficial, incluyendo llamadas a herramientas en formato nativo y bloques de razonamiento con etiquetas think. Los routers, el sesgo de router y las escalas de normalización permanecen en F32 en todos los builds para preservar el enrutamiento.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat estilo ChatML embebida en los metadatos del GGUF.
- Razonamiento nativo con etiquetas think, activado por defecto y conmutable mediante la opción enable_thinking de la plantilla.
- Soporte de llamadas a herramientas en formato nativo, presente también en el corpus de calibración.
- Capacidades multilingües, con etiquetas que declaran inglés, multilingüe y polaco.
- Razonamiento multi-paso y uso como agente, favorecido por el contexto de 512k tokens del modelo base.
- Decodificación especulativa compatible mediante el modelo draft publicado por OpenBMB (MiniCPM5-15B-A2.5B-DSpark-GGUF) y el parámetro --spec-type draft-dspark de llama.cpp.
- Despliegue híbrido: posibilidad de mantener tronco y atención en GPU y enviar todos los expertos a RAM del sistema con un override de tensor.

## Casos de uso

- Asistencia conversacional en local: el modelo puede mantener diálogos multi-turno con contexto largo gracias a su ventana de 512k tokens, ejecutándose íntegramente en una GPU de 12 GB con el build BALANCED.
- Generación de código con razonamiento: el modo think activado por defecto permite trazar pasos intermedios antes de responder, útil en tareas de depuración o explicación de fragmentos de código.
- Agentes con llamadas a herramientas: el soporte nativo de tool calling y el contexto extenso permiten orquestar flujos de varios pasos que consultan APIs externas y mantienen el estado de la conversación.
- Procesamiento de documentos largos: con 512k tokens de contexto, cabe analizar contratos, informes o bases de código extensas en una sola pasada sin truncar.
- Despliegue en estaciones de trabajo con GPU de consumo: el build NANO (6,71 GiB) cabe completamente en 8 GB de VRAM, lo que permite prototipado y demos en hardware asequible.
- Servicio en servidor con división híbrida: en máquinas con GPU modesta y mucha RAM, el override de expertos a CPU mantiene el tronco en GPU con un consumo medido de unos 3,3 GiB a 16k de contexto.
- Traducción y contenido multilingüe: el soporte declarado de inglés, polaco y multilingüe cubre tareas de localización y redacción en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: QUALITY 10,57 GiB; BALANCED 9,77 GiB (pico medido de aproximadamente 10,6 GiB de VRAM con 16k de contexto); COMPACT 8,57 GiB; MINI 7,49 GiB; NANO 6,71 GiB.
- GPU recomendadas: cualquier GPU con 12 GB de VRAM para los builds QUALITY a MINI con contexto moderado; GPU de 8 GB para NANO en modo totalmente GPU o para MINI en división híbrida.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB (por ejemplo, RTX 3060 de 12 GB, RTX 4070) y en tarjetas de 8 GB con el build NANO.
- Opciones de despliegue: llama.cpp con soporte de minicpm5_moe (build b12847 o posterior); el modelo necesita esta versión reciente del runtime.
- División híbrida: con -ngl 99 y el override -ot "exps=CPU" se envían todos los expertos a RAM del sistema; el consumo medido es de aproximadamente 3,3 GiB de VRAM a 16k de contexto.
- Latencia y throughput: no disponible.
- Muestreo recomendado por el autor: --min-p 0 al servir.
- Decodificación especulativa: compatible con el draft model de OpenBMB mediante --spec-type draft-dspark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (base) | 15,0B totales / 2,5B activos | 512k | Apache-2.0 | Hugging Face (safetensors) | Modelo original en BF16; requiere hardware de mayor capacidad |
| MiniCPM5-15B-A2.5B-APEX-GGUF (esta ficha) | 15,0B totales / 2,5B activos | 512k | Apache-2.0 | Hugging Face (GGUF) | Cinco builds cuantizados para 8-12 GB de VRAM |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El corpus de calibración es mayoritariamente inglés, con algo de polaco y una pequeña proporción de chino; el rendimiento en otros idiomas puede degradarse.
- Las cuantizaciones de baja precisión (MINI y NANO) usan expertos en 3 y 4 bits; aunque el autor indica que COMPACT mantiene una perplejidad plana frente a BALANCED, no se aportan métricas que lo respalden.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de fidelidad en esta colección.
- El modo de razonamiento está activado por defecto, lo que incrementa la latencia y el consumo de tokens si no se desactiva con enable_thinking.
- Requiere una build reciente de llama.cpp (b12847 o posterior) con soporte de minicpm5_moe; versiones anteriores no cargarán el modelo.
- La división híbrida con expertos en RAM depende del ancho de banda de memoria del sistema; el rendimiento puede caer de forma notable frente a la ejecución totalmente en GPU.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar los avisos de copyright y la atribución correspondiente.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validación de la comunidad sobre la calidad de los builds.

## Enlaces

- Repositorio GGUF: https://huggingface.co/White-Wolf13/MiniCPM5-15B-A2.5B-APEX-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo draft para decodificación especulativa: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Metodología apex-quant: https://github.com/mudler/apex-quant
- Runtime llama.cpp: https://github.com/ggml-org/llama.cpp
