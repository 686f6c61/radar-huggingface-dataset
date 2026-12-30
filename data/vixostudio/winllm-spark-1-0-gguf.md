# VixoStudio/WinLLM-Spark-1.0-GGUF

## Resumen

WinLLM Spark 1.0 es un modelo de lenguaje de 1.720.574.976 parametros (1,7B) desarrollado por VixoStudio, publicado en formato GGUF para su ejecucion en llama.cpp y runners compatibles. Se trata de un ajuste fino mediante QLoRA sobre la base `huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2`, del cual hereda la familia Qwen3 y la estrategia de "abliteracion" (eliminacion de rechazos por defecto en las respuestas).

El modelo esta pensado como asistente conversacional local y privado, orientado a preguntas de matematicas, fisica, quimica, idiomas, historia y programacion, respondiendo en el idioma del usuario (ruso o ingles segun los metadatos). Su relevancia practica esta en el coste: con 1,03 GiB de pesos en cuantizacion Q4_K_M y unos 4 GB de RAM recomendados, puede ejecutarse en portatiles y equipos de consumo sin GPU dedicada, desplegandose mediante `llama-server` con API compatible con OpenAI.

La ficha describe el estado exacto del repositorio: un unico cuantizado Q4_K_M, contexto operativo de 2048 tokens (maximo 4096) y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia del modelo base, detalles de capas no disponibles) |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens recomendados; maximo 4096 |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ruso y ingles (metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M, 1.107.410.720 bytes) |
| Tamano del repositorio | 1,1 GB |
| Formato de prompt | ChatML |
| RAM recomendada | 4 GB |

## Arquitectura y entrenamiento

El modelo parte de `huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2`, una version del Qwen3 de 1,7B en la que se ha aplicado "abliteracion" para suprimir el comportamiento de rechazo sistematico. Sobre esa base, VixoStudio indica haber realizado un ajuste fino con QLoRA y un posterior pipeline de fusion de adaptadores (merge) y cuantizacion a GGUF, empleando una mezcla de datos propia denominada "mezcla WinLLM".

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la longitud de entrenamiento ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones sobre la arquitectura de atencion ni tecnicas de decodificacion especulativa. Las etiquetas think propias de Qwen3 estan mencionadas en la model card en relacion con el uso del variante `qwen3_nothink` del template.

## Capacidades

- Generacion de texto conversacional y multi-turno en formato ChatML.
- Respuestas de dominio tecnico y academico: matematicas, fisica, quimica, historia e idiomas.
- Asistencia de programacion y explicacion de codigo.
- Conmutacion de idioma: responde en ruso o en ingles.
- Modo sin rechazos por defecto (base abliterada), con el alcance que permita la alineacion de la base Qwen3.
- Ejecucion local en llama.cpp con servidor HTTP compatible con OpenAI (`llama-server`).
- Soporte de plantillas Jinja (`--jinja`) para chat templates.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo agente multi-paso; no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente personal sin conexion: el modelo cabe en 4 GB de RAM y 1,03 GiB de disco, por lo que puede ejecutarse en un portatil con `llama-cli` para conversaciones y consultas privadas sin enviar datos a la nube.
- Tutor de deberes de ciencias y matematicas: con contexto de 2048 tokens puede resolver ejercicios de fisica, quimica y matematicas en sesiones turno a turno, aunque requiere verificacion manual por el riesgo de alucinacion de las bases de 1,7B.
- Explicacion y revision de fragmentos de codigo: util en entornos sin acceso a red para describir funciones, sugerir refactors pequeños o comentar errores de sintaxis.
- Practica de idiomas ruso-ingles: conversacion en la lengua del usuario para ejercicios de redaccion o traduccion informal, con la limitacion de los dos unicos idiomas declarados.
- Laboratorio de prompts para investigacion: modelo ligero para estudiar efectos de la abliteracion y del ajuste QLoRA en un entorno reproducible y de bajo coste.
- Servicio local detras de un endpoint compatible con OpenAI: Levantar `llama-server --port 8080` para integrar el modelo en aplicaciones o scripts existentes que ya consuman la API de OpenAI, sin salir de la red local.
- Prototipado de chatbots tematicos: base para iterar prompts de sistema en ChatML antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no hay GPU disponible como requisito; con cuantizacion Q4_K_M los pesos ocupan 1,03 GiB y el modelo puede cargarse parcial o totalmente en VRAM de 2 GB o superior.
- GPU recomendadas: dado el tamano, cualquier GPU con 2 GB o mas de VRAM puede alojar los pesos; GPU de 6-8 GB permiten cargar el modelo completo con margen para el contexto.
- Cabe en GPU de consumo: si (por ejemplo, GTX 1650 de 4 GB, RTX 3050, RTX 4060), usando `-ngl auto` para descargar capas.
- Alternativa sin GPU: ejecucion en CPU con 4 GB de RAM recomendados por el autor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API HTTP compatible con OpenAI). No se documentan vLLM, TGI, Ollama ni `llama-server` con cuantizaciones superiores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WinLLM Spark 1.0 (este modelo) | 1,7B | 2048 (max. 4096) | Q4_K_M | Apache-2.0 | GGUF en Hugging Face |
| huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2 | 1,7B | no disponible | no disponible | no disponible | Hugging Face (base) |
| Familias Qwen3 de 1,7B equivalentes | 1,7B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparados ni de otros modelos GGUF de igual tamano verificados en la informacion proporcionada; la comparativa cuantitativa queda por tanto sin resultados numericos.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte de que el modelo puede inventar hechos y citas; toda afirmacion factual debe verificarse.
- Sesgos y contenido: la base abliterada reduce los rechazos por defecto; el propio autor senala que esto no garantiza la ausencia de contenido inadecuado ni de imprecisiones, y la responsabilidad de filtrado recae en el usuario.
- Degradacion por cuantizacion: la unica variante publicada es Q4_K_M, con posibles perdidas de precision en cadenas de razonamiento largas, repeticiones y menor estabilidad en temas poco frecuentes.
- Contexto limitado: 2048 tokens operativos (4096 maximo) restringen tareas con documentos extensos o conversaciones muy largas.
- Idiomas: cobertura declarada unicamente de ruso e ingles; el castellano no figura en los metadatos y previsiblemente degrada la calidad.
- Licencia: Apache-2.0 permite uso comercial y modificacion, pero exige conservar los avisos de copyright y el texto de la licencia; las condiciones por defecto de la base se mantienen.
- Uso critico: el autor indica explicitamente que el modelo no constituye asesoramiento legal, medico ni financiero.
- Sin garantias: los pesos se ofrecen "tal cual", sin garantia de idoneidad para tareas concretas.
- Repositorio recien creado (0 descargas y 0 likes en el momento de la consulta) y sin benchmarks publicados: no hay evidencia de calidad medida frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Spark-1.0-GGUF
- Repositorio de la base: https://huggingface.co/huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2
- llama.cpp: https://github.com/ggml-org/llama.cpp
