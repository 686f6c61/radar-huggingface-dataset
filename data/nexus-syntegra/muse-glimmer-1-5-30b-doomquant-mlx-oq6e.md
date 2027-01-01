# nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ6e

## Resumen
Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ6e es una cuantizacion de 6,49 bits por parametro en promedio del modelo base meta-models/Muse-Glimmer-1.5-30B, realizada por Nexus-Syntegra con su metodo DoomQuant y empaquetada en formato MLX para Apple Silicon. El repositorio pesa 22,61 GB frente a los 59,55 GB del original, una reduccion del 62 %, y mantiene la ventana de contexto de 1.048.576 tokens del modelo base.

La cuantizacion esta disenada con prioridad a la calidad antes que al tamano: segun el autor, la copia elige la misma siguiente palabra que el original el 98,4 % de las veces y conserva aproximadamente el 99 % de la puntuacion del original en pruebas cotidianas (estimacion no medida aun sobre este archivo). El modelo esta orientado a generacion de texto conversacional, llamada a herramientas (tool calling y function calling) y razonamiento previo a la respuesta mediante etiquetas think.

Es relevante porque permite ejecutar un modelo de 30.000 millones de parametros con contexto de un millon de tokens en un Mac con Apple Silicon (M1 o posterior) usando mlx-lm, sin instalar componentes adicionales, manteniendo la licencia Apache 2.0 del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer 1.5 30B; la cuantizacion es MLX con DoomQuant) |
| Parametros totales | 30B nominales segun el nombre del modelo; recuento de parametros no verificado |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits (oQ6e); precision media de 6,49 bits por parametro; versiones alternativas oQ3.5e, oQ4e y oQ5e |
| Idiomas soportados | ingles (testado en ingles; el fabricante del modelo base no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (formato nativo de mlx-lm) |

## Arquitectura y entrenamiento
La ficha no detalla la arquitectura del modelo base Muse-Glimmer 1.5 30B mas alla de su capacidad de conversacion, llamada a herramientas y razonamiento con etiquetas think. La capa de cuantizacion es DoomQuant: un esquema de cuantizacion MLX de 6 bits cuyo criterio de diseno es preservar calidad, despues velocidad y despues tamano, calibrado especificamente para este modelo y para el runtime mlx-lm. Cada version de DoomQuant se ajusta por separado al modelo y al programa que lo ejecuta, y se evalua con texto no visto previamente frente a archivos MLX publicados.

El autor mide la deriva (drift) de la cuantizacion como metrica de fidelidad. Para oQ6e, la deriva es de 2,67 (0 seria una copia perfecta), la coincidencia de siguiente palabra es del 98,4 % y la media de bits por parametro es 6,49. La estimacion de rendimiento se elaboro con datos publicados de 142 copias cuantizadas de 10 modelos de entre 1.900 y 35.000 millones de parametros, prediccion que acerto en las 142 de 142 puntuaciones con un error medio del 1,2 % respecto a la puntuacion del original. La cuantizacion fue validada sobre 266.799 tokens de texto ajeno al proceso de cuantizacion. No se detallan los datos de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en ingles.
- Razonamiento previo a la respuesta mediante etiquetas think.
- Llamada a herramientas y function calling (tags tool-calling y function-calling).
- Capacidad de razonamiento multi-paso implicita en el modo de pensamiento, aunque no se detalla soporte de agentes.
- Ventana de contexto de 1.048.576 tokens, apta para documentos muy largos.
- El modelo base declara capacidad de lectura de imagenes; la cuantizacion oQ6e declaracion "made to" excluye la lectura de imagenes: chat, call tools y think (sin vision).
- Multilingue: no disponible (solo testado en ingles).

## Casos de uso
- Atencion al cliente automatizada: con 1.048.576 tokens de contexto puede gestionar conversaciones multi-turno y arrastrar historial extenso sin truncar, en ingles.
- Asistente de codigo con herramientas: el soporte de tool calling permite conectar el modelo a editores, terminales o APIs para generar, revisar y ejecutar cambios de codigo en ciclos de razonamiento previo.
- Busqueda y sintesis sobre corpus largos: analisis de repositorios, documentacion legal o registros extensos de un solo archivo gracias al contexto de un millon de tokens.
- Ejecucion de agentes locales en Mac: integracion via mlx-lm en pipelines que requieran llamadas a funciones, sin depender de servicios en la nube y con licencia Apache 2.0.
- Extraccion estructurada desde documentos: function calling para obligar al modelo a devolver JSON validado en tareas de extraccion de campos.
- Prototipado de investigacion en local: evaluacion de un modelo de 30B cuantizado a 6 bits en hardware Apple Silicon para tareas de generacion y razonamiento sin coste de GPU en la nube.
- Chat tecnico con razonamiento visible: el modo think permite separar el razonamiento de la respuesta final en aplicaciones que quieran auditar el proceso de decision.

## Benchmarks y rendimiento
No hay benchmarks estandar publicados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor aporta metricas propias de fidelidad de cuantizacion:

| Metrica | oQ6e | Original |
|---|---|---|
| Descarga | 22,61 GB | 59,55 GB |
| Coincidencia de siguiente palabra (de 100) | 98,4 | 100 |
| Deriva (drift) | 2,67 | 0 |
| Bits por parametro (media) | 6,49 | 16 |
| Contexto (tokens) | 1.048.576 | 1.048.576 |
| Retencion esperada de puntuacion | ~99 % (estimacion, rango 97-100 %) | 100 % |
| Licencia | la misma | Apache 2.0 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- Inferencia solo en Mac con Apple Silicon (M1 o posterior); no soporta GPU NVIDIA ni CUDA.
- Memoria unificada: el archivo ocupa 22,61 GB, por lo que se necesita al menos un sistema con 32 GB de memoria unificada para cargar los pesos con holgura; 24 GB resulta ajustado.
- GPU recomendadas: no aplicable (no hay soporte CUDA). En Apple Silicon, equipos con 32 GB o mas de memoria unificada (M1 Max, M2 Max, M2 Ultra, M3 Max, M4 Max).
- Opciones de despliegue: mlx-lm y aplicaciones construidas sobre el (formato MLX nativo); no emplea GGUF, por lo que llama.cpp, Ollama o vLLM no son compatibles con esta distribucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Tasa de cuantizacion | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ6e | 30B (nominal) | 1.048.576 | MLX (6,49 bits/param) | Apache 2.0 | 22,61 GB | Hugging Face (0 descargas) |
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ5e | 30B (nominal) | 1.048.576 | MLX | Apache 2.0 | no disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ4e | 30B (nominal) | 1.048.576 | MLX | Apache 2.0 | no disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ3.5e | 30B (nominal) | 1.048.576 | MLX | Apache 2.0 | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (original) | 30B (nominal) | 1.048.576 | pesos originales | Apache 2.0 | 59,55 GB | Hugging Face |

El propio autor anticipa una retencion estimada de ~99 % de puntuacion para las cuatro versiones cuantizadas (rango 97-100 %), por lo que la eleccion entre ellas depende principalmente del presupuesto de memoria. No se dispone de datos de benchmarks para comparar frente a modelos de otras familias.

## Limitaciones y advertencias
- La ficha ha sido generada automaticamente a partir de la model card y metadatos; el error de redaccion en el idioma se ha mantenido por fidelidad a la fuente: solo se ha testado en ingles.
- El modelo base declara lectura de imagenes; esta cuantizacion no la conserva.
- La estimacion de retencion del 99 % es una prediccion basada en datos de terceros, no una medicion directa sobre este archivo.
- La coincidencia de siguiente palabra del 98,4 % no implica igualdad en razonamientos largos ni en tareas sensibles.
- Recuento de parametros sin verificar por el autor del modelo; no se debe inferir tamano de pesos ni VRAM a partir del nombre "30B".
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la procedencia del modelo base debe verificarse si se redistribuye.
- Hardware limitado a Apple Silicon; no hay versiones CUDA ni GGUF en esta familia DoomQuant.
- Repositorio con 0 descargas y 0 likes; no hay validacion de la comunidad.

## Enlaces
- [Repositorio Hugging Face](https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ6e)
- [Modelo base Muse-Glimmer 1.5 30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Version oQ3.5e](https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ3.5e)
- [Version oQ4e](https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ4e)
- [Version oQ5e](https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ5e)
- [arXiv 2605.12327](https://arxiv.org/abs/2605.12327)
- [arXiv 2606.19558](https://arxiv.org/abs/2606.19558)
- [llm-quantization-tradeoffs (GitHub)](https://github.com/JAYANSHUBADLANI/llm-quantization-tradeoffs)
- [Qwen3.5-4B-GGUF (referencia comparativa citada)](https://huggingface.co/sliedes/Qwen3.5-4B-GGUF)
