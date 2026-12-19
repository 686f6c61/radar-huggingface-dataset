# saddam213/MOSS-Image-SFT-NPU2

## Resumen

MOSS-Image-SFT-NPU2 es una conversión del modelo de generación de imágenes OpenMOSS-Team/MOSS-Image-SFT, adaptada para ejecutarse sobre las NPU AMD XDNA2 que integran los procesadores Ryzen AI 300 y posteriores. No se trata de un modelo nuevo ni reentrenado: el autor, saddam213, ha reempaquetado los pesos originales en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que operan en paralelo. La licencia se mantiene en Apache 2.0, heredada del modelo original.

Su relevancia es acotada pero específica: permite ejecutar un modelo de texto a imagen en hardware de PC con NPU integrada en lugar de depender exclusivamente de GPU dedicadas o de la nube. La conversión está pensada para el paquete .NET `TensorStack.FastFlowLM`, que carga el directorio del repositorio como `FastFlowLMOptions.ModelPath`. El repositorio ocupa 22,1 GB y contiene 8 archivos (20,5 GB de pesos), incluyendo `model.config` y el tokenizador.

No hay información pública sobre el número de parámetros, la arquitectura interna ni el contexto del modelo original en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusión texto a imagen según la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos reempaquetados en formatos de bloque para kernels XDNA2) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formatos de bloque propietarios de TensorStack para NPU AMD XDNA2 (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

La model card describe el artefacto como una conversión del modelo OpenMOSS-Team/MOSS-Image-SFT: los pesos originales se han reempaquetado en los formatos de bloque que consumen los kernels de la NPU AMD XDNA2, e incluye los pesos del codificador de texto y del decodificador que se ejecutan junto al modelo principal. No se aportan detalles sobre la arquitectura subyacente (tipo de backbone, número de capas, mecanismo de atención o esquema de difusión), ni sobre el proceso de entrenamiento del modelo original (tokens, composición del dataset, uso de RLHF o DPO).

La innovación técnica del repositorio es exclusivamente de despliegue: adaptar un modelo de texto a imagen a la NPU integrada de los Ryzen AI 300 mediante el runtime `TensorStack.FastFlowLM` en .NET. La model card advierte explícitamente de que no se trata de un modelo nuevo ni reentrenado y de que no funciona en otros runtimes distintos del previsto.

## Capacidades

- Generación de imágenes a partir de texto (texto a imagen), según la descripción de la model card.
- Ejecución sobre NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante el paquete .NET `TensorStack.FastFlowLM`.
- Carga autocontenida: el repositorio incluye `model.config`, pesos y tokenizador, y se usa apuntando `FastFlowLMOptions.ModelPath` al directorio descargado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible; el modelo es de generación de imágenes, no de comprensión multimodal.

## Casos de uso

- Generación de imágenes en portátiles y equipos con Ryzen AI 300: el modelo se ejecuta sobre la NPU integrada mediante `TensorStack.FastFlowLM`, lo que permite generar imágenes sin GPU dedicada ni conexión a la nube, aprovechando el bloque XDNA2 del procesador.
- Prototipado de aplicaciones .NET de texto a imagen: al integrarse como paquete NuGet en un proyecto .NET, se puede cargar el directorio del modelo con `FastFlowLMOptions.ModelPath` y exponer la generación dentro de una aplicación de escritorio o servicio local.
- Creación de activos gráficos en entornos con requisitos de privacidad: al ejecutarse localmente sobre la NPU, las prompts y las imágenes generadas no salen del equipo, lo que resulta adecuado para flujos con datos sensibles.
- Pruebas de concepto de inferencia en NPU para investigación de hardware: el repositorio sirve para evaluar el rendimiento de kernels XDNA2 con un modelo de difusión real y comparar latencias frente a ejecuciones en CPU o GPU.
- Educación y demostraciones de IA en el borde: permite mostrar generación de imágenes en un portátil estándar con Ryzen AI, sin infraestructura adicional, en talleres o aulas.
- Integración en pipelines de generación de contenido por lotes en local: al ser un directorio autocontenido de 20,5 GB de pesos, se puede copiar a un equipo con NPU compatible y lanzar trabajos por lotes mediante el runtime .NET.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA2 integrada en procesadores Ryzen AI 300 series o posteriores; es el único backend soportado según la model card.
- VRAM estimada: no disponible. El modelo está orientado a ejecutarse en la NPU, no en GPU, y no se detalla el consumo de memoria de la NPU ni de la RAM del sistema.
- GPU recomendadas: no aplica; la model card indica que no funciona en otros runtimes distintos de `TensorStack.FastFlowLM` sobre XDNA2.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible; el artefacto está empaquetado para kernels de NPU.
- Opciones de despliegue: paquete .NET `TensorStack.FastFlowLM`, cargando el directorio del repositorio como `FastFlowLMOptions.ModelPath`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Almacenamiento: 22,1 GB de repositorio (20,5 GB de pesos en 8 archivos).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saddam213/MOSS-Image-SFT-NPU2 | Conversión para NPU AMD XDNA2 | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo original de texto a imagen | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base referenciado) |
| Otras conversiones TensorStack para XDNA2 | Conversiones de modelos a NPU | No disponible | No disponible | Variable | No disponible en la información proporcionada |

La comparación se limita al modelo original y a su conversión, ya que no se dispone de datos de parámetros, contexto ni benchmarks de ninguno de los dos.

## Limitaciones y advertencias

- Es una conversión, no un modelo nuevo: cualquier limitación del modelo original OpenMOSS-Team/MOSS-Image-SFT se hereda íntegramente.
- Dependencia estricta del runtime: solo funciona con el paquete .NET `TensorStack.FastFlowLM` sobre NPU AMD XDNA2 (Ryzen AI 300 o posterior); no es portable a otros runtimes ni a GPU.
- Requiere hardware específico: sin una NPU XDNA2 compatible, el artefacto no es utilizable.
- Sin datos de rendimiento: no hay benchmarks, latencias ni métricas de calidad publicadas para esta conversión.
- Sin información sobre sesgos, riesgo de alucinación visual, idiomas soportados ni limitaciones de contexto; no disponible.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se deben conservar los avisos de copyright y la atribución al modelo original; la model card indica que todos los derechos permanecen en los autores originales.
- La model card no documenta el proceso de conversión ni garantiza equivalencia numérica con el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saddam213/MOSS-Image-SFT-NPU2
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
