# RolandFlyBoy/Piccolo-1b

## Resumen

Piccolo-1B es un modelo de lenguaje de tipo chat desarrollado por Roland Selmer (usuario RolandFlyBoy en Hugging Face) y publicado bajo licencia MIT. A pesar del sufijo "1B" en su nombre, el modelo tiene 50,3 millones de parámetros reales según los metadatos del Hub, lo que lo sitúa en la categoría de modelos ultracompactos. Está construido sobre una arquitectura Qwen3 densa de 8 capas con un tamaño de ocultación de 512 y una ventana de contexto de 2.048 tokens.

El modelo está diseñado para tareas ligeras de conversación, instrucciones simples y experimentación en hardware modesto. Su rasgo más distintivo es el soporte de tool calling en el formato de Qwen3, con dos herramientas concretas para las que fue entrenado explícitamente: `web_search` y `read_file`. Se distribuye en formatos GGUF (F16 y Q8_0) y safetensors, lo que facilita su despliegue tanto en llama.cpp, Ollama o LM Studio como en transformers y mlx-lm.

Su relevancia actual radica en el nicho de modelos extremadamente pequeños con capacidades de agente y tool calling, útiles para prototipado rápido, entornos con recursos muy limitados y estudios sobre comportamiento de modelos compactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (decoder denso) |
| Parametros totales | 50,3 M |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16 (precisión completa) y Q8_0 (8 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |

Datos adicionales de arquitectura: 8 capas, tamaño de ocultación 512, 8 cabezas de atención (4 de key-value) y vocabulario de 49.152 tokens.

## Arquitectura y entrenamiento

Piccolo-1B emplea una arquitectura transformer densa de tipo decoder, heredada de la familia Qwen3, con 8 capas, dimensión de ocultación 512 y atención con 8 cabezas (4 de key-value). El vocabulario es de 49.152 tokens. No se trata de un modelo MoE ni de una arquitectura híbrida o SSM; es un transformer denso convencional.

El entrenamiento se dividió en dos fases: un preentrenamiento sobre 9.000 millones de tokens y un ajuste supervisado (SFT) con 565 millones de tokens de respuesta por pasada. Las fuentes de datos incluyen smol-smoltalk para el ajuste supervisado (licencia Apache 2.0), y para el preentrenamiento texto web educativo, libros de texto, matemáticas (todos con licencia ODC-BY) y Wikipedia (CC-BY-SA-3.0 y GFDL). No se menciona el uso de RLHF ni DPO en la información disponible.

La innovación técnica más destacable es el entrenamiento específico para tool calling en el formato de Qwen3, con dos herramientas concretas (`web_search` y `read_file`) cuyas descripciones y parámetros deben ofrecerse tal cual para obtener el comportamiento esperado.

## Capacidades

- Generación de texto conversacional en inglés, orientada a respuestas cortas e instrucciones simples.
- Tool calling en el formato de Qwen3: las llamadas se devuelven como JSON entre las etiquetas `<tool_call>` y `</tool_call>`, y los resultados se pasan como mensaje `tool`.
- Soporte para dos herramientas entrenadas explícitamente: `web_search` (búsqueda web con consulta) y `read_file` (lectura de archivos por ruta).
- Capacidad de encadenar el resultado de una herramienta en la respuesta final, según la model card.
- Plantilla de chat integrada en el tokenizador y en cada archivo GGUF.
- Razonamiento multi-paso y capacidades de agente: no disponible (no se documentan).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: el modelo puede gestionar conversaciones multi-turno breves en inglés gracias a su plantilla de chat y a su ventana de 2.048 tokens, suficiente para diálogos acotados en entornos de desarrollo.
- Agentes ligeros con acceso a herramientas: al estar entrenado para llamar a `web_search` y `read_file`, puede integrarse en flujos donde el modelo decide cuándo buscar información o leer un archivo local y luego compone la respuesta con el resultado.
- Experimentación educativa y de investigación: su tamaño de 50,3 M de parámetros y licencia MIT lo hacen adecuado para estudiar comportamiento de modelos compactos, efectos de la cuantización Q8_0 (apenas +0,26 % de perplejidad frente a F16) o dinámicas de tool calling.
- Despliegue en hardware muy limitado: con un archivo Q8_0 de 55 MB, puede ejecutarse en Raspberry Pi, móviles o CPUs sin GPU mediante llama.cpp, Ollama o LM Studio, para tareas de chat simple sin conexión.
- Generación de respuestas cortas en pipelines de automatización: para clasificación ligera, resúmenes breves o respuestas plantilla donde no se requiere razonamiento profundo y prima la latencia mínima.
- Integración en aplicaciones de escritorio con mlx-lm en Apple Silicon: el formato safetensors es compatible con mlx-lm, lo que permite ejecutar el modelo localmente en Macs para asistentes de escritorio o demos interactivas.
- Evaluación comparativa de modelos pequeños: útil como línea base en estudios sobre instruction following (IFEval estricto del 16 %) y estabilidad de parada (80 % de paradas limpias).

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Bits por byte en texto reservado | 1,025 |
| Paradas limpias | 80 % |
| Instruction following (IFEval, estricto) | 16 % |
| Identidad | 90 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en cualquier cuantización; el archivo Q8_0 ocupa 55 MB y el F16 102 MB, por lo que la memoria necesaria es mínima.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer, incluida una Raspberry Pi o un móvil, gracias a su tamaño reducido.
- Opciones de despliegue: llama.cpp (y runners basados en él como LM Studio u Ollama), transformers, mlx-lm en Apple Silicon y text-generation-inference según los tags del Hub.
- Latencia y throughput estimados: no disponible en la información proporcionada. Por el tamaño del modelo, se espera una latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Piccolo-1B | 50,3 M | 2.048 | MIT | safetensors, GGUF | Tool calling entrenado, inglés |
| SmolLM2-135M | 135 M | 2.048 | Apache 2.0 | safetensors, GGUF | Modelo compacto de Hugging Face, más parámetros |
| Qwen2.5-0.5B | 0,5 B | 32.768 | Apache 2.0 | safetensors, GGUF | Contexto mucho mayor, multilingüe |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | safetensors, GGUF | Modelo de 1 B parámetros reales |

No hay datos de benchmarks comparativos en la información disponible para establecer una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- Un modelo de 50,3 M de parámetros afirma hechos incorrectos con confianza; hay que verificar cualquier dato relevante.
- Conocimiento limitado a los datos de entrenamiento y nulo sobre eventos posteriores al entrenamiento.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo soporta inglés según los metadatos; no se documenta comportamiento en otros idiomas.
- Instruction following estricto bajo (16 % en IFEval), lo que limita su uso en tareas que exijan cumplir instrucciones complejas con precisión.
- El tool calling está entrenado para dos herramientas concretas con nombres y parámetros específicos; ofrecer otras herramientas o modificar las descripciones puede degradar el comportamiento.
- No ha sido probado para usos críticos de seguridad, médicos, legales o financieros.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo no ofrece garantías de calidad para producción.
- El nombre "1B" puede inducir a error: los parámetros reales son 50,3 M.

## Enlaces

- Hugging Face: https://huggingface.co/RolandFlyBoy/Piccolo-1b
- Repositorio de archivos GGUF y safetensors: incluido en la misma página del modelo en Hugging Face
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
