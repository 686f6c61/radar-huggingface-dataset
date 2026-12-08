# pranil00/ONIX-Bespoke-Stratos-7B-GGUF

## Resumen

ONIX-Bespoke-Stratos-7B-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo Bespoke-Stratos-7B, desarrollado originalmente por Bespoke Labs a partir de la familia Qwen2.5-7B. El modelo base es un modelo de razonamiento conversacional afinado con datos de trazas de razonamiento generadas por DeepSeek-R1, orientado a tareas que requieren cadenas de pensamiento explícitas. Esta versión concreta la publica el usuario pranil00 bajo la etiqueta "ONIX Community" y afirma haber sido cuantizada en Apple Silicon con Metal mediante llama.cpp.

El interés de esta ficha radica en que ofrece el modelo de razonamiento de Bespoke Labs en un formato ligero y desplegable en hardware de consumo: el archivo pesa 4,36 GB en Q4_K_M, lo que permite ejecutarlo en GPUs consumer con 8 GB de VRAM o incluso en CPU. El modelo base cuenta con 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) y hereda la arquitectura transformer decoder-only de Qwen2.5.

La licencia declarada es Apache 2.0 y el repositorio tiene un tamaño de 4,7 GB. No obstante, la información publicada por el autor es mínima: no se detallan idiomas soportados, benchmarks propios de la cuantización ni datos de entrenamiento en esta model card, por lo que muchos apartados de esta ficha se apoyan en las características conocidas del modelo base y se marcan como "no disponible" cuando no hay confirmación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5 soporta hasta 32.768 tokens nativos, ampliable; no confirmado para esta cuantizacion) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4,36 GB el archivo Q4_K_M; repo de 4,7 GB) |

## Arquitectura y entrenamiento

El modelo base Bespoke-Stratos-7B parte de Qwen2.5-7B, un transformer decoder-only denso con atención de múltiples cabezas, RoPE y normalización RMSNorm. Bespoke Labs lo afinó mediante destilación de trazas de razonamiento generadas por DeepSeek-R1, un enfoque de "reasoning distillation" que enseña al modelo a producir cadenas de pensamiento largas antes de responder. El modelo base se distribuye con licencia Apache 2.0 y está pensado para tareas de razonamiento matemático, lógico y de código.

Sobre el proceso de cuantización de esta versión concreta, el autor indica que se realizó con llama.cpp en Apple Silicon (Metal) y que la conversión de tensores fue "verificada como auténtica". No se especifican en la model card el número de tokens de entrenamiento del modelo base, la composición del dataset de destilación, ni si hubo fases de RLHF o DPO posteriores. Tampoco se documentan innovaciones adicionales en la cuantización más allá del esquema estándar Q4_K_M de llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno, con formato de chat heredado de Qwen2.5.
- Razonamiento explícito mediante cadenas de pensamiento (el modelo base fue destilado de trazas de DeepSeek-R1), útil para problemas matemáticos y lógicos.
- Generación y explicación de código, incluyendo depuración y refactorización.
- Razonamiento matemático paso a paso (el modelo base se entrenó con datos de razonamiento).
- Soporte de tool calling y function calling: no confirmado explícitamente en esta model card, aunque el modelo base Qwen2.5 lo soporta; debe validarse en la práctica.
- Capacidades de agente y razonamiento multi-paso: plausibles por la naturaleza del modelo base, no verificadas en esta cuantización.
- Capacidades multilingües: no disponibles (no se declaran idiomas en el repo).
- Modo "thinking": el modelo base produce trazas de razonamiento; en esta cuantización no se documenta el uso de etiquetas think ni un modo de razonamiento conmutable.

## Casos de uso

- Asistente de razonamiento matemático en local: desplegar el GGUF con llama.cpp u Ollama para resolver problemas paso a paso en un portátil o estación de trabajo sin GPU dedicada, aprovechando la cadena de pensamiento del modelo base.
- Tutor de programación offline: integrar el modelo en un IDE o CLI para explicar código, sugerir correcciones y generar tests, ejecutándolo en CPU con Q4_K_M y sin enviar código a servicios externos.
- Prototipado rápido de agentes: usar el modelo como motor de razonamiento en un bucle de agente (planificación, llamada a herramientas, verificación) durante fases de desarrollo, gracias a su bajo coste de despliegue.
- Análisis de documentos técnicos con contexto moderado: procesar extractos de documentación o logs y pedir resúmenes razonados, siempre que el contexto no supere la ventana efectiva del modelo base.
- Educación y divulgación: generar explicaciones didácticas con pasos intermedios visibles para entornos de aprendizaje, donde el razonamiento explícito aporta valor pedagógico.
- Evaluación comparativa de cuantizaciones: usar este GGUF como referencia para medir la pérdida de calidad de Q4_K_M frente al modelo base en tareas de razonamiento, útil para investigadores que estudian el impacto de la cuantización.
- Automatización de scripts y tareas de texto en servidores sin GPU: al ser un GGUF de 4,36 GB, puede ejecutarse en contenedores con CPU y RAM limitada para tareas de generación de texto por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantización no incluye métricas propias (MMLU, GSM8K, HumanEval ni comparativas con el modelo base), y no se dispone de datos verificados del modelo Bespoke-Stratos-7B en la información proporcionada. No se deben asumir cifras del modelo base sin confirmación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB en Q4_K_M (archivo de 4,36 GB más overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el ámbito profesional, A100 o H100 si se quiere servir a varios usuarios con contexto largo.
- Cabe en GPU consumer: sí, en cualquier GPU con 8 GB o más de VRAM; también puede ejecutarse en CPU con suficiente RAM (recomendable 8-16 GB de RAM del sistema).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run pranil00/ONIX-Bespoke-Stratos-7B-GGUF`), y otros runners compatibles con GGUF. vLLM y TGI no cargan GGUF de forma nativa, por lo que requerirían convertir a safetensors o usar variantes compatibles.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la longitud de la cadena de razonamiento generada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ONIX-Bespoke-Stratos-7B-GGUF (esta ficha) | 7,6 B | no disponible | GGUF Q4_K_M | Apache 2.0 | Cuantizacion comunitaria del modelo de Bespoke Labs |
| Bespoke-Stratos-7B (modelo base) | 7,6 B | no disponible | safetensors | Apache 2.0 | Modelo original de razonamiento destilado de DeepSeek-R1 |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (nativo) | safetensors, GGUF | Apache 2.0 | Modelo generalista base de la familia; sin destilacion de razonamiento |
| DeepSeek-R1-Distill-Qwen-7B | 7,6 B | 32.768 tokens (nativo) | safetensors, GGUF | MIT | Destilacion oficial de DeepSeek-R1 sobre Qwen2.5; alternativa directa en razonamiento |

La comparativa se basa en las características conocidas de los modelos de la misma familia y tamaño; no se dispone de métricas de rendimiento verificadas para esta cuantización concreta.

## Limitaciones y advertencias

- La model card es extremadamente escasa: no documenta idiomas, contexto efectivo, ni resultados de validación de la cuantización más allá de la afirmación del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de que los pesos funcionen correctamente; conviene verificar la integridad del GGUF antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos de 7 B, especialmente en tareas factuales y en cadenas de razonamiento largas donde el modelo puede divergir.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo base; el impacto en tareas de razonamiento matemático puede ser notable y no está medido.
- Sesgos conocidos: no documentados para esta versión; el modelo base hereda los sesgos de los datos de Qwen2.5 y de las trazas de DeepSeek-R1.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías y la licencia del modelo base debe respetarse igualmente.
- El soporte de tool calling y de agentes no está confirmado en esta cuantización; debe probarse antes de integrarlo en pipelines automatizados.
- No se garantiza compatibilidad con plantillas de chat específicas de Qwen2.5 en todos los runners; verificar el formato de prompt antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Bespoke-Stratos-7B-GGUF
- Modelo base: https://huggingface.co/bespokelabs/Bespoke-Stratos-7B
- llama.cpp (herramienta de cuantización e inferencia): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Qwen2.5 (familia del modelo base): https://huggingface.co/Qwen/Qwen2.5-7B
- DeepSeek-R1 (origen de las trazas de razonamiento): https://github.com/deepseek-ai/DeepSeek-R1
