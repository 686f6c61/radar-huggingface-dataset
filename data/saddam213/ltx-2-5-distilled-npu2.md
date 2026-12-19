# saddam213/LTX-2.5-Distilled-NPU2

## Resumen

LTX-2.5-Distilled-NPU2 es una conversión del modelo de generación de vídeo texto-a-vídeo Lightricks/LTX-2.5, redistribuida por el usuario saddam213 en formato compatible con las NPU AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. No se trata de un modelo nuevo ni reentrenado: los pesos originales se han reempaquetado en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador y decodificador de texto que se ejecutan a su lado. El paquete está pensado para consumirse desde la librería .NET `TensorStack.FastFlowLM`, que expone la ruta del modelo mediante `FastFlowLMOptions.ModelPath`.

El modelo base combina la arquitectura de difusión de vídeo de Lightricks (LTX-2.5, en su variante destilada) con el codificador de texto google/gemma-4-12B-it, lo que sitúa el repositorio en 46,0 GB de tamaño total (42,8 GB en pesos repartidos en 6 ficheros). La relevancia de esta conversión es de nicho pero concreta: permite ejecutar generación de vídeo texto-a-vídeo sobre hardware de PC con NPU integrada en lugar de GPU dedicada, un escenario hasta ahora poco cubierto por los runtimes habituales de difusión.

Al ser una conversión de terceros con 0 descargas y 0 likes en el momento de la consulta, debe tratarse como un artefacto experimental de disponibilidad muy limitada y sin validación comunitaria publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo (LTX-2.5 destilado) con codificador de texto google/gemma-4-12B-it; no se detalla la arquitectura interna en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos reempaquetados en formatos de bloque para kernels NPU AMD XDNA2; no se especifican niveles de cuantización concretos |
| Idiomas soportados | no disponibles |
| Licencia | ltx-2.x-community-license-agreement (LTX-2.x Community License Agreement) |
| Formato de pesos | Ficheros de pesos propietarios del runtime TensorStack.FastFlowLM (6 ficheros, 42,8 GB), más `model.config` y tokenizer |

## Arquitectura y entrenamiento

La información disponible describe el artefacto como una conversión, no como un entrenamiento: los pesos del modelo original Lightricks/LTX-2.5 (variante destilada) se han reempaquetado en los formatos de bloque que consumen los kernels de la NPU AMD XDNA2, e incluye además los pesos del codificador y decodificador de texto que se ejecutan junto al modelo de difusión. El codificador de texto de partida es google/gemma-4-12B-it, según la relación `base_model` declarada en la model card.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo original empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detalla ninguna innovación técnica específica de la destilación (número de pasos de muestreo, destilación por consistencia, etc.). Lo único relevante desde el punto de vista de despliegue es que el paquete no funciona en otros runtimes distintos de `TensorStack.FastFlowLM` y que el repositorio es autocontenido: se descarga en una carpeta y se pasa como `FastFlowLMOptions.ModelPath`.

## Capacidades

- Generación de vídeo texto-a-vídeo (text to video), según la model card.
- Codificación de texto mediante google/gemma-4-12B-it como componente del pipeline.
- Ejecución sobre NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante el paquete .NET `TensorStack.FastFlowLM`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles; no se indica qué idiomas entiende el codificador de texto en este empaquetado.

## Casos de uso

- Generación de vídeo corto en local sobre portátiles y mini-PC con Ryzen AI 300: el modelo permite crear clips texto-a-vídeo sin GPU dedicada, aprovechando la NPU XDNA2 integrada en el SoC, lo que encaja en equipos de bajo consumo y formato compacto.
- Prototipado de pipelines de vídeo generativo en .NET: al distribuirse como paquete `TensorStack.FastFlowLM`, se integra directamente en aplicaciones .NET existentes sin necesidad de montar un stack Python de difusión.
- Evaluación de hardware NPU para IA generativa: útil como banco de pruebas para medir latencia y viabilidad de cargas de difusión de vídeo en NPU frente a GPU, en entornos de investigación de arquitecturas heterogéneas.
- Creación de contenido de marketing de baja fidelidad en estaciones de trabajo ofimáticas: clips breves para pruebas internas o borradores, siempre que la licencia comunitaria lo permita.
- Docencia y demostraciones de difusión de vídeo: el repositorio autocontenido (descargar carpeta y apuntar `ModelPath`) simplifica la puesta en marcha en aulas o talleres con hardware Ryzen AI.
- Integración en herramientas de edición en escritorio: generación de planos de relleno o B-roll a partir de descripciones textuales dentro de una aplicación de escritorio .NET, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU obligatoria: AMD XDNA2, presente en Ryzen AI 300 series y posteriores. El modelo no está pensado para ejecutarse en otros runtimes ni, presumiblemente, en GPU o CPU convencionales.
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 46,0 GB (42,8 GB en 6 ficheros de pesos), pero no se indica el consumo en memoria en tiempo de ejecución ni si los pesos se cargan completos en la NPU o en memoria del sistema.
- GPU recomendadas: no aplica; el artefacto está empaquetado para kernels NPU.
- Cabe en GPU consumer: no disponible; no es el objetivo del paquete.
- Opciones de despliegue: exclusivamente `TensorStack.FastFlowLM` (.NET), configurando `FastFlowLMOptions.ModelPath` a la carpeta del repositorio descargado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2.5-Distilled-NPU2 (este) | Conversión NPU de difusión de vídeo | no disponible | no disponible | LTX-2.x Community License | 0 descargas, 0 likes; solo runtime FastFlowLM |
| Lightricks/LTX-2.5 | Modelo original de difusión de vídeo | no disponible | no disponible | LTX-2.x Community License | Repositorio oficial del autor original |
| google/gemma-4-12B-it | LLM codificador de texto (componente) | 12B (según el nombre) | no disponible | no disponible en la información proporcionada | Repositorio oficial de Google |

No se dispone de datos de rendimiento ni de parámetros detallados del modelo original LTX-2.5 en la información proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Es una conversión de terceros, no un modelo nuevo: cualquier defecto de calidad proviene del modelo original o del proceso de reempaquetado, y el autor declara explícitamente que no funciona en otros runtimes.
- Dependencia total de `TensorStack.FastFlowLM` y de hardware AMD XDNA2; no hay alternativa de despliegue documentada.
- Licencia LTX-2.x Community License Agreement: el uso comercial está limitado por la licencia y debe leerse antes de cualquier uso en producción; el texto se incluye en el repositorio y en `model.config`.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks ni ejemplos de salida publicados.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible; al ser un modelo de difusión de vídeo, el riesgo se traduce en contenido visual incoherente o no fiel al prompt.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe del codificador de texto en este empaquetado.
- Tamaño del repositorio elevado (46,0 GB) para un equipo de escritorio, lo que condiciona el espacio en disco y el tiempo de descarga.
- No se especifican requisitos de memoria en tiempo de ejecución, por lo que el dimensionamiento en producción debe medirse empíricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saddam213/LTX-2.5-Distilled-NPU2
- Modelo base original: https://huggingface.co/Lightricks/LTX-2.5
- Codificador de texto: https://huggingface.co/google/gemma-4-12B-it
- Licencia LTX-2.x Community License Agreement: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
