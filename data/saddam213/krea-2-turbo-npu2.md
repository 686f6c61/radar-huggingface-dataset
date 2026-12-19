# saddam213/Krea-2-Turbo-NPU2

## Resumen

Krea-2-Turbo-NPU2 es una conversión del modelo de generación de imágenes Krea-2-Turbo (desarrollado por Krea) para ejecutarse en las NPU AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. El autor de la conversión es el usuario de Hugging Face saddam213, y el paquete de ejecución es TensorStack.FastFlowLM, una biblioteca .NET. No se trata de un modelo nuevo ni reentrenado: los pesos originales se reempaquetan en los formatos de bloque que leen los kernels de la NPU, junto con el codificador de texto y el decodificador necesarios.

La relevancia de esta ficha radica en que permite ejecutar un modelo de difusión texto-a-imagen en hardware de consumo con NPU integrada, sin depender de GPU dedicada, algo poco habitual en el ecosistema de modelos de imagen open source. El repositorio ocupa 19,9 GB (18,5 GB en 9 archivos) e incluye el archivo `model.config`, los pesos y el tokenizador. La licencia es la Krea 2 Community License, que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (conversión del original para kernels NPU XDNA2); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Repackeado en formatos de bloque para NPU (XDNA2); niveles concretos no disponibles |
| Idiomas soportados | no disponible (prompts de texto; idiomas no especificados) |
| Licencia | krea-2-community-license |
| Formato de pesos | Formatos de bloque propietarios de TensorStack.FastFlowLM para NPU, con `model.config` y tokenizador incluidos |

## Arquitectura y entrenamiento

Se trata de una conversión de pesos, no de un entrenamiento nuevo. El modelo original Krea-2-Turbo es un generador texto-a-imagen; esta versión reempaqueta sus pesos en los formatos de bloque que consumen los kernels de la NPU AMD XDNA2, e incluye los pesos del codificador de texto y del decodificador que se ejecutan junto al modelo principal. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo original usó RLHF, DPO u otras técnicas de ajuste.

La innovación técnica destacable es la adaptación a NPU: el modelo solo funciona en el runtime TensorStack.FastFlowLM (.NET) y no es portable a otros runtimes. Requiere hardware AMD XDNA2 (Ryzen AI 300 o posterior).

## Capacidades

- Generación de imágenes a partir de texto (text-to-image).
- Ejecución en NPU AMD XDNA2 integrada en procesadores Ryzen AI 300 y posteriores.
- Integración mediante el paquete .NET TensorStack.FastFlowLM, configurando la carpeta del modelo como `FastFlowLMOptions.ModelPath`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.
- Capacidades multilingües no documentadas.

## Casos de uso

- Generación de imágenes en portátiles con Ryzen AI 300 sin GPU dedicada: el modelo se ejecuta en la NPU integrada mediante FastFlowLM, lo que permite crear ilustraciones o prototipos visuales en equipos de consumo.
- Prototipado de assets para aplicaciones .NET: al integrarse como paquete NuGet/.NET, se puede invocar desde una aplicación de escritorio para generar iconos, fondos o ilustraciones bajo demanda.
- Flujos de trabajo offline y privados: al ejecutarse localmente en la NPU, las peticiones de generación no salen del equipo, útil en entornos con requisitos de privacidad.
- Automatización de contenido visual en herramientas internas: generación por lotes de imágenes para documentación, presentaciones o material de marketing en un equipo de desarrollo con hardware Ryzen AI.
- Evaluación de despliegue en NPU: sirve como referencia para medir latencia y consumo energético de modelos de difusión en XDNA2 frente a ejecución en CPU o GPU.
- Integración en pipelines .NET de escritorio: al estar empaquetado para FastFlowLM, encaja en aplicaciones Windows/.NET existentes sin añadir dependencias de Python ni CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA2 obligatoria: procesadores Ryzen AI 300 series y posteriores.
- No funciona en otros runtimes ni, según la model card, fuera del ecosistema TensorStack.FastFlowLM.
- Tamaño del repositorio: 19,9 GB (18,5 GB en 9 archivos), espacio en disco necesario para descargar el modelo completo.
- No se indica que funcione en GPU consumer (RTX 4090, etc.) ni en CPU; el runtime objetivo es la NPU.
- Despliegue: paquete .NET TensorStack.FastFlowLM, configurando `FastFlowLMOptions.ModelPath` con la carpeta del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-Turbo-NPU2 (esta ficha) | Difusión texto-a-imagen, conversión NPU | no disponible | no disponible | krea-2-community-license | Hugging Face (saddam213) |
| Krea-2-Turbo (original) | Difusión texto-a-imagen | no disponible | no disponible | krea-2-community-license | Hugging Face (krea) |
| Otros modelos de imagen open source (p. ej. Stable Diffusion, FLUX) | Difusión texto-a-imagen | no disponible en esta búsqueda | no disponible | variables | Hugging Face |

La comparación se limita al modelo original y a la categoría general; no se dispone de datos de parámetros, contexto ni rendimiento de los alternativos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión, no un modelo nuevo: no funciona en otros runtimes distintos de TensorStack.FastFlowLM.
- Requiere hardware AMD XDNA2 (Ryzen AI 300 o posterior); no es ejecutable en GPU o CPU convencionales según la documentación.
- La licencia Krea 2 Community License limita el uso comercial; hay que leerla antes de usar el modelo en producción.
- No se documentan sesgos, riesgo de alucinación visual, idiomas soportados ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación.
- El pipeline de Hugging Face no está disponible, por lo que no se puede usar con las herramientas estándar de la plataforma.
- Al descargar o usar los archivos se aceptan los términos de la licencia incluida en el repositorio y en `model.config`.

## Enlaces

- Hugging Face: https://huggingface.co/saddam213/Krea-2-Turbo-NPU2
- Modelo original: https://huggingface.co/krea/Krea-2-Turbo
- Licencia (PDF): https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
