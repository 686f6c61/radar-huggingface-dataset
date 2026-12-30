# Xylolabs/LFM2.5-2.6B-Mobilint-ARIES

## Resumen

LFM2.5-2.6B-Mobilint-ARIES es un paquete cuantizado y compilado del modelo LiquidAI/LFM2.5-2.6B, publicado por Xylolabs para ejecutarse en el acelerador NPU Mobilint ARIES (MLA100). No es un modelo nuevo entrenado desde cero: es un checkpoint BF16 original convertido a precisión W8A16/O16 y empaquetado en el formato propietario `.mxqpack` que consume el runtime `aries-rt`. La arquitectura subyacente es la de LFM2.5-2.6B, un transformer híbrido con capas de convolución corta ("shortconv") de Liquid AI, con 2.600 millones de parámetros y una ventana de contexto de 128.000 tokens.

Su relevancia práctica es acotada pero concreta: permite desplegar un modelo de 2,6B con capacidades agénticas en hardware NPU de borde sin depender de GPUs. Según los datos del autor, el bundle ocupa 3,28 GB en disco, requiere 2,54 GiB de DRAM de la NPU y alcanza 20,20 tok/s en decodificación, con un TTFT de 207,3 ms a 128 tokens y un consumo de 24,54 W (1,215 J/token). La fidelidad frente al modelo FP32 se mide con divergencia KL de 0,0067 en WikiText-2 y 0,0033 en prompts de chat.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 21 de diciembre de 2026 y actualizado el 30 de diciembre de 2026. La licencia del paquete compilado es propietaria de Xylolabs, mientras que el modelo original permanece bajo LFM Open License v1.0 con restricción comercial para entidades con ingresos anuales de 10 millones de dólares o más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de convolucion corta (shortconv), arquitectura LFM2 de Liquid AI |
| Parametros totales | 2,6B (modelo base); el empaquetado .mxqpack no cambia el numero de parametros |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 128.000 tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | W8A16 (Global8): pesos a 8 bits, activaciones a 16 bits, salida O16; unico bundle publicado |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, japones, coreano y espanol |
| Licencia | Xylolabs Proprietary License 1.0 para el paquete compilado; LFM Open License v1.0 para el modelo original |
| Formato de pesos | `.mxqpack` (formato de bundle de Mobilint ARIES); no se distribuyen safetensors ni GGUF en este repositorio |
| Tamano del repositorio | 3,3 GB (bundle de 3,28 GB) |
| Pipeline | text-generation |
| Libreria | mobilint |

## Arquitectura y entrenamiento

El modelo base LFM2.5-2.6B emplea la arquitectura LFM2 de Liquid AI, descrita en el arXiv 2511.23404 referenciado en las etiquetas del repositorio: un transformer híbrido que combina capas de atención con capas de convolución corta (shortconv), diseñado específicamente para despliegue en dispositivo. El contexto alcanza 128.000 tokens. Liquid AI indica que el modelo fue sometido a post-entrenamiento agéntico, entrenándose dentro de los arneses de agentes más populares con refuerzo para mejorar la compatibilidad de tool calling e instrucciones multi-paso. No se dispone en la información proporcionada de datos sobre el número exacto de tokens de entrenamiento, composición del dataset ni si hubo DPO o RLHF clásico más allá del post-entrenamiento con aprendizaje por refuerzo agéntico mencionado.

La contribución de Xylolabs en este repositorio no es de entrenamiento, sino de compresión y compilación: toma el checkpoint BF16 de LiquidAI/LFM2.5-2.6B (commit `3048f2902e`) y lo cuantiza a W8A16/O16 con una configuración "Global8", compilándolo mediante `mblt-open-compiler` (build de desarrollo anterior a la v0.1.1) para su uso con `mblt-open-runtime` v0.2.1 o superior y `aries-open-driver` 1.15.0 sobre el dispositivo `/dev/aries0`. La cuantización se evalúa comparando logits y top-1 frente a la versión FP32 de Hugging Face: 95,31% de top-1 en WikiText-2 y 98,05% en prompts de chat EN+KO.

## Capacidades

- Generación de texto en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Soporte para casos de uso agénticos: la model card del modelo base lo describe como competitivo con modelos cuatro veces más grandes en uso de herramientas, seguimiento de instrucciones y tareas multi-paso.
- Compatibilidad con plantillas de chat: el runtime debe ser `aries-rt` v0.2.1 o superior, ya que versiones anteriores no aplican correctamente la plantilla de chat con `--chat`.
- Inferencia en NPU Mobilint ARIES (MLA100) con prefill batcheado de 8 núcleos y `M=64` en la configuración medida.
- Decodificación greedy utilizada en las mediciones publicadas.
- No se documentan en la información disponible capacidades de visión, audio, modo de razonamiento explícito ni decodificación especulativa.

## Casos de uso

- Asistentes conversacionales en dispositivo de borde: el modelo puede servir chats multi-turno con hasta 128.000 tokens de contexto en un NPU MLA100, sin GPU y con un consumo medido de 24,54 W, lo que lo hace apto para electrónica embebida y equipos de bajo presupuesto energético.
- Automatización de agentes con uso de herramientas: el post-entrenamiento agéntico de LFM2.5 y el soporte de plantilla de chat en `aries-rt` permiten construir flujos de function calling y razonamiento multi-paso en entornos sin acceso a la nube.
- Generación y revisión de código en local: el prompt de ejemplo de la model card solicita una función Python `is_prime(n)`, lo que indica soporte razonable para tareas de programación de pequeño y medio alcance en un entorno aislado.
- Procesamiento de documentos largos en castellano: con 128.000 tokens de contexto y español entre los idiomas soportados, resulta viable resumir o extraer información de documentos extensos sin fragmentación agresiva.
- Despliegue industrial con presupuesto térmico estricto: las métricas de 1,215 J/token y 24,54 W permiten planificar el dimensionamiento energético de flotas de dispositivos de inferencia en fábrica o campo.
- Evaluación de cuantización y reproducibilidad: los ficheros `BENCHMARKS.md`, `MANIFEST` y SHA-256 publicados permiten auditar la fidelidad del bundle frente al modelo FP32 como paso previo a un despliegue en producción.

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren a la fidelidad de la cuantización y al rendimiento del hardware, no a benchmarks académicos estándar.

| Metrica | Valor | Entorno |
|---|---|---|
| WikiText-2 KL (256 tokens) | 0,0067 | Greedy decode, Global8, frente a FP32 |
| WikiText-2 top-1 | 95,31% | Greedy decode, Global8, frente a FP32 |
| Chat EN+KO KL | 0,0033 | Greedy decode, Global8, frente a FP32 |
| Chat EN+KO top-1 | 98,05% | Greedy decode, Global8, frente a FP32 |
| Throughput (tg128) | 20,20 tok/s | MLA100, PCIe 4.0 x8, fw 1.2.8, Ryzen 5 9600X, 64 GB DDR5 |
| TTFT @ 128 | 207,3 ms | Mismo entorno |
| Consumo | 24,54 W | Mismo entorno |
| Energia por token | 1,215 J/tok | Mismo entorno |
| Tamano en disco | 3,28 GB | Bundle `.mxqpack` |
| DRAM de la NPU | 2,54 GiB | Mismo entorno |

No se han publicado resultados de benchmarks como MMLU, HumanEval o GSM8K en la información disponible. La model card del modelo base cita 220 tok/s en Apple M5 Max y 113 tok/s en CPU AMD Ryzen con menos de 2,5 GB de memoria, pero esos datos corresponden a LFM2.5-2.6B ejecutado en otro hardware y no a este bundle.

## Requisitos de hardware

- Acelerador: NPU Mobilint ARIES (MLA100), único hardware soportado por el bundle `.mxqpack`.
- Software: `aries-open-driver` 1.15.0, `mblt-open-runtime` v0.2.1 o superior (proporciona `aries-rt`) y dispositivo `/dev/aries0` disponible.
- Memoria: 2,54 GiB de DRAM de la NPU y 3,28 GB de almacenamiento para el fichero `.mxqpack`.
- Entorno de referencia medido: PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB de DDR5 y Ubuntu 26.04.1 LTS.
- GPU: no aplica; no se documenta ejecución en CUDA, ROCm ni Metal en este repositorio.
- Opciones de despliegue: `aries-rt` mediante el subcomando `pack-llm` con `--chat` y `--max-tokens`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,20 tok/s en `tg128`, TTFT de 207,3 ms a 128 tokens, 24,54 W y 1,215 J/token con decodificación greedy y prefill batcheado Global8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-Mobilint-ARIES | 2,6B | 128.000 | NPU Mobilint MLA100 | Xylolabs Proprietary 1.0 (bundle) + LFM Open License v1.0 (base) | Hugging Face, 0 descargas |
| LiquidAI/LFM2.5-2.6B | 2,6B | 128.000 | GPU, CPU, Apple Silicon | LFM Open License v1.0 | Hugging Face, modelo upstream |
| LFM2.5-2.6B-Base | 2,6B | No disponible en la informacion | GPU, CPU, Apple Silicon | LFM Open License v1.0 | Hugging Face, enlazado desde el upstream |
| Otros modelos de 2-3B cuantizados en GGUF | No disponible | No disponible | CPU y GPU de consumo | Variable | No disponible en la informacion |

La comparación más directa es con el propio upstream LFM2.5-2.6B: idéntica arquitectura y contexto, pero el bundle de Xylolabs cambia el backend de ejecución (NPU ARIES en lugar de GPU o CPU), la precisión (W8A16/O16) y la licencia del artefacto compilado. No se dispone de datos públicos de rendimiento de terceros para comparar frente a otros paquetes de cuantización en el mismo hardware.

## Limitaciones y advertencias

- Licencia propietaria: los ficheros compilados están bajo Xylolabs Proprietary License 1.0, más restrictiva que la licencia del modelo base. El uso comercial por entidades con ingresos anuales iguales o superiores a 10 millones de dólares requiere una licencia separada de Liquid AI, Inc.
- Dependencia de hardware: el bundle solo funciona en NPU Mobilint ARIES (MLA100) con el driver y runtime específicos; no es portable a GPU ni CPU.
- Versionado del runtime: con `aries-rt` anterior a v0.2.1 la opción `--chat` no aplica la plantilla de chat del modelo, lo que degrada la calidad de las respuestas conversacionales.
- Compilador de desarrollo: el bundle se generó con una build de desarrollo de `mblt-open-compiler` anterior a v0.1.1, no con una versión estable.
- Sin benchmarks académicos: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares en la información disponible, por lo que las afirmaciones de la model card upstream sobre competitividad agéntica no están verificadas en este artefacto.
- Riesgo de alucinación: inherente a los modelos de 2,6B parámetros; la cuantización W8A16 introduce además una pérdida medible de fidelidad (95,31% de coincidencia top-1 en WikiText-2).
- Adopción incipiente: el repositorio registra 0 descargas y 0 likes en la fecha de consulta, sin evidencia pública de despliegues en producción.
- Aviso de marcas: es un proyecto comunitario independiente, sin afiliación ni respaldo de Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint.
- Idiomas: la evaluación de fidelidad de la cuantización se realizó sobre WikiText-2 y prompts EN+KO; no se han publicado mediciones específicas para español, árabe, chino, francés, alemán o japonés.
- Reconstrucción reciente: el 28 de diciembre de 2026 se reconstruyó el fichero `.mxqpack` sin cambios en pesos, tamaño ni resultados; conviene verificar el SHA-256 en el `MANIFEST` antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B (commit `3048f2902ed66200b45e63a9610e026785fc3607`)
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/lfm2.5-2.6b-mobilint-aries/
- Repositorio mblt-open-suite: https://github.com/XylolabsInc/mblt-open-suite
- Compilador mblt-open-compiler: https://github.com/XylolabsInc/mblt-open-compiler
- Runtime mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Driver aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de la arquitectura LFM2: arXiv 2511.23404
- Blog de Liquid AI sobre LFM2.5-2.6B: https://www.liquid.ai/blog/lfm2-5-2-6b
- Documentación de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de LFM: https://playground.liquid.ai/
- Demo WebGPU: https://huggingface.co/spaces/LiquidAI/LFM2.5-2.6B-WebGPU
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Ficheros incluidos en el repositorio: LICENSE, LICENSE-ORIGINAL, NOTICE, BENCHMARKS.md, MANIFEST
