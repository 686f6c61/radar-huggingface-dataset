# saddam213/Qwen-Image-2.1-NPU2

## Resumen

Qwen-Image-2.1-NPU2 es una conversión del modelo de generación de imágenes texto-a-imagen Qwen/Qwen-Image-2.1, adaptada por el usuario saddam213 para ejecutarse en las NPU AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. No se trata de un modelo nuevo ni reentrenado: los pesos originales se reempaquetan en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que operan a su lado.

La relevancia de esta ficha radica en que permite ejecutar un modelo de difusión de gran tamaño en hardware de consumo con NPU dedicada, sin depender de una GPU discreta. El repositorio ocupa 17,7 GB y contiene 9 archivos (16,5 GB de pesos), con el modelo configurado para el paquete .NET `TensorStack.FastFlowLM`.

La licencia es la Qwen Research License, de uso exclusivamente no comercial y de investigación, heredada del modelo original. La conversión solo funciona en el runtime específico para el que fue empaquetada y no es portable a otros motores de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (pesos reempaquetados para kernels NPU XDNA2); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formatos de bloque propios de los kernels NPU XDNA2 (no se detallan niveles) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (solo uso no comercial / investigacion) |
| Formato de pesos | Formatos de bloque para TensorStack.FastFlowLM (.NET); 9 archivos, 16,5 GB |

## Arquitectura y entrenamiento

El modelo es una conversión de Qwen/Qwen-Image-2.1, un modelo de generación de imágenes a partir de texto. Los pesos originales se reempaquetaron en los formatos de bloque que consumen los kernels de la NPU AMD XDNA2, e incluyen el codificador de texto y el decodificador que se ejecutan junto al modelo principal. No se ha realizado ningún reentrenamiento ni ajuste: la model card indica explícitamente que es una conversión y no un modelo nuevo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas del modelo original dentro de la información proporcionada. La conversión está pensada para ejecutarse exclusivamente con el paquete `TensorStack.FastFlowLM` en .NET, apuntando a la ruta del modelo mediante `FastFlowLMOptions.ModelPath`.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image).
- Ejecución en NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante TensorStack.FastFlowLM.
- Codificador de texto y decodificador incluidos en el repositorio para operar junto al modelo principal.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de imágenes en equipos con Ryzen AI: el modelo permite crear ilustraciones o imágenes a partir de prompts de texto aprovechando la NPU integrada, sin necesidad de GPU discreta, lo que es útil en portátiles y estaciones de trabajo con esos procesadores.
- Prototipado de investigación en IA generativa: al ser de licencia no comercial, encaja en entornos académicos y de experimentación donde se evalúan modelos de difusión en hardware de consumo.
- Pruebas de integración con .NET: el paquete TensorStack.FastFlowLM permite a desarrolladores .NET invocar el modelo desde aplicaciones propias configurando la ruta del modelo, útil para validar pipelines de inferencia en NPU.
- Demostraciones y pruebas de concepto: permite mostrar generación texto-a-imagen en un portátil Ryzen AI sin infraestructura cloud, adecuado para presentaciones y validaciones internas.
- Evaluación de rendimiento en NPU: sirve para medir latencia y consumo del modelo en XDNA2 frente a alternativas en GPU, dentro de proyectos de investigación sobre aceleradores.
- Generación de activos visuales en entornos de investigación no comerciales: creación de imágenes de apoyo para experimentos, datasets sintéticos de prueba o material de estudio, respetando la restricción de uso no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA2 (Ryzen AI 300 series y posteriores), requisito principal de ejecución.
- Tamaño del repositorio: 17,7 GB (16,5 GB de pesos en 9 archivos), lo que implica espacio en disco y memoria suficiente para cargar el modelo completo.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no aplica; el modelo está empaquetado para NPU XDNA2 y no se indica soporte en GPU.
- Opciones de despliegue: paquete .NET `TensorStack.FastFlowLM`, configurando `FastFlowLMOptions.ModelPath` con la carpeta del modelo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-NPU2 (esta ficha) | Conversion para NPU XDNA2 | no disponible | no disponible | Qwen Research (no comercial) | Hugging Face, repo de 17,7 GB |
| Qwen/Qwen-Image-2.1 | Modelo original texto-a-imagen | no disponible | no disponible | Qwen Research (no comercial) | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research License: uso exclusivamente no comercial y de investigación; cualquier uso comercial está restringido.
- La conversión solo funciona en el runtime TensorStack.FastFlowLM para NPU XDNA2; no es portable a otros motores ni a GPU.
- Al ser una conversión de pesos y no un modelo reentrenado, la calidad de generación depende del modelo original Qwen-Image-2.1.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información disponible.
- No hay información sobre requisitos mínimos de memoria, latencia o throughput, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.
- La fecha de creación y actualización indicada (diciembre de 2026) debe verificarse antes de usar el modelo en entornos reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saddam213/Qwen-Image-2.1-NPU2
- Modelo original: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
