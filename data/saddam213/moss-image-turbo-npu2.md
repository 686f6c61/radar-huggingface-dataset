# saddam213/MOSS-Image-Turbo-NPU2

## Resumen

MOSS-Image-Turbo-NPU2 es una conversión del modelo de generación de imágenes MOSS-Image-SFT (y su variante destilada a 4 pasos, MOSS-Image-SFT-4-steps) para ejecutarse sobre las NPU AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. El repositorio lo publica el usuario saddam213 y no contiene un modelo nuevo ni reentrenado: los pesos originales se han reempaquetado en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que se ejecutan a su lado.

La relevancia de esta conversión es de despliegue: permite inferencia texto-a-imagen en hardware de PC con NPU dedicada, sin depender de una GPU discreta, mediante el paquete .NET `TensorStack.FastFlowLM`. El repositorio ocupa 22,1 GB y consta de 8 ficheros (20,5 GB de pesos) más `model.config` y el tokenizador. La licencia es Apache 2.0, heredada del modelo original, y la arquitectura subyacente corresponde al modelo de difusión MOSS-Image, cuyos detalles técnicos no se documentan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion texto-a-imagen (detalles de la arquitectura no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Formatos de bloque propietarios de los kernels NPU XDNA2 (no se especifican niveles de bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados para TensorStack.FastFlowLM (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos, no un entrenamiento nuevo. Los pesos de MOSS-Image-SFT y de la variante destilada a 4 pasos se han reempaquetado en los formatos de bloque que consumen los kernels de la NPU AMD XDNA2, e incluyen los pesos del codificador de texto y del decodificador que se ejecutan junto al modelo principal. El pipeline declarado es texto-a-imagen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas del modelo original. La única particularidad documentada de esta conversión es la destilación a 4 pasos heredada de `akhaliq/MOSS-Image-SFT-4-steps`, que reduce el número de pasos de muestreo necesarios para generar una imagen.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en la NPU AMD XDNA2 de procesadores Ryzen AI 300 y posteriores.
- Muestreo acelerado: la variante de 4 pasos permite generar imágenes con pocas iteraciones del proceso de difusión.
- Ejecución exclusiva mediante el paquete .NET `TensorStack.FastFlowLM`, configurando la carpeta del repositorio como `FastFlowLMOptions.ModelPath`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión de entrada ni capacidades multilingües.
- No se documentan capacidades de edición de imagen, inpainting ni control condicional.

## Casos de uso

- Generación de imágenes en portátiles y mini-PC con Ryzen AI 300: el modelo se ejecuta en la NPU integrada, lo que permite crear ilustraciones o assets sin GPU discreta y con menor consumo que en CPU.
- Prototipado de aplicaciones .NET de texto-a-imagen: al integrarse mediante `TensorStack.FastFlowLM`, encaja en herramientas de escritorio Windows desarrolladas en C# o .NET sin añadir dependencias de Python.
- Generación de assets para interfaces y documentación: con la variante de 4 pasos se pueden producir iconos, fondos o ilustraciones de forma iterativa en local, sin enviar prompts a servicios en la nube.
- Flujos creativos offline con requisitos de privacidad: al ejecutarse completamente en local sobre la NPU, los prompts y las imágenes no salen del equipo, lo que es adecuado para entornos con datos sensibles.
- Evaluación de rendimiento de NPU XDNA2: el repositorio sirve como banco de pruebas para medir latencia y throughput de difusión en NPU frente a GPU o CPU en el mismo equipo.
- Integración en pipelines de generación por lotes en estaciones de trabajo AMD: la inferencia en NPU libera la GPU para otras tareas (por ejemplo, entrenamiento o renderizado) mientras se generan imágenes en paralelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA2 integrada en procesadores Ryzen AI 300 series o posteriores; es el único hardware soportado según la model card.
- El repositorio ocupa 22,1 GB en disco (20,5 GB de pesos), por lo que se necesita al menos ese espacio libre.
- No se documenta el consumo de memoria en inferencia ni si el modelo cabe completo en la memoria de la NPU; no disponible.
- No es ejecutable en GPU (NVIDIA, AMD discreta) ni en CPU mediante los runtimes habituales: la model card indica explícitamente que no funciona en otros runtimes.
- Opciones de despliegue: únicamente el paquete .NET `TensorStack.FastFlowLM`, con `FastFlowLMOptions.ModelPath` apuntando a la carpeta del repositorio. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| MOSS-Image-Turbo-NPU2 | Conversión cuantizada de MOSS-Image-SFT (4 pasos) | NPU AMD XDNA2 (Ryzen AI 300+) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo original texto-a-imagen | GPU (runtime estándar) | Apache 2.0 | Hugging Face |
| akhaliq/MOSS-Image-SFT-4-steps | Destilación a 4 pasos del original | GPU (runtime estándar) | Apache 2.0 | Hugging Face |

La comparación con alternativas de otros autores en la misma categoría (por ejemplo, otros modelos de difusión texto-a-imagen para NPU) no está disponible en la información proporcionada. Frente a los dos modelos base, la única diferencia documentada es el reempaquetado de pesos y la restricción de runtime: esta conversión no añade capacidades ni cambia la calidad del modelo original.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo nuevo: la calidad de generación es la del modelo original y no se ha validado en esta ficha.
- Solo funciona en NPU AMD XDNA2 (Ryzen AI 300 o posterior) con `TensorStack.FastFlowLM`; no es portable a otros runtimes ni a GPU o CPU.
- El repositorio tiene 0 descargas y 0 likes y se creó en diciembre de 2026, por lo que no hay evidencia pública de uso ni de validación por terceros.
- No se documentan sesgos, tasas de alucinación visual, idiomas soportados ni limitaciones de resolución de imagen.
- La licencia Apache 2.0 permite uso comercial, pero los derechos del modelo original pertenecen a sus autores (OpenMOSS-Team y akhaliq); conviene revisar las condiciones de los repositorios base.
- Al ser un modelo de difusión, puede reproducir sesgos presentes en los datos de entrenamiento del original; no hay información específica al respecto.
- No se especifican requisitos de memoria de la NPU ni si el modelo completo se ejecuta en ella o reparte capas con CPU/GPU, lo que supone un riesgo para el despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saddam213/MOSS-Image-Turbo-NPU2
- Modelo base original: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Variante destilada a 4 pasos: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
