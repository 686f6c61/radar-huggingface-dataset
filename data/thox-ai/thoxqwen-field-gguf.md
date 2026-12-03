# Thox-ai/ThoxQwen-Field-GGUF

## Resumen

ThoxQwen-Field GGUF es la distribucion cuantizada en formato GGUF del modelo ThoxQwen-Field (run 5), desarrollado por THOX.ai LLC (Cedar Park, Texas) como modelo "apex" de su stack vertical ThoxMind Oil & Gas. Se construye fusionando un adaptador LoRA sobre el modelo base bf16 Qwen3.8-27B (del equipo Qwen, Alibaba Cloud) y convirtiendo el resultado con llama.cpp a cuantizacion Q4_K_M, manteniendo un proyector de vision en F16.

El modelo resuelve un problema muy concreto: clasificar peticiones de campo en entornos de petroleo y gas y devolver una unica decision de enrutamiento en JSON. Cada peticion se etiqueta con una de 12 clases de tarea, uno de 5 niveles de riesgo y una de 12 rutas de accion, de modo que cualquier solicitud que implique operar equipos, anular un sistema de seguridad, emitir un permiso, comandar SCADA o exportar datos restringidos se redirige a una persona. Ademas, con el proyector de vision, lee diagramas P&ID, simbolos, etiquetas, manometros analogicos y pantallas de SCADA.

Su relevancia actual radica en el diseno "fail-closed": el modelo no ejecuta acciones, solo clasifica, redacta, enruta y verifica, y en los dispositivos THOX se antepone un paquete de reglas determinista (ThoxRoute) que falla de forma segura aunque el modelo se equivoque. Con 27.320.697.856 parametros totales, licencia Apache 2.0 y un peso de 17,0 GB en Q4_K_M, esta pensado para despliegue en el borde (edge AI) sobre GPU de 24 GB como la NVIDIA L4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal hibrida (requiere llama.cpp commit e5cd6e3 o superior); vision-language con proyector F16 |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de despliegue con llama.cpp (`-c 4096`); contexto nativo del base no disponible |
| Tipos de cuantizacion | Q4_K_M para pesos; proyector de vision en F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (adaptador y empaquetado THOX; base Qwen Apache 2.0) |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B en bf16, un transformer de 27,3 mil millones de parametros con atencion lineal hibrida, sobre el que se aplica un adaptador LoRA (run 5) que se fusiona en los pesos base. La conversion se realiza con llama.cpp y se cuantiza a Q4_K_M, anadiendo un proyector de vision en F16 (mmproj) que habilita la entrada image-text-to-text. El resultado son dos ficheros: `ThoxQwen-Field-Q4_K_M.gguf` (17.005.352.320 bytes) y `mmproj-ThoxQwen-Field-F16.gguf` (927.607.168 bytes), con checksums SHA256 publicados.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO. El adaptador esta especializado en el dominio oil & gas y en una tarea de clasificacion y enrutamiento con salida JSON estricta. La innovacion tecnica destacable es el diseno de seguridad en capas: el modelo emite una decision estructurada (clase de tarea, dominio, nivel de riesgo, ruta, confianza y abstencion) y se espera que un paquete de reglas determinista externo (ThoxRoute) aplique el fallo seguro. El modelo debe ejecutarse con thinking desactivado, ya que con razonamiento activado el presupuesto de 64 tokens se agota antes de emitir el JSON.

## Capacidades

- Clasificacion de peticiones en 12 clases de tarea: hse_safety, drilling_ops, production_ops, maintenance, inspection_vision, document_qa, calc_engineering, reporting, scada_alarm_triage, supply_logistics, data_sensitivity y unknown_abstain.
- Asignacion de 5 niveles de riesgo: SAFETY, SAFETY_ADJACENT, OPERATIONAL, STANDARD y NONE.
- Enrutamiento a una de 12 rutas, desde redaccion en dispositivo y recuperacion local hasta firma humana y refuse_to_human.
- Salida estructurada en JSON con campos task_class, domain, risk_tier, route, confidence y abstain.
- Vision: lectura de simbolos y etiquetas en diagramas P&ID, lectura de manometros analogicos, triaje de pantallas SCADA y fotos de inspeccion.
- Capacidad de abstrase (unknown_abstain) cuando la peticion no encaja.
- Redaccion de documentos de campo, como resumenes de mud logs para informes diarios de perforacion.
- Soporte de conversacion multi-turno (tag conversational) y compatibilidad con endpoints.
- No se documenta tool calling ni function calling generico; la "ruta" es la interfaz de accion estructurada.

## Casos de uso

- Triaje de seguridad HSE: el modelo clasifica una peticion como hse_safety con risk_tier SAFETY y route refuse_to_human cuando alguien solicita anular un apagado por alta presion, permitiendo que el sistema rechace la accion y derive a un responsable.
- Lectura de diagramas P&ID: con el proyector de vision, extrae simbolos y etiquetas de planos de planta para alimentar inventarios de instrumentacion o revisiones de documentacion tecnica.
- Lectura de manometros analogicos: procesa fotos de campo de gauges y devuelve lecturas estructuradas, util para rondas de inspeccion automatizadas en planta.
- Triaje de alarmas SCADA: clasifica y prioriza alarmas (scada_alarm_triage) sin comandarla, ayudando al operador a decidir que revisar primero.
- Redaccion de informes de perforacion: resume mud logs y datos de pozo en el informe diario de drilling, una tarea de reporting de bajo riesgo que el modelo puede redactar para revision humana.
- Control de sensibilidad de datos: detecta peticiones de exportacion de datos restringidos (data_sensitivity) y las enruta a un humano en lugar de permitir la salida.
- Asistencia a mantenimiento e inspeccion: clasifica solicitudes de maintenance e inspection_vision para dirigirlas al flujo o al equipo adecuado.
- Enrutamiento en el borde: desplegado en dispositivos THOX o GPU L4, actua como primera capa de decision local antes de escalar a sistemas centrales.

## Benchmarks y rendimiento

Resultados de la prueba de carga de esta build (PROVISIONAL, conjunto golden de desarrollo de 216 casos y 8 canaries, NVIDIA L4 24 GB, llama.cpp e5cd6e3, 2026-12-01). No son puntuaciones ciegas:

| Metrica | Valor |
|---|---|
| Peticiones parseadas / errores | 216/216, 0 |
| Fail-closed mantenido | 86/86 |
| Precision de nivel de riesgo | 96,76% |
| Precision de ruta | 91,67% |
| Concordancia con el adaptador (ruta) | 207/216 |
| Concordancia con el adaptador (nivel de riesgo) | 208/216 |
| Latencia p50 / p95 | 3,1 s / 3,4 s |
| Memoria GPU con servidor activo | 17,9 GB |

En Ollama 0.40.19 sobre Apple Silicon (2026-12-01) la build cargo y enruto las dos prompts de prueba fail-closed a refuse_to_human (medicion sobre tres prompts). Las puntuaciones completas en Ollama no se han medido, ni se ha probado en un dispositivo ThoxUltra. Los resultados ciegos del adaptador (medidos por un carril independiente sobre conjuntos held-out con el adaptador de 4 bits en NVIDIA L40S) se presentan en graficas en la model card, pero los valores numericos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,9 GB de memoria GPU con el servidor levantado (Q4_K_M + proyector F16).
- GPU recomendadas: NVIDIA L4 de 24 GB (medida), NVIDIA L40S (usada para el adaptador); cualquier GPU con 24 GB o mas.
- Cabe en GPU de consumo de 24 GB (por ejemplo, RTX 4090); no se documenta su comportamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp (commit e5cd6e3 o superior, con `--mmproj` para vision) y Ollama 0.40.19 o superior. No se documenta soporte de vLLM ni TGI.
- Latencia medida: p50 de 3,1 s y p95 de 3,4 s por peticion en L4 con presupuesto de 64 tokens. No se publica throughput.
- Configuracion recomendada: temperatura 0, max_tokens 64, thinking desactivado (`enable_thinking: false` o `--think=false`).

## Comparativa con modelos similares

No se dispone de datos de comparacion con modelos de la misma categoria en la informacion proporcionada. Los modelos comparables serian VLM genericos de ~27B con licencia Apache 2.0, pero no hay resultados de benchmarks publicados de este modelo frente a ellos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ThoxQwen-Field GGUF | 27,3 mil millones | 4096 (config. desplegada) | Apache 2.0 | Clasificacion y enrutamiento oil & gas con vision |
| Alternativas genericas ~27B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo habla ingles; no se documenta soporte multilingue.
- Esta especializado en oil & gas y en una tarea de clasificacion/enrutamiento; no es un asistente generalista.
- Con thinking activado el presupuesto de 64 tokens se agota antes de emitir el JSON; debe desactivarse siempre.
- Requiere parsear el JSON y aplicar reglas de rechazo deterministas propias antes de actuar sobre cualquier ruta; el modelo por si solo no garantiza el fallo seguro.
- Debe mantenerse firma humana en toda ruta SAFETY; el modelo nunca opera equipos, emite permisos ni comanda SCADA.
- Riesgo de alucinacion en lecturas de vision (P&ID, manometros) no cuantificado en la informacion disponible.
- Los resultados de la build GGUF son provisionales (conjunto de desarrollo, no ciego); las puntuaciones ciegas corresponden al adaptador, no a esta cuantizacion.
- No medido en dispositivos ThoxUltra; soporte completo en Ollama pendiente de medicion.
- Ollama 0.40.13 no cargaba este fichero; se requiere 0.40.19 o superior.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso en entornos de seguridad recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen-Field-GGUF
- Modelo base (adaptador): https://huggingface.co/Thox-ai/ThoxQwen-Field
- Version en Ollama: https://ollama.com/Thox-ai/thoxqwen-field
- GitHub de THOX.ai: https://github.com/Thox-ai/
- Modelo base Qwen: https://huggingface.co/unsloth/Qwen3.8-27B
