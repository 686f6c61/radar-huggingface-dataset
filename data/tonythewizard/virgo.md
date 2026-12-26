# TonyTheWizard/Virgo

## Resumen

Virgo es una familia de modelos de lenguaje en formato GGUF distribuida por el usuario TonyTheWizard bajo licencia MIT, pensada para ejecución 100 % local en GPU de consumo. La ficha del Hub agrupa variantes de distinto tamaño (Virgo 1, Virgo 1 Pro, Virgo Coder y Virgo 1 Ultra) con un total de 4.022.468.096 parámetros declarados en los metadatos del repositorio, lo que sitúa a la variante principal en el rango de los 4B parámetros. El modelo está orientado a generación de código, ingeniería de CLI, matemáticas y conversación en italiano e inglés.

La propuesta de valor es la relación inteligencia por gigabyte: las variantes van desde 964 MB hasta 5,8 GiB cuantizadas con `imatrix`, con soporte nativo para `llama.cpp`, Ollama y LM Studio, y decodificación especulativa por búsqueda de n-gramas (`--spec-type ngram-simple`) que el autor reporta como sin pérdida. El autor declara un "auto-router" de dos capas y modos manuales por barra (`/fast`, `/deep`, `/c11`, `/check`, `/optimize`, `/break`, `/forge`, `/build`) para alternar entre respuestas rápidas sin razonamiento y tareas de programación de sistemas.

La relevancia actual es acotada pero clara: es un modelo pequeño, de licencia permisiva y con una model card muy detallada en cifras de benchmark, lo que facilita evaluarlo rápido para despliegues en portátil o GPU de 8 GB. Conviene tratar las cifras con cautela, ya que proceden exclusivamente del autor y no se han publicado resultados independientes en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (tipo no detallado en la model card) |
| Parametros totales | 4.022.468.096 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor recomendado en el Modelfile de ejemplo) |
| Tipos de cuantizacion | Q4_K_XL con imatrix (Ultra), cuantizacion asimetrica con imatrix (Coder), IQ4_XS con imatrix (Pro y Virgo 1) |
| Idiomas soportados | italiano, ingles |
| Licencia | MIT |
| Formato de pesos | GGUF |

| Variante | Fichero | Tamano | Cuantizacion | Contexto recomendado |
|---|---|---|---|---|
| Virgo 1 Ultra | `Virgo-1-Ultra.gguf` | 5,8 GiB | Q4_K_XL (imatrix) | 8192 |
| Virgo Coder | `Virgo-Coder.gguf` | 4,7 GiB | asimetrica de codigo (imatrix) | no disponible |
| Virgo 1 Pro | `Virgo-1-Pro.gguf` | 2,2 GB | IQ4_XS (imatrix) | no disponible |
| Virgo 1 | `Virgo-1.gguf` | 964 MB | IQ4_XS (imatrix) | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de etiquetar el pipeline como generación de texto y el formato como GGUF. Los metadatos del Hub declaran 4.022.468.096 parámetros de pesos completos, lo que corresponde a la variante principal; el repositorio ocupa 38,8 GB en total porque contiene las cuatro variantes cuantizadas y material gráfico. No se especifica si hay atención completa o lineal, ni mecanismos como MoE o modelos de estado (SSM).

Tampoco se documentan datos de entrenamiento: no hay número de tokens, composición del dataset, ni si se empleó RLHF, DPO u otro método de alineamiento. Lo único que sí aparece es el procedimiento de cuantización, con matrices de importancia (`imatrix`) para las cuatro variantes, y un "auto-router" de dos capas de 0 MB que, según el autor, alterna de forma automática entre saludos instantáneos sin razonamiento, código de sistemas en C11/Linux, depuración con predicción antes de reparar e ingeniería de CLI. Esa capa de enrutado no viene acompañada de descripción técnica ni de código en la información disponible, por lo que no es posible verificar cómo se implementa. La model card menciona etiquetas think para el modo de razonamiento, aunque no detalla su formato.

## Capacidades

- Generación de texto conversacional en italiano e inglés, con fluencia declarada de 80,0 % en la variante Ultra y 50,0 % en Virgo 1 (medición propia del autor).
- Generación de código, con foco declarado en C11 y programación de sistemas en Linux.
- Matemáticas: resolución de problemas aritméticos y de competición (GSM8K y MATH-500 en la tabla de benchmarks).
- Modo de razonamiento con etiquetas think, activado o desactivado por el auto-router o mediante los modos manuales por barra.
- Modos manuales de operación: `/fast`, `/deep`, `/c11`, `/check`, `/optimize`, `/break`, `/forge` y `/build`.
- Depuración de código con una estrategia declarada de "predecir antes de reparar".
- Ingeniería de CLI y tareas multi-paso de terminal, con resultados declarados en Terminal-Bench 2.1 y 4.1.
- Decodificación especulativa por búsqueda de n-gramas (`--spec-type ngram-simple`) en llama.cpp, descrita como sin pérdida.
- Compatibilidad con Ollama, llama.cpp y LM Studio; la etiqueta `endpoints_compatible` del Hub sugiere compatibilidad con endpoints tipo OpenAI, aunque la model card no lo detalla.
- No se declaran capacidades de visión, audio, tool calling explícito ni function calling en la información proporcionada.

## Casos de uso

- Asistente de programación en estación local: con 5,8 GiB de peso y 8192 tokens de contexto, Virgo 1 Ultra permite autocompletar y revisar código en un portátil con 8 GB de VRAM sin enviar fuentes a la nube. El énfasis declarado en C11 encaja en proyectos de sistemas y embebidos.
- Generación de scripts de shell y tuberías de CLI: los modos `/build` y `/forge`, junto con los resultados declarados en Terminal-Bench, apuntan a un uso específico para redactar y depurar comandos de terminal en un entorno aislado.
- Tutoría de matemáticas en italiano: la combinación de 94,5 % declarado en GSM8K y fluencia en italiano lo hace apto para explicar paso a paso problemas de secundaria y bachillerato en un despliegue sin conexión, por ejemplo en un aula con equipos modestos.
- Atención a usuarios en italiano y inglés: como modelo conversacional de bajo coste, puede gestionar diálogos multi-turno dentro de la ventana de 8192 tokens, con la ventaja de que los datos no salen del equipo.
- Evaluación de código en pipelines de integración: la variante Virgo Coder, de 4,7 GiB, puede usarse para revisar diferencias y proponer correcciones en un runner con GPU, siempre que se acepte la ausencia de informes de benchmarks independientes.
- Prototipado en portátiles sin GPU dedicada: Virgo 1 (964 MB) y Virgo 1 Pro (2,2 GB) corridos con llama.cpp en CPU permiten asistentes de completado rápido, documentación o resúmenes en máquinas de 8 a 16 GB de RAM.
- Herramienta de análisis de incidencias en sistemas embebidos: el sesgo hacia C11 y Linux lo hace adecuado para explicar errores de compilación y proponer parches sobre código de sistemas en entornos sin acceso a servicios externos.

## Benchmarks y rendimiento

Todas las cifras siguientes proceden del autor, medidas según su model card en una única NVIDIA RTX 3070 Ti de 8 GB con llama.cpp CUDA (`sm_86`). No hay resultados de terceros en la información disponible.

| Modelo | HumanEval 164 (1-shot / agéntico) | MBPP (100) | GSM8K (200) | MATH-500 (50) | Terminal-Bench 2.1 / 4.1 | Fluencia IT / EN | Velocidad (tok/s) |
|---|---|---|---|---|---|---|---|
| Virgo 1 Ultra (5,8 GiB) | 87,80 % / 93,90 % | 80,0 % | 94,5 % | 62,0 % | 75,0 % / 56,2 % | 80,0 % (73,3 / 86,7) | 80,6 / 152,4 con especulativa |
| Virgo Coder (4,7 GiB) | 84,15 % / 90,24 % | no disponible | no disponible | no disponible | 75,0 % / 56,2 % | 80,0 % (66,7 / 93,3) | 84,0 (ingesta 1848,7 tok/s) |
| Virgo 1 Pro (2,2 GB) | 77,44 % / 89,02 % | 76,0 % | 87,0 % | 38,0 % | 6,2 % / no disponible | 70,0 % (66,7 / 73,3) | 154,5 / 512,1 con especulativa |
| Virgo 1 (964 MB) | 60,98 % / 83,54 % | no disponible | 70,0 % | no disponible | 6,2 % / no disponible | 50,0 % (33,3 / 66,7) | 254,7 |

El autor compara sus resultados con cifras de modelos publicadas por terceros: HumanEval 93,9 % frente a 93,0 % de Claude 3.7 Sonnet, 92,7 % de Qwen2.5-Coder-32B, 91,6 % de DeepSeek-V3 y 90,2 % de GPT-4o; MATH-500 62,0 % frente a 60,1 % de Claude 3 Opus y 52,9 % de GPT-4. Estas comparaciones no están acompañadas de la misma metodología de evaluación en todos los casos y deben leerse con reservas.

## Requisitos de hardware

- Virgo 1 Ultra: 5,8 GiB de pesos en Q4_K_XL; cabe en GPU de 8 GB (RTX 3070 Ti, RTX 4060 Ti 8 GB, RTX 4070) dejando margen para la caché KV con contexto de 4096 a 8192.
- Virgo Coder: 4,7 GiB; cabe en GPU de 6 a 8 GB.
- Virgo 1 Pro: 2,2 GB en IQ4_XS; cabe en GPU de 4 GB (GTX 1650, RTX 3050) y funciona en CPU con AVX2.
- Virgo 1: 964 MB; ejecutable en CPU y en iGPU, apto para portátiles sin GPU dedicada.
- GPU de centro de datos (A100, H100) no son necesarias; para estas variantes el cuello de botella es la VRAM y no el cómputo. No se han publicado cifras para esas GPU.
- Despliegue: llama.cpp (nativo, con soporte de `--spec-type ngram-simple`), Ollama (>= 0.4, con `ollama run hf.co/TonyTheWizard/Virgo:<fichero>`), LM Studio. vLLM y TGI no se mencionan en la información disponible y el formato GGUF no es su formato nativo.
- Rendimiento declarado en RTX 3070 Ti: de 80,6 tok/s (Ultra, sin especulativa) a 254,7 tok/s (Virgo 1); con decodificación especulativa por n-gramas, hasta 152,4 tok/s en Ultra y 512,1 tok/s en Pro. Ingesta de prompt declarada de 1848,7 tok/s en Coder.
- Ajuste recomendado por el autor en Ollama: `repeat_penalty 1.08` y `num_ctx 8192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Virgo 1 Ultra | 4.022.468.096 (variante principal) | 8192 (recomendado) | 93,90 % agéntico (autor) | MIT | GGUF en HF, Ollama, llama.cpp, LM Studio |
| Qwen2.5-Coder-32B | 32B | no disponible aqui | 92,7 % (cifra citada por el autor) | no disponible aqui | pesos abiertos en HF |
| Llama-3.3-70B | 70B | no disponible aqui | 88,4 % (cifra citada por el autor) | no disponible aqui | pesos abiertos en HF |
| DeepSeek-V3 | MoE de gran tamano | no disponible aqui | 91,6 % (cifra citada por el autor) | no disponible aqui | pesos abiertos en HF |

La comparación es desigual: Virgo compite en la categoría de modelos de 4B cuantizados a 4 bits, mientras que las referencias que cita el autor son modelos de 32B a varios cientos de miles de millones de parámetros. La ventaja declarada de Virgo es el tamaño en disco y la velocidad en GPU de 8 GB; la desventaja es la falta de verificación independiente y de documentación sobre entrenamiento.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor, medidos en un único equipo y sin réplica independiente; las comparaciones con Claude, GPT-4o o DeepSeek-V3 mezclan metodologías distintas.
- No hay información sobre datos de entrenamiento, alineamiento ni filtrado, por lo que no se puede evaluar el riesgo de sesgo ni de contaminación de benchmarks.
- El modelo solo declara italiano e inglés; no hay soporte documentado de español ni de otros idiomas, y la fluencia en italiano baja al 50 % en la variante de 964 MB.
- La ventana de contexto recomendada es de 8192 tokens; no se documenta comportamiento más allá de ese límite ni si el modelo fue entrenado para contextos mayores.
- El "auto-router" y los modos por barra se describen en la model card sin especificación técnica ni código, por lo que su comportamiento real en producción no es verificable.
- Riesgo de alucinación no cuantificado: no se han publicado tasas de error en tareas abiertas ni evaluaciones de calibración.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero conviene verificar los términos de los modelos base si Virgo deriva de pesos de terceros, dato que no se indica.
- El repositorio ocupa 38,8 GB por incluir cuatro variantes; para desplegar una sola hay que descargar únicamente el fichero GGUF correspondiente.
- No se documenta soporte de tool calling, function calling ni agentes con llamadas a herramientas; los modos de CLI descritos son de generación de texto, no de ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TonyTheWizard/Virgo
- Ficheros GGUF y árbol del repositorio: https://huggingface.co/TonyTheWizard/Virgo/tree/main
- Licencia MIT del repositorio: https://huggingface.co/TonyTheWizard/Virgo/blob/main/LICENSE
- Ejecución con Ollama: `ollama run hf.co/TonyTheWizard/Virgo:Virgo-1-Ultra.gguf` (y equivalentes para `Virgo-Coder.gguf`, `Virgo-1-Pro.gguf` y `Virgo-1.gguf`)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
