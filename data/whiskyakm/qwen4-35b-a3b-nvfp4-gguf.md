# WhiskyAKM/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, desarrollada por el usuario WhiskyAKM para su uso con llama.cpp y otros runtimes compatibles con GGUF. El modelo base es un transformer de tipo mixture of experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 35.000 millones de parámetros totales de los cuales 3.000 millones se activan por token, más una capa PLE (probablemente "parallel layer expansion" o similar) que añade 20.000 millones de parámetros adicionales, alcanzando los 55.518 millones de parámetros totales según los pesos en safetensors.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo multimodal (image-text-to-text) de gran tamaño en hardware de consumo o servidores con VRAM limitada, gracias a la cuantización NVFP4 combinada con Q8_0 en atención e IQ4_NL en la capa PLE. El autor reporta valores de KLD (divergencia KL) de 0.088 y 0.085 para las dos variantes publicadas, lo que indica una degradación controlada respecto al modelo original en precisión completa.

El modelo está publicado bajo licencia Apache 2.0, soporta múltiples idiomas y está diseñado para conversación multimodal, con capacidad de procesar imágenes y texto. Su tamaño de repositorio es de 71,9 GB, e incluye un proyector visual separado (mmproj.gguf) de 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa PLE adicional (multimodal image-text-to-text) |
| Parametros totales | 55.518.086.414 (55,5B) según safetensors; 35B en el modelo base MoE + 20B en capa PLE |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de uso; el máximo del modelo base no está especificado en la información disponible) |
| Tipos de cuantizacion | NVFP4 (mayoría de capas), Q8_0 (atención), Q5_K o Q8_0 (FFN down según variante), IQ4_NL (PLE); proyector visual en mmproj.gguf |
| Idiomas soportados | Multilingüe (sin listado específico en la información disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Tamano del repo | 71,9 GB |
| Variantes publicadas | iq4_nl-nvfp4 (33,0 GB, KLD 0,088) e iq4_nl-nvfp4-xl (37,0 GB, KLD 0,085) |
| Proyector visual | mmproj.gguf (0,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B. Una particularidad destacable es la inclusión de una capa PLE que añade 20.000 millones de parámetros adicionales (hasta 55,5B totales), y que según el autor puede descargarse a SSD, lo que sugiere un diseño orientado a reducir la presión sobre la VRAM durante la inferencia. El modelo es multimodal (image-text-to-text) e incorpora un proyector visual separado en el ecosistema GGUF.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. La cuantización NVFP4 emplea formato de coma flotante de 4 bits con escala por bloque, combinada con Q8_0 en las capas de atención para preservar precisión en los mecanismos de atención, IQ4_NL en la capa PLE y Q5_K o Q8_0 en las capas FFN down según la variante. Los valores de KLD reportados (0,088 y 0,085) cuantifican la divergencia respecto al modelo original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imágenes y texto (pipeline image-text-to-text) mediante el proyector visual mmproj.gguf.
- Razonamiento y respuesta a instrucciones en formato conversacional.
- Capacidades multilingües (el modelo base está etiquetado como multilingüe, sin listado detallado de idiomas).
- Compatibilidad con API compatible con OpenAI a través de llama-server.
- Ejecución en llama.cpp y runtimes compatibles con GGUF (llama-cli, llama-server).
- No se especifica en la información disponible soporte explícito de tool calling, function calling, agentes o modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistencia conversacional multimodal en local: desplegar llama-server con el modelo y el proyector visual para atender consultas que combinen texto e imágenes, aprovechando la ventana de 32.768 tokens para conversaciones con historial extenso.
- Análisis de documentos con imágenes: procesar capturas, diagramas o fotografías junto con preguntas en texto, útil en entornos donde los datos no pueden salir de la infraestructura propia.
- Prototipado de aplicaciones con API compatible con OpenAI: usar llama-server para exponer un endpoint compatible y conectar herramientas existentes sin modificar el código cliente.
- Inferencia en hardware de consumo: la cuantización NVFP4 reduce el peso a 33-37 GB, permitiendo ejecutar el modelo en GPUs con 24-48 GB de VRAM (con offload parcial de la capa PLE a SSD o RAM).
- Investigación y evaluación de cuantizaciones: los valores de KLD publicados permiten comparar la fidelidad de distintas configuraciones de cuantización frente al modelo original.
- Despliegue en entornos air-gapped: al ser un GGUF autónomo con licencia Apache 2.0, puede ejecutarse sin conexión a servicios externos, adecuado para sectores con requisitos de confidencialidad.
- Generación de descripciones de imágenes y etiquetado asistido: el pipeline image-text-to-text permite producir texto descriptivo a partir de imágenes en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta métricas de fidelidad de cuantización (KLD):

| Variante | Tamano | KLD |
|---|---|---|
| iq4_nl-nvfp4 | 33,0 GB | 0,088 |
| iq4_nl-nvfp4-xl | 37,0 GB | 0,085 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 33 GB para la variante iq4_nl-nvfp4 y 37 GB para la variante xl, más ~0,9 GB del proyector visual y overhead de contexto KV.
- La capa PLE (20B parámetros) puede descargarse a SSD según el autor, lo que reduce la VRAM necesaria a costa de latencia adicional por acceso a disco.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB), RTX 4090 (24 GB) solo con offload parcial de capas a RAM/SSD.
- No cabe íntegramente en GPUs de consumo de 24 GB sin offload; sí es viable en GPUs de 48 GB o en configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server). No se mencionan vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo base Qwen4-35B-A3B (35B MoE, 3B activos, licencia Apache 2.0) se sitúa en la categoría de modelos MoE de tamaño medio con capacidades multimodales; sin embargo, no se han facilitado parámetros, contexto ni rendimiento de modelos alternativos para contrastar.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión respecto al modelo original; el KLD reportado (0,085-0,088) cuantifica esa divergencia, pero no se traducen a impacto concreto en tareas específicas.
- La capa PLE de 20B parámetros puede requerir offload a SSD, lo que incrementa la latencia y depende de la velocidad del almacenamiento.
- No se especifican los idiomas concretos soportados más allá de la etiqueta "multilingual".
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- No se documentan sesgos conocidos del modelo base ni de la cuantización.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original.
- El contexto máximo real del modelo base no está confirmado; los ejemplos de uso configuran 32.768 tokens.
- No se confirma soporte de tool calling ni de modo de razonamiento extendido, lo que limita su uso en pipelines de agentes sin validación previa.
- El repositorio tiene pocos likes (1) y fue creado en diciembre de 2026; la madurez y el mantenimiento de la cuantización no están garantizados.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/WhiskyAKM/Qwen4-35B-A3B-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggerganov/llama.cpp
