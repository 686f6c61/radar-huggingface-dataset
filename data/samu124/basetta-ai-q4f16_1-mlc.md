# samu124/basetta-ai-q4f16_1-MLC

## Resumen

basetta-ai-q4f16_1-MLC es un modelo de lenguaje afinado a partir de Qwen/Qwen2.5-1.5B-Instruct y empaquetado en formato MLC para su ejecución en el navegador mediante WebLLM. Lo desarrolla el usuario samu124 y su propósito es actuar como asistente integrado en Basetta, una aplicación de diseño de placas de circuito impreso (PCB) orientada a principiantes. El modelo traduce peticiones en lenguaje natural, como "un LED azul que parpadea con la pila" o "hazlo más rápido", en respuestas JSON con acciones concretas sobre la placa (añadir, modificar o eliminar un bloque).

Técnicamente es un transformer denso de 1.500 millones de parámetros, derivado de la familia Qwen2.5, al que se le aplicó un ajuste fino con LoRA sobre aproximadamente 5.600 ejemplos específicos de Basetta; los adaptadores se fusionaron con los pesos base y el conjunto se cuantizó a 4 bits (esquema q4f16_1) en el formato de MLC-LLM. El repositorio ocupa 0,9 GB y está pensado para descargarse y ejecutarse localmente en el cliente, sin necesidad de servidor de inferencia.

Su relevancia radica en el nicho: demuestra un patrón de despliegue de un modelo pequeño y especializado directamente en el navegador para una tarea estructurada (generación de acciones en JSON), con licencia Apache 2.0 y soporte declarado de italiano e inglés. No obstante, la información pública disponible es muy limitada y no incluye métricas de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct), empaquetado para MLC-LLM |
| Parámetros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens; no confirmado en esta ficha) |
| Tipos de cuantización | q4f16_1 (4 bits con activaciones en float16), formato MLC |
| Idiomas soportados | italiano (it), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC-LLM (artefactos compilados para WebLLM); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención causal estándar. Sobre esa base se realizó un ajuste fino con LoRA empleando aproximadamente 5.600 ejemplos propios de Basetta, orientados a la interpretación de instrucciones de diseño de circuitos y a la emisión de acciones estructuradas en JSON. Los adaptadores LoRA se fusionaron con los pesos del modelo base, de modo que el resultado es un modelo único sin adaptadores separados.

Posteriormente, los pesos se cuantizaron a 4 bits con el esquema q4f16_1 y se compilaron en el formato de MLC-LLM para su uso con WebLLM. La model card indica que para WebLLM debe reutilizarse la librería del modelo Qwen2-1.5B-Instruct-q4f16_1 ya publicada por MLC, lo que sugiere que la arquitectura compilada es compatible con la del modelo base. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO adicionales más allá del ajuste supervisado con LoRA.

## Capacidades

- Generación de texto conversacional en italiano e inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Interpretación de instrucciones en lenguaje natural referidas a componentes electrónicos y comportamiento de circuitos (por ejemplo, "un LED azul que parpadea con la pila").
- Generación de respuestas estructuradas en JSON con acciones sobre la placa: añadir, cambiar o eliminar un bloque.
- Comprensión de instrucciones de modificación incremental ("hazlo más rápido"), lo que implica cierto seguimiento de contexto conversacional.
- Ejecución en el navegador del cliente mediante WebLLM, sin backend de inferencia.
- No se documentan capacidades de tool calling genérico, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Asistente integrado en la aplicación Basetta: el modelo recibe la petición del usuario en lenguaje natural y devuelve el JSON de acciones que la interfaz aplica sobre el esquema de la placa; es su función principal y para la que fue entrenado.
- Edición iterativa de circuitos por voz o texto: el usuario describe un cambio ("cambia el LED a rojo") y el modelo emite la acción correspondiente, aprovechando el ajuste sobre ejemplos de modificación incremental.
- Prototipado educativo de electrónica: al ejecutarse en el navegador con WebLLM, permite que estudiantes practiquen sin instalar herramientas ni depender de una API externa.
- Demostración de despliegue de LLM en cliente: sirve como referencia técnica para equipos que quieran empaquetar un modelo pequeño cuantizado a 4 bits y servirlo desde el navegador con MLC-LLM.
- Base para ajustes de dominio similares: al derivar de Qwen2.5-1.5B con licencia Apache 2.0, puede reutilizarse el pipeline LoRA + MLC para otras aplicaciones de generación de acciones estructuradas.
- Generación de JSON controlado en aplicaciones de nicho: el patrón (instrucción en lenguaje natural → objeto JSON de acciones) es trasladable a otros asistentes de configuración guiada, siempre que se reentrene con datos del nuevo dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado a 4 bits, los pesos ocupan aproximadamente 0,9 GB; en WebLLM la inferencia se ejecuta sobre WebGPU, con consumo de memoria gráfica del orden de 1 a 2 GB según el tamaño de contexto y el navegador.
- GPU recomendadas: cualquier GPU con soporte de WebGPU en navegador (integradas modernas, Apple Silicon, GPUs de escritorio recientes). Para despliegue en servidor con MLC-LLM, una GPU con 4-8 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU de consumo recientes con WebGPU; también en portátiles y equipos de gama media.
- Opciones de despliegue: WebLLM (navegador, vía WebGPU) y MLC-LLM (servidor o cliente nativo). No se distribuyen pesos en GGUF, por lo que llama.cpp u Ollama no son aplicables directamente a este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| basetta-ai-q4f16_1-MLC | 1,5 B | no disponible | Apache 2.0 | MLC / WebLLM | Ajustado a dominio PCB, italiano e inglés |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens (según modelo base) | Apache 2.0 | safetensors, GGUF, MLC | Modelo generalista del que deriva; sin ajuste de dominio |
| Qwen2-1.5B-Instruct-q4f16_1 (MLC) | 1,5 B | no disponible | Apache 2.0 | MLC / WebLLM | Librería de referencia que la model card indica reutilizar para WebLLM |

## Limitaciones y advertencias

- El ajuste está acotado al dominio de Basetta: fuera de instrucciones sobre circuitos y acciones de placa, el comportamiento esperable es el del modelo base de 1,5 B, con calidad limitada en tareas generales.
- Riesgo de alucinación en la generación de JSON: puede emitir acciones con bloques o parámetros inexistentes; conviene validar el esquema de salida antes de aplicarlo sobre la placa.
- Idiomas declarados: italiano e inglés. El castellano no figura entre los idiomas soportados, por lo que su uso en español no está garantizado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados: no hay evidencia empírica pública de su calidad.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-1.5B-Instruct; conviene revisar la licencia del modelo base y de los artefactos de MLC utilizados.
- Al ser un artefacto MLC compilado, no es portable a otros runtimes sin reconversión; la model card remite a la librería de Qwen2-1.5B-Instruct-q4f16_1 de MLC, lo que introduce una dependencia de esa publicación concreta.
- La ventana de contexto efectiva para WebLLM no está documentada en este repositorio y puede ser inferior a la del modelo base según la configuración de compilación.

## Enlaces

- Repositorio del modelo: https://huggingface.co/samu124/basetta-ai-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- WebLLM: https://github.com/mlc-ai/web-llm
- MLC-LLM: https://github.com/mlc-ai/mlc-llm
