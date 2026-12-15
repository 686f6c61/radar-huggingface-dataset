# rrchat/Argus-12B-GGUF

## Resumen

Argus-12B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Argus-12B, desarrollado por rrchat dentro de su linea RR-Gen2 y derivado de google/gemma-4-12B-it. Se trata de un modelo de 11.907.350.576 parametros (aproximadamente 12B) con capacidad de vision (pipeline image-text-to-text), disenado para respuestas directas y concisas en ingles y ruso sin cadenas largas de razonamiento.

Su propuesta principal es la latencia: segun el autor, en la misma GPU (RTX 3060 12GB, cuantizacion Q5_K_M, thinking desactivado) completa las evaluaciones entre 1,5 y 3 veces mas rapido que su modelo base, a costa de perder puntuacion en algunos benchmarks. Esta optimizado para enrutadores de peticiones, agentes locales con tool calling/MCP y asistentes multimodales interactivos donde el tiempo de respuesta importa mas que la precision maxima.

El repositorio incluye cuatro ficheros: tres cuantizaciones del modelo (Q4_K_M, Q5_K_M y Q8_0) y un proyector de vision BF16 (mmproj), lo que permite desplegarlo con llama.cpp o llama-server en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base google/gemma-4-12B-it); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como especificacion oficial; los ejemplos de uso emplean -c 16384 (texto) y -c 8192 (multimodal) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF); proyector de vision en BF16 |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj GGUF para vision |

## Arquitectura y entrenamiento

Argus-12B es un fine-tuning de google/gemma-4-12B-it orientado a respuestas directas, sin cadenas de razonamiento extensas. La model card no detalla la arquitectura interna ni el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF o DPO; toda esa informacion figura como no disponible. Lo que si se explicita es el objetivo del ajuste: eliminar las derivaciones paso a paso verbosas que el modelo base sigue emitiendo incluso con el modo thinking desactivado, y que a menudo agotan los limites de longitud de salida.

El modelo conserva la naturaleza multimodal del base mediante un proyector de vision separado (mmproj-Argus-12B-BF16.gguf, 167,0 MiB), que se carga junto al GGUF principal en llama-server con la opcion --mmproj. El autor menciona una variante RR-Gen2-Thinking en preparacion, pensada para cargas donde prima la precision en matematicas y codigo sobre la latencia, pero no forma parte de este repositorio.

## Capacidades

- Generacion de texto en ingles y ruso (modelo bilingue).
- Vision: entrada de imagen + texto (image-text-to-text) mediante el proyector mmproj.
- Razonamiento directo y conciso, sin cadenas de pensamiento largas (modo thinking desactivable).
- Codigo y matematicas: evaluado en LiveCodeBench v6 y GPQA Diamond.
- Tool calling y function calling: puntuacion de 80,0% en BFCL-V4, equivalente al modelo base.
- Integracion con agentes y MCP, orientado a flujos multi-paso.
- Uso como enrutador de peticiones de baja latencia.
- Conversacion e instrucciones en un solo turno con respuestas inmediatas.
- Compatible con endpoints (tag endpoints_compatible) y con llama.cpp/llama-server.

## Casos de uso

- Enrutador de peticiones de baja latencia: clasificar y derivar consultas entrantes a modelos especializados; su ventaja de 1,7x en latencia global frente a Gemma 4 12B-it lo hace adecuado para la primera capa de un pipeline de atencion.
- Agentes locales con tool calling y MCP: el 80,0% en BFCL-V4 permite ejecutar llamadas a funciones y flujos multi-paso en un entorno local con llama-server y --jinja.
- Asistente multimodal interactivo: con mmproj cargado, puede describir imagenes, responder preguntas sobre capturas o documentos escaneados en conversaciones en tiempo real.
- Generacion de codigo asistida en editor: el 3,5x de velocidad en LiveCodeBench v6 frente al base reduce el tiempo hasta la primera respuesta util en autocompletado y explicaciones de codigo.
- Atencion al cliente bilingue (ingles/ruso): respuestas directas y concisas sin derivaciones largas, con contexto configurable hasta 16K tokens en modo texto.
- Clasificacion y extraccion de informacion sobre imagenes: procesamiento de tickets, formularios o capturas con el proyector de vision en despliegues con 8K de contexto.
- Evaluacion rapida de QA tecnico: GPQA Diamond con 68,33% (por encima del 65,0% del base) y 1,6x menos tiempo, util para triaje de preguntas cientificas.

## Benchmarks y rendimiento

Evaluados en RTX 3060 12GB, cuantizacion Q5_K_M, KV-cache Q8_0, contexto 16384, thinking desactivado y temperatura 0,2.

| Benchmark | Argus-12B | Gemma 4 12B-it | Tiempo Argus | Tiempo base |
|---|---|---|---|---|
| GPQA Diamond | 68,33% | 65,0% | 19,4 min | 31,9 min |
| BFCL-V4 | 80,0% | 80,0% | no disponible | no disponible |
| Vision Check | 8/8 | 8/8 | no disponible | no disponible |
| MMLU-Redux | no disponible | no disponible | 9,7 min | 20,5 min |
| LiveCodeBench v6 | no disponible | no disponible | 15,5 min | 54,5 min |
| Evaluacion global | no disponible | no disponible | 123,3 min | 212,1 min |

El autor indica que, en puntuacion bruta, los modelos RR-Gen2 quedan por detras de sus bases salvo en GPQA Diamond, y que la mejora principal es de latencia (1,7x global, 3,5x en LiveCodeBench v6, 2,1x en MMLU-Redux y 1,6x en GPQA Diamond).

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 6,87 GiB (7,38 GB); Q5_K_M 7,96 GiB (8,55 GB); Q8_0 11,80 GiB (12,67 GB). A esto se suma el proyector de vision (167,0 MiB) y la KV-cache (Q8_0 en los ejemplos).
- GPU de referencia del autor: RTX 3060 12GB con Q5_K_M, KV-cache Q8_0 y contexto 16384 en modo texto; con vision el ejemplo baja el contexto a 8192.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M y contexto reducido; 12 GB permiten Q5_K_M con contexto amplio; Q8_0 requiere 16 GB o mas.
- Despliegue: llama.cpp / llama-server (comandos de ejemplo en la model card con -ngl 99, --jinja, -fa on, -ctk q8_0, -ctv q8_0); compatible con endpoints.
- Throughput y latencia: no se publican tokens por segundo; los tiempos de evaluacion indican 1,7x mas rapido que el base en el conjunto global (123,3 min frente a 212,1 min).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Argus-12B-GGUF | 11,9B | 16K en ejemplos (no oficial) | GPQA Diamond 68,33%, BFCL-V4 80,0%, Vision 8/8; 1,7x mas rapido que el base | apache-2.0 | GGUF en HF |
| google/gemma-4-12B-it | 12B (aprox.) | no disponible | GPQA Diamond 65,0%, BFCL-V4 80,0%, Vision 8/8 | no disponible en la informacion | modelo base en HF |
| Hydra-9B (RR-Gen2) | 9B | no disponible | 3,5x mas rapido que Qwen3.5-9B en evaluacion global | no disponible en la informacion | linea RR-Gen2 |
| Styx-2B (RR-Gen2) | 2B | no disponible | 3,2x mas rapido que MiniCPM5-2B en evaluacion global | no disponible en la informacion | linea RR-Gen2 |

## Limitaciones y advertencias

- El propio autor reconoce que en puntuacion bruta de benchmarks los modelos RR-Gen2 quedan por detras de sus bases, salvo en GPQA Diamond; no es un modelo para maximizar precision.
- Al priorizar respuestas directas sobre cadenas de razonamiento, puede perder precision en problemas complejos de matematicas y codigo donde el modelo base si acierta.
- Solo soporta ingles y ruso; no hay soporte declarado de castellano.
- La longitud de contexto no esta especificada oficialmente; los valores de 16384 y 8192 son configuraciones de ejemplo, no garantias.
- El modo thinking esta desactivado por diseno en este ajuste; la variante RR-Gen2-Thinking aun no esta publicada.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de 12B, conviene validar salidas en produccion.
- Licencia apache-2.0 permite uso comercial, pero el modelo deriva de Gemma 4 12B-it, cuyos terminos no se detallan en la informacion proporcionada; conviene revisar la licencia del base antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rrchat/Argus-12B-GGUF
- Pesos completos: https://huggingface.co/rrchat/Argus-12B
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it
- Organizacion: https://huggingface.co/rrchat
