# unified-analytics/ops-coach-gemma-4-31b-GGUF

## Resumen

`ops-coach-gemma-4-31b-GGUF` es un fine-tune de tipo conversacional especializado en coaching operativo, liderazgo y gestion de equipos, publicado por Unified Analytics en Norsk y distribuido en formato GGUF para inferencia 100 % local. Parte del modelo base `google/gemma-4-31B-it` y conserva sus capacidades generales, pero se orienta a un comportamiento concreto: escuchar primero, formular preguntas ancladas en el contexto real del usuario y co-disennar planes de accion en lugar de volcar listas genericas en el primer turno.

El modelo cubre diez idiomas europeos (noruego, sueco, danes, ingles, neerlandes, aleman, polaco, frances, espanol e italiano) y esta pensado para entornos donde la confidencialidad es critica: planes operativos, notas internas y conversaciones laborales no salen del equipo. Se ofrece unicamente en GGUF, con tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) que cubren desde una RTX 3090/4090 de 24 GB hasta estaciones de trabajo con 96 GB de VRAM.

Su relevancia ahora es doble: por un lado, hereda el contexto nativo de 262.144 tokens y el soporte de razonamiento por pasos de Gemma 4 31B; por otro, anade un ajuste de dominio que lo hace mas fiable en conversaciones multi-turno de gestion de equipos que un modelo generalista del mismo tamano. Es un modelo con cero descargas y cero likes en el momento de la ficha, por lo que su validacion por la comunidad es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only (heredada de Gemma 4 31B; no se especifican detalles de atencion) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos (256K); 16.384 recomendado por defecto, 32.768+ para RAG largo |
| Tipos de cuantizacion | GGUF: Q4_K_M (18,69 GB), Q5_K_M (21,85 GB), Q8_0 (32,64 GB) |
| Idiomas soportados | en, nb, sv, da, nl, de, pl, fr, es, it (10 idiomas) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 73,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-31B-it`, un transformer de aproximadamente 30,7 mil millones de parametros con 262.144 tokens de contexto nativo y soporte de razonamiento por pasos mediante etiquetas think. No se publica en la informacion disponible ningun detalle sobre la arquitectura interna (tipo de atencion, uso de decodificacion especulativa, compresion de KV cache u otras innovaciones de Gemma 4). Tampoco se documenta si existe una variante MoE.

El ajuste se realizo sobre el modelo instruct (`-it`) para comportamiento de coaching operativo y consejeria laboral. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; unicamente describe el comportamiento esperado (curiosidad guiada, preguntas de aclaracion, co-diseno de siguientes pasos) y la disponibilidad de un hermano ligero de 12B, `unified-analytics/ops-coach-gemma-4-12b-GGUF`, con cuantizacion Q4_K_M de 7,4 GB orientado a GPUs de 12-16 GB en noruego, sueco e ingles.

Sobre la cuantizacion, el repo ofrece tres niveles de GGUF independientes, y la propia card advierte de que la generacion de tokens esta limitada principalmente por el ancho de banda de memoria, recomendando dejar 3-6 GB libres para la KV cache con contextos de 16K-32K.

## Capacidades

- Generacion de texto conversacional multi-turno con comportamiento de coaching: escucha activa, preguntas de aclaracion y propuesta de pasos concretos antes de emitir recomendaciones.
- Razonamiento por pasos opcional: soporta modo thinking activado o desactivado (etiquetas think en el modelo base); con thinking activo mejora la memoria entre turnos y la disciplina de preguntar.
- Consejeria operativa y de gestion de equipos: comunicacion de equipo, diseno de flujos de trabajo y mejora continua.
- RAG local: la card incluye ejemplos de uso con Open WebUI y documentos PDF o Word pegados en el chat para sparring sobre planes operativos.
- Multilingue real en 10 idiomas europeos: noruego, sueco, danes, ingles, neerlandes, aleman, polaco, frances, espanol e italiano.
- Compatible con endpoints tipo API conversacional (tag `endpoints_compatible`) y con la libreria `llama.cpp`/Ollama.
- No se documenta soporte de tool calling, function calling, agentes autonomos, vision, audio ni ejecucion de codigo en la informacion proporcionada; las capacidades de codigo y matematicas heredadas del modelo base no se detallan.

## Casos de uso

- Coaching de liderazgo confidencial: un manager conversa con el modelo sobre un conflicto de equipo y recibe preguntas de aclaracion y un plan de pasos. La ejecucion 100 % local en Ollama o llama.cpp garantiza que los detalles del equipo no salgan del servidor.
- Soporte a responsables de turnos y operaciones: el modelo ayuda a estructurar incidencias y a co-disennar continuidad durante cambios de turno, apoyandose en conversaciones multi-turno de 16K tokens.
- Formacion interna de mandos intermedios: sesiones de role-play en las que el modelo simula un colaborador o un superior y guia al directivo en tecnica de conversacion, en cualquiera de los 10 idiomas soportados.
- Sparring sobre planes operativos con RAG local: pegar un plan de mejora o un documento de procedimiento y discutir debilidades con el modelo, usando contextos de 32K o mas en hardware de 32-48 GB o superior.
- Retroalimentacion y revisión de procesos en equipos multilingues: el modelo mantiene la calidad de expresion en noruego, sueco, danes, neerlandes, aleman, polaco, frances, espanol e italiano, lo que permite usarlo como coach interno en organizaciones europeas distribuidas.
- Entorno regulado sin salida a la nube: equipos sanitarios, legales o financieros pueden integrar el modelo via llama-server con `--jinja` para dejar el razonamiento de gestion dentro de su red.
- Asistencia en reuniones y notas: resumir y transformar notas de reunion en acciones con responsables y plazos, con el contexto necesario para arrastrar decisiones previas entre turnos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta recomendaciones de cuantizacion, contexto y parametros de muestreo, sin resultados comparativos en MMLU, HumanEval, GSM8K ni evaluaciones en idiomas distintos del ingles.

## Requisitos de hardware

- VRAM estimada para inferencia (con KV cache de 16K-32K, dejando 3-6 GB libres): Q4_K_M requiere 24 GB; Q5_K_M recomienda 32-48 GB; Q8_0 recomienda 48-96 GB.
- GPUs recomendadas por la card: RTX 3090 / 4090 (24 GB) con Q4_K_M y contexto 8K-16K; RTX 5090 (32 GB) con Q5_K_M o Q4_K_M y contexto 16K-32K; RTX 6000 Ada / A6000 (48 GB) con Q5_K_M (usada en la demo en vivo) o Q8_0 y contexto 16K-65K; RTX PRO 6000 Blackwell (96 GB) con Q8_0 y contexto 65K-131K.
- Apple Silicon: M2/M3/M4 Pro/Max/Ultra con 32-48 GB unificados para Q4_K_M o Q5_K_M; Mac Studio de 64-128 GB para Q8_0.
- Cabe en GPU de consumo: si, en RTX 3090/4090/5090 con Q4_K_M (18,69 GB) o Q5_K_M (21,85 GB). Para equipos de 12-16 GB la card remite al hermano de 12B en Q4_K_M (7,4 GB).
- Opciones de despliegue: Ollama (`ollama run hf.co/...`), llama.cpp con `llama-server -ngl 99 --jinja`, LM Studio y Open WebUI como interfaz sobre Ollama.
- Latencia y throughput estimados: no disponible. La card solo indica que el rendimiento esta limitado por ancho de banda de memoria, sin cifras de tokens por segundo.
- Ajustes recomendados: `num_ctx 16384` por defecto y `32768`+ para RAG largo; temperatura 0,5 (0,6 para mayor variabilidad), top-p 0,9; thinking activado cuando la pila lo permita (Ollama `think: true`, `llama-server --jinja`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unified-analytics/ops-coach-gemma-4-31b-GGUF` | ~30,7 B | 262.144 tokens | Coaching operativo en 10 idiomas europeos | no disponible | GGUF, Ollama, LM Studio, llama.cpp |
| `unified-analytics/ops-coach-gemma-4-12b-GGUF` | no disponible (etiquetado 12B) | no disponible | Mismo enfoque en nb, sv, en; Q4_K_M de 7,4 GB | no disponible | GGUF |
| `google/gemma-4-31B-it` | ~30,7 B | 262.144 tokens | Asistente generalista instruct, sin ajuste de dominio | licencia de Gemma 4 (no detallada aqui) | Pesos originales en safetensors y derivados GGUF |
| Modelos de coaching o management ajustados comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa se reduce al modelo base y al hermano de 12B del mismo autor; no se ha identificado en la informacion disponible una alternativa publica equivalente de coaching operativo multilingue para 10 idiomas europeos.

## Limitaciones y advertencias

- Licencia no disponible: el repo no declara licencia, por lo que no puede asumirse permiso para uso comercial ni redistribucion sin consultar con el autor y verificar la licencia heredada de Gemma 4.
- Modelo sin traccion: cero descargas y cero likes en el momento de la ficha; no hay evidencia externa de calidad ni de estabilidad en produccion.
- Riesgo de alucinacion heredado del transformer base y acentuado por el estilo de coaching: el modelo puede inventar marcos de gestion, normativa laboral o datos internos si no se le aporta contexto.
- Sesgos: no se documentan evaluaciones de sesgo ni de equidad; el dominio de coaching laboral es sensible a sesgos culturales y de genero, y la card no aporta controles al respecto.
- Cobertura de idiomas: aunque declara 10 idiomas, no hay evaluaciones publicadas por idioma; la calidad en polaco, neerlandes o danes frente a noruego o ingles no esta verificada, y el hermano de 12B solo cubre tres.
- Contexto efectivo: 262K es el maximo nativo, pero la card recomienda operar en 16K-32K por memoria; contextos muy superiores degradan probablemente la coherencia y fuerzan hardware de 64 GB o mas.
- Cuantizacion: Q4_K_M y Q5_K_M introducen perdida de precision que puede afectar mas a los idiomas menos representados en el ajuste.
- No se documenta soporte de tool calling ni agentes: si el flujo necesita llamadas a APIs o ejecucion de acciones, el modelo no ofrece garantias.
- Alcance del ajuste: es un modelo de coaching y consejo, no un emisor de asesoramiento legal, medico o laboral vinculante; conviene establecer avisos y validacion humana en cualquier despliegue cliente.
- Repo de 73,2 GB: el almacenamiento necesario para descargar todas las cuantizaciones es considerable.

## Enlaces

- Hugging Face: https://huggingface.co/unified-analytics/ops-coach-gemma-4-31b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Hermano ligero 12B: https://huggingface.co/unified-analytics/ops-coach-gemma-4-12b-GGUF
- Demo en vivo: https://coach.unifiedanalytics.no
- Publicador: https://unifiedanalytics.no
- Ollama: https://ollama.com
