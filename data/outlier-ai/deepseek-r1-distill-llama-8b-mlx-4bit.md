# Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit

## Resumen
DeepSeek-R1-Distill-Llama-8B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo deepseek-ai/DeepSeek-R1-Distill-Llama-8B, un modelo de razonamiento de 8.000 millones de parámetros destilado a partir de la familia DeepSeek-R1 y publicado originalmente por DeepSeek. La conversión la firma Outlier-Ai, que únicamente modifica el formato en disco (safetensors MLX 4-bit, plantilla de chat y tokenizador) manteniendo los pesos y la licencia MIT del modelo base.

Su relevancia radica en que permite ejecutar localmente, sin nube, un modelo con modo de razonamiento tipo cadena de pensamiento sobre hardware Apple Silicon (M1 a M4), en portátiles y equipos de escritorio con Mac. Al estar pensado para carga en memoria unificada de Mac, reduce las necesidades de VRAM respecto a los pesos en punto flotante y se apoya en la librería mlx-lm 0.31.x. La model card no documenta la longitud de contexto del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama (derivado de DeepSeek-R1-Distill-Llama-8B); detalles adicionales no disponibles en la informacion proporcionada |
| Parametros totales | 8.000 millones (indicado en el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 4-bit, grupo de tama\u00f1o 64, sim\u00e9trica |
| Idiomas soportados | en, zh, fr, es, pt, de, ru, ja, ko, ar |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato MLX 4-bit (m\u00faltiples shards, config.json, tokenizer, chat_template.jinja) |

## Arquitectura y entrenamiento
El repositorio es una conversión de formato, no un reentrenamiento: parte de deepseek-ai/DeepSeek-R1-Distill-Llama-8B, un modelo de 8.000 millones de parámetros basado en la arquitectura Llama, destilado para razonamiento con etiquetas think y cadena de pensamiento. Outlier-Ai repaqueta los pesos originales en MLX 4-bit con grupo de 64 y cuantización simétrica, destinado a ejecutarse con mlx-lm 0.31.x sobre Apple Silicon.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron RLHF o DPO en el modelo base. Las innovaciones visibles en esta ficha se limitan a las características del modelo destilado (razonamiento explícito mediante etiquetas think) y a la compatibilidad con Metal y memoria unificada de Apple.

## Capacidades
- Generación de texto con razonamiento explícito mediante cadena de pensamiento (etiquetas think).
- Resolución de problemas matemáticos y acertijos lógicos, con ejemplos publicados de problemas de máquinas/artículos, cuadrículas lógicas y problemas de velocidad.
- Modo conversacional e instrucciones de chat mediante chat_template.jinja.
- Multilingüismo declarado en 10 idiomas (inglés, chino, francés, español, portugués, alemán, ruso, japonés, coreano y árabe).
- Ejecución local y offline sin dependencia de la nube.
- No se documenta en la información disponible soporte de tool calling, function calling, visión, audio ni capacidades de agente multi-paso.
- Modelo destilado para razonamiento; su comportamiento y precisión siguen dependiendo del modelo base.

## Casos de uso
- Asistente de razonamiento local en portátil Mac: uso con mlx-lm para resolver problemas matemáticos y de lógica sin conexión, aprovechando el almacenamiento de pesos en 4 bits.
- Tutoría de matemáticas: el modo de cadena de pensamiento muestra pasos intermedios de soluciones, útil para explicaciones guiadas en entornos educativos offline.
- Automatización de consultas privadas: procesamiento de texto sensible de forma local en Mac Studio o Mac mini sin enviar datos a un servicio externo.
- Prototipado de aplicaciones de razonamiento: integración directa en Python con mlx-lm para validar algoritmos de prompting antes de escalar a modelos mayores.
- Análisis y resolución de problemas con múltiples pasos: el modelo muestra su razonamiento para tareas de lógica de negocio, acertijos o planificación de pruebas.
- Traducción y asistencia multilingüe básica en inglés, español, francés, alemán, etc., en flujos de trabajo personales en Mac.
- Demos y evaluación de modelos en Apple Silicon para investigación, aprovechando la compatibilidad con Metal y memoria unificada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras de referencia de su equipo son experimentos internos y no pruebas de publicación, y no incluye tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware
- Inferencia en Apple Silicon únicamente (M1, M2, M3, M4) mediante MLX y Metal; no se menciona soporte CUDA.
- Tamaño del repositorio: 4,5 GB, como referencia aproximada del espacio en disco; el tamaño de los pesos en memoria no se detalla y no se infiere a partir del recuento de parámetros.
- Debe ejecutarse en equipos Mac con memoria unificada suficiente para el modelo, la caché KV y el sistema operativo; no se especifica la cantidad mínima en la información disponible.
- Despliegue: mlx-lm 0.31.x, mediante `mlx_lm.generate` o carga en Python; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-8B (base) | 8.000 millones | No disponible | MIT | Hugging Face (pesos originales) |
| Fispa/Ficha: DeepSeek-R1-Distill-Qwen-7B (conversión MLX 4-bit, mismo autor) | 7.000 millones | No disponible | MIT | Hugging Face, 1.932 descargas |
| DeepSeek-R1-Distill-Qwen-14B (conversión MLX 4-bit, mismo autor) | 14.000 millones | No disponible | No disponible | Hugging Face, 1.087 descargas |

La comparación se limita a tamaños y disponibilidad; no hay datos de rendimiento publicados en la información proporcionada.

## Limitaciones y advertencias
- Conversión no oficial: los pesos son del modelo base, pero el formato y el empaquetado los publica Outlier-Ai; la licencia procede del modelo base (MIT) y conviene revisar la model card original.
- No se documentan sesgos conocidos, tasas de alucinación ni restricciones adicionales en la información disponible.
- Longitud de contexto no especificada: puede limitar conversaciones largas y el razonamiento extendido.
- El modelo está pensado exclusivamente para Apple Silicon (MLX); no es portable a GPU NVIDIA/AMD sin reconversión.
- La model card advierte de que las cifras internas no son pruebas de publicación; no hay benchmarks verificables.
- Al ser un modelo de 8.000 millones de parámetros destilado, el razonamiento puede ser menos fiable que el de modelos mayores de la familia R1.
- Etiquetas think: la salida puede incluir razonamiento explícito que conviene filtrar o controlar en producción.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- App Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Datos de Outlier: https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard
- DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-32B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-14B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit
- Outlier-Core-27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
