# Sentovara/Sentinel-3Bv4.1

## Resumen

Sentinel-3Bv4.1 es un modelo de lenguaje de 3.075 millones de parametros (~3,1B) especializado en function calling y uso de herramientas, desarrollado por Sentovara. Se trata de un fine-tuning del checkpoint Sentinel-3Bv3, que a su vez parte de la familia SmolLM3 de Hugging Face, y se distribuye como checkpoint BF16 fusionado (sin adaptadores) bajo licencia Apache 2.0. Su proposito principal es elegir herramientas, encadenar resultados entre llamadas y solicitar informacion faltante en conversaciones multi-turno.

El modelo esta orientado exclusivamente al ingles y su entrenamiento se ha centrado en datos de function calling: tool-worlds-v1, xLAM-60k, ToolACE, Funcdex-MT, Hermes Function Calling v1 y Glaive Function Calling v2. La version v4.1 mejora respecto a v3 en multi-turno (de 18,63% a 23,25% en BFCL v4 Multi-turn) y en la capacidad de omitir correctamente herramientas irrelevantes en escenarios live (de 75,11% a 81,90%), aunque pierde 1,10 puntos en AST single-turn no-live.

Su relevancia actual radica en que es un modelo pequeno (3B) que puede ejecutarse en GPU de consumo y en entornos locales, planteado como alternativa ligera para pipelines de agentes y tool calling donde no se requiere un modelo de gran escala. El autor advierte explicitamente de que el multi-turno sigue siendo una limitacion significativa (solo 186 de 800 casos completos superados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM3); detalles internos no disponibles |
| Parametros totales | 3.075.098.624 (~3,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF Q4_K_M y Q8_0 (repositorio separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo Sentinel-3Bv4.1-GGUF |
| Tamano del repositorio | 6,2 GB |
| Modelo base | Sentovara/Sentinel-3Bv3 (fine-tune) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Sentinel-3Bv4.1 es un fine-tune del checkpoint Sentinel-3Bv3, que a su vez deriva de la arquitectura SmolLM3 (transformer decoder-only de 3B parametros). El modelo se ha entrenado con seis datasets de function calling y tool use: Sentovara/tool-worlds-v1, Salesforce/xlam-function-calling-60k, Team-ACE/ToolACE, prem-research/Funcdex-MT-Function-Calling, NousResearch/hermes-function-calling-v1 y glaiveai/glaive-function-calling-v2. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El modelo utiliza la plantilla de chat de SmolLM3 e incluye la etiqueta de modo de razonamiento (think) del modelo base; las evaluaciones se realizaron con el modo `/no_think`. Las llamadas a herramientas se emiten dentro de etiquetas `<tool_call>` y las respuestas de herramientas se incorporan en mensajes con rol `tool` envueltos en `<tool_response>`. El checkpoint distribuido es la fusion completa en BF16, sin adaptadores LoRA, y se carga directamente con `transformers`.

## Capacidades

- Generacion de texto en ingles con soporte de plantilla de chat SmolLM3.
- Function calling y tool use: emision de llamadas a herramientas en JSON dentro de etiquetas `<tool_call>`.
- Encadenamiento de llamadas multi-turno: incorporacion de resultados de herramientas en mensajes de rol `tool` para la siguiente ronda.
- Seleccion de herramientas y omision de herramientas irrelevantes (capacidad medida en BFCL v4, seccion irrelevance).
- Solicitud de informacion faltante en los parametros de una llamada (aunque con rendimiento bajo: 36 de 200 casos completados).
- Modo de razonamiento heredado de SmolLM3 (etiquetas think), desactivado con `/no_think` en las evaluaciones.
- Conversaciones multi-turno.
- No se documentan capacidades de vision, audio, matematicas avanzadas ni generacion de codigo general fuera del ambito de tool calling.

## Casos de uso

- Agentes de automatizacion con herramientas locales: el modelo puede elegir entre funciones definidas por el desarrollador (por ejemplo, consultar fechas, leer registros) y emitir la llamada en el formato esperado, integrándose en un bucle de agente controlado por la aplicacion.
- Asistentes de atencion al cliente con acciones: en flujos donde el asistente debe invocar operaciones como consultar un pedido o abrir una incidencia, el modelo propone la llamada y el backend la ejecuta y valida.
- Pipelines de orquestacion en entornos con recursos limitados: al ser un modelo de 3B en BF16, puede desplegarse en GPU de consumo o en CPU con cuantizacion GGUF Q4_K_M, lo que lo hace adecuado para prototipos y despliegues en edge.
- Clasificacion y enrutado de intenciones hacia herramientas: la capacidad de omitir herramientas irrelevantes (81,90% en BFCL live irrelevance) permite usarlo como primer filtro para decidir si una peticion requiere invocar una herramienta o no.
- Evaluacion y desarrollo de frameworks de tool calling: el modelo sirve como banco de pruebas para validar parsers de `<tool_call>`/`<tool_response>` y plantillas de chat en pipelines propios.
- Generacion de llamadas en entornos de investigacion: util para experimentar con fine-tuning de modelos pequenos en tareas de function calling y comparar frente a modelos mayores.
- Automatizacion de consultas estructuradas: en escenarios donde el usuario formula preguntas en lenguaje natural sobre datos accesibles mediante API, el modelo traduce la pregunta a una llamada con parametros (por ejemplo, codigos de trabajo o identificadores), siempre con validacion posterior de argumentos.

## Benchmarks y rendimiento

Resultados declarados por el autor (autoevaluacion Sentovara, no verificados) sobre BFCL v4:

| BFCL v4 | v3 | v4 | v4.1 |
|---|---:|---:|---:|
| Multi-turn | 149/800 (18,63%) | 168/800 (21,00%) | 186/800 (23,25%) |
| Live single-turn AST | 64,77% | 65,43% | 65,51% |
| Non-live single-turn AST | 82,52% | 83,46% | 81,42% |
| Correctly skipped tools, live | 664/884 (75,11%) | 639/884 (72,29%) | 724/884 (81,90%) |
| Correctly skipped tools, non-live | no disponible | no disponible | 77,08% |

Notas del autor: de los 614 fallos en multi-turno, 326 terminaron en un estado incorrecto y 69 alcanzaron el limite de pasos. En la seccion de parametros faltantes solo se completaron 36 de 200 casos. El modelo gano 37 casos multi-turno respecto a v3, pero perdio 1,10 puntos porcentuales en AST single-turn no-live.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,2 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 7 y 8 GB para secuencias cortas.
- VRAM estimada en GGUF Q8_0: aproximadamente 3,3-4 GB; en Q4_K_M: aproximadamente 2-2,5 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas en BF16 (RTX 3070/4060 Ti 8 GB en adelante); A100, H100 o L40S para despliegues con concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas en BF16 y en tarjetas de 4-6 GB con cuantizacion Q4_K_M.
- Opciones de despliegue: transformers (referencia del autor), llama.cpp y Ollama mediante los GGUF Q4_K_M/Q8_0, vLLM y TGI para servidores (compatibilidad no verificada en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel-3Bv4.1 | ~3,08B | no disponible | Function calling / tool use (ingles) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| SmolLM3-3B (base) | ~3B | no disponible | Modelo generalista con modo razonamiento | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | ~3B | no disponible | Generalista, multilingue, tool use | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre Sentinel-3Bv4.1 y estos modelos en la informacion proporcionada; los unicos resultados publicados son los de BFCL v4 del propio autor.

## Limitaciones y advertencias

- Multi-turno muy debil: solo 186 de 800 casos BFCL completos (23,25%); el autor recomienda validar argumentos, comprobar resultados de herramientas y exigir confirmacion en acciones con consecuencias.
- Parametros faltantes: solo 36 de 200 casos completados; el modelo tiende a asumir valores en lugar de preguntar.
- Riesgo de estado incorrecto: 326 de los 614 fallos multi-turno terminaron en estado erroneo, lo que puede invalidar acciones posteriores.
- Solo ingles: no hay soporte multilingue documentado.
- Alucinacion en llamadas: puede proponer nombres de herramienta o argumentos no validos; es obligatorio validar contra el esquema de funciones permitidas.
- Requiere limite de llamadas repetidas para evitar bucles (69 fallos por limite de pasos).
- Resultados de benchmarks no verificados (autoevaluacion del autor, campo `verified: false`).
- Sin datos publicados sobre sesgos, contexto maximo ni comportamiento en dominios fuera de tool calling.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Sentinel-3Bv4.1
- Repositorio GGUF (Q4_K_M y Q8_0): https://huggingface.co/Sentovara/Sentinel-3Bv4.1-GGUF
- Version anterior v3: https://huggingface.co/Sentovara/Sentinel-3Bv3
- Evaluacion completa: https://huggingface.co/Sentovara/Sentinel-3Bv4.1/blob/main/EVALUATION.md
- Resultados por subtest (CSV): https://huggingface.co/Sentovara/Sentinel-3Bv4.1/resolve/main/bfcl.csv
- Resultados agregados (JSON): https://huggingface.co/Sentovara/Sentinel-3Bv4.1/resolve/main/results.json
- Checksums SHA-256: https://huggingface.co/Sentovara/Sentinel-3Bv4.1/blob/main/SHA256SUMS
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
