# saddam213/Krea-2-Raw-NPU2

## Resumen

Krea-2-Raw-NPU2 es una conversión del modelo de generación de imágenes Krea-2-Raw (desarrollado por Krea AI) para ejecutarse sobre las NPU AMD XDNA2 presentes en los procesadores Ryzen AI 300 y posteriores. El autor de la conversión es el usuario de Hugging Face saddam213, que ha reempaquetado los pesos del modelo original en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que se ejecutan a su lado.

No se trata de un modelo nuevo ni reentrenado: es una adaptación de despliegue que solo funciona con el paquete .NET `TensorStack.FastFlowLM`, y no es ejecutable en otros runtimes. La tarea soportada es text-to-image. El repositorio ocupa 19,9 GB (18,5 GB en 9 archivos) e incluye `model.config`, los archivos de pesos y el tokenizador.

Su relevancia radica en que permite ejecutar un modelo de difusión de gran tamaño en hardware de consumo con NPU integrada, sin depender de una GPU dedicada, lo que abre la generación de imágenes local en portátiles y equipos de sobremesa con Ryzen AI. La licencia es la Krea 2 Community License, que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion text-to-image; detalles del backbone no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos reempaquetados en formatos de bloque para kernels NPU XDNA2 (no se detalla el esquema numerico exacto) |
| Idiomas soportados | no disponible (la tarea es text-to-image; el codificador de texto no especifica idiomas) |
| Licencia | krea-2-community-license (uso comercial limitado) |
| Formato de pesos | formato propietario de TensorStack.FastFlowLM para NPU (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo original Krea-2-Raw (tipo de backbone, número de parámetros, datos de entrenamiento, tokens vistos o técnicas de alineación como RLHF/DPO). Lo único documentado es que se trata de un modelo de generación de imágenes text-to-image y que esta conversión reempaqueta sus pesos en los formatos de bloque que consumen los kernels de la NPU AMD XDNA2.

La innovación técnica de esta ficha no está en el modelo sino en el despliegue: la conversión incluye, además de los pesos del generador, los del codificador de texto y del decodificador, de modo que todo el pipeline de inferencia se ejecuta sobre la NPU mediante `TensorStack.FastFlowLM`. El repositorio es autocontenido: se descarga en una carpeta y se indica como `FastFlowLMOptions.ModelPath`. No se ha publicado información sobre técnicas de aceleración adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de imágenes a partir de texto (text-to-image).
- Ejecución íntegra del pipeline (codificador de texto, generador y decodificador) sobre NPU AMD XDNA2.
- Compatibilidad con procesadores Ryzen AI 300 series y posteriores.
- Integración en aplicaciones .NET mediante el paquete `TensorStack.FastFlowLM`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.

## Casos de uso

- Generación de imágenes local en portátiles Ryzen AI: el modelo se ejecuta sobre la NPU integrada sin necesidad de GPU dedicada, lo que permite crear ilustraciones o assets visuales en equipos de consumo con bajo consumo energético.
- Prototipado de pipelines text-to-image en .NET: al exponerse mediante `TensorStack.FastFlowLM`, se integra directamente en aplicaciones de escritorio o servicios .NET sin capas de compatibilidad adicionales.
- Creación de assets para videojuegos y aplicaciones: generación de sprites, fondos o iconos en local, evitando el envío de prompts a servicios en la nube.
- Herramientas de diseño asistido en entornos con requisitos de privacidad: al ejecutarse en local, las descripciones y las imágenes generadas no salen del equipo.
- Automatización de contenido visual para marketing: generación por lotes de variaciones de una imagen a partir de prompts, aprovechando que el pipeline completo cabe en el repositorio y no requiere dependencias externas.
- Educación y experimentación con NPUs: sirve como ejemplo práctico de despliegue de un modelo de difusión sobre XDNA2 para desarrolladores que quieran medir rendimiento y consumo en este hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se documentan métricas de latencia, throughput ni calidad de imagen (FID, CLIP score u otras) para esta conversión.

## Requisitos de hardware

- NPU AMD XDNA2 obligatoria: procesadores Ryzen AI 300 series o posteriores. El modelo no funciona en otros runtimes ni, presumiblemente, en GPU o CPU sin la NPU.
- Tamaño en disco: 19,9 GB de repositorio (18,5 GB en 9 archivos), por lo que se necesita al menos ese espacio libre.
- VRAM estimada: no disponible; la inferencia se ejecuta sobre la NPU, cuya memoria compartida depende del modelo de procesador concreto.
- GPU recomendadas: no aplica; el modelo está empaquetado específicamente para NPU XDNA2.
- Cabe en hardware de consumo: sí, en equipos con Ryzen AI 300 o superior, que son plataformas de consumo.
- Opciones de despliegue: exclusivamente `TensorStack.FastFlowLM` (.NET), configurando la carpeta del repositorio como `FastFlowLMOptions.ModelPath`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Krea-2-Raw-NPU2 (esta ficha) | Text-to-image (conversion NPU) | no disponible | no disponible | NPU AMD XDNA2 (Ryzen AI 300+) | krea-2-community-license | Hugging Face, 0 descargas |
| krea/Krea-2-Raw | Text-to-image (original) | no disponible | no disponible | GPU (runtime original) | krea-2-community-license | Hugging Face |
| Otros modelos text-to-image de consumo | Text-to-image | no disponible | no disponible | GPU de consumo | variables | no disponible en la informacion proporcionada |

La única comparación directa posible con los datos disponibles es frente al modelo original krea/Krea-2-Raw: misma licencia y misma tarea, pero distinto hardware objetivo y distinto formato de pesos. No se dispone de información sobre modelos comparables adicionales.

## Limitaciones y advertencias

- La conversión solo funciona con el paquete .NET `TensorStack.FastFlowLM` y sobre NPU AMD XDNA2; no es portable a otros runtimes ni a GPU o CPU.
- Requiere hardware Ryzen AI 300 series o posterior; en equipos sin XDNA2 el modelo no se puede ejecutar.
- Licencia Krea 2 Community License: el uso comercial está limitado y debe leerse el texto completo antes de cualquier despliegue productivo. El texto de la licencia se incluye en el repositorio y en `model.config`.
- Al ser una conversión de pesos y no un modelo reentrenado, la calidad de imagen depende del modelo original; no se han publicado evaluaciones de la conversión.
- No se documentan sesgos, riesgo de alucinación visual, idiomas del codificador de texto ni limitaciones de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de funcionamiento ni soporte.
- Los derechos del modelo original permanecen en sus autores (Krea AI); esta conversión no otorga derechos adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saddam213/Krea-2-Raw-NPU2
- Modelo original: https://huggingface.co/krea/Krea-2-Raw
- Licencia Krea 2 Community License: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
