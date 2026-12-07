# Xylolabs/gemma-4-12B-it-MLX-4bit

## Resumen

Xylolabs/gemma-4-12B-it-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo google/gemma-4-12B-it, publicada por Xylolabs para su uso con la libreria mlx-lm en hardware Apple Silicon. El modelo base es un transformer denso de aproximadamente 11.900 millones de parametros desarrollado por Google DeepMind, que forma parte de la familia Gemma 4 y que, en su version original, es multimodal (texto, imagen, audio y video). Esta version MLX omite expresamente las torres de vision y audio, por lo que el artefacto distribuido es solo de texto.

La relevancia de esta ficha radica en que empaqueta un modelo de 12B en 6,9 GB de pesos, lo que permite ejecutarlo en equipos de consumo con memoria unificada, desde un Mac mini M4 de 16 GB hasta estaciones Mac Studio de 512 GB. El modelo base declara una ventana de contexto de hasta 256K tokens y soporte de mas de 140 idiomas, aunque la model card del autor limita la guia de despliegue a 32K tokens de contexto para esta cuantizacion concreta.

La licencia es Apache 2.0 tanto para el modelo base como para la conversion, lo que facilita su uso comercial. El repositorio acumula 109 descargas y ningun "like" en el momento de la consulta, y fue creado el 1 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4, variante "unified" multimodal en el modelo base; solo texto en esta conversion) |
| Parametros totales | 11.907.350.272 (aprox. 11,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens en el modelo base; 32K tokens segun la guia de hardware del autor para esta cuantizacion |
| Tipos de cuantizacion | 4 bits (MLX); existe tambien una version 8 bits del mismo autor |
| Idiomas soportados | Mas de 140 idiomas segun el modelo base; no se detalla lista especifica en la informacion disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); tambien disponible GGUF en otro repositorio del mismo autor |
| Tamano del repositorio | 6,9 GB |
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Modalidades | Solo texto en esta conversion (vision y audio omitidos) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-12B-it es un transformer denso de la familia Gemma 4, que Google DeepMind describe como una familia con arquitecturas tanto densas como Mixture-of-Experts. La variante de 12B pertenece al bloque denso y, en su forma original, integra capacidades multimodales nativas (texto, imagen, audio y video) sin codificadores separados, un enfoque que Google denomina "encoder-free". La model card del modelo base indica que la familia esta disenada para razonamiento, generacion de texto y codigo.

La conversion de Xylolabs aplica cuantizacion de 4 bits a los pesos de texto y descarta las torres de vision y audio, de modo que el artefacto resultante es un modelo de generacion de texto conversacional. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; la model card original solo menciona que existen variantes preentrenada e instruction-tuned y que todos los modelos de la familia estan disenados con capacidades de razonamiento.

Como innovacion tecnica destacable de la conversion, el autor publica una evaluacion de fidelidad respecto a los pesos BF16 del mismo modelo en MLX, midiendo divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out, ademas de una comprobacion cualitativa de respuestas. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat propia del modelo base.
- Razonamiento: el modelo base esta disenado explicitamente para tareas de razonamiento.
- Generacion de codigo: la familia Gemma 4 se presenta como apta para coding.
- Capacidades multilingues: mas de 140 idiomas declarados en el modelo base.
- Contexto largo: hasta 256K tokens en el modelo base; la guia practica del autor recomienda 32K para esta cuantizacion.
- Capacidades multimodales (vision y audio): presentes en el modelo base, pero eliminadas en esta conversion MLX.
- Tool calling y function calling: no se detalla en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no se detalla en la informacion disponible.
- Modo thinking con etiquetas think: no se detalla en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: con 6,9 GB de pesos, el modelo cabe en un Mac mini M4 de 16 GB de memoria unificada y permite mantener conversaciones multi-turno sin conexion a servicios en la nube, usando mlx_lm.chat.
- Generacion de texto y documentacion tecnica: el modelo puede redactar borradores, resumir documentos y reescribir contenido en un flujo de trabajo de escritorio, aprovechando la ventana de contexto de hasta 32K tokens indicada por el autor.
- Prototipado rapido de aplicaciones de IA en Apple Silicon: al integrarse con mlx-lm, se puede invocar desde scripts Python y pipelines de generacion para validar ideas antes de pasar a un despliegue mayor.
- Procesamiento por lotes de texto en local: mediante mlx_lm.generate se pueden lanzar generaciones sobre lotes de prompts en un Mac Studio, sin coste por token y con los datos sin salir del equipo.
- Traduccion y atencion multilingue: el modelo base declara soporte de mas de 140 idiomas, lo que permite tareas de traduccion o asistencia en varios idiomas en entornos locales.
- Educacion y experimentacion: investigadores pueden comparar el comportamiento de la cuantizacion 4 bits frente a la 8 bits del mismo autor usando las metricas de divergencia KL y top-1 publicadas, como base para estudiar el impacto de la cuantizacion.
- Desarrollo de asistentes de codigo en local: dado que la familia Gemma 4 se presenta como apta para coding, el modelo puede integrarse en editores o terminales de un Mac para autocompletar y explicar fragmentos de codigo.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad de la cuantizacion respecto a los pesos MLX BF16 del modelo base, medidas con mlx-lm sobre WikiText-2 en texto sin plantilla de chat y sobre un conjunto held-out. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Metrica | MLX 4-bit (6,896 GB) | MLX 8-bit (12,652 GB) |
|---|---|---|
| KL en WikiText-2 | 1,004519 | 0,261352 |
| Top-1 en WikiText-2 | 64,735% | 83,902% |
| KL en held-out | 0,677568 | 0,211011 |
| Top-1 en held-out | 73,902% | 88,284% |
| Answer check | 6/7 | 7/7 |

El propio autor advierte que, sobre texto sin plantilla de chat, este modelo instruction-tuned presenta una divergencia KL alta, y que las puntuaciones con plantilla de chat seran similares. La comparacion completa con otros archivos y competidores esta en el archivo BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM/memoria estimada: 6,9 GB de pesos en 4 bits; el autor indica que cabe en equipos con 16 GB de memoria unificada en adelante.
- Hardware Apple Silicon recomendado por el autor: Mac mini M4 (16 GB y 24 GB), Mac Studio M5 Max (36, 48, 64 y 128 GB), Mac Studio M5 Ultra (96, 256 y 512 GB).
- GPU dedicadas (A100, H100, RTX 4090): no se mencionan en la informacion disponible; el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: no se detalla para GPU NVIDIA/AMD; si cabe en equipos Apple de consumo con memoria unificada.
- Opciones de despliegue: mlx-lm (version 0.32.2), con los comandos mlx_lm.generate y mlx_lm.chat. El autor tambien publica pesos GGUF en Xylolabs/gemma-4-12B-it-GGUF, lo que abre la puerta a llama.cpp y Ollama, aunque no se detalla en la informacion disponible.
- Latencia y throughput: no disponibles.
- Contexto practico: 32K tokens segun la tabla de guia de hardware del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-4bit | 11,9B | 32K (practico) / 256K (base) | MLX safetensors 4-bit | Apache 2.0 | Solo texto; 6,9 GB |
| Xylolabs/gemma-4-12B-it-MLX-8bit | 11,9B | 32K (practico) / 256K (base) | MLX safetensors 8-bit | Apache 2.0 | Solo texto; 12,65 GB; mejor fidelidad (top-1 88,284% en held-out) |
| google/gemma-4-12B-it | 11,9B | 256K | safetensors BF16 | Apache 2.0 | Modelo base multimodal (texto, imagen, audio, video) |
| Xylolabs/gemma-4-12B-it-GGUF | 11,9B | no disponible | GGUF | Apache 2.0 | Misma familia, formato para llama.cpp/Ollama |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento cualitativo con modelos de otros autores; la comparacion disponible se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la fidelidad respecto a BF16: la divergencia KL en WikiText-2 es de 1,004519 frente a 0,261352 de la version 8 bits, y el acuerdo top-1 cae al 64,735% frente al 83,902%.
- El autor advierte que sobre texto sin plantilla de chat el modelo instruction-tuned presenta una KL alta; conviene usar la plantilla de chat para obtener resultados representativos.
- Esta conversion elimina las torres de vision y audio: no puede procesar imagenes, audio ni video, aunque el modelo base si pueda.
- La guia de hardware del autor limita el contexto a 32K tokens, muy por debajo de los 256K del modelo base; no se detalla el motivo de esta restriccion.
- No se detallan sesgos conocidos, riesgos de alucinacion ni limitaciones por idioma en la informacion disponible; el modelo base declara mas de 140 idiomas pero no se especifica su calidad relativa.
- El formato MLX esta orientado a Apple Silicon; para GPU NVIDIA/AMD habria que recurrir a la version GGUF u otra conversion.
- Aunque la licencia es Apache 2.0, se recomienda revisar el archivo NOTICE del repositorio por si la conversion anade condiciones adicionales.
- El repositorio tiene muy poca traccion (109 descargas, 0 likes) y fue creado recientemente, por lo que la validacion por parte de la comunidad es limitada.
- No se detalla soporte de tool calling, agentes ni modo thinking en la informacion disponible; no conviene asumirlos en produccion sin verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Version MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Version GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Model card del modelo base (commit referenciado): https://huggingface.co/google/gemma-4-12B-it/blob/43c9d014b231474fa7212dbb48a762566c2b255d/README.md
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
