# nikkuisgoodboy/webhands-gptoss-20b

## Resumen

WebHands es un ajuste fino de `openai/gpt-oss-20b` orientado a la operación de sitios web desde texto, sin capturas de pantalla. El modelo lee la tarea, el historial de pasos previos y la página representada como árbol de accesibilidad, genera un razonamiento breve y emite una única acción de BrowserGym (`click`, `fill`, `select_option`, `press`, `scroll`, `goto`, `send_msg_to_user`, entre otras). Lo desarrolla el usuario nikkuisgoodboy en el marco de la competición White Circle Halo (pista de post-entrenamiento `ft-gpt-oss`).

El modelo parte de la arquitectura gpt-oss de OpenAI (transformer con mezcla de expertos, 20.914.757.184 parámetros totales según los pesos en safetensors) y se post-entrena mediante SFT con LoRA (r=32, alpha=64) sobre atención y capas de expertos agrupados, manteniendo el router congelado. El resultado es un agente web de propósito específico que mejora de forma notable la tasa de éxito en tareas de navegación simulada frente al modelo base, a costa de un ligero descenso en benchmarks de conocimiento general.

Su relevancia actual reside en que demuestra que un ajuste LoRA relativamente económico (una época, una H200) sobre un modelo abierto de 20B puede convertir un LLM generalista en un agente de navegación competitivo, con un formato de llamada a herramientas estructurado (Harmony) y sin dependencia de modelos propietarios. La licencia Apache-2.0 facilita su reutilización comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (gpt-oss), ajuste LoRA sobre atención y capas de expertos agrupados |
| Parámetros totales | 20.914.757.184 |
| Parámetros activos | no disponible (el modelo base gpt-oss-20b es MoE, pero la model card no detalla el reparto activo) |
| Longitud de contexto | 8.192 tokens de longitud máxima de entrenamiento (contexto nativo del base no especificado en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (nueve shards raíz fusionados en step 380) más directorio de adaptador LoRA nativo Halo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gpt-oss de OpenAI: un transformer con mezcla de expertos que emplea attention sinks (mantenidos activos durante el ajuste con `reset_sinks: false` y flex attention). El post-entrenamiento se realiza con Halo, un esquema de SFT con LoRA de rango 32 y alpha 64 aplicado sobre las capas de atención y las capas de expertos agrupados, dejando el router congelado. La configuración de entrenamiento usa learning rate 1e-4 con decaimiento coseno, acumulación de gradiente 32, longitud máxima 8.192 y una única GPU H200 en Hugging Face Jobs, durante aproximadamente una época (checkpoint step 380).

Los datos provienen del dataset `nikkuisgoodboy/webhands-phase1`, con 12.146 filas: 11.254 pasos de agente web sobre 295 sitios web más 892 filas de habilidades generales, con el razonamiento de cada paso verificado por un juez. El formato de interacción es Harmony: el canal de análisis transporta el razonamiento y a continuación se emite una única llamada a herramienta. El prompt sigue el esquema de `webhands/webfmt.py`: system prompt con 15 esquemas de herramientas y un mensaje de usuario compuesto por `GOAL / HISTORY / PAGE`.

## Capacidades

- Generación de acciones de navegación web estructuradas sobre árbol de accesibilidad: `click`, `fill`, `select_option`, `press`, `scroll`, `goto`, `send_msg_to_user` y otras hasta 15 herramientas definidas.
- Razonamiento de un paso antes de actuar, emitido en el canal de análisis del formato Harmony.
- Tool calling / function calling con parser dedicado (`gpt_oss_text`) en vLLM.
- Ejecución de tareas multi-paso con historial de acciones previas en el contexto.
- Comprensión de páginas renderizadas como árbol de accesibilidad por BrowserGym (sin visión).
- Conservación de habilidades generales del modelo base: matemáticas (GSM8K) y conocimiento (MMLU-Pro) apenas degradados.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Automatización de flujos de formularios web: el modelo rellena campos, selecciona opciones y envía formularios leyendo el árbol de accesibilidad, adecuado para tareas repetitivas de back-office con estructura HTML estable.
- Testing end-to-end de aplicaciones web: puede integrarse en pipelines de CI/CD para ejecutar guiones de navegación sobre entornos de staging y detectar regresiones funcionales sin escribir selectores manuales.
- Extracción de información de portales: navegar hasta páginas concretas mediante `goto` y `click` y reportar resultados al usuario con `send_msg_to_user`, útil para tareas de scraping guiado por objetivos.
- Asistencia a usuarios en portales internos: un agente que interpreta el objetivo en lenguaje natural y opera la interfaz en nombre del usuario, con el historial de pasos como traza auditable.
- Evaluación y benchmarking de agentes web: sirve como referencia reproducible sobre BrowserGym, MiniWoB++ y Mind2Web para comparar estrategias de post-entrenamiento.
- Investigación en agentes de computer-use basados en texto: base para experimentos de SFT con LoRA sobre modelos MoE abiertos, dado su bajo coste de entrenamiento (una H200, una época).
- Automatización de tareas de consulta en sitios de práctica simulados (CareBook, MedMart): aunque el rendimiento en tareas nuevas simuladas es bajo (0/160 episodios en el checkpoint publicado), el modelo es útil como punto de partida para ampliar datos.

## Benchmarks y rendimiento

Resultados publicados en la model card (medias de tres semillas; el modelo base y el step 380 se ejecutaron en el mismo job H200):

| Métrica | Base | WebHands (step 380) |
|---|---:|---:|
| Tareas en sitio de práctica (simulado, 73 tareas) | 60,27 | 86,30 |
| Tareas de práctica reservadas (12 tareas, dos flujos) | 44,47 | 94,47 |
| Mind2Web next-step, cross-task | 16,00 | 35,67 |
| Mind2Web next-step, cross-website | 15,67 | 30,37 |
| Mind2Web next-step, cross-domain | 22,23 | 42,03 |
| MiniWoB++ completion | 34,57 | 34,77 |
| Sin acción válida tras reintento (menor es mejor) | 0,53 | 0,05 |
| Errores de entorno MiniWoB++ por paso (menor es mejor) | 5,37 | 13,93 |
| GSM8K test accuracy | 96,00 | 95,33 |
| MMLU-Pro test accuracy | 71,47 | 70,40 |

En 80 tareas nuevas simuladas de CareBook y MedMart con dos semillas, el base resolvió 1/160 episodios y el step 380 resolvió 0/160. En pruebas de solo lectura sobre sitios en vivo, el base resolvió 24/30 y el step 380, 25/30.

## Requisitos de hardware

- VRAM estimada: con 20.914.757.184 parámetros, en bf16/fp16 se requieren aproximadamente 42 GB de pesos, más overhead de activaciones y caché KV; el repo ocupa 42,7 GB. En cuantización de 8 bits bajaría a unos 21 GB y en 4 bits a unos 11 GB, aunque la model card no publica recetas de cuantización.
- GPU recomendadas: H200 (usada en entrenamiento), A100 80 GB y H100 80 GB para bf16 sin cuantizar; en consumer GPU solo cabría con cuantización agresiva (por ejemplo, RTX 4090 de 24 GB en 4 bits, con margen ajustado).
- Despliegue: la model card indica servir con la imagen vLLM de Halo, plantilla de chat `jinja-templates/gpt-oss/gpt-oss-harmony.jinja`, `--enable-auto-tool-choice`, plugin de parser de herramientas `gpt_oss_text` y parser de razonamiento `openai_gptoss`. No se documentan opciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebHands (este) | 20,9B | 8.192 (entrenamiento) | Agente web textual (BrowserGym) | Apache-2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | 20,9B | no disponible | LLM generalista MoE | Apache-2.0 | Hugging Face |
| Alternativas de agente web de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más fiable es contra su propio modelo base, con las diferencias de rendimiento recogidas en la tabla de benchmarks: mejora sustancial en tareas de navegación (por ejemplo, de 16,00 a 35,67 en Mind2Web cross-task) y degradación mínima en GSM8K y MMLU-Pro. No se dispone de datos de otros agentes web comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés y solo texto: no procesa capturas de pantalla; las páginas deben llegar como árbol de accesibilidad tal como las renderiza BrowserGym.
- El modelo actúa sobre lo que muestra la página, incluido texto no confiable: no incorpora capa de seguridad (confirmación antes de pagos, ignorar instrucciones embebidas en la página); el autor la planifica para una fase posterior.
- Los datos de entrenamiento de sitios reales provienen de capturas de 2023-2025, por lo que la interfaz de sitios actualizados puede diferir.
- Riesgo de alucinación en el razonamiento intermedio y en la selección de acciones; la tasa de "sin acción válida tras reintento" es baja (0,05) pero no nula.
- El rendimiento en tareas nuevas simuladas fuera de la distribución de entrenamiento es muy bajo (0/160 episodios en CareBook y MedMart), lo que indica poca generalización a flujos no vistos.
- Mayor tasa de errores de entorno en MiniWoB++ (13,93 frente a 5,37 del base), lo que puede requerir gestión de reintentos en producción.
- Licencia Apache-2.0 permite uso comercial, pero las fuentes de datos y sus licencias se detallan en el NOTICE del dataset; conviene revisarlas antes de un despliegue comercial.
- El checkpoint publicado corresponde al step 380 (aproximadamente una época); no se documenta una selección exhaustiva de checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikkuisgoodboy/webhands-gptoss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/nikkuisgoodboy/webhands-phase1
- Informe de la competición y repeticiones de tareas: https://huggingface.co/spaces/nikkuisgoodboy/webhands-report
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
