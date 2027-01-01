# Xylolabs/Qwen3-4B-Uncensored-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-Uncensored-MLX-8bit es una version cuantizada a 8 bits y "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen3-4B de Alibaba, empaquetada en formato MLX de Apple para su ejecucion en hardware de la familia Apple Silicon. El modelo conserva la arquitectura y el conocimiento del Qwen3-4B original, pero se ha modificado para eliminar las capas de alineacion que provocan rechazos ante determinadas peticiones, lo que lo hace adecuado para aplicaciones donde se requiere una generacion de texto sin filtros de seguridad predefinidos.

Con 4.000 millones de parametros en precision de 8 bits, este modelo busca ofrecer un equilibrio entre calidad de generacion y requisitos de memoria reducidos, permitiendo su despliegue en Mac con GPU integrada de gama media. Su relevancia actual radica en la creciente demanda de modelos locales sin censura para tareas de investigacion, generacion creativa sin restricciones y entornos de desarrollo en los que no se desea depender de APIs externas con politicas de contenido restrictivas.

Es importante senalar que el acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones de uso en Hugging Face. El modelo deriva del Qwen3-4B original bajo licencia Apache 2.0, pero la modificacion "abliterated" puede introducir comportamientos no previstos que deben evaluarse antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B), cuantizada a 8 bits |
| Parametros totales | 4B (modelo base Qwen/Qwen3-4B; recuento no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen/Qwen3-4B, un modelo de 4.000 millones de parametros desarrollado por Alibaba. La cuantizacion a 8 bits se ha realizado con la libreria MLX de Apple, que permite ejecutar modelos de lenguaje de forma nativa en chips Apple Silicon (series M1, M2, M3 y M4) aprovechando la memoria unificada del sistema.

El proceso de "abliteration" consiste en aplicar una tecnica de edicion de pesos que identifica y elimina las direcciones del espacio de activaciones responsables de los comportamientos de rechazo aprendidos durante el alineamiento (RLHF/DPO) del modelo original. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset o los metodos especificos de alineacion del Qwen3-4B base en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la cuantizacion y la edicion de pesos.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del Qwen3-4B base.
- Razonamiento y resolucion de problemas de complejidad media, limitado por el tamano de 4B parametros.
- Generacion de codigo y soporte basico de matematicas, segun las capacidades del modelo original.
- Ausencia de mecanismos de rechazo ante peticiones que el modelo original filtraria, gracias al proceso de abliteration.
- Capacidad multilingue: no disponible en la informacion proporcionada (el Qwen3 base soporta multiples idiomas, pero no se detalla el subconjunto en esta ficha).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion creativa sin restricciones: el modelo permite producir narrativa, guiones o poesia sin las limitaciones de contenido que impone el Qwen3-4B original, lo que resulta util en entornos de escritura creativa profesional donde el autor necesita control total sobre el contenido.
- Investigacion sobre alineamiento y seguridad: al ser una version abliterated, sirve como objeto de estudio para comparar el comportamiento del modelo con y sin mecanismos de rechazo, permitiendo analizar que patrones linguisticos se asocian a la censura.
- Desarrollo local en Apple Silicon: la cuantizacion MLX 8-bit permite ejecutar el modelo en un Mac con 16 GB de memoria unificada, facilitando prototipado de aplicaciones de texto sin depender de la nube ni de APIs externas.
- Generacion de codigo en entornos aislados: para desarrolladores que trabajan en maquinas Apple y necesitan un asistente de codigo local que no envie datos a servidores externos, el modelo ofrece una opcion de 4B parametros con requisitos modestos.
- Chatbots de proposito general con contexto controlado: el modelo puede gestionar conversaciones multi-turno basicas; sin embargo, la longitud exacta de contexto no esta documentada, por lo que su uso en conversaciones largas requiere validacion previa.
- Experimentacion con tecnicas de cuantizacion: el repositorio sirve como referencia para estudiar el impacto de la cuantizacion 8-bit en MLX sobre la calidad de generacion respecto al modelo en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,3 GB, por lo que se requiere al menos esa cantidad de memoria unificada o VRAM para cargar los pesos en 8 bits. En la practica, con overhead de ejecucion, se recomienda un minimo de 8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4) con al menos 8 GB de memoria unificada. No esta disenado para GPUs NVIDIA o AMD, ya que el formato MLX es especifico de Apple.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon de gama media (M1 con 8 GB o superior). No aplica a RTX 4090 u otras GPUs de consumo convencionales, al no ser compatible el formato MLX con CUDA.
- Opciones de despliegue: libreria MLX (mlx-lm) de Apple, que permite cargar y ejecutar modelos en formato MLX directamente desde Python. No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Uncensored-MLX-8bit | 4B (8-bit) | No disponible | Apache 2.0 | Gated en Hugging Face, formato MLX |
| Qwen/Qwen3-4B | 4B | No disponible | Apache 2.0 | Publico en Hugging Face, con alineamiento estandar |
| Modelos abliterated de otros autores (p. ej., variantes de Llama o Mistral) | 7B-8B tipicamente | Variable | Variable segun base | Publicos o gated segun autor |

El modelo se posiciona como una alternativa sin censura al Qwen3-4B original, con la ventaja de la cuantizacion MLX para Apple Silicon y la desventaja de no estar disponible para GPUs NVIDIA sin conversion previa a otro formato. Frente a otros modelos abliterated de mayor tamano (7B-8B), ofrece menores requisitos de memoria a costa de una capacidad de razonamiento mas limitada. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar del Qwen3-4B, hereda los sesgos de su dataset de entrenamiento; el proceso de abliteration no elimina sesgos, solo los mecanismos de rechazo.
- Riesgo de alucinacion: como todo modelo de 4B parametros, tiene una tendencia significativa a generar informacion incorrecta con apariencia de verosimilitud, especialmente en tareas que requieren conocimiento factual extenso.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion proporcionada, lo que impide garantizar su comportamiento en conversaciones largas o en idiomas distintos del ingles y el chino (idiomas principales del Qwen3 base).
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones adicionales en Hugging Face que deben revisarse antes de cualquier despliegue.
- Caveat para produccion: la falta de benchmarks publicados y de documentacion sobre el proceso de abliteration impide evaluar objetivamente el impacto de la modificacion en la calidad del modelo; se recomienda realizar evaluaciones propias antes de usar el modelo en aplicaciones criticas.
- Compatibilidad limitada: el formato MLX solo es compatible con hardware Apple Silicon, lo que excluye su uso directo en servidores con GPU NVIDIA o AMD sin conversion previa a otro formato (por ejemplo, GGUF o safetensors estandar).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper de referencia (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Libreria MLX: https://github.com/ml-explore/mlx
