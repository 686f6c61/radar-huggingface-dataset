# saddam213/FLUX.2-klein-base-4B-NPU2

## Resumen

FLUX.2 Klein 4B Base para NPU es una conversión del modelo de generación de imágenes text-to-image FLUX.2-klein-base-4B de Black Forest Labs, empaquetada para ejecutarse en las unidades de procesamiento neuronal (NPU) AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. El autor de la conversión es el usuario saddam213, y el paquete se distribuye a través del runtime .NET `TensorStack.FastFlowLM`.

No se trata de un modelo nuevo ni reentrenado: los pesos originales se han reempaquetado en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador. El resultado es un repositorio de 9,1 GB con 9 archivos que solo funciona en ese runtime concreto y no en otros motores de inferencia.

Su relevancia radica en que permite ejecutar un modelo de difusión de 4.000 millones de parámetros en hardware de consumo con NPU integrada, sin depender de una GPU dedicada. La licencia es Apache 2.0, heredada del modelo original, aunque la model card incluye una restricción geográfica explícita que prohíbe su descarga y uso desde California y el Reino Unido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión text-to-image (conversión para NPU AMD XDNA2); arquitectura interna detallada no disponible |
| Parametros totales | 4B (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos reempaquetados en formatos de bloque para kernels NPU; niveles concretos no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | Formatos propietarios de bloque para NPU AMD XDNA2 (no safetensors ni GGUF estándar); runtime TensorStack.FastFlowLM |

## Arquitectura y entrenamiento

El modelo base es FLUX.2-klein-base-4B de Black Forest Labs, un modelo de difusión para generación de imágenes a partir de texto con 4.000 millones de parámetros. La conversión de saddam213 no modifica la arquitectura ni reentrena los pesos: repaqueta el modelo original en los formatos de bloque que leen los kernels de la NPU XDNA2, e incluye además los pesos del codificador de texto y del decodificador necesarios para la inferencia.

No se dispone de información sobre los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas específicas de esta conversión más allá del reempaquetado de pesos. La model card no documenta ningún proceso de ajuste adicional ni cambios en el pipeline de difusión.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image), única modalidad documentada.
- Ejecución en NPU AMD XDNA2 mediante el paquete .NET `TensorStack.FastFlowLM`.
- Integración como biblioteca .NET: el repositorio se descarga a una carpeta local y se configura como `FastFlowLMOptions.ModelPath`.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (visión, audio, modo thinking): no disponibles; solo generación de imagen.

## Casos de uso

- Generación de ilustraciones en portátiles con Ryzen AI 300: el modelo se ejecuta íntegramente en la NPU integrada, lo que permite crear imágenes sin GPU dedicada ni conexión a la nube, útil para prototipado creativo en equipos de consumo.
- Aplicaciones .NET de escritorio con generación de imágenes embebida: al distribuirse como paquete `TensorStack.FastFlowLM` y cargarse desde una ruta local, se integra en herramientas .NET existentes para generar assets visuales bajo demanda dentro de la propia aplicación.
- Maquetación y generación de imágenes en entornos con restricciones de hardware: en equipos donde no hay GPU discreta pero sí NPU XDNA2, permite incorporar text-to-image en flujos de trabajo internos sin servidores externos.
- Prototipado de interfaces y assets de marketing: la ventana de 4B parámetros permite iterar sobre prompts y estilos en local antes de escalar a modelos mayores en infraestructura dedicada.
- Generación de fondos y elementos gráficos para aplicaciones y juegos: el modelo puede invocarse desde un pipeline .NET para producir recursos visuales consistentes durante el desarrollo, con el modelo cargado en memoria una sola vez.
- Evaluación de modelos de difusión en hardware NPU: sirve para medir rendimiento y calidad de ejecución de un modelo de difusión de 4B parámetros en NPU XDNA2, como referencia para decisiones de despliegue en equipos Ryzen AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad de imagen (FID, CLIP score), ni comparativas de rendimiento, ni datos de latencia o throughput.

## Requisitos de hardware

- NPU: AMD XDNA2 obligatoria; el modelo está empaquetado específicamente para Ryzen AI 300 series y posteriores.
- VRAM/GPU dedicada: no aplica; el modelo está diseñado para ejecutarse en la NPU integrada, no en GPU.
- GPU recomendadas: ninguna; el runtime no soporta otros motores de inferencia.
- Ejecución en GPU de consumo: no disponible; la conversión no funciona con llama.cpp, Ollama, vLLM ni TGI.
- Opciones de despliegue: únicamente el runtime .NET `TensorStack.FastFlowLM`, cargando el directorio del repositorio como `FastFlowLMOptions.ModelPath`.
- Espacio en disco: 9,1 GB para el repositorio (9 archivos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saddam213/FLUX.2-klein-base-4B-NPU2 | 4B | no disponible | no disponible | Apache 2.0 (con restricción geográfica) | Solo NPU AMD XDNA2 vía TensorStack.FastFlowLM |
| black-forest-labs/FLUX.2-klein-base-4B | 4B | no disponible | no disponible | Apache 2.0 | Modelo original; runtimes estándar de difusión |
| Alternativas de difusión text-to-image de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada; la comparación se limita al vínculo con el modelo base original.

## Limitaciones y advertencias

- Restricción geográfica: la model card advierte que el modelo no puede descargarse, accederse ni usarse desde California ni el Reino Unido, por normativa de gobernanza de IA (Assembly Bill 853 y Senate Bill 1000 de California).
- No es un modelo nuevo: los pesos son los del modelo original reempaquetados; cualquier limitación del modelo base aplica íntegramente.
- Solo funciona en NPU AMD XDNA2: no es portable a GPU, CPU ni otros runtimes; no se puede usar con llama.cpp, Ollama, vLLM o TGI.
- Dependencia del runtime .NET `TensorStack.FastFlowLM`: sin ese paquete el repositorio no es utilizable.
- Alcance limitado: solo text-to-image; sin tool calling, agentes ni capacidades multilingües documentadas.
- Idiomas no disponibles: no se especifica el soporte de prompts en distintos idiomas.
- Reputación del autor: el repositorio tiene 0 descargas y 0 likes, y no hay evidencia de validación por parte de la comunidad; conviene verificar la integridad de los archivos antes de usarlo en producción.
- Riesgo de alucinación: no aplica en el sentido textual, pero no hay métricas que garanticen la fidelidad de las imágenes generadas respecto al prompt.

## Enlaces

- Hugging Face: https://huggingface.co/saddam213/FLUX.2-klein-base-4B-NPU2
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Documentación del runtime TensorStack.FastFlowLM: no disponible
