# Xylolabs/gemma-4-E2B-it-NPU40

## Resumen

gemma-4-E2B-it-NPU40 es una compilación cuantizada de google/gemma-4-E2B-it (revisión `4adf15748de9e1a0097b6274cee9c15836c41c37`) realizada por Xylolabs y empaquetada en el formato `.n40pack` para tarjetas NPU PCIe mediante el compilador abierto `xylo-npu-compiler` y el runtime `xylo-npu-runtime` v0.16.0 o superior. Incluye el decodificador de texto, el codificador de visión y el codificador de audio del modelo original, por lo que mantiene capacidades multimodales (image-text-to-text y audio) aunque empaquetadas para ejecución sobre NPU.

El paquete ofrece cinco variantes de pesos (W6A16 con Hadamard+GPTQ, W8A16, W8A16 de 4 núcleos y W8A8 de 4 núcleos, más los codificadores de visión y audio en W8A16) con tamaños de entre 183 MB y 5,15 GB por fichero, dentro de un repositorio de 20,5 GB. Su relevancia actual es acotada: no es un modelo nuevo, sino una distribución de inferencia optimizada para hardware NPU concreto, publicada en diciembre de 2026 y con licencia propietaria propia.

Es importante señalar que el modelo base (gemma-4-E2B-it) no está documentado en la información disponible: no se especifican parámetros, contexto, arquitectura ni benchmarks del original, por lo que los datos de esta ficha son los que proporciona el autor de la compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (compilación del modelo multimodal google/gemma-4-E2B-it: decodificador de texto + codificador de visión + codificador de audio) |
| Parametros totales | no disponible (la nomenclatura "E2B" sugiere modelo pequeño, sin cifra confirmada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W6A16 con Hadamard+GPTQ global8; W8A16 global8; W8A16 4-core; W8A8 4-core; visión y audio en W8A16 global8 (m64) |
| Idiomas soportados | en, ko, multilingual |
| Licencia | xylolabs-proprietary-1.0 (ficheros compilados y textos); modelo original bajo Apache 2.0 |
| Formato de pesos | .n40pack (NPU), cargable con xylo-npu-runtime v0.16.0+ |

Ficheros incluidos en el repositorio:

| Fichero | Precision | Tamano |
|---|---|---:|
| `gemma4_e2b_it_w6a16o16_had_gptq_global8.n40pack` | W6A16 Had+GPTQ (G8) | 4,60 GB |
| `gemma4_e2b_w8a16o16_global8.n40pack` | W8A16 (G8) | 5,15 GB |
| `w8a16-4core/gemma4_e2b_w8a16o16_4core.n40pack` | W8A16 (4-core) | 5,14 GB |
| `w8a8/gemma4_e2b_w8a8_4core.n40pack` | W8A8 (4-core) | 5,14 GB |
| `gemma4_e2b_it_vision_global8_m64.n40pack` | Vision W8A16 (G8) | 183 MB |
| `gemma4_e2b_it_audio_global8_m64.n40pack` | Audio W8A16 (G8) | 312 MB |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura detallada, los datos de entrenamiento ni los procedimientos de alineación (RLHF/DPO) del modelo base google/gemma-4-E2B-it en la información disponible. La model card de esta compilación únicamente indica que los ficheros contienen el decodificador de texto, el codificador de visión y el codificador de audio del modelo base, compilados para una tarjeta NPU PCIe.

La innovación técnica documentada corresponde a la cuantización y compilación: se aplica GPTQ con transformada de Hadamard (Hadamard+GPTQ, grupo global8) para la variante de menor precisión (W6A16, 4,60 GB) y cuantización de pesos y activaciones (W8A16, W8A8) en las restantes, con una variante específica configurada para 4 núcleos de NPU. El empaquetado `.n40pack` y el toolchain `xylo-npu-compiler` / `xylo-npu-runtime` son específicos de Xylolabs y no son compatibles con los formatos habituales del ecosistema (GGUF, safetensors, etc.).

## Capacidades

- Generación de texto e inferencia multimodal del modelo base (pipeline declarado: image-text-to-text).
- Procesamiento de imágenes mediante el codificador de visión incluido (`gemma4_e2b_it_vision_global8_m64.n40pack`).
- Procesamiento de audio mediante el codificador de audio incluido (`gemma4_e2b_it_audio_global8_m64.n40pack`).
- Soporte multilingüe declarado en etiquetas: inglés, coreano y otros idiomas.
- Capacidades adicionales del modelo base (razonamiento, código, matemáticas, tool calling, modo "thinking") no verificadas en la información disponible; la model card no las detalla.

## Casos de uso

- Inferencia multimodal en hardware NPU dedicado: despliegue de un modelo texto+visión+audio en servidores con tarjeta NPU PCIe Xylolabs para clasificación de imágenes o análisis de contenido audiovisual sin depender de GPU.
- Edge computing con acelerador NPU: los ficheros de visión (183 MB) y audio (312 MB) permiten encajar los codificadores en entornos de memoria limitada donde no se dispone de GPU NVIDIA.
- Procesamiento de documentos escaneados con OCR asistido: entrada image-text y salida en inglés o coreano para extracción y resumen de contenidos.
- Atención al cliente multilingüe en inglés y coreano: generación de respuestas de texto sobre NPU con menor consumo energético que una GPU equivalente.
- Prototipado interno de sistemas multimodal sobre el stack Xylolabs: uso del compilador y runtime propios para validar pipelines antes de escalar.
- Evaluación técnica de cuantización: comparar las variantes W6A16 Had+GPTQ frente a W8A16 y W8A8 midiendo calidad frente a tamaño en un caso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware de ejecución: tarjeta NPU PCIe con soporte de `xylo-npu-runtime` v0.16.0 o superior; no se documentan GPU CUDA ni inferencia en CPU.
- Memoria estimada: 5,15 GB para la variante W8A16 más 183 MB (visión) y 312 MB (audio); 4,60 GB para la variante W6A16 Had+GPTQ.
- GPU recomendadas: no aplica; no hay soporte documentado para A100, H100, RTX 4090 ni GPUs de consumo.
- Motor de despliegue: exclusivamente `xylo-npu-runtime` v0.16.0+; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables empaquetados para NPU en formato `.n40pack`, ni se dispone de datos de rendimiento del modelo base para comparar con alternativas de texto+visión+audio.

## Limitaciones y advertencias

- Licencia propietaria `xylolabs-proprietary-1.0` para los ficheros compilados y textos: es necesario revisar el fichero `LICENSE` antes de cualquier uso comercial. El modelo original es Apache 2.0, pero la compilación añade una licencia distinta.
- Dependencia de hardware y runtime muy específicos (NPU PCIe Xylolabs + `xylo-npu-runtime` v0.16.0+): no ejecutable en GPUs estándar ni compatible con toolchains convencionales.
- Modelo no verificado: 0 descargas y 0 likes en el repositorio en la fecha de consulta, creado el 16 de diciembre de 2026.
- Riesgo de alucinación, sesgos y límites de contexto: no documentados en la información disponible.
- Idiomas confirmados limitados a inglés y coreano (más "multilingual" declarado sin idiomas enumerados); el rendimiento fuera de esos idiomas no está verificado.
- Cuantización W6A16 y W8A8 pueden degradar la calidad respecto al modelo base; la model card no aporta mediciones comparativas.
- Contexto máximo no disponible; no debe asumirse capacidad para conversaciones largas sin verificar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-NPU40
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it/tree/4adf15748de9e1a0097b6274cee9c15836c41c37
- Compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Repositorio de la librería de cuantización (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de licencia y avisos (en el propio repositorio): `LICENSE`, `LICENSE-ORIGINAL`, `NOTICE`
