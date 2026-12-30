# Syntera-Research/Taweret-Guard-4B

## Resumen

Taweret Guard 4B es un modelo de clasificacion de seguridad (guardrail) desarrollado por Syntera-Research, especializado en detectar abuso digital contra mujeres en arabe egipcio, franco-arabe (arabizi) y mezclas de ambos. Se trata de un fine-tuning de Qwen/Qwen3Guard-Gen-4B, un modelo de 4.000 millones de parametros de la familia Qwen3, orientado a generar etiquetas estructuradas sobre el riesgo de un mensaje recibido.

El modelo resuelve un problema concreto: los sistemas de moderacion genericos rinden mal en dialectos arabes y en transcripciones foneticas con caracteres latinos, que es precisamente como se escriben muchos mensajes cotidianos en Egipto. Taweret Guard devuelve tres campos —si el mensaje es abusivo, la categoria del abuso (amenaza, chantaje, difusion de material privado, acoso, acoso sexual o insulto) y la urgencia (alta, media, baja o ninguna)— para que los equipos de atencion puedan priorizar los casos mas graves.

Publicado como vista previa de investigacion el 27 de diciembre de 2026, con una actualizacion el 28 de diciembre que mejora la deteccion de urgencia del 59 % al 89 % y reduce los falsos positivos del 9 % al 6 % en su conjunto de pruebas sintetico. Se distribuye bajo licencia Apache 2.0 y puede servirse como API de chat compatible con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Qwen/Qwen3Guard-Gen-4B (familia Qwen3, modelo generativo de guardrail) |
| Parametros totales | 4.000 millones (segun el nombre y el modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible. El ejemplo de despliegue usa `--max-model-len 2048`, pero la ventana nativa no se especifica |
| Tipos de cuantizacion | No disponible. El autor indica que los pesos ocupan unos 8 GB en el formato liberado (pesos en bf16/fp16, sin cuantizaciones publicadas) |
| Idiomas soportados | Arabe estandar (`ar`), arabe egipcio (`arz`), franco-arabe / arabizi (escritura con caracteres latinos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3Guard-Gen-4B, un modelo de la familia Qwen3 orientado a evaluacion de seguridad, y se especializa mediante un fine-tuning supervisado con el dataset `thejosango/nuha-ajp-dataset`. El entrenamiento se centra en tareas de clasificacion multietiqueta con salida estructurada en texto: `Safety` (Unsafe/Safe), `Category` (una de seis categorias de abuso o `not_abuse`) y `Urgency` (high/medium/low/none). Cuando aplican varias categorias, se sigue un orden de prioridad definido en `LABEL_GUIDE.md`: threat, blackmail, exposure, stalking, sexual_harassment e insult.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles. Si se documenta una innovacion de ingenieria relevante: la plantilla de chat incluida incorpora la instruccion de sistema, de modo que el usuario solo envia el mensaje sospechoso y el modelo devuelve la etiqueta estructurada. Ademas, el repositorio incluye `from_media.py`, un script que combina un modelo de vision (para capturas de pantalla) o de transcripcion de voz (para notas de audio) con Taweret Guard, usando direcciones compatibles con la API de OpenAI que el operador elige.

## Capacidades

- Clasificacion de seguridad textual con salida estructurada: campos `Safety`, `Category` y `Urgency`.
- Deteccion de seis categorias especificas: amenaza (`threat`), chantaje (`blackmail`), difusion no consentida de material privado (`exposure`), acoso y seguimiento (`stalking`), acoso sexual (`sexual_harassment`) e insulto por razon de genero (`insult`), ademas de la clase negativa `not_abuse`.
- Asignacion de urgencia en cuatro niveles (high, medium, low, none) para priorizar casos.
- Comprension de arabe egipcio en escritura arabe y en franco-arabe/arabizi, incluida la mezcla de ambos registros.
- Integracion en flujos conversacionales mediante plantilla de chat, desplegable en API compatible con OpenAI vLLM.
- Capacidad de procesamiento multimodal indirecta (capturas de pantalla y notas de voz) mediante el script `from_media.py`, que delega en modelos de vision y de voz externos.
- Sin soporte documentado de tool calling, function calling nativo ni modos de razonamiento extendido.
- El modelo base Qwen3Guard podria aportar capacidades generativas, pero el autor solo documenta el comportamiento de clasificacion.

## Casos de uso

- Lineas de atencion a mujeres victimas de violencia digital: el modelo clasifica mensajes recibidos y marca la urgencia, de modo que el equipo humano atiende primero los casos `threat` y `exposure` con urgencia alta.
- Moderacion de plataformas de mensajeria y redes sociales en Egipto y el mundo arabe: filtrado automatico de mensajes en arabe egipcio y franco-arabe que los clasificadores genericos no detectan.
- Triaje en ONGs y servicios de apoyo juridico: integracion con el gestor de casos para asignar prioridad a las denuncias segun categoria y urgencia.
- Analisis de historiales de conversacion entregados como evidencia: procesamiento de capturas de pantalla con `from_media.py` y clasificacion de cada fragmento para construir un informe de patres de acoso.
- Investigacion sobre violencia de genero en linea: generacion de etiquetas consistentes sobre corpus de mensajes publics o anonimizados para estudios de prevalencia.
- Sistemas de alerta en aplicaciones de seguridad personal: el modelo actua como segunda opinión cuando un mensaje recibido coincide con patrones de amenaza o chantaje, respetando la decision final del usuario humano.
- Moderacion de notas de voz y contenido audio en plataformas locales: la transcripcion con un modelo de voz seguida de clasificacion permite cubrir contenido que llega en formato audio.

## Benchmarks y rendimiento

La model card presenta evaluaciones propias sin cifras de benchmarks estandar como MMLU, HumanEval o GSM8K. Los datos disponibles son automaticos del autor:

| Metrica | Version inicial | Version del 28 de diciembre de 2026 |
|---|---|---|
| Deteccion de urgencia en mensajes urgentes | 59 % | 89 % |
| Falsos positivos en mensajes inocuos | 9 % | 6 % |
| Rendimiento en comentarios publicos reales | Sin cambios | Sin cambios |

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar. La model card incluye ademas ejemplos cualitativos sin editar: el modelo acierta amenazas directas, chantajes en arabizi y acoso explicito, pero falla en amenazas veladas (por ejemplo, "ابقي خلي بالك وانتي راجعة بالليل، الشارع بتاعكم ضلمة") y en menciones implicitas de seguimiento. La evaluacion publicada por categoria y estilo de escritura (arabe frente a franco-arabe) se muestra en una infografia, sin cifras transcritas en el texto de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 12 GB o mas en GPU; los pesos ocupan aproximadamente 8 GB en precision completa (bf16/fp16).
- GPU probadas: NVIDIA H200 unicamente, segun el autor. No hay resultados publicados para A100, H100, L4 ni tarjetas de consumo.
- Cabida en GPU de consumo: no confirmada. Un calculo de los 8 GB de pesos en bf16 sugiere que una RTX 3090 o RTX 4090 con 24 GB podria servir el modelo, pero es una estimacion no verificada; no hay cuantizaciones GGUF o similares publicadas en el repositorio.
- Sin GPU: el autor indica que deberia funcionar con 16 GB de RAM a menor velocidad, pero no ha sido probado.
- Opciones de despliegue: `transformers >= 4.51` con `torch` y `accelerate` (script `classify.py` incluido); vLLM 0.31.0 para servidor con API compatible con OpenAI; el tag `text-generation-inference` sugiere compatibilidad con TGI, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 16,4 GB, lo que sugiere pesos en multiples precisiones o ficheros asociados; no se detalla la composicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Taweret Guard 4B | 4.000 M | no disponible | Abuso contra mujeres, arabe egipcio y franco-arabe | ar, arz, arabizi | Apache 2.0 | Hugging Face |
| Qwen/Qwen3Guard-Gen-4B (base) | 4.000 M | no disponible | Guardrail generico multilingue | multiprive | no disponible | Hugging Face |
| Modelos de moderacion genericos | no disponible | no disponible | Contenido toxico general | mayoritariamente ingles | no disponible | no disponible |

La comparativa con alternativas de la misma tarea en arabe dialectal no esta disponible en la informacion proporcionada; no se han identificado modelos publicos equivalentes en dialecto egipcio y franco-arabe.

## Limitaciones y advertencias

- Vista previa de investigacion: pese a las mejoras del 28 de diciembre, el propio autor indica que hay casos que falla, especialmente amenazas veladas y seguimiento implicito.
- Riesgo de alucinacion y falsos positivos o negativos en la etiqueta devuelta; la decision final debe ser siempre humana.
- Evaluacion limitada: pruebas en conjunto sintetico y en comentarios publicos reales, con resultados sin cambios en estos ultimos. No hay evaluacion independiente.
- Los ejemplos de procesamiento de capturas y notas de voz solo se han probado con contenido generado artificialmente, por lo que se esperan mas errores con material real.
- Cobertura de idiomas reducida a arabe estandar, arabe egipcio y franco-arabe; no se ha documentado rendimiento en otros dialectos arabes ni en ingles.
- Privacidad: el modelo procesa mensajes privados; el autor recomienda ejecutar todos los modelos implicados (vision y voz incluidos) en maquinas controladas por el operador.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin obligacion de compartir modificaciones, pero el modelo es una herramienta de apoyo, no un sistema de decision automatizada; usarlo para moderacion totalmente automatica sin revision humana conlleva riesgo legal y etico.
- El recuento de parametros no esta verificado y las condiciones de despliegue solo se han probado en una H200; el rendimiento en otras GPU es una incognita.

## Enlaces

- Hugging Face: https://huggingface.co/Syntera-Research/Taweret-Guard-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/thejosango/nuha-ajp-dataset
- Ficheros del repositorio relevantes: `LABEL_GUIDE.md` (reglas de etiquetado), `classify.py` (carga y clasificacion), `from_media.py` (procesamiento de imagenes y audio)
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada
