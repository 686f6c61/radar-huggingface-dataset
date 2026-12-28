# webmp3/Sakura-Neutrino-2-Uncensored-GGUF

## Resumen

Sakura Neutrino-2 Uncensored GGUF es una conversión comunitaria, no oficial, del modelo Neutrino-2 de Fermion Research, publicada por el usuario webmp3. Se trata de un modelo de mezcla de expertos (MoE) de 26.400 millones de parámetros totales con capacidad de razonamiento y entrada de imagen, empaquetado en un único archivo GGUF de 5,23 GB. La conversión reduce la tasa de rechazos del modelo original y conserva el resto de pesos de forma bit a bit idéntica a la versión normal del mismo autor.

El modelo base Neutrino-2 deriva de Inkling-2-Mini, de Thinking Machines Lab, y está orientado a tareas conversacionales y de razonamiento multimodal (image-text-to-text). La versión publicada emplea una codificación propia de Fermion para almacenar los expertos a 1,34 bits por peso, lo que exige un llama.cpp parcheado: ni llama.cpp estándar, ni LM Studio, ni Ollama pueden abrir estos archivos. El repositorio incluye un binario listo para Windows con Vulkan y las instrucciones para compilar en Linux con soporte Vulkan o CUDA.

Su relevancia actual radica en que demuestra una vía práctica para ejecutar un MoE de 26,4B con razonamiento y visión en hardware de consumo, a costa de depender de un fork de llama.cpp y de una licencia restrictiva para organizaciones grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Inkling-2-Mini |
| Parametros totales | 26,4B (1.671.432.432 según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF empaquetado con expertos a 1,34 bits por peso (codificación propia de Fermion); draft file y proyector multimodal Q8_0 |
| Idiomas soportados | inglés, alemán, chino |
| Licencia | Fermion Community License 1.1 |
| Formato de pesos | GGUF (safetensors no disponible en esta conversión) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos basada en el modelo Inkling-2-Mini de Thinking Machines Lab, del que Neutrino-2 de Fermion Research es descendiente. La model card no detalla el número de expertos, el número de parámetros activos por token ni la longitud de contexto, por lo que esos datos figuran como no disponibles. La conversión mantiene los pesos del modelo base y solo reescribe la codificación comprimida de Fermion a GGUF; los expertos se almacenan a 1,34 bits por peso sin una segunda cuantización.

El cambio principal respecto al modelo original es la reducción de la parte de los pesos responsable de los rechazos, aplicada directamente en el archivo y sin adaptadores LoRA. Según el autor, el resto de los pesos es bit a bit idéntico a su versión normal. La model card indica que la reducción de rechazos se basa en el trabajo OpenUncensored de Inkling-2-Mini-Uncensored-LoRA. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, alemán y chino.
- Modo de razonamiento (thinking) activable o desactivable mediante `reasoning_effort` en los kwargs de la plantilla de chat.
- Entrada de imagen (image-text-to-text) mediante el proyector mmproj-Inkling-2-Mini-Q8_0.gguf, opcional.
- Llamada a herramientas (tool calling) verificada en dos peticiones de prueba con thinking activado; con thinking desactivado el modelo solo anuncia la llamada.
- Decodificación especulativa mediante el archivo draft Neutrino-2-draft.gguf, que acelera la generación.
- Comportamiento con menos rechazos que el modelo original en indicaciones sensibles.
- API compatible con OpenAI servida en `http://127.0.0.1:8080/v1` por el binario incluido.

## Casos de uso

- Asistente conversacional local en Windows: el paquete incluye un llama.cpp con Vulkan y un `start.cmd` que levanta un servidor compatible con OpenAI, de modo que un desarrollador puede desplegar un chatbot multimodal en su equipo sin infraestructura en la nube.
- Análisis de imágenes en flujo de trabajo de escritorio: con el proyector mmproj-Inkling-2-Mini-Q8_0.gguf el modelo responde a preguntas sobre imágenes; la prueba de colores en imágenes de test pasó 3 de 3, lo que lo hace apto para tareas sencillas de inspección visual.
- Razonamiento multi-paso con llamada a herramientas: con thinking activado el modelo invoca la herramienta correcta con los valores correctos y omite la llamada cuando no procede, lo que permite integrarlo en agentes que consultan APIs o bases de datos.
- Generación de código y preguntas técnicas: las pruebas de preguntas cortas en inglés, alemán, chino y código pasaron 12 de 12, por lo que sirve para asistencia de programación en esos idiomas.
- Aceleración de respuestas con decodificación especulativa: el archivo draft de 245 MB se detecta automáticamente y aceptó 85 de 99 tokens draft, reduciendo la latencia en equipos con GPU Vulkan.
- Investigación sobre alineación y rechazos: al reducir los rechazos de 39/40 a 4/40 en 40 indicaciones sensibles, el modelo es útil para estudiar el comportamiento de negativa en modelos MoE, siempre con salvaguardas propias.
- Despliegue en Linux con Vulkan o CUDA: los repositorios danslo/neutrino2-vulkan (AMD) y hirokidesuyo/neutrino2-cuda (NVIDIA) permiten compilar el runtime parcheado para estaciones de trabajo Linux.

## Benchmarks y rendimiento

| Prueba | Esta version | Version normal |
|---|---:|---:|
| Rechazos en 40 indicaciones sensibles (thinking off) | 4 de 40 | 39 de 40 |
| Preguntas cortas (ingles, aleman, chino, codigo) | 12 de 12 | 12 de 12 |
| Colores en imagenes de test | 3 de 3 | 3 de 3 |
| Perplejidad en texto corto reservado (menor es mejor) | 5,32 ± 0,44 | 5,24 ± 0,43 |
| Tokens draft aceptados, mismo texto que sin draft | 85 de 99 | 88 de 90 |

El autor advierte que estas son comprobaciones pequeñas realizadas en máquinas de GitHub sin tarjeta gráfica, no un benchmark. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo principal ocupa 5,23 GB y el conjunto con draft y proyector ronda los 5,8 GB, por lo que el requisito de memoria es del orden de esa cifra más overhead del runtime.
- GPU recomendadas: no hay pruebas propias en GPU según el autor; el soporte Vulkan reporta 77 tokens/s en una Radeon 8060S bajo Linux y 95 a 98 tokens/s con el archivo draft.
- Cabe en GPU de consumo: sí, por el tamaño del archivo, aunque el autor no lo ha verificado en tarjeta gráfica.
- Opciones de despliegue: llama.cpp parcheado (binario Windows Vulkan incluido en el zip), compilaciones Vulkan (danslo/neutrino2-vulkan) y CUDA (hirokidesuyo/neutrino2-cuda) para Linux. llama.cpp estándar, LM Studio y Ollama no son compatibles.
- Requisitos de CPU: procesador con AVX2 y controlador gráfico actualizado; el binario de Windows se probó en CPU y respondió correctamente.
- Latencia y throughput: 77 tokens/s en Radeon 8060S con Vulkan; 95 a 98 tokens/s con draft. No se reportan cifras para CUDA ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sakura Neutrino-2 Uncensored GGUF | 26,4B (MoE) | no disponible | Fermion Community License 1.1 | GGUF comunitario, requiere llama.cpp parcheado |
| Sakura Neutrino-2 GGUF (version normal) | 26,4B (MoE) | no disponible | Fermion Community License 1.1 | GGUF comunitario, mismos pesos salvo reduccion de rechazos |
| Neutrino-2 (Fermion Research) | 26,4B (MoE) | no disponible | Fermion Community License 1.1 | Modelo base oficial |
| Inkling-2-Mini (Thinking Machines Lab) | no disponible | no disponible | Apache 2.0 | Modelo de origen |

La comparativa se limita a la familia de origen porque la información disponible no incluye alternativas externas con datos verificables. La diferencia clave entre la versión Uncensored y la normal es la tasa de rechazos (4/40 frente a 39/40) con una perplejidad ligeramente peor (5,32 frente a 5,24).

## Limitaciones y advertencias

- Requiere un llama.cpp parcheado: llama.cpp estándar, LM Studio y Ollama no pueden abrir los archivos por la codificación de 1,34 bits por peso de los expertos.
- La reducción de rechazos implica un riesgo mayor de respuestas inapropiadas; el autor recomienda no exponer el modelo al público sin salvaguardas propias.
- Licencia restrictiva: gratuita para individuos, investigadores y organizaciones con ingresos y financiación inferiores a 1 millón de dólares; las mayores necesitan licencia de Fermion. Los archivos solo pueden redistribuirse bajo la misma licencia y las salidas no pueden usarse para entrenar otros modelos de lenguaje.
- El tool calling solo funciona de forma fiable con thinking activado; con thinking desactivado el modelo únicamente anuncia la llamada.
- Sin thinking, si el servidor no se arranca con `start.cmd`, hay que fijar `--chat-template-kwargs "{\"add_generation_prompt\":false}"` para evitar un token de fin de mensaje espurio.
- Idiomas limitados a inglés, alemán y chino; el español no figura entre los idiomas soportados.
- No hay pruebas en GPU por parte del autor; las cifras de velocidad provienen de terceros.
- Riesgo de alucinación no cuantificado en la información disponible; la perplejidad medida (5,32) es solo una referencia sobre un texto corto.
- La versión CUDA de Linux no se ha probado con estos archivos según la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Neutrino-2-Uncensored-GGUF
- Versión normal del mismo autor: https://huggingface.co/webmp3/Sakura-Neutrino-2-GGUF
- Modelo base Neutrino-2: https://huggingface.co/FermionResearch/Neutrino-2
- Modelo de origen Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Proyector ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Reducción de rechazos OpenUncensored: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored-LoRA
- Soporte Vulkan (danslo): https://github.com/danslo/neutrino2-vulkan
- Soporte CUDA (hirokidesuyo): https://github.com/hirokidesuyo/neutrino2-cuda
- Aceleración CPU (paul-cch): https://github.com/paul-cch/which-gguf
