# PantagrueLLM/panta-gen-grpo

## Resumen

panta-gen-grpo es un modelo multimodal de lenguaje de gran tamano orientado a Comunicacion Aumentativa y Alternativa (AAC) basada en pictogramas, desarrollado por PantagrueLLM y presentado en el articulo FRAAC (arXiv:2611.20094). Acepta texto, pictogramas del sistema ARASAAC o voz como entrada y genera en una sola pasada texto, pictogramas y voz con una voz fija, cubriendo tareas de transcripcion y respuesta a preguntas sencillas en frances de lectura facil (FALC).

El modelo sigue una arquitectura "thinker/talker": un LLM compartido (Ministral-3 8B Instruct) con un codificador de pictogramas (torre de vision Pixtral con perceiver pooling) y un codificador de voz (Whisper large-v3 con adaptador), mas dos decodificadores autorregresivos pequenos acoplados a los estados ocultos del LLM, uno para voz (codigos BiCodec) y otro para pictogramas. Esta version concreta es el modelo SFT (panta-gen-sft) cuyos decodificadores de voz y pictogramas se refinaron posteriormente con GRPO.

Es relevante porque aborda un nicho poco cubierto: la generacion multimodal francesa para AAC, un ambito donde los modelos generalistas no ofrecen pictogramas ni salida de voz coherente. No obstante, el propio autor lo declara prototipo de investigacion no validado para uso real en AAC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thinker/talker multimodal: LLM Ministral-3 8B Instruct + codificador de pictogramas (Pixtral vision tower + perceiver pooling) + codificador de voz (Whisper large-v3 + adaptador) + dos decodificadores autorregresivos (voz BiCodec y pictogramas) |
| Parametros totales | 11.997.812.736 (aproximadamente 12 mil millones, segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | frances (fr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, audio_tokenizer/model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura combina un LLM troncal (Ministral-3 8B Instruct) con dos codificadores de entrada y dos decodificadores de salida. Los pictogramas ARASAAC se procesan mediante una torre de vision Pixtral seguida de perceiver pooling, y la voz de entrada mediante Whisper large-v3 con un adaptador. Sobre los estados ocultos del LLM se conectan dos decodificadores autorregresivos pequenos: uno genera codigos BiCodec para sintesis de voz y otro genera secuencias de pictogramas. El procesador (PantaProcessor) incluye tokenizador, extractor de caracteristicas de Whisper y vocabulario de pictogramas.

El modelo parte de un checkpoint SFT (panta-gen-sft) cuyos decodificadores de voz y pictogramas se refinaron con GRPO (Group Relative Policy Optimization). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada. Los pesos se distribuyen en bfloat16.

## Capacidades

- Generacion de texto en frances, con estilo de lectura facil (FALC).
- Generacion de secuencias de pictogramas ARASAAC (identificadores como "6971.png").
- Sintesis de voz con una voz fija mediante codigos BiCodec.
- Transcripcion multimodal: texto, pictogramas o voz como entrada, con salida simultanea de texto, pictogramas y voz.
- Respuesta a preguntas sencillas en frances de lectura facil, con la respuesta tambien en pictogramas y voz.
- Procesamiento de entrada de voz mediante Whisper large-v3.
- Procesamiento de entrada visual de pictogramas mediante torre Pixtral.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Investigacion en AAC multimodal: el modelo sirve como base experimental para estudiar la generacion conjunta de texto, pictogramas y voz en frances, dado que es un prototipo de investigacion y no una herramienta de produccion.
- Generacion de pictogramas a partir de texto: convertir frases en frances en secuencias de pictogramas ARASAAC para prototipos de interfaces de comunicacion aumentativa, aprovechando el decodificador de pictogramas entrenado con GRPO.
- Transcripcion de voz a pictogramas y texto: a partir de una entrada de voz (procesada con Whisper large-v3), obtener simultaneamente la transcripcion textual y su representacion en pictogramas, util en estudios de accesibilidad.
- Sintesis de voz a partir de pictogramas: dado un conjunto de pictogramas de entrada, generar texto y voz asociados, para explorar la conversion pictograma-a-voz en entornos de investigacion.
- Evaluacion de coherencia multimodal: analizar si las salidas de texto, pictogramas y voz coinciden entre si, como linea de investigacion sobre consistencia en modelos multimodales.
- Generacion de respuestas en lectura facil (FALC): producir respuestas sencillas en frances acompanadas de pictogramas y voz para estudios de comprension lectora, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con aproximadamente 12 mil millones de parametros en bfloat16, los pesos ocupan unos 24 GB, por lo que se requiere al menos una GPU con 24 GB o mas para inferencia sin cuantizar.
- GPU recomendadas: no disponible; por tamano de pesos, encajan A100 (40/80 GB), H100 o RTX 4090 (24 GB, al limite en bfloat16).
- Cabe en GPU de consumo: potencialmente en RTX 4090 (24 GB) en bfloat16, aunque el modelo tambien carga el tokenizador de voz BiCodec y los codificadores, lo que anade memoria.
- Opciones de despliegue: la inferencia requiere el paquete `panta_gen` del repositorio GitHub audibert-alexandre-fra/panta_gen con el backend `panta-common`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el propio autor cita panta-gen-sft como modelo relacionado:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| panta-gen-grpo | ~12B | no disponible | no disponible | no disponible | Hugging Face (PantagrueLLM) |
| panta-gen-sft | ~12B (mismo LLM y codificadores) | no disponible | no disponible | no disponible | Hugging Face (PantagrueLLM) |

Ambos comparten LLM, codificadores y procesador; solo difieren en los decodificadores de voz y pictogramas refinados con GRPO en panta-gen-grpo.

## Limitaciones y advertencias

- Prototipo de investigacion: el autor indica explicitamente que no ha sido probado en entornos reales de AAC y que no debe usarse para ese proposito.
- No validado para AAC: no ha sido evaluado con usuarios de AAC, cuidadores ni clinicos; no debe usarse como ayuda a la comunicacion ni en entornos medicos, educativos o de cuidados.
- Pruebas de seguridad limitadas: como cualquier LLM, puede producir contenido incorrecto, sesgado, inapropiado o danino; no ha pasado evaluaciones extensas de seguridad ni red teaming.
- Consistencia de salida no garantizada: el texto, los pictogramas y la voz generados pueden contener errores o contradecirse entre si, y las secuencias de pictogramas pueden ser enganosas o alterar el significado pretendido.
- Solo frances: el modelo esta orientado exclusivamente al idioma frances.
- Licencia no disponible: no se especifica la licencia, lo que impide confirmar condiciones de uso comercial.
- Uso responsable: los autores recomiendan uso exclusivamente investigador y revision humana de todas las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PantagrueLLM/panta-gen-grpo
- Modelo SFT relacionado: https://huggingface.co/PantagrueLLM/panta-gen-sft
- Repositorio de inferencia (GitHub): https://github.com/audibert-alexandre-fra/panta_gen
- Articulo FRAAC (arXiv): https://arxiv.org/abs/2611.20094
