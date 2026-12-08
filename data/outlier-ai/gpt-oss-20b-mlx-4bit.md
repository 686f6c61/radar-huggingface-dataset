# Outlier-Ai/gpt-oss-20b-MLX-4bit

## Resumen

gpt-oss-20b-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo openai/gpt-oss-20b, publicada por Outlier-Ai para su ejecucion en Apple Silicon. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos, la licencia y el comportamiento base son los del modelo original de OpenAI, y el trabajo del publicador se limita al cambio de formato en disco (safetensors MLX 4-bit, plantilla de chat y tokenizer) para que pueda cargarse con `mlx-lm` y con la aplicacion de escritorio Outlier en macOS.

El modelo subyacente es un transformer de tipo mixture-of-experts con 20.914.755.648 parametros totales (segun los safetensors del repositorio) y una ventana de contexto amplia, orientado a generacion de texto, conversacion y function calling. La version cuantizada ocupa 11,2 GB en disco, lo que la situa en el rango de equipos Apple Silicon con 16 GB o mas de memoria unificada, y permite inferencia totalmente local y sin conexion.

Su relevancia actual es practica: ofrece una alternativa de despliegue on-device para desarrolladores que necesitan un LLM de tamano medio con soporte de herramientas y sin dependencia de la nube, aprovechando el backend Metal de MLX. La ficha siguiente describe las caracteristicas conocidas de esta conversion; los detalles de arquitectura y entrenamiento del modelo original se indican solo cuando estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base gpt-oss-20b |
| Parametros totales | 20.914.755.648 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion de esta conversion |
| Tipos de cuantizacion | 4-bit MLX, group size 64, simetrica |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (MLX 4-bit), con config.json, tokenizer y chat_template.jinja |
| Libreria de inferencia | mlx-lm 0.31.x |
| Tamano del repositorio | 11,2 GB |
| Modelo base | openai/gpt-oss-20b |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo original openai/gpt-oss-20b, un transformer con mezcla de expertos. Esta publicacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras) del modelo base; esos datos deben consultarse en la model card de OpenAI. Tampoco se documentan innovaciones tecnicas propias del modelo en esta conversion.

El unico cambio tecnico introducido por Outlier-Ai es la cuantizacion: pesos en 4 bits con group size 64 y esquema simetrico, empaquetados en safetensors compatibles con MLX. Se incluyen `config.json`, el tokenizer y `chat_template.jinja` para que el modelo funcione directamente con `mlx-lm` y con la aplicacion Outlier. No hay destilacion, pruning ni ajuste fino; la fidelidad respecto al modelo original depende exclusivamente del error introducido por la cuantizacion a 4 bits.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, con plantilla de chat incluida.
- Razonamiento general y respuesta a preguntas de conocimiento, segun los ejemplos de la model card (explicacion de MoE, resumenes comparativos).
- Function calling y tool calling, indicado por las etiquetas del repositorio.
- Uso como modelo instructivo para asistentes locales.
- Inferencia totalmente offline, sin claves de API ni conexion a la nube.
- Ejecucion en Apple Silicon mediante Metal y MLX.
- Capacidades multilingues limitadas al ingles segun el campo `language` del repositorio.
- No se documentan en esta conversion capacidades de vision, audio ni un modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente conversacional local en macOS: cargar el modelo con `mlx-lm` o con la app Outlier permite mantener conversaciones multi-turno en un MacBook o Mac mini sin enviar datos a terceros, adecuado para entornos con requisitos de privacidad.
- Prototipado de agentes con herramientas: la etiqueta function-calling y la plantilla de chat permiten integrar el modelo en bucles de agente que invocan APIs locales o scripts, todo dentro del equipo del desarrollador.
- Procesamiento de documentos sensibles: resumenes y extraccion de informacion sobre textos internos sin salida a Internet, usando la ventana de contexto del modelo base.
- Desarrollo y pruebas de pipelines LLM: servir como sustituto local de modelos en la nube durante el desarrollo de aplicaciones, reduciendo coste de tokens y latencia de red.
- Educacion e investigacion: experimentar con cuantizacion 4-bit y comparar la calidad frente al modelo original en tareas de razonamiento y generacion.
- Automatizacion personal en el escritorio: tareas de redaccion, reescritura y clasificacion de texto ejecutadas por lotes en un Mac Studio o Mac mini con memoria unificada suficiente.
- Evaluacion de despliegue edge: medir throughput y consumo de memoria en silicio Apple antes de decidir una arquitectura de produccion on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta conversion. La model card remite a la pagina externa outlier.host/benchmarks para cifras de MMLU, HumanEval y tokens por segundo en equipos M-series, pero esos datos no se incluyen en el repositorio y no se reproducen aqui. Tampoco se aportan resultados del modelo base en esta informacion.

## Requisitos de hardware

- Memoria: el repositorio ocupa 11,2 GB; se recomienda un Mac con al menos 16 GB de memoria unificada para dejar margen al contexto y al runtime, y 24-32 GB para contextos largos o uso concurrente.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No esta pensado para GPU NVIDIA ni para CPU x86.
- Equipos consumer: cabe en MacBook Air, MacBook Pro, Mac mini y Mac Studio con memoria suficiente; en configuraciones de 8 GB no es viable.
- Despliegue: `mlx-lm` 0.31.x mediante CLI o API de Python, y la aplicacion Outlier para macOS. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/gpt-oss-20b-MLX-4bit | 20,9 mil millones | no disponible | MLX 4-bit safetensors | apache-2.0 | Hugging Face, app Outlier |
| openai/gpt-oss-20b | 20,9 mil millones | no disponible | safetensors originales | apache-2.0 | Hugging Face |
| Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit | 30 mil millones (MoE) | no disponible | MLX 4-bit safetensors | no disponible en esta informacion | Hugging Face |
| Outlier-Ai/Outlier-Core-27B-MLX-4bit | 27 mil millones | no disponible | MLX 4-bit safetensors | no disponible en esta informacion | Hugging Face |

La comparacion principal es con el modelo base sin cuantizar: misma arquitectura y licencia, pero mayor huella de memoria y sin optimizacion para Apple Silicon. Frente a las otras conversiones de Outlier, gpt-oss-20b-MLX-4bit es la opcion de tamano medio con linaje OpenAI y licencia Apache 2.0 explicita.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de calidad respecto al modelo original; no se documenta la degradacion medida.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los LLM; no hay evaluaciones publicadas en esta conversion.
- No se dispone de informacion sobre sesgos del modelo base en esta ficha; deben consultarse las evaluaciones de OpenAI.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la model card del modelo base para condiciones adicionales.
- Requiere hardware Apple Silicon; no es portable a otras plataformas sin reconversion.
- La model card advierte que las cifras mencionadas provienen de experimentos internos y no de pruebas de release del publicador.
- El modelo no se distribuye con la aplicacion Outlier; es una conversion independiente mantenida por Outlier-Ai.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/gpt-oss-20b-MLX-4bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Aplicacion Outlier: https://outlier.host/
- Benchmarks del publicador: https://outlier.host/benchmarks
- Conversion DeepSeek-R1-Distill-Qwen-7B MLX 4-bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Conversion Qwen3-Coder-30B-A3B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Conversion Qwen2.5-Coder-7B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
- Conversion Outlier-Core-27B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Conversion Outlier-Nano-4B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
