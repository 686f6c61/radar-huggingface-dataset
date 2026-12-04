# netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B-LayerFit-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B del equipo Qwen, preparada por NetProjects para su ejecucion sobre Apple Silicon mediante la libreria MLX. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen a texto, y esta pensado para inferencia local en hardware de Apple con un presupuesto de memoria contenido.

La particularidad de esta conversion es que la etiqueta "4-bit" no implica precision uniforme: el autor aplica una receta LayerFit que asigna precision afina de 3, 4 y 5 bits a los modulos del lenguaje segun la sensibilidad medida de cada capa, mantiene la torre de vision y la cabeza MTP nativa en BF16, y cuantiza la tabla de n-gramas a 4 bits con mapeo de memoria. El repositorio ocupa 35,2 GB repartidos en siete shards.

Es relevante porque ejemplifica el ecosistema de cuantizacion no uniforme sobre MLX: ofrece un runner de referencia offline verificado con generacion de texto corta, una imagen, una llamada a herramienta estructurada y una comprobacion de tokenizacion de marcadores de imagen. No se publican datos de benchmarks generales ni comparativas de calidad frente a cuantizaciones uniformes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con cabeza MTP nativa |
| Parametros totales | 56.823.261.843 (dato de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afina mixta 3/4/5 bits en modulos de lenguaje; vision y MTP en BF16; n-gramas a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 35.152.399.592 bytes |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con entrada multimodal de imagen y texto, desarrollado por el equipo Qwen. Incluye una cabeza MTP (multi-token prediction) nativa que, en esta conversion, se conserva en BF16 y fue verificada de forma independiente contra el checkpoint original, teniendo en cuenta la division de una proyeccion de experto fusionada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion de esta ficha es la receta de cuantizacion LayerFit: en lugar de aplicar 4 bits uniformes, se usan modulos afines de 3, 4 y 5 bits y se asigna mas precision a las capas localmente sensibles. La tabla de n-gramas se cuantiza a 4 bits afines y puede mapearse en memoria. El autor incluye un runner de referencia para Apple Silicon que usa el runtime de compatibilidad Qwen4 de oMLX 0.8.5, carga los modulos de procesador y tokenizador empaquetados en local sin codigo remoto y emplea decodificacion greedy simple. No se ha validado la decodificacion especulativa ni la paridad greedy a traves de una API de servicio.

## Capacidades

- Generacion de texto conversacional y multimodal de imagen a texto.
- Procesamiento de imagenes junto con preguntas en lenguaje natural (pipeline image-text-to-text).
- Llamada a herramientas estructurada: el runner de referencia supero una llamada a herramienta estructurada y el uso de su resultado devuelto.
- Modo de razonamiento con etiquetas think segun la nomenclatura del modelo base (no confirmado en la informacion disponible).
- Tokenizacion de marcadores de imagen verificada mediante una prueba de regresion literal.
- Capacidades multilingues: no disponible.
- Capacidades de agente multi-paso: no disponible de forma explicita.

## Casos de uso

- Asistente visual local en Mac: el modelo puede responder preguntas sobre imagenes (por ejemplo, identificar la forma o el color de un objeto) ejecutandose en local con MLX y el runner incluido, sin enviar datos a la nube.
- Automatizacion de escritorio con tool calling: al soportar llamadas a herramientas estructuradas y el uso de su resultado, puede integrarse en flujos que consulten APIs locales o ejecuten acciones del sistema en un Mac.
- Prototipado de aplicaciones multimodales en Apple Silicon: util para desarrolladores que quieran validar pipelines de imagen a texto sobre MLX antes de pasar a produccion.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, diagramas o formularios combinando vision y generacion de texto.
- Evaluacion de tecnicas de cuantizacion no uniforme: sirve como referencia practica para investigadores que comparen recetas LayerFit frente a cuantizacion uniforme de 4 bits.
- Inferencia offline en entornos air-gapped: el runner funciona con HF_HUB_OFFLINE=1 y sin codigo remoto para los pesos, lo que encaja en entornos sin conectividad.
- Chat conversacional de contexto medio en local: mediante decodificacion greedy simple para respuestas de texto cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una prueba interna: la cuantizacion uniforme de 4 bits de tamano comparable obtuvo 5/6 frente a 4/6 de esta candidata en una comprobacion estricta de texto corto, con diferencias de formato y no de correccion de respuesta. Tambien se verifico la cabeza MTP: coincidencia de 32/33 tokens siguientes del verificador en tres prompts cortos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo ocupa 35,2 GB, por lo que se necesita un Mac con memoria unificada suficiente para cargar los pesos mas el estado de inferencia; el autor no declara ningun minimo de RAM para Mac.
- Plataforma objetivo: Apple Silicon con MLX; no se indica soporte para GPU NVIDIA.
- Cabe en GPU de consumo: no disponible para CUDA; en Apple Silicon depende del modelo de chip y de la memoria unificada.
- Despliegue: runtime de compatibilidad Qwen4 de oMLX 0.8.5 (instalacion Homebrew de jundot/omlx), con runner `run_qwen4.py` incluido; no se valida el servidor oMLX estandar.
- Dependencias del runner: transformers 5.25.1, xgrammar 0.2.9, torch 2.15.0, torchvision 0.29.2.
- Latencia y throughput: no disponibles; el runner usa decodificacion greedy simple y no es un servidor de produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-4bit | 56,8B totales (nombre 35B-A3B) | no disponible | Mixta 3/4/5 bits MLX | apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | BF16 | apache-2.0 | Hugging Face |
| Cuantizacion uniforme 4-bit de tamano comparable | no disponible | no disponible | 4 bits uniforme | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo mas alla de la prueba interna de 5/6 frente a 4/6 en texto corto.

## Limitaciones y advertencias

- No se declara ninguna ventaja general de calidad o velocidad frente a cuantizacion uniforme de 4 bits u otras builds MLX.
- La decodificacion especulativa y la paridad greedy a traves de una API de servicio no han sido validadas.
- El runner es un ejemplo de referencia con decodificacion greedy, no un servidor de produccion.
- No se aportan garantias para el servidor oMLX estandar, para video ni para ningun minimo de RAM en Mac.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados y longitud de contexto: no disponibles.
- Licencia apache-2.0 permite uso comercial, pero debe revisarse el aviso de licencia del modelo base y de los componentes empaquetados.
- La etiqueta "4-bit" no refleja precision uniforme; conviene tenerlo en cuenta al comparar tamanos y rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del modelo base en la revision indicada: `849378c8db0d4537b7c6731738147378729d8920`
- oMLX (Homebrew, jundot/omlx): no disponible en la informacion proporcionada como URL
- Paper, blog o demo adicionales: no disponibles
