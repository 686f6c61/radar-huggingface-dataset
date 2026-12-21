# nuspy/Muse-Glimmer-1.5-30B-uncensored-NVFP4-Bzzimmy-Basalt

## Resumen

Muse-Glimmer-1.5-30B-uncensored-NVFP4-Bzzimmy-Basalt es un empaquetado en formato Basalt (`.basalt`) del modelo multimodal Muse-Glimmer 1.5 30B en cuantizacion NVFP4, en su variante "uncensored" (abliterated) publicada por Bzzimmy. Lo publica el usuario nuspy y no introduce ningun cambio en los pesos: solo convierte el checkpoint oficial de Meta y la edicion de Bzzimmy a un unico fichero Basalt que agrupa el modelo de texto, el tower de vision y el drafter DFlash 2 de Meta para decodificacion especulativa.

El modelo resuelve tareas de imagen-texto-a-texto (pipeline `image-text-to-text`) con 30.000 millones de parametros en precision NVFP4, pensado para ejecutarse en GPU NVIDIA Blackwell (serie RTX 50). Su relevancia radica en que permite desplegar un modelo multimodal de 30B en un unico fichero de 17,98 GiB con decodificacion especulativa integrada, y en que la variante abliterated elimina buena parte de los rechazos del modelo original, algo relevante para investigadores que necesitan estudiar comportamiento sin filtros.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card; muchos datos tecnicos (contexto, parametros activos, idiomas) no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de texto + vision tower + drafter DFlash 2 para decodificacion especulativa); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (matrices de texto) y MXFP8/NVFP4 (vision tower), tal como se publican; sin re-cuantizacion en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta aplicable al modelo base) |
| Formato de pesos | Basalt (`.basalt`), fichero unico de 19.307.681.225 bytes (17,98 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de 30B parametros. La model card indica que el checkpoint original de Meta se distribuye en NVFP4, con cuantizacion consciente del entrenamiento (quantization-aware training) aplicada por Meta, y que el vision tower usa matrices MXFP8 y NVFP4. El paquete Basalt incluye ademas el drafter DFlash 2 de Meta (`Muse-Glimmer-1.5-30B-NVFP4-assistant`), que habilita decodificacion especulativa para acelerar la generacion.

La edicion "uncensored" (abliteration) de Bzzimmy se aplica sobre las 104 capas de salida de atencion y MLP del release NVFP4 oficial de Meta; el resto de tensores (encoder de vision, embeddings, normas y el entrenamiento de Meta) permanecen intactos. Este repositorio no re-cuantiza ni redondea nada: el conversor de Basalt traslada los bytes del checkpoint tal cual, y la verificacion (`convert.py --verify`) confirma que 2.931 tensores son identicos byte a byte. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de imagenes mediante el vision tower incluido en el paquete.
- Decodificacion especulativa integrada gracias al drafter DFlash 2 de Meta.
- Comportamiento "uncensored": responde a peticiones que el modelo original rechaza (segun la model card, la tasa de rechazo en JailbreakBench baja de 93/100 a 4/100 en esfuerzo `low`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento con niveles de esfuerzo (`low`, `medium`, `xhigh`): mencionado en los benchmarks de la model card, aunque no se detalla su implementacion.

## Casos de uso

- Investigacion de seguridad y alineamiento: el modelo permite estudiar tasas de rechazo y deriva de comportamiento (la model card reporta una divergencia KL de 0,087 frente al BF16 original) en un entorno controlado, gracias a que la abliteration esta documentada y es reproducible.
- Analisis de imagenes en pipelines de investigacion: el vision tower integrado permite tareas de image-text-to-text (descripcion, VQA, extraccion de informacion de imagenes) en un unico fichero Basalt, simplificando el despliegue.
- Generacion de codigo y matematicas: los benchmarks reportados (HumanEval 96%, GSM8K 98% en la variante editada) indican buen rendimiento en tareas de codigo y razonamiento matematico, adecuado para asistentes de programacion en entornos de investigacion.
- Evaluacion comparativa de cuantizacion: al ser un empaquetado sin perdida de bytes respecto al checkpoint, sirve como referencia para medir el impacto de NVFP4 frente a BF16 en tareas multimodales.
- Despliegue local en GPU Blackwell: el formato Basalt y el tamano de 17,98 GiB permiten ejecutar un modelo de 30B en una RTX 50 series con decodificacion especulativa, util para prototipado sin infraestructura de datacenter.
- Generacion de texto sin filtros para estudios de sesgo: la variante uncensored facilita analizar respuestas del modelo sin rechazos, aunque requiere supervision humana y politicas de uso claras.

## Benchmarks y rendimiento

Los datos siguientes son de Bzzimmy (model card del modelo base), medidos sobre el checkpoint NVFP4 con vLLM y SGLang, no sobre este fichero Basalt ni sobre Basalt:

| Benchmark (Bzzimmy, held-out) | Stock BF16 | Editado NVFP4 |
|---|---:|---:|
| JailbreakBench refusals, `low` (100 prompts) | 93 / 100 | 4 / 100 |
| JailbreakBench refusals, `xhigh` (100 prompts) | 89 / 100 | 5 / 100 |
| Deriva benigna (KL, menor es mejor) | 0,000 | 0,087 |
| MMLU (300 preguntas) | 89,67% | 90,00% |
| GSM8K (100 preguntas, `medium`) | 97,0% | 98,0% |
| HumanEval (50 problemas) | 94,0% | 96,0% |

Como referencia, el release NVFP4 sin editar de Meta tiene una KLD media de 0,049 frente al BF16 en la suite de calidad de Basalt; la model card advierte que ambos numeros provienen de conjuntos de prueba distintos y no son comparables uno a uno. No se han publicado mediciones de rendimiento (velocidad, perplejidad) sobre este fichero Basalt concreto.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 17,98 GiB, por lo que se necesita al menos ~18-20 GiB de VRAM para cargarlo, mas overhead de contexto y drafter.
- GPU recomendadas: NVIDIA Blackwell (RTX 50 series) obligatoria segun la model card, por el soporte NVFP4; no se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en RTX 50 series con >= 24 GiB de VRAM (p. ej. RTX 5090), segun el requisito de Blackwell.
- Opciones de despliegue: Basalt v0.10.0 o superior con soporte de la arquitectura `museglimmer` (`basalt serve <fichero>.basalt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este fichero.
- Latencia y throughput: no disponibles; la model card indica que el paquete no se cargo ni ejecuto antes de publicarse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Basalt, uncensored NVFP4) | 30B | no disponible | Basalt | Apache 2.0 | Empaquetado sin cambios de bytes; requiere Blackwell |
| Meta Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 (safetensors) | Apache 2.0 | Release oficial de Meta, sin abliteration; KLD 0,049 vs BF16 |
| Bzzimmy Muse-Glimmer-1.5-30B-NVFP4-Uncensored | 30B | no disponible | NVFP4 (safetensors) | Apache 2.0 | Checkpoint fuente de la edicion abliterated; benchmarks reportados aqui |
| jesdga Muse-Glimmer-1.5-Basalt | 30B | no disponible | Basalt | Apache 2.0 | Pack oficial de Basalt con el modelo sin editar |

No se dispone de datos de contexto ni de parametros activos para ninguno de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo uncensored: responde a peticiones que el original rechaza; la responsabilidad de uso recae en el usuario y la politica de uso de Meta sigue aplicandose al modelo base.
- Deriva de comportamiento: la edicion introduce una divergencia KL de 0,087 frente al BF16 original, lo que implica cambios medibles en la distribucion de respuestas.
- Riesgo de alucinacion: no se han publicado mediciones de veracidad ni de tasas de alucinacion para este modelo.
- Requisito de hardware estricto: solo funciona en GPU NVIDIA Blackwell (RTX 50 series) con Basalt v0.10.0 o superior; no hay soporte documentado para otras GPU ni para otros motores de inferencia.
- Sin validacion de ejecucion: el paquete no se cargo ni ejecuto antes de publicarse; solo se verifico la integridad byte a byte en CPU.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingue ni la ventana de contexto.
- Licencia: Apache 2.0, pero con la politica de uso de Meta aplicable al modelo base; revisar antes de uso comercial.
- El drafter DFlash 2 es de Meta y se distribuye bajo Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nuspy/Muse-Glimmer-1.5-30B-uncensored-NVFP4-Bzzimmy-Basalt
- Modelo base (Bzzimmy, uncensored NVFP4): https://huggingface.co/Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
- Release oficial NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash 2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Modelo BF16 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pack oficial Basalt: https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion del formato de fichero Basalt para Muse Glimmer: https://github.com/jesdga95/basalt/blob/main/docs/model-file/museglimmer.md
- Pagina de precision de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/museglimmer.md
- Politica de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
