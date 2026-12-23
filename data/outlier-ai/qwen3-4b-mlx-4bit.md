# Outlier-Ai/Qwen3-4B-MLX-4bit

## Resumen

Qwen3-4B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3-4B, publicada por Outlier-Ai para su ejecución local en Apple Silicon (M1, M2, M3 y M4) mediante la librería mlx-lm. El modelo original lo desarrolla el equipo Qwen (Alibaba), y esta variante mantiene la arquitectura y la licencia Apache 2.0 del modelo base, reduciendo el peso del repositorio a 2,3 GB para facilitar la inferencia en dispositivos con memoria unificada limitada.

El objetivo de esta conversión es ofrecer un modelo de razonamiento y generación de texto de 4B parámetros que pueda ejecutarse íntegramente en local, sin nube, con soporte de tool calling, modo de razonamiento (etiquetas think) y capacidades multilingües en 15 idiomas. Es relevante porque permite desplegar un asistente conversacional con function calling en un MacBook Air o Mac mini sin depender de APIs externas, manteniendo los datos en el dispositivo.

La model card advierte de que esta conversión no se distribuye en la aplicación Outlier y de que las cifras que aparecen en ella proceden de experimentos internos, no de pruebas de release. No se publican benchmarks específicos de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, modelo base Qwen/Qwen3-4B) |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit (MLX 4bit) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería mlx) |

## Arquitectura y entrenamiento

Esta ficha corresponde a una conversión cuantizada, no a un entrenamiento nuevo. El modelo base es Qwen/Qwen3-4B, un transformer denso de la familia Qwen3 orientado a razonamiento, generación de texto y uso de herramientas. La conversión aplica cuantización a 4 bits en el formato MLX de Apple, pensado para aprovechar Metal y la memoria unificada de los chips Apple Silicon. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

La model card no describe innovaciones técnicas adicionales de la conversión más allá de la propia cuantización a 4 bits y la integración con mlx-lm. El modelo base Qwen3 incorpora modo de razonamiento (etiquetas think) y soporte de tool calling, según las etiquetas y la descripción del repositorio.

## Capacidades

- Generación de texto conversacional y de instrucciones (chat, instruct).
- Razonamiento con modo de pensamiento (etiquetas think) y respuestas directas.
- Soporte de tool calling y function calling.
- Uso en agentes y razonamiento multi-paso (etiqueta tool-use, reasoning).
- Capacidades multilingües en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local y offline en Apple Silicon (edge-ai, on-device, no-cloud).
- No se mencionan capacidades de visión ni de audio.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar diálogos multi-turno en un MacBook Air o Mac mini sin conexión a internet, manteniendo la privacidad de los datos al no enviar prompts a la nube.
- Automatización con tool calling en flujos de trabajo personales: gracias al soporte de function calling, puede invocar funciones locales (calendario, ficheros, scripts) integradas mediante mlx-lm en una aplicación de escritorio.
- Generación de código y explicaciones técnicas en el editor: al ser un modelo instruct con razonamiento, puede usarse como asistente de código local en entornos de desarrollo sobre macOS.
- Prototipado de agentes multi-paso: su modo de razonamiento y tool-use permite construir agentes que descomponen tareas y llaman a herramientas en un entorno de desarrollo local antes de llevarlos a producción.
- Atención al cliente en idiomas europeos y asiáticos: los 15 idiomas soportados permiten respuestas en español, francés, alemán, japonés o árabe en aplicaciones de soporte desplegadas en local.
- Evaluación de modelos en investigación: al ser una cuantización 4-bit de un modelo base conocido, sirve para medir la degradación de calidad frente al Qwen3-4B original en tareas de razonamiento y generación.
- Aplicaciones de privacidad reforzada: sectores con requisitos de confidencialidad (sanidad, legal, finanzas) pueden ejecutar el modelo en el propio dispositivo sin exponer datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras que contiene proceden de experimentos internos y no de pruebas de release, y no incluye tablas de MMLU, HumanEval, GSM8K ni similares para esta conversión.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 2,3 GB en disco; en inferencia a 4 bits se espera un consumo del orden de 2-3 GB de memoria unificada, aunque no se proporciona una cifra oficial.
- GPU recomendadas: chips Apple Silicon M1, M2, M3 y M4 (MacBook Air, MacBook Pro, Mac mini, Mac Studio), según las etiquetas del repositorio.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no está pensado para GPUs NVIDIA (formato MLX).
- Opciones de despliegue: mlx-lm (comando `python -m mlx_lm.generate`), integración en la aplicación Outlier para macOS y Windows; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-MLX-4bit (este) | 4B | No disponible | MLX 4-bit (safetensors) | Apache 2.0 | Hugging Face, 58 descargas |
| Qwen/Qwen3-4B (base) | 4B | No disponible | safetensors (precisión original) | Apache 2.0 | Hugging Face |
| Outlier-Ai/Qwen3-8B-MLX-4bit | 8B | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face, 107 descargas |
| Outlier-Ai/Outlier-Nano-4B-MLX-4bit | 4B | No disponible | MLX 4-bit | Apache 2.0 | Hugging Face, 67 descargas |

La comparativa se limita a modelos del mismo autor y familia, ya que no se dispone de datos de rendimiento para contrastar con alternativas de otros proveedores.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la precisión en tareas de razonamiento y matemáticas frente al modelo base en precisión completa; no hay benchmarks publicados que cuantifiquen esta pérdida.
- Riesgo de alucinación inherente a los modelos de 4B parámetros, especialmente en dominios especializados.
- La model card advierte de que esta conversión no se distribuye en la aplicación Outlier y de que las cifras mencionadas proceden de experimentos internos, no de pruebas de release.
- El formato MLX está restringido a Apple Silicon; no es directamente ejecutable en GPUs NVIDIA ni en CPU x86 sin conversión adicional.
- La longitud de contexto no está documentada en la información proporcionada, por lo que no se puede garantizar el comportamiento en conversaciones largas.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la model card del modelo base Qwen/Qwen3-4B para condiciones adicionales.
- La model card incluye promoción comercial de la aplicación Outlier y enlaces con parámetros de seguimiento; no constituyen documentación técnica del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Qwen3-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Aplicación Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/data/
- Conversión relacionada Qwen3-8B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-8B-MLX-4bit
- Conversión relacionada Qwen3-14B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-14B-MLX-4bit
- Conversión relacionada Qwen3-Coder-30B-A3B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Conversión relacionada Outlier-Nano-4B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Conversión relacionada Outlier-Core-27B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
