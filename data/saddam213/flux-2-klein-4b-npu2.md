# saddam213/FLUX.2-klein-4B-NPU2

## Resumen

FLUX.2-klein-4B-NPU2 es una conversión del modelo de generación de imágenes FLUX.2-klein-4B de Black Forest Labs, repackado por el usuario saddam213 para ejecutarse sobre las NPUs AMD XDNA2 presentes en los procesadores Ryzen AI 300 y posteriores, mediante el paquete .NET `TensorStack.FastFlowLM`. No se trata de un modelo nuevo ni reentrenado: los pesos originales se reorganizan en los formatos de bloque que esperan los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que se ejecutan a su lado.

El interés de esta conversión es de despliegue: permite ejecutar un modelo de difusión texto-a-imagen de 4B de parámetros en hardware de PC con NPU integrada, sin depender de una GPU dedicada, lo que abre la generación de imágenes local en portátiles y mini-PC con Ryzen AI. La ficha se centra en lo que la model card documenta; los detalles de arquitectura, entrenamiento y benchmarks del modelo base no se detallan en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión texto-a-imagen del base FLUX.2-klein-4B; detalles de arquitectura no documentados en la model card) |
| Parámetros totales | 4B (según el nombre del modelo base) |
| Parámetros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos repackados en formatos de bloque para kernels de NPU XDNA2) |
| Idiomas soportados | no disponibles |
| Licencia | Apache License 2.0 |
| Formato de pesos | formato propietario de TensorStack/FastFlowLM para NPU (no safetensors ni GGUF estándar); 9 archivos, 8,5 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Se trata de FLUX.2-klein-4B de Black Forest Labs, un modelo de generación de imágenes texto-a-imagen con 4B de parámetros según la nomenclatura, y esta conversión mantiene sus pesos reorganizados en los formatos de bloque que leen los kernels de la NPU AMD XDNA2. La conversión incluye además los pesos del codificador de texto y del decodificador que se ejecutan junto al modelo principal.

No hay información en la documentación proporcionada sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de esta conversión más allá del repacking de pesos para NPU y la integración con `TensorStack.FastFlowLM`.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image), según indica la model card.
- Ejecución sobre NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante `TensorStack.FastFlowLM` (.NET).
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte multilingüe ni idiomas concretos.
- No se documentan capacidades de visión, audio, razonamiento o thinking mode.
- El modelo no funciona en otros runtimes distintos de FastFlowLM/NPU XDNA2, según la propia model card.

## Casos de uso

- Generación de imágenes local en portátiles Ryzen AI: el modelo se ejecuta en la NPU XDNA2 integrada, lo que permite crear ilustraciones o assets visuales sin GPU dedicada ni conexión a servicios en la nube.
- Prototipado de pipelines texto-a-imagen en .NET: al distribuirse como paquete `TensorStack.FastFlowLM` con `FastFlowLMOptions.ModelPath`, encaja en aplicaciones .NET que necesiten generar imágenes dentro de la propia aplicación de escritorio.
- Creación de contenido para aplicaciones de escritorio: integración de generación de imágenes bajo demanda en herramientas de diseño, presentaciones o documentación que corran en equipos con Ryzen AI.
- Pruebas de concepto de IA en el borde: evaluación de modelos de difusión en hardware de consumo con NPU para equipos sin GPU, útil en entornos educativos o de investigación de despliegue.
- Generación de assets para desarrollo de videojuegos o prototipos: creación rápida de sprites, texturas o conceptos visuales en la máquina del desarrollador sin depender de APIs externas.
- Automatización de flujos creativos offline: generación de variaciones de imágenes en lote en entornos con requisitos de privacidad o sin acceso a internet, siempre que el equipo disponga de NPU XDNA2 y el runtime FastFlowLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA2 obligatoria: Ryzen AI 300 series y posteriores, según la model card.
- El modelo no funciona en otros runtimes ni, presumiblemente, en GPU o CPU convencionales, ya que los pesos están repackados para los kernels de la NPU.
- Tamaño del repositorio: 9,1 GB (9 archivos, 8,5 GB de pesos y configuración), por lo que se necesita al menos ese espacio en disco más margen para el runtime.
- VRAM estimada: no disponible; la ejecución se realiza en la NPU, no en VRAM de GPU.
- GPU recomendadas: no aplica; el modelo está orientado a NPU XDNA2.
- Opciones de despliegue: `TensorStack.FastFlowLM` (.NET), configurando la carpeta del repositorio como `FastFlowLMOptions.ModelPath`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-NPU2 (esta conversión) | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face (saddam213), solo NPU XDNA2 |
| FLUX.2-klein-4B (original) | 4B | no disponible | no disponible | Apache 2.0 | Hugging Face (black-forest-labs), runtimes estándar de difusión |
| Otros modelos texto-a-imagen de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo base original: misma licencia y mismos derechos, pero distinto formato de pesos y distinto runtime (NPU XDNA2 frente a los runtimes habituales del modelo original).

## Limitaciones y advertencias

- Restricción de hardware y runtime: solo funciona en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) con el paquete .NET `TensorStack.FastFlowLM`; no es portable a otros entornos.
- Es una conversión, no un modelo nuevo: los pesos se han repackado y no se ha reentrenado; cualquier limitación del modelo base se hereda.
- No hay información sobre sesgos, tasas de alucinación visual ni calidad de generación en la documentación proporcionada.
- No se documentan idiomas soportados ni limitaciones de contexto.
- Licencia Apache 2.0: permite uso comercial, pero los derechos pertenecen a los autores originales (Black Forest Labs); el texto de la licencia se incluye en el repositorio y en `model.config`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de funcionamiento ni de soporte.
- No se documenta pipeline de Hugging Face ni integración con herramientas estándar (diffusers, ComfyUI, etc.).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saddam213/FLUX.2-klein-4B-NPU2
- Modelo base original: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
