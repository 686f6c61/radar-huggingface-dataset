# truongdogki/qwen2-vl-2b-ocr-lora

## Resumen

truongdogki/qwen2-vl-2b-ocr-lora es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base unsloth/Qwen2-VL-2B-Instruct, segun los metadatos del repositorio. El nombre del repositorio sugiere una especializacion en OCR (reconocimiento optico de caracteres) sobre la variante de 2.000 millones de parametros de la familia Qwen2-VL, aunque la model card publicada por el autor no contiene ninguna descripcion funcional, datos de entrenamiento ni resultados de evaluacion.

El modelo base Qwen2-VL-2B-Instruct es un transformer multimodal (vision-lenguaje) desarrollado por el equipo Qwen de Alibaba, capaz de procesar imagenes y texto de forma conjunta. El adaptador hereda esa arquitectura, pero el repositorio solo distribuye los pesos LoRA (0,3 GB en safetensors), no el modelo completo, por lo que su uso requiere descargar por separado el modelo base y cargar el adaptador con la libreria PEFT.

La relevancia de esta ficha es limitada: el autor no ha documentado el proceso de entrenamiento, el dataset utilizado, las capacidades reales del adaptador ni sus metricas. Cualquier evaluacion practica debe realizarse por cuenta del usuario, comparando el adaptador contra el modelo base en tareas de OCR antes de considerarlo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen2-VL-2B-Instruct (vision-lenguaje) |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,3 GB; el modelo base tiene 2.000 millones de parametros segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2-VL-2B-Instruct soporta contexto largo, pero el valor exacto no se detalla) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones habituales como bf16, fp16 o 4/8 bits) |
| Idiomas soportados | Ingles (segun el campo `language` del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente un adaptador LoRA de tipo PEFT, entrenado con SFT (supervised fine-tuning) usando las librerias transformers, TRL y Unsloth, segun los tags del repositorio. El modelo base es unsloth/Qwen2-VL-2B-Instruct, una version del Qwen2-VL-2B-Instruct de Alibaba distribuida por Unsloth, que combina un encoder visual con un decoder de lenguaje de 2.000 millones de parametros.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos, la presencia de RLHF/DPO ni los hiperparametros del entrenamiento. La model card incluye unicamente la plantilla por defecto de Hugging Face con marcadores "[More Information Needed]" en todas las secciones. La unica version de framework documentada es PEFT 0.21.2.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen2-VL-2B-Instruct.
- Procesamiento de imagenes y texto de forma conjunta (modelo vision-lenguaje), presumiblemente orientado a tareas de OCR segun el nombre del repositorio, aunque el autor no lo documenta.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende de las capacidades del modelo base, no verificadas para este adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: el repositorio declara solo ingles.
- Capacidades especiales (modo thinking, audio, vision): vision por herencia del modelo base; el resto no disponible.

## Casos de uso

- Extraccion de texto de documentos escaneados: el adaptador, si cumple lo que sugiere su nombre, podria transcribir texto de imagenes de facturas, recibos o formularios. Requiere validacion empirica contra el modelo base antes de usarlo.
- Digitalizacion de documentos historicos o manuscritos: uso potencial en pipelines de archivo, siempre que el adaptador haya sido entrenado con datos representativos de ese dominio, extremo no documentado.
- Preprocesamiento en pipelines de RAG sobre documentos fisicos: convertir imagenes de paginas en texto indexable antes de pasarlo a un motor de busqueda vectorial.
- Automatizacion de entrada de datos: lectura de tickets, etiquetas o formularios en flujos internos de back office, con revision humana posterior.
- Investigacion sobre fine-tuning multimodal: el adaptador sirve como ejemplo de SFT con LoRA sobre Qwen2-VL-2B usando Unsloth, util para reproducir el flujo de entrenamiento.
- Prototipado rapido de asistentes visuales: al ser un adaptador ligero (0,3 GB), permite experimentar con vision-lenguaje en hardware modesto, cargando el base en cuantizacion de 4 u 8 bits.
- Evaluacion comparativa de adaptadores OCR: util como punto de partida para medir la mejora frente al modelo base en tareas de reconocimiento de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion ni metricas de OCR, y el autor no aporta comparaciones con el modelo base ni con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, el modelo base Qwen2-VL-2B-Instruct en bf16 requiere aproximadamente 4-5 GB de VRAM, a los que se suma el adaptador LoRA (0,3 GB). En cuantizacion de 4 bits el modelo base puede ocupar en torno a 2 GB.
- GPU recomendadas: no documentadas por el autor. Para el modelo base, una RTX 3090, RTX 4090, A100 o H100 son opciones sobredimensionadas; una GPU consumer con 8 GB o mas deberia ser suficiente en bf16.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, etc.), aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: transformers con PEFT (metodo documentado implicitamente por los tags), vLLM con soporte de adaptadores LoRA, llama.cpp u Ollama si se convierte el modelo base a GGUF y se fusiona el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| truongdogki/qwen2-vl-2b-ocr-lora | Adaptador sobre 2B | No disponible | Apache 2.0 | Hugging Face (43 descargas) | Sin documentacion ni benchmarks |
| Qwen2-VL-2B-Instruct (base) | 2B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo oficial de Alibaba, con model card completa |
| Qwen2-VL-7B-Instruct | 7B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Version mayor de la misma familia, mas capacidad a mayor coste |
| MiniCPM-V 2.6 | 8B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Alternativa multimodal de tamano medio, orientada a OCR y vision |

La comparativa se limita a modelos de la misma categoria (vision-lenguaje de pequeno tamano); no se dispone de datos de rendimiento para establecer una comparacion cuantitativa con el adaptador.

## Limitaciones y advertencias

- La model card no contiene informacion sustantiva: no hay descripcion, dataset, hiperparametros ni evaluacion. La calidad del adaptador es desconocida.
- El campo de idiomas declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta documentado y podria ser deficiente.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos (2B) y no mitigado de forma documentada.
- Posibles sesgos heredados del modelo base Qwen2-VL-2B-Instruct, no analizados por el autor.
- El adaptador debe cargarse junto al modelo base; no es un modelo autonomo. Un uso incorrecto de la configuracion PEFT puede producir resultados degenerados.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base y de los datos de entrenamiento (no documentados) antes de un uso comercial.
- No se han publicado resultados que demuestren mejora alguna sobre el modelo base en tareas de OCR; el nombre del repositorio es la unica indicacion de su proposito.
- El repositorio tiene muy pocas descargas (43) y cero likes, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/truongdogki/qwen2-vl-2b-ocr-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct
- Referencia citada en los tags (paper sobre impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
