# saddam213/Z-Image-NPU2

## Resumen

Z-Image-NPU2 es una conversion del modelo de generacion de imagenes Z-Image (desarrollado por Tongyi-MAI) para ejecutarse sobre las NPU AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. El autor de la conversion es el usuario de Hugging Face saddam213, y el paquete que la consume es `TensorStack.FastFlowLM`, una libreria .NET. No se trata de un modelo nuevo ni reentrenado: los pesos originales se han reempaquetado en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador.

La relevancia de esta ficha radica en que permite ejecutar generacion texto-a-imagen en hardware de consumo con NPU dedicada (portatiles y mini-PC con Ryzen AI), sin depender de una GPU discreta. El repositorio ocupa 13,7 GB y contiene 9 archivos: `model.config`, los pesos y el tokenizador. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conversion de Tongyi-MAI/Z-Image; pesos reempaquetados para kernels NPU XDNA2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato de bloque propio de los kernels NPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | formato de bloque para NPU AMD XDNA2, consumido por `TensorStack.FastFlowLM` (.NET); no compatible con otros runtimes |

Datos adicionales del repositorio: 9 archivos, 12,7 GB de pesos (13,7 GB de tamano total del repo), etiquetas `tensorstack`, `npu`, `amd`, `xdna2`, `ryzen-ai`, `image`.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo original Z-Image (tipo de difusion, backbone, numero de parametros o contexto) en la informacion proporcionada. Lo que si se indica es que esta publicacion es una conversion: los pesos del modelo base Tongyi-MAI/Z-Image se han reempaquetado en los formatos de bloque que leen los kernels de la NPU AMD XDNA2, incluyendo el codificador de texto y el decodificador que se ejecutan junto a ellos.

No hay datos sobre el entrenamiento del modelo original (tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones tecnicas especificas de la conversion mas alla del reempaquetado de pesos. La ejecucion se realiza a traves de `TensorStack.FastFlowLM`, un paquete .NET que actua como runtime para NPU.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image), segun la model card.
- Ejecucion en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante `TensorStack.FastFlowLM` (.NET).
- Repositorio autocontenido: se descarga a una carpeta y se configura como `FastFlowLMOptions.ModelPath`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de imagenes en portatiles Ryzen AI: ejecutar text-to-image aprovechando la NPU integrada sin GPU discreta, liberando la CPU y la GPU para otras tareas.
- Prototipado de aplicaciones .NET de vision generativa: integrar `TensorStack.FastFlowLM` en una app de escritorio Windows para generar ilustraciones o assets bajo demanda.
- Creacion de contenido en local con privacidad: generar imagenes sin enviar prompts a servicios en la nube, util en entornos con requisitos de confidencialidad.
- Herramientas de diseno asistido en mini-PC: generar variaciones de bocetos o conceptos visuales en equipos compactos con Ryzen AI.
- Educacion y demostraciones de IA en NPU: mostrar en talleres o cursos como se ejecuta un modelo de difusion sobre aceleradores NPU en lugar de GPU.
- Automatizacion de assets para pipelines internos: generar imagenes de marcador de posicion o variaciones visuales en lotes sobre hardware de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA2 obligatoria: Ryzen AI 300 series y posteriores, segun la model card.
- No se indica VRAM ni memoria requerida; el repositorio ocupa 13,7 GB en disco (12,7 GB de pesos), por lo que se necesita al menos ese espacio mas margen para la ejecucion.
- No cabe en GPU consumer ni en GPU de datacenter como runtime: la conversion solo funciona en NPU XDNA2 con `TensorStack.FastFlowLM`.
- Opciones de despliegue: unicamente `TensorStack.FastFlowLM` (.NET), configurando la carpeta del modelo como `FastFlowLMOptions.ModelPath`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Runtime |
|---|---|---|---|---|---|
| Z-Image-NPU2 (esta conversion) | Text-to-image en NPU | no disponible | no disponible | Apache 2.0 | `TensorStack.FastFlowLM` (.NET), NPU XDNA2 |
| Tongyi-MAI/Z-Image (original) | Text-to-image | no disponible | no disponible | Apache 2.0 | runtime original del modelo base |
| Alternativas de text-to-image en NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones del modelo original en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Es una conversion, no un modelo nuevo: no mejora ni modifica las capacidades del modelo base Tongyi-MAI/Z-Image.
- Solo funciona en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) con `TensorStack.FastFlowLM`; no es portable a otros runtimes ni a GPU.
- Requiere descargar 13,7 GB y disponer de ese espacio en disco.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, idiomas soportados ni limites de contexto/prompt.
- Licencia Apache 2.0 heredada del modelo original; se incluye el texto de la licencia en el repositorio y en `model.config`. Uso comercial permitido segun Apache 2.0, con las obligaciones habituales de atribucion.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion comunitaria.
- No se documentan requisitos de memoria en ejecucion ni latencias, lo que dificulta planificar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saddam213/Z-Image-NPU2
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
