# szybkie-ai/SkrootLM-4B-WebGPU

## Resumen

SkrootLM-4B-WebGPU es la variante empaquetada para el motor WebGPU de szybkie.ai del modelo base SkrootLM-4B de 4.000 millones de parámetros, desarrollado por szybkie-ai. Esta versión concreta redistribuye los pesos en cuantización de 4 bits con una única tabla de embeddings compartida y una capa de predicción multi-token pensada para decodificación especulativa, con el objetivo de ejecutar inferencia directamente en un navegador de escritorio. El modelo base está vinculado a Qwen3.5-4B a través del enlace de licencia de la model card, aunque la relación exacta con ese linaje no se detalla en la información disponible. El tamaño del repositorio es de 2,5 GB y la licencia declarada es Apache 2.0. Es relevante ahora porque permite despliegues de un LLM de 4B completamente en cliente, sin servidor ni API, reduciendo costes de infraestructura y evitando la salida de datos del dispositivo. No se dispone de datos sobre arquitectura interna, longitud de contexto ni composición del entrenamiento más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base SkrootLM-4B; la model card menciona una capa de predicción multi-token para decodificación especulativa) |
| Parametros totales | 4B (según el nombre del modelo; no se detalla el desglose) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (WebGPU); el modelo base también ofrece 16 bits, GGUF y MLX 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados para el motor WebGPU de szybkie.ai (no se especifica el formato contenedor exacto) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura del modelo base (no se confirma si es un transformer denso, MoE o híbrido). Lo que sí se indica es que esta variante WebGPU incluye una capa de predicción multi-token que habilita decodificación especulativa, una técnica que genera varios tokens candidatos por paso y los verifica, reduciendo el número de pasos secuenciales y la latencia en el navegador. También se especifica una única tabla de embeddings compartida (tied embeddings), lo que reduce el número de parámetros almacenados.

No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones adicionales como atención lineal o mecanismos híbridos. El enlace de licencia apunta al repositorio de Qwen3.5-4B, lo que sugiere una posible ascendencia o inspiración en esa familia, pero no se confirma en la model card.

## Capacidades

- Generación de texto en el navegador mediante WebGPU, sin backend remoto.
- Decodificación especulativa con una capa de predicción multi-token para acelerar la generación.
- Ejecución local en cliente con pesos de 4 bits y tabla de embeddings compartida, lo que facilita el despliegue en dispositivos de escritorio.
- Disponibilidad en múltiples formatos del mismo modelo base: 16 bits, GGUF y MLX 4-bit, además de esta versión WebGPU.
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo; no disponible.

## Casos de uso

- Asistente de texto embebido en una aplicación web: el modelo se ejecuta en el navegador del usuario, por lo que la aplicación puede ofrecer generación de texto sin servidor de inferencia ni coste por token.
- Procesamiento de documentos sensibles en cliente: al no enviar datos a un servidor externo, es adecuado para resúmenes o extracción de información sobre textos que el usuario no quiere subir a la nube.
- Demos y prototipos interactivos: el enlace de demo pública en szybkie.ai permite integrar un chat funcional en una página sin levantar infraestructura de GPU.
- Aplicaciones offline o de baja conectividad: una vez cargados los pesos, la inferencia en WebGPU no depende de una API remota, lo que encaja en entornos con red intermitente.
- Educación y experimentación con LLM: estudiantes e investigadores pueden probar un modelo de 4B directamente en el navegador con un coste de infraestructura nulo.
- Herramientas de escritorio basadas en web (Electron, Tauri con WebView): el paquete WebGPU encaja en aplicaciones de escritorio que usan tecnologías web y quieren incorporar generación de texto local.
- Reducción de latencia en flujos interactivos: la capa de predicción multi-token está pensada para disminuir el tiempo por token percibido en interfaces de conversación, aunque no se aportan cifras medidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 4B parámetros en 4 bits y tabla de embeddings compartida, el repositorio ocupa 2,5 GB, lo que da una cota superior aproximada del espacio de pesos en memoria; el consumo real de GPU en WebGPU no se documenta.
- GPU recomendadas: no se especifican modelos concretos. La ejecución depende de que el navegador y el sistema operativo expongan WebGPU sobre la GPU del dispositivo.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas de escritorio con WebGPU habilitado, dado el tamaño de 2,5 GB del repositorio, pero no hay confirmación ni lista de modelos soportados en la información disponible.
- Opciones de despliegue: motor WebGPU propio de szybkie.ai en navegador de escritorio; para otros entornos existen las variantes 16 bits, GGUF (compatible con llama.cpp y derivados) y MLX 4-bit (Apple Silicon).
- Latencia y throughput: no disponibles. La model card menciona la decodificación especulativa como mecanismo de aceleración, pero no publica cifras.

## Comparativa con modelos similares

No hay información suficiente para construir una comparativa con alternativas concretas: no se dispone de benchmarks ni de especificaciones detalladas del propio modelo base (contexto, idiomas, arquitectura). Como referencia de linaje, la model card enlaza la licencia de Qwen3.5-4B, pero no se confirma que SkrootLM-4B-WebGPU sea una cuantización directa de ese modelo ni se aportan datos de rendimiento comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SkrootLM-4B-WebGPU | 4B (según el nombre) | No disponible | Apache 2.0 | Hugging Face y demo en szybkie.ai |
| SkrootLM-4B (16 bits) | 4B (según el nombre) | No disponible | Apache 2.0 | Hugging Face |
| SkrootLM-4B-GGUF | 4B (según el nombre) | No disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | No disponible | No disponible | Apache 2.0 (enlace de licencia del repositorio) | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta el dataset de entrenamiento ni procesos de alineación.
- Riesgo de alucinación: no cuantificado; como cualquier LLM de 4B sin benchmarks publicados, el riesgo no puede evaluarse con datos.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se indican, por lo que no se puede garantizar su comportamiento en tareas de contexto largo ni en castellano.
- Restricciones de licencia: la licencia declarada es Apache 2.0, que permite uso comercial, pero el enlace de licencia apunta a Qwen3.5-4B; conviene verificar que las condiciones de la model card y del modelo base sean coherentes antes de un despliegue comercial.
- Dependencia de WebGPU: la inferencia en navegador requiere un navegador y un sistema operativo con WebGPU habilitado; no se detallan las combinaciones soportadas ni el comportamiento en dispositivos sin esa capacidad.
- Cuantización de 4 bits: puede degradar la calidad respecto a la variante de 16 bits; no se publican comparativas de calidad entre ambas versiones.
- Madurez del artefacto: el repositorio se creó el 28 de diciembre de 2026 y no tiene descargas ni likes registrados en el momento de la consulta, por lo que su validación por la comunidad es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szybkie-ai/SkrootLM-4B-WebGPU
- Demo en navegador: https://www.szybkie.ai/en/skrootlm/play/
- Modelo base (16 bits): https://huggingface.co/szybkie-ai/SkrootLM-4B
- Variante GGUF: https://huggingface.co/szybkie-ai/SkrootLM-4B-GGUF
- Variante MLX 4-bit: https://huggingface.co/szybkie-ai/SkrootLM-4B-MLX-4bit
- Licencia referenciada (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
