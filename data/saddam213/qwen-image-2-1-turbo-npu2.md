# saddam213/Qwen-Image-2.1-Turbo-NPU2

## Resumen

Qwen-Image-2.1-Turbo-NPU2 es una conversión del modelo de generación de imágenes Qwen/Qwen-Image-2.1-Turbo, publicada por el usuario saddam213, para ejecutarse sobre las unidades de procesamiento neuronal (NPU) AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. No se trata de un modelo nuevo ni reentrenado: los pesos originales se han reempaquetado en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que se ejecutan a su lado.

La relevancia de esta conversión es de despliegue: permite ejecutar un modelo de difusión texto-a-imagen en hardware de consumo con NPU AMD, sin depender de GPU dedicada, mediante el paquete .NET `TensorStack.FastFlowLM`. El repositorio ocupa 17,7 GB (16,5 GB en 9 archivos: `model.config`, pesos y tokenizador) y está distribuido bajo la Qwen Research License, de uso exclusivamente no comercial.

No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas soportados en la documentación proporcionada; todos esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion texto-a-imagen, segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos reempaquetados en formatos de bloque para kernels NPU XDNA2 (no se detalla el esquema numerico) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License, solo uso no comercial) |
| Formato de pesos | formatos de bloque propietarios de TensorStack.FastFlowLM (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base Qwen-Image-2.1-Turbo: no se indica si el generador es un transformer de difusion, un modelo de flujo o una variante híbrida, ni se detallan el número de parámetros, los tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica del modelo original.

Lo único documentado es el proceso de conversión: los pesos del modelo original se han repackado en los formatos de bloque que consumen los kernels de la NPU AMD XDNA2, incluyendo los pesos del codificador de texto y del decodificador que se ejecutan junto al generador. El resultado solo funciona en el runtime `TensorStack.FastFlowLM` (.NET) y no es portable a otros runtimes. El autor indica explícitamente que no es un modelo nuevo ni reentrenado y que todos los derechos permanecen en los autores originales.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image), según la model card.
- Ejecución en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante el paquete .NET `TensorStack.FastFlowLM`.
- Incluye el tokenizador y los pesos del codificador de texto y del decodificador necesarios para el pipeline completo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento.
- No se documenta soporte multilingüe; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Generación de imágenes en portátiles con Ryzen AI: el modelo se ejecuta en la NPU XDNA2 integrada, lo que permite generar imágenes sin GPU dedicada y con menor consumo energético que una ejecución en CPU o GPU.
- Prototipado de pipelines texto-a-imagen en .NET: al distribuirse como paquete `TensorStack.FastFlowLM` con `FastFlowLMOptions.ModelPath`, se integra directamente en aplicaciones .NET de escritorio o servicios locales.
- Investigación académica en hardware de consumo: la licencia Qwen Research License permite uso no comercial, adecuado para experimentos de laboratorio o tesis sobre difusión en NPU.
- Evaluación de kernels NPU para difusión: el repositorio sirve como referencia de cómo se repackan los pesos de un modelo de difusión para kernels XDNA2.
- Demos locales sin conexión: al ser un repositorio autocontenido (16,5 GB en 9 archivos), se puede descargar a una carpeta y ejecutar sin dependencias de red ni servicios en la nube.
- Comparativas de rendimiento NPU frente a GPU: útil para medir latencia y throughput de generación de imágenes en Ryzen AI frente a alternativas en GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA2 integrada en procesadores Ryzen AI 300 series o posteriores (requisito explícito de la model card).
- Almacenamiento: 17,7 GB de tamaño de repositorio (16,5 GB en 9 archivos).
- VRAM estimada: no disponible; el modelo está pensado para ejecutarse en NPU, no en GPU.
- GPU recomendadas: no aplica; la conversión no funciona en otros runtimes ni, según la model card, fuera de `TensorStack.FastFlowLM`.
- Opciones de despliegue: exclusivamente el paquete .NET `TensorStack.FastFlowLM`, configurando la carpeta del repositorio como `FastFlowLMOptions.ModelPath`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-NPU2 | Conversion NPU de difusion texto-a-imagen | no disponible | no disponible | qwen-research (no comercial) | TensorStack.FastFlowLM (.NET) |
| Qwen/Qwen-Image-2.1-Turbo | Modelo original de difusion texto-a-imagen | no disponible | no disponible | qwen-research (no comercial) | no disponible en la informacion |
| Otras conversiones NPU XDNA2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo base Qwen/Qwen-Image-2.1-Turbo, del que esta conversión hereda pesos y licencia. No se dispone de datos de parámetros, contexto ni rendimiento de ninguno de los dos, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia Qwen Research License: uso exclusivamente no comercial (investigación). Cualquier uso comercial requiere licencia aparte de los autores originales.
- Dependencia total del runtime `TensorStack.FastFlowLM` (.NET): el modelo no funciona en otros runtimes ni en GPU.
- Requiere hardware específico: NPU AMD XDNA2 en Ryzen AI 300 series o posteriores; no es ejecutable en equipos sin esa NPU.
- Es una conversión de pesos, no un modelo nuevo: cualquier sesgo, riesgo de alucinación visual o limitación del modelo original se hereda sin cambios.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación ni de estabilidad en producción.
- El pipeline de Hugging Face no está disponible, lo que impide usar la inferencia gestionada de la plataforma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saddam213/Qwen-Image-2.1-Turbo-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo/blob/main/LICENSE
