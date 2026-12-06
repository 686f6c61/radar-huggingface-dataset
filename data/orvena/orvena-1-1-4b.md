# Orvena/Orvena-1.1-4B

## Resumen

Orvena 1.1 4B es un modelo de lenguaje y vision de 4.660 millones de parametros desarrollado por Orvena, un asistente privado que se ejecuta en iPhone. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen3.5-4B de Alibaba, orientado especificamente a la ejecucion de tareas de agente en dispositivos moviles: lectura de calendario, creacion de alarmas y recordatorios, busqueda de lugares y rutas, busqueda web y operacion con servicios externos conectados mediante el protocolo MCP (Notion, Todoist, Airtable, Gmail).

El modelo emplea la arquitectura hibrida de su base Qwen3.5-4B, que combina 24 capas Gated DeltaNet con 8 capas de atencion completa, ademas de un codificador de vision. Se distribuye bajo licencia Apache 2.0 y soporta 30 idiomas, incluido el castellano. Una de sus caracteristicas diferenciales es que opera sin paso de razonamiento separado (thinking off por defecto), lo que reduce la latencia en un entorno movil, y que incorpora una cabeza de prediccion multi-token (multi-token prediction) reentrenada para acelerar la decodificacion especulativa.

Su relevancia actual radica en que demuestra un flujo de entrenamiento completo para agentes de dispositivo: imitacion supervisada de un profesor mayor (Orvena 4B) seguida de una etapa de aprendizaje por refuerzo con gradiente de politica relativo a grupo (GRPO) directamente en el bucle de agente real, con recompensas por completar tareas en pocos pasos y penalizaciones por llamadas repetidas o erroneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet + 8 capas de atencion completa, con codificador de vision |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (pesos publicados); build MLX de 4 bits disponible en repositorio separado |
| Idiomas soportados | 30: bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); MLX 4-bit en repositorio aparte |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de Qwen3.5-4B: 24 capas Gated DeltaNet (un mecanismo de atencion lineal recurrente) combinadas con 8 capas de atencion completa, mas un codificador de vision que habilita la modalidad image-text-to-text. Sobre esta base se entreno un adaptador LoRA de rango 16 y alpha 320 aplicado a las 248 capas lineales del modelo de lenguaje, en dos etapas, que posteriormente se fusiono en los pesos publicados.

La primera etapa fue de imitacion supervisada: Orvena 4B ejecuto 4.806 escenarios de entrenamiento ocho veces cada uno sobre un iPhone simulado que expone el catalogo real de herramientas de Orvena y servidores MCP con las listas de herramientas de doce servicios. Se conservo el intento mas corto que superaba todas las comprobaciones sin llamadas repetidas ni rechazos, lo que produjo 4.005 ejecuciones propias del modelo y 386 procedentes de los datos de entrenamiento de Orvena 4B. Se anadieron 3.822 respuestas generales del modelo base para preservar el seguimiento de instrucciones de formato y la resolucion de problemas matematicos multilingues: prompts estilo IFEval de argilla/ifeval-like-data, problemas de GSM8K traducidos a 35 idiomas y prompts del dataset Aya. La segunda etapa aplico GRPO en el bucle de agente real durante 100 iteraciones (mas 25 adicionales con preguntas web cuya respuesta esta en la pagina), con recompensa de 1 por superar las comprobaciones del escenario y penalizaciones por cada ronda extra de herramientas, llamada repetida o llamada fallida. Todo el entrenamiento se realizo con thinking desactivado. La cabeza de prediccion multi-token se reentreno sobre las propias salidas del modelo y acepta el 93,5 % de sus tokens propuestos en 400 rondas reservadas (93,0 % para la cabeza del modelo base y 93,3 % para la de Orvena 4B).

## Capacidades

- Generacion de texto conversacional multi-turno en 30 idiomas, con respuestas sin paso de razonamiento separado por defecto (se puede activar con `enable_thinking=True`).
- Comprension de imagenes (pipeline image-text-to-text) mediante el codificador de vision heredado de Qwen3.5-4B.
- Tool calling y function calling: invocacion del catalogo de herramientas del asistente con argumentos estructurados.
- Integracion con servidores MCP de servicios externos (Notion, Todoist, Airtable, Gmail, entre otros).
- Razonamiento multi-paso y comportamiento de agente: planificacion de secuencias de llamadas a herramientas hasta completar la tarea.
- Gestion de solicitudes incompletas: pide aclaracion cuando falta un detalle en lugar de actuar con informacion insuficiente.
- Abstenccion controlada: no invoca herramientas cuando ninguna encaja con la peticion.
- Busqueda web con apertura de paginas solo cuando los resultados de busqueda no contienen la respuesta.
- Tareas de dispositivo: lectura de calendario, creacion de alarmas y recordatorios, busqueda de lugares y calculo de tiempos de desplazamiento.
- Seguimiento de instrucciones de formato (estilo IFEval) y resolucion de problemas matematicos (GSM8K) en multiples idiomas.
- Decodificacion especulativa mediante cabeza de prediccion multi-token reentrenada.

## Casos de uso

- Asistente personal en iPhone: el modelo gestiona de forma nativa calendario, alarmas, recordatorios y rutas dentro de la aplicacion Orvena, con pesos bf16 o la build MLX 4-bit disenada para descarga en el dispositivo.
- Atencion al cliente con integracion MCP: conectado a servidores MCP de CRM o helpdesk, el modelo puede consultar tickets, actualizar registros y responder al usuario en su idioma, pidiendo aclaracion cuando la peticion es ambigua.
- Automatizacion de productividad personal: integracion con Notion, Todoist y Airtable para crear tareas, actualizar bases de datos y consultar estados, aprovechando el entrenamiento especifico en estas herramientas.
- Gestion de correo asistida: conexion a Gmail via MCP para buscar mensajes, resumir hilos y redactar respuestas, con la capacidad de abstenerse cuando la peticion no requiere ninguna herramienta.
- Agente de busqueda web con verificacion: el modelo busca en la web y solo abre paginas cuando los fragmentos de busqueda no bastan, lo que reduce llamadas innecesarias en pipelines de investigacion ligera.
- Despliegue en dispositivos de borde (edge): con ~4,66 mil millones de parametros en bf16 o 4 bits MLX, es viable en hardware movil y en GPUs de consumo, adecuado para asistentes privados que no envian datos a la nube.
- Procesamiento multimodal de capturas: al aceptar entrada de imagen y texto, puede interpretar capturas de pantalla o fotos como parte de una solicitud de agente (por ejemplo, extraer datos de una imagen para crear un recordatorio).
- Evaluacion de pipelines de agentes: el banco Orvena Bench (547 escenarios en 30 idiomas) y el catalogo de herramientas publicados permiten reproducir la evaluacion en entornos propios.

## Benchmarks y rendimiento

La model card describe la existencia de resultados comparativos en el informe tecnico y en el banco Orvena Bench (547 escenarios reservados en 30 idiomas, ejecutados en el bucle de agente de Orvena sobre datos de telefono simulados y servidores MCP), con comparaciones frente a Nemotron 3.5 Bolt-E4B, Granite 4.2 3B, MiniCPM5-2B, Gemma 4 E4B y LFM2.5-2.6B servidos en vLLM 0.33.0 sobre una NVIDIA H100. Sin embargo, los valores numericos concretos de esos benchmarks no estan incluidos en la informacion proporcionada.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 9,3 GB solo para pesos (el repositorio ocupa 9,3 GB), mas overhead de activaciones y cache KV; en cuantizacion 4-bit (build MLX), el peso se reduce a unos 2,3-2,5 GB.
- GPU recomendadas: NVIDIA H100 o A100 para servicio a plena precision con vLLM (configuracion usada en la evaluacion del autor); GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB) pueden alojar la version bf16 con margen.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y similares con 16-24 GB de VRAM en bf16; en GPUs de 8-12 GB es preferible la cuantizacion 4-bit.
- Despliegue en movil: la build MLX 4-bit (Orvena/Orvena-1.1-4B-MLX-4bit) esta pensada para ejecutarse en iPhone dentro de la aplicacion Orvena.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en la evaluacion del autor), MLX para Apple Silicon; no se confirma soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles como cifras absolutas; la model card indica que la ausencia de paso de razonamiento y la cabeza de prediccion multi-token (93,5 % de aceptacion de tokens propuestos) estan disenadas para reducir la latencia en movil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Orvena 1.1 4B | ~4,66 B | No disponible | Apache 2.0 | Agente movil con MCP, vision, sin thinking por defecto | Hugging Face (bf16 y MLX 4-bit) |
| Orvena 4B | No disponible | No disponible | No disponible | Predecesor, mismo dominio de agente | Hugging Face |
| Qwen3.5-4B (base) | ~4 B (no confirmado) | No disponible | No disponible | Modelo generalista con vision | Hugging Face |
| Nemotron 3.5 Bolt-E4B | No disponible | No disponible | No disponible | Agente; thinking on por defecto | No disponible |
| Granite 4.2 3B | ~3 B (por nombre) | No disponible | No disponible | Generalista; thinking on por defecto | No disponible |
| MiniCPM5-2B | ~2 B (por nombre) | No disponible | No disponible | Generalista; thinking on por defecto | No disponible |
| Gemma 4 E4B | No disponible | No disponible | No disponible | Generalista; thinking off por defecto | No disponible |
| LFM2.5-2.6B | ~2,6 B (por nombre) | No disponible | No disponible | Generalista; siempre thinking | No disponible |

Los datos de rendimiento comparativo entre estos modelos existen en el informe tecnico del autor, pero sus cifras no estan incluidas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en el dominio de agente de Orvena (calendario, alarmas, rutas, MCP); su rendimiento en tareas generales fuera de ese dominio puede ser inferior al de su base Qwen3.5-4B, aunque se anadieron 3.822 respuestas generales para mitigarlo.
- Riesgo de alucinacion en llamadas a herramientas: aunque el entrenamiento con recompensas penaliza llamadas erroneas, el modelo puede invocar herramientas con argumentos incorrectos o inventar parametros en escenarios no vistos.
- El entrenamiento se realizo integramente con thinking desactivado; activar `enable_thinking=True` puede degradar el comportamiento respecto al que se obtuvo en la etapa de refuerzo.
- La cobertura linguistica declarada es de 30 idiomas, pero no se especifica el volumen de datos por idioma; el castellano esta soportado, aunque la calidad relativa frente al ingles no esta cuantificada en la informacion disponible.
- La longitud de contexto no se documenta en la informacion proporcionada, lo que impide garantizar conversaciones o documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y las condiciones del modelo base Qwen3.5-4B.
- El numero de descargas (84) y likes (2) es bajo, por lo que la validacion por parte de la comunidad es limitada.
- La evaluacion se realizo sobre un iPhone simulado y servidores MCP simulados con las listas de herramientas reales; el comportamiento en produccion con APIs reales puede diferir.
- El modelo depende del ecosistema de herramientas de Orvena para su caso de uso principal; fuera de ese catalogo, su ventaja frente a modelos generalistas se reduce.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Orvena/Orvena-1.1-4B
- Build MLX 4-bit: https://huggingface.co/Orvena/Orvena-1.1-4B-MLX-4bit
- Modelo predecesor Orvena 4B: https://huggingface.co/Orvena/Orvena-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe tecnico: Orvena-1.1-4B-technical-report.pdf (en el repositorio del modelo)
- Dataset de evaluacion Orvena Bench: https://huggingface.co/datasets/Orvena/orvena-bench
- Dataset argilla/ifeval-like-data: https://huggingface.co/datasets/argilla/ifeval-like-data
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Aplicacion Orvena: https://orvena.app
- Licencia: https://huggingface.co/Orvena/Orvena-1.1-4B/blob/main/LICENSE
