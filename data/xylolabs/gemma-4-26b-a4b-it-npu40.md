# Xylolabs/gemma-4-26B-A4B-it-NPU40

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-NPU40` es un paquete de pesos cuantizados y compilados de `google/gemma-4-26B-A4B-it` (revisión `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`), distribuido por Xylolabs Inc. No es un modelo entrenado desde cero, sino una conversión del decodificador de texto del Gemma 4 MoE para ejecutarse sobre tarjetas NPU PCIe mediante el compilador `xylo-npu-compiler` y el runtime `xylo-npu-runtime` (v0.16.0 o superior). El artefacto contiene un único fichero `gemma-4-26b-a4b-it-npu40.n40pack` de 18,01 GB en formato propietario `n40pack`, con expertos en 4 y 6 bits, atención en 6 bits y activaciones en 16 bits.

El modelo base es un transformer de mezcla de expertos (MoE) de 26B parámetros totales con 4B activos por token, etiquetado como `it` (instruction-tuned). Este paquete resulta relevante porque permite desplegar ese modelo en aceleradores NPU en lugar de GPU convencionales, reduciendo el peso en memoria desde la huella en precisión original hasta 18 GB. La licencia del paquete compilado es propietaria (`xylolabs-proprietary-1.0`), mientras que el modelo original permanece bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según el modelo base `google/gemma-4-26B-A4B-it`); empaquetado y compilado para NPU PCIe |
| Parametros totales | 26B (modelo base) |
| Parametros activos | 4B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos en 4 y 6 bits; atención en 6 bits; activaciones en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | `xylolabs-proprietary-1.0` para los ficheros compilados; Apache 2.0 para el modelo original |
| Formato de pesos | `n40pack` (fichero único `gemma-4-26b-a4b-it-n40pack`, 18,01 GB) |

## Arquitectura y entrenamiento

El paquete contiene exclusivamente el decodificador de texto del modelo base Gemma 4 26B-A4B-it, una arquitectura de mezcla de expertos con 26B parámetros totales y 4B activos por token. La conversión aplica cuantización mixta: expertos en 4 y 6 bits, capas de atención en 6 bits y activaciones en 16 bits, seguida de compilación con `xylo-npu-compiler` para generar el formato `n40pack` que consume `xylo-npu-runtime` v0.16.0 o superior.

No hay información disponible en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de ajuste por instrucciones (RLHF/DPO/SFT) ni innovaciones técnicas específicas del modelo base. El proceso de conversión y empaquetado fue realizado por Jiyong Youn (hletrd) en Xylolabs Inc., según el fichero NOTICE.

## Capacidades

- Generación de texto e instrucciones en modo conversacional (variante `it` del modelo base).
- Razonamiento y procesamiento de contexto mediante el decodificador de texto del Gemma 4 MoE.
- Capacidades de código y matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados en la model card).
- Capacidades especiales (modo thinking, visión, audio): no disponible. El paquete incluye únicamente el decodificador de texto.
- Ejecución en hardware NPU PCIe a través de `xylo-npu-runtime`.

## Casos de uso

- Despliegue en servidores con tarjetas NPU PCIe: el paquete está compilado específicamente para este hardware y permite ejecutar un MoE de 26B con 4B activos sin GPU, con una huella de 18 GB en memoria.
- Inferencia de texto autoalojada con presupuesto de memoria reducido: la cuantización mixta (expertos 4/6 bits, atención 6 bits) rebaja el requisito de memoria frente al modelo en precisión original, útil en nodos con NPU y RAM limitada.
- Integración en pipelines de generación de texto por lotes: el formato `n40pack` y el runtime `xylo-npu-runtime` permiten cargar el modelo como artefacto único en servicios de inferencia internos.
- Evaluación comparativa de cuantización: útil para medir la pérdida de calidad de la cuantización 4/6 bits frente al Gemma 4 26B-A4B-it original en tareas de instrucciones.
- Prototipado de asistentes conversacionales en entornos con aceleradores NPU: la variante `it` del modelo base está orientada a seguir instrucciones en diálogo.
- Pruebas de portabilidad de modelos MoE a stack NPU propietario: el paquete sirve como referencia para validar el compilador y el runtime de Xylolabs con un modelo de 26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el fichero `n40pack` ocupa 18,01 GB; se requiere al menos esa cantidad de memoria en la NPU más el overhead del runtime.
- Hardware objetivo: tarjeta NPU PCIe compatible con `xylo-npu-compiler` y `xylo-npu-runtime` v0.16.0 o superior. No se especifican modelos concretos de tarjeta.
- GPU consumer: no aplica; el formato `n40pack` está compilado para NPU, no para CUDA ni ROCm.
- Opciones de despliegue: `xylo-npu-runtime` v0.16.0+. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-NPU40 | 26B totales / 4B activos | no disponible | n40pack (18,01 GB) | xylolabs-proprietary-1.0 (compilado); Apache 2.0 (base) | NPU PCIe |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | safetensors (modelo original) | Apache 2.0 | GPU/CPU |
| Otras cuantizaciones del mismo modelo base | 26B totales / 4B activos | no disponible | GGUF, AWQ, etc. | Apache 2.0 | GPU/CPU |

La diferencia principal frente al modelo base y a cuantizaciones estándar es el formato propietario y el hardware objetivo (NPU en lugar de GPU), junto con la licencia propietaria del paquete compilado.

## Limitaciones y advertencias

- Licencia propietaria `xylolabs-proprietary-1.0` para los ficheros compilados: el uso comercial del paquete está sujeto a los términos de esa licencia, distinta del Apache 2.0 del modelo original.
- Dependencia de hardware y software propietarios: requiere `xylo-npu-runtime` v0.16.0 o superior y una NPU PCIe compatible; no es portable a GPU ni CPU con los runtimes habituales.
- Solo incluye el decodificador de texto: no se distribuyen componentes multimodales del modelo base, si los hubiera.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento en castellano ni en otros idiomas sin evaluarlo.
- Longitud de contexto no disponible: no se conoce la ventana máxima efectiva tras la compilación.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad ni de sesgo para este paquete; el comportamiento hereda el del modelo base sin datos de verificación.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la degradación introducida por la cuantización 4/6 bits.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de usuarios y soporte muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NPU40
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Compilador: https://github.com/XylolabsInc/xylo-npu-compiler
- Runtime: https://github.com/XylolabsInc/xylo-npu-runtime
- Repositorio de assets/licencia: https://github.com/XylolabsInc/tensix-bfp-gptq
