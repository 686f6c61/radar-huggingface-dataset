# Xylolabs/gemma-4-12B-it-Mobilint-ARIES

## Resumen

`Xylolabs/gemma-4-12B-it-Mobilint-ARIES` es un paquete cuantizado en formato `.mxqpack` del modelo `google/gemma-4-12B-it`, compilado específicamente para la NPU Mobilint ARIES (MLA100) mediante el compilador `aries-open-compiler` y el runtime `aries-open-runtime`. Lo publica Xylolabs Inc. como proyecto comunitario independiente, sin afiliación con Mobilint, y su propósito es ejecutar el decodificador de texto de Gemma 4 12B en una única tarjeta MLA100 de 16 GiB de DRAM.

El bundle contiene únicamente el decodificador de texto: los embedders de visión y audio del modelo base han sido omitidos. Utiliza cuantización W8A8 y ocupa 11,15 GiB de DRAM en la NPU, con un tamaño de fichero de 13,01 GB. Frente al BF16 de referencia, medido sobre 2.048 tokens de WikiText-2, presenta una KL de 0,5007, un top-1 del 79,64 % y 8/8 en preguntas de control de calidad.

Su relevancia radica en que demuestra una ruta de despliegue de un LLM de 12B parámetros sobre aceleradores NPU de bajo consumo (24,14 W medidos en inferencia, 5,435 J/token), una alternativa a GPU para inferencia local con restricciones energéticas o de espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (decodificador de texto de Gemma 4 12B; visión y audio omitidos) |
| Parametros totales | 12B (según nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | Inglés, coreano, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (bundle propietario para NPU Mobilint ARIES / MLA100) |

## Arquitectura y entrenamiento

El paquete deriva de `google/gemma-4-12B-it` (commit `43c9d014b2`), del que se conserva exclusivamente el decodificador de texto. La cuantización W8A8 se ha realizado con el pipeline de Xylolabs (`tensix-bfp-gptq`), y el artefacto resultante se ha compilado con `aries-open-compiler` (commit `277c94f`) para ejecutarse sobre `aries-open-runtime` (commit `2f87b3b`) y `aries-open-driver` (commit `a1bfa28`).

No se detalla en la información disponible el esquema de atención, la composición del dataset de entrenamiento, el número de tokens vistos ni si el modelo base incorporó RLHF o DPO. Tampoco se especifica el método exacto de calibración empleado para la cuantización W8A8, aunque la model card remite a `BENCHMARKS.md` para los detalles de calibración. La innovación técnica principal del artefacto es el empaquetado y compilación para una NPU concreta, con un grafo de ejecución de 4 núcleos ("4-core local gang") y decodificación greedy.

## Capacidades

- Generación de texto en inglés, coreano y otros idiomas (etiqueta `multilingual`).
- Ejecución en modo chat mediante el flag `--chat` del runtime `aries-rt`.
- Inferencia en decodificación greedy sobre la NPU MLA100.
- Capacidades de visión y audio: no disponibles en este paquete (los embedders correspondientes fueron omitidos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de bajo consumo en edge: el bundle cabe en una MLA100 de 16 GiB con 11,15 GiB de DRAM ocupada y 24,14 W medidos, lo que permite desplegar un modelo de 12B en entornos con presupuesto energético restringido, como equipos embebidos o servidores de baja potencia.
- Asistente conversacional en inglés y coreano: el runtime admite `--chat`, por lo que puede montarse un servicio de chat multi-turno para usuarios de esos idiomas sin depender de GPU.
- Generación de texto por lotes en pipelines offline: con 4,44 tok/s en `tg128`, es adecuado para tareas de resumen, clasificación o extracción de información donde la latencia no es crítica y prima el consumo energético.
- Evaluación de despliegues NPU en investigación: el paquete sirve como referencia reproducible para medir calidad frente a BF16 (KL 0,5007, top-1 79,64 %) y comparar entre aceleradores mediante el repositorio `npu-benchmarks`.
- Prototipado de aplicaciones de texto en entornos sin GPU: al no requerir CUDA ni VRAM dedicada, permite a desarrolladores con hardware Mobilint ARIES probar un modelo de 12B en local.
- Benchmarking energético de modelos cuantizados: los datos de potencia (24,14 W) y eficiencia (5,435 J/tok) permiten comparar coste por token frente a cuantizaciones GGUF o W4A16 en GPU.

## Benchmarks y rendimiento

Medidos frente a BF16 sobre 2.048 tokens de WikiText-2 (chunks de 512 tokens con prefijo `<bos>`) y en una tarjeta Mobilint MLA100 PCIe 4.0 x8 en vivo (firmware 1.2.8, AMD Ryzen 5 9600X, AMD B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS, 4-core local gang, greedy `tg128`):

| Metrica | Valor |
|---|---|
| Precision | W8A8 |
| Tamano del fichero | 13,01 GB |
| DRAM en NPU | 11,15 GiB |
| KL frente a BF16 | 0,5007 |
| Top-1 frente a BF16 | 79,64 % |
| Preguntas de control | 8/8 |
| Throughput en vivo (`tg128`) | 4,44 tok/s |
| Consumo | 24,14 W |
| Eficiencia | 5,435 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES (MLA100), una única tarjeta de 16 GiB; el bundle ocupa 11,15 GiB de DRAM en la NPU.
- GPU: no aplica; el formato `.mxqpack` está compilado para la NPU MLA100 y no es ejecutable en GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Software necesario: `aries-open-driver`, `aries-open-runtime` (>= `2f87b3b`) y `aries-rt` compilado; el dispositivo se expone como `/dev/aries0`.
- Plataforma de referencia: PCIe 4.0 x8, CPU AMD Ryzen 5 9600X (6C/12T), placa AMD B850, 64 GB DDR5-5200, Ubuntu 26.04.1 LTS.
- Throughput medido: 4,44 tok/s en `tg128` con decodificación greedy.
- Consumo medido: 24,14 W (5,435 J/token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-Mobilint-ARIES | 12B | No disponible | `.mxqpack` (NPU MLA100) | Apache 2.0 | Hugging Face |
| google/gemma-4-12B-it (base) | 12B | No disponible | BF16 (safetensors) | Apache 2.0 | Hugging Face |
| Alternativas cuantizadas de 12B para GPU | No disponible | No disponible | GGUF / otros | Variable | No disponible |

La comparación directa con otras cuantizaciones de Gemma 4 12B no está disponible en la información proporcionada. El repositorio `XylolabsInc/npu-benchmarks` se cita como fuente de datos cruzados entre NPU, pero no se incluyen cifras en esta ficha.

## Limitaciones y advertencias

- Solo decodificador de texto: no incluye visión ni audio, por lo que no puede procesar imágenes o audio que el modelo base sí soportaría.
- Dependencia total del ecosistema Mobilint ARIES: el artefacto solo se ejecuta en NPU MLA100 con el driver y runtime específicos; no es portable a GPU ni CPU.
- Throughput bajo: 4,44 tok/s en `tg128` limita su uso en aplicaciones interactivas con requisitos de latencia estrictos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de seguridad; la única métrica de calidad es KL 0,5007 y top-1 79,64 % frente a BF16 sobre WikiText-2.
- Idiomas: la model card declara inglés, coreano y multilingüe, pero no se aportan evaluaciones por idioma; el rendimiento en castellano no está verificado.
- Licencia: Apache 2.0, derivada de `google/gemma-4-12B-it`; conviene revisar el `NOTICE` del repositorio para obligaciones de atribución.
- Proyecto comunitario: no está afiliado ni respaldado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas registradas de Mobilint.
- Contexto máximo: no disponible en la información proporcionada, lo que impide planificar cargas con ventanas largas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- Benchmarks del bundle: `BENCHMARKS.md` en el repositorio de Hugging Face
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
