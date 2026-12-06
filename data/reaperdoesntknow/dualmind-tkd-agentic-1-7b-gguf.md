# reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF

## Resumen

DualMind-TKD-Agentic-1.7B-GGUF es un modelo de lenguaje de 1.720.574.976 parámetros (aproximadamente 1,7 mil millones) publicado por el usuario reaperdoesntknow en Hugging Face. Se distribuye exclusivamente en formato GGUF, lo que indica que está pensado para su ejecución con llama.cpp y herramientas compatibles, y que ha sido convertido y ajustado mediante Unsloth. La model card lo etiqueta como "agentic", lo que sugiere un ajuste fino orientado a tareas de agente, aunque no se detalla el procedimiento ni el conjunto de datos empleado. La información pública disponible es muy limitada: no se especifican licencia, idiomas, arquitectura base ni resultados de evaluación.

El modelo pertenece a la familia Qwen3 según las etiquetas del repositorio, lo que apunta a una arquitectura transformer derivada de dicha familia, aunque el autor no lo confirma explícitamente en la model card. Con un tamaño de 1,7B y cuantizaciones Q4_K_M, Q6_K y Q8_0, está claramente orientado a inferencia local en hardware de consumo. El repositorio acumula 2.953 descargas, lo que indica cierto interés práctico pese a la escasez de documentación.

Su relevancia actual reside en la combinación de tamaño reducido, formato GGUF listo para llama.cpp y un supuesto enfoque "agentic", un nicho en el que los modelos pequeños con soporte de tool calling resultan útiles para prototipado y despliegue en el borde. No obstante, la ausencia de benchmarks, licencia explícita y detalles de entrenamiento obliga a tratar cualquier afirmación de rendimiento con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3 según tags; no confirmado en la model card) |
| Parámetros totales | 1.720.574.976 (≈1,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors reportado como dato real del repo) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. Las etiquetas del repositorio incluyen "qwen3", lo que sugiere que el modelo parte de una base de la familia Qwen3, presumiblemente un transformer decoder-only de aproximadamente 1,7B parámetros. El autor indica que el ajuste fino y la conversión a GGUF se realizaron con Unsloth, una herramienta que acelera el fine-tuning de modelos pequeños y medianos y facilita la exportación a llama.cpp. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineamiento.

Tampoco se detalla ninguna innovación técnica específica (decodificación especulativa, atención lineal, mezcla de expertos, etc.). El sufijo "TKD" y el término "Agentic" en el nombre no se explican en la documentación, por lo que no es posible determinar a qué se refieren con certeza. La única información operativa es la instrucción de uso con `llama-cli` y la bandera `--jinja`, que activa el uso de plantillas de chat Jinja en llama.cpp.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" y la plantilla Jinja indican soporte para diálogo multi-turno.
- Orientación a agentes: el nombre incluye "Agentic", aunque no se documenta explícitamente el soporte de tool calling ni de razonamiento multi-paso.
- Ejecución local: al estar en GGUF, funciona con llama.cpp y derivados (Ollama, LM Studio, etc.).
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse a través de infraestructura compatible con la API de Hugging Face.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Soporte de function calling: no confirmado en la documentación.

## Casos de uso

- Prototipado de agentes locales: el modelo puede integrarse en un bucle de agente sencillo ejecutado en una máquina de desarrollo con llama.cpp, aprovechando su tamaño reducido para iterar rápidamente sobre prompts y plantillas Jinja.
- Asistente conversacional embebido: por su tamaño de 1,7B y cuantización Q4_K_M, puede desplegarse en dispositivos con recursos limitados para mantener conversaciones multi-turno sin conexión.
- Pruebas de pipelines de inferencia: sirve como modelo de referencia para validar integraciones con llama.cpp, Ollama o servidores compatibles con la API de Hugging Face antes de migrar a modelos mayores.
- Generación de texto en el borde: aplicaciones de escritorio o móviles que requieran generación de texto sin enviar datos a la nube pueden usar las variantes Q4_K_M o Q6_K.
- Educación y experimentación: útil para estudiar el comportamiento de modelos pequeños ajustados con Unsloth y comparar cuantizaciones.
- Sustituto ligero en entornos de CI: para pruebas automatizadas de pipelines conversacionales donde no se requiere calidad de frontera pero sí velocidad y bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en Q4_K_M, 1,5 GB en Q6_K y 1,9 GB en Q8_0 (estimación a partir del número de parámetros; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio y otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B | ≈1,7B | no disponible | no disponible | GGUF | Hugging Face |
| Qwen3-1.7B | ≈1,7B | no disponible en esta ficha | según familia Qwen3 | safetensors, GGUF | Hugging Face |
| Llama 3.2 1B | ≈1,2B | 128K (según model card oficial) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |
| Gemma 2 2B | ≈2,6B | 8K (según model card oficial) | Gemma Terms of Use | safetensors, GGUF | Hugging Face |

La comparación con Qwen3-1.7B es la más directa por la etiqueta del repositorio, pero no se dispone de datos de rendimiento del modelo evaluado para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Ausencia de licencia explícita: no se indica la licencia, lo que impide confirmar si el uso comercial está permitido. Debe contactarse con el autor o asumir riesgo legal.
- Sin benchmarks: no hay evidencia publicada de calidad, razonamiento o robustez; cualquier uso en producción requiere evaluación propia.
- Documentación mínima: no se detallan datos de entrenamiento, idiomas ni arquitectura, lo que dificulta reproducir o auditar el modelo.
- Riesgo de alucinación: inherente a los modelos de 1,7B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Contexto desconocido: al no especificarse la longitud de contexto, no se puede garantizar el comportamiento en conversaciones largas.
- Sesgos: no documentados; los modelos pequeños ajustados con datasets no publicados pueden heredar sesgos de la base y del fine-tuning.
- Etiqueta "agentic" no verificada: no hay evidencia de soporte real de tool calling o razonamiento multi-paso más allá del nombre.
- Fecha de creación futura (2026): conviene verificar la procedencia y vigencia del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF
- Unsloth (herramienta de fine-tuning y conversión): https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
