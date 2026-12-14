# PranavViswanath/gpt-oss-20b-trainium2-nki

## Resumen

gpt-oss-20b-trainium2-nki es un ajuste fino del modelo abierto gpt-oss-20b de OpenAI, publicado por PranavViswanath, orientado a una tarea muy concreta: generar kernels NKI (Neuron Kernel Interface) correctos y rápidos para aceleradores AWS Trainium2. El modelo parte de los pesos de gpt-oss-20b (aproximadamente 20.900 millones de parámetros segun los metadatos del Hub) y se post-entrena mediante SFT seguido de aprendizaje por refuerzo con GRPO en un entorno asincrono denominado Halo, donde la recompensa proviene de un Trainium2 digital que verifica correccion contra una referencia en float64 y mide la velocidad frente al limite fisico de cada tarea.

El interes de esta ficha no esta en el modelo base, ampliamente conocido, sino en el pipeline de post-entrenamiento con recompensa en el chip (chip-in-the-loop), una tecnica que acerca el RL de modelos de codigo a dominios de hardware especializado donde la correccion y el rendimiento son verificables de forma objetiva. El repositorio usa la libreria `kernels` del Hub y ocupa unos 41,9 GB en safetensors, lo que sugiere pesos en precision alta del modelo completo, no solo los adaptadores LoRA empleados durante el entrenamiento.

Se trata de un artefacto de investigacion ligado a la competicion White Circle Halo (track ft-gpt-oss), con licencia Apache 2.0 heredada del modelo base. No es un modelo de proposito general: es una especializacion para generacion de kernels NKI y debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openai/gpt-oss-20b), ajustada para generacion de kernels NKI |
| Parametros totales | 20.914.757.184 (aprox. 20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `kernels`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-20b de OpenAI y se post-entrena en dos fases. La primera es un SFT sobre pasos de mejora verificados en chip (victorias del modelo base y del profesor, con su propio razonamiento), con learning rate 1e-4, 2 epocas y LoRA de rango 64. La segunda es RL con GRPO asincrono en el entorno Halo, usando una recompensa win-only de log-speedup: ln(t_start/t)/ln(106.11) para un kernel correcto al menos 1,01x mas rapido que su punto de partida, y 0 en caso contrario. Se emplea scoring best-of-draft, LoRA r64, learning rate 2e-5, 16 tareas x 8 muestras por paso y 9 pasos sobre las 57 tareas de entrenamiento cuyo kernel experto de la AWS NKI Library queda por debajo del 35% del limite fisico.

La innovacion destacable es el bucle de recompensa con hardware en el circuito: un Trainium2 digital (hash de chip 812ab21d) evalua correccion contra una referencia float64 en cada caso oculto y mide velocidad frente al limite fisico de la tarea. Los datos de entrenamiento excluyen explicitamente las tareas de dev y eval, y la familia b3 (MLA) es solo de evaluacion. La evaluacion se realiza sobre 66 tareas de un split reservado con un contrato juzgado (1 borrador calificado mas envio), midiendo la fraccion fisica = limite / tiempo para un kernel correcto.

## Capacidades

- Generacion de kernels NKI para AWS Trainium2, con enfasis en correccion frente a referencia float64 y velocidad frente al limite fisico.
- Razonamiento sobre pasos de mejora de kernels, incluyendo reescrituras y optimizaciones sucesivas.
- Generacion de codigo especializado en un DSL de hardware (NKI), no codigo generico de alto nivel.
- Capacidad de autoevaluacion implicita: el entrenamiento con recompensa en chip favorece kernels que pasan verificacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, limitado al bucle de mejora de kernels descrito en el entrenamiento.
- Capacidades multilingues: no disponibles; el foco es codigo NKI.
- Capacidades especiales: modo de razonamiento heredado del base (no confirmado en la model card); sin vision ni audio documentados.

## Casos de uso

- Optimizacion de kernels NKI en produccion: dado un kernel de partida y su limite fisico, el modelo propone reescrituras que buscan superar el umbral de 1,01x de speedup manteniendo correccion float64, lo que encaja en pipelines de tuning de operadores para Trainium2.
- Generacion de borradores en competiciones de kernels: el contrato de evaluacion (1 borrador calificado mas envio) sugiere su uso directo en entornos tipo White Circle Halo, donde se puntua correccion y fraccion fisica.
- Asistencia a ingenieros de rendimiento: como generador de variantes de un kernel existente, el modelo acelera la exploracion de alternativas de tiling, fusion y vectorizacion en NKI.
- Automatizacion de PRs de optimizacion: integrado en CI con un verificador en chip, podria proponer parches de kernels que solo se aceptan si pasan la referencia float64 y superan el umbral de velocidad.
- Investigacion en RL con recompensa verificable: sirve como caso de estudio de GRPO con recompensa en hardware para replicar el pipeline Halo en otros DSL (Triton, CUDA, etc.).
- Docencia y formacion interna: util para mostrar a equipos de compiladores y kernels como se estructura una optimizacion guiada por limite fisico, usando el modelo como generador de ejemplos.
- Benchmarking de modelos de codigo en dominios de hardware: permite comparar la capacidad de un modelo de 20,9 mil millones de parametros frente a alternativas generalistas en tareas NKI verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `competition/SUBMISSION.md` del repositorio de entrenamiento para numeros y el comando de evaluacion, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 20,9 mil millones de parametros, en FP16 se situaria en torno a 42 GB de pesos, y en cuantizaciones de 8 y 4 bits aproximadamente 21 GB y 11 GB respectivamente (estimacion estandar, no confirmada por el autor).
- GPU recomendadas: no disponible; el modelo esta orientado a generar codigo para Trainium2, no a ejecutarse en el.
- Cabe en GPU de consumo: probablemente en configuraciones de 4 bits en GPUs con 16-24 GB, pero sin confirmacion del autor.
- Opciones de despliegue: no disponible; el repositorio usa la libreria `kernels` del Hub y safetensors, sin indicar vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-trainium2-nki | ~20,9 mil millones | no disponible | Kernels NKI para Trainium2 | Apache 2.0 | Hugging Face (repo de investigacion) |
| openai/gpt-oss-20b | ~20,9 mil millones | no disponible | Proposito general, razonamiento y codigo | Apache 2.0 | Hugging Face |
| Alternativas de codigo de tamano similar | no disponible | no disponible | Codigo generalista | no disponible | no disponible |

La comparacion mas directa es con el modelo base openai/gpt-oss-20b, del que hereda pesos y licencia; el ajuste anade especializacion en NKI a costa de posible degradacion en tareas generales, algo no cuantificado en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta post-entrenado para NKI en Trainium2; su rendimiento en codigo general o en otros DSL no esta documentado y podria degradarse respecto al base.
- Sesgo de dominio: el entrenamiento se limita a 57 tareas de entrenamiento y la evaluacion a 66 tareas de un split reservado, con la familia b3 (MLA) solo en evaluacion; la generalizacion a familias de kernels no vistas es incierta.
- Riesgo de alucinacion: como todo modelo de codigo, puede generar kernels sintacticamente plausibles pero incorrectos; la recompensa en chip mitiga pero no elimina este riesgo en produccion.
- Dependencia de verificador: el valor del modelo depende de disponer de un Trainium2 (o emulador) para validar correccion float64 y medir velocidad; sin ese verificador, la calidad de salida no es comprobable.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base openai/gpt-oss-20b, que deben revisarse por separado.
- Idiomas y contexto no documentados: no hay informacion sobre soporte multilingue ni longitud de ventana, lo que limita su uso en tareas de contexto largo.
- Artefacto de competicion: con 0 descargas y 0 likes, no hay evidencia de uso en produccion ni de validacion independiente.
- Sin benchmarks publicados en la informacion disponible, no es posible comparar su rendimiento con alternativas de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PranavViswanath/gpt-oss-20b-trainium2-nki
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio de entrenamiento con `competition/SUBMISSION.md`: no disponible como URL en la informacion proporcionada
- White Circle Halo Competition (track ft-gpt-oss): no disponible como URL en la informacion proporcionada
- AWS NKI Library: no disponible como URL en la informacion proporcionada
