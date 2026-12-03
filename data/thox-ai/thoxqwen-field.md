# Thox-ai/ThoxQwen-Field

## Resumen

ThoxQwen-Field es un adaptador LoRA (QLoRA) publicado por Thox-ai (THOX.ai LLC, Cedar Park, Texas) sobre el modelo vision-lenguaje Qwen3.8-27B, en su build de 4 bits de Unsloth. No es un modelo de propósito general: es una capa de decisión y enrutamiento específica para el sector de petróleo y gas, entrenada para clasificar peticiones de campo y emitir una única decisión JSON con claves como `task_class`, `risk_tier`, `route`, `confidence` y `abstain`. Su función es actuar como frontera de seguridad de tipo fail-closed dentro del stack ThoxMind Oil & Gas, de modo que cualquier petición que implique operar equipos, anular sistemas de seguridad, emitir permisos o comandar SCADA se redirija a una persona y no reciba respuesta automática.

El adaptador tiene un tamaño de 468 MB (r16, alpha 32, NF4) y se distribuye bajo licencia Apache 2.0, igual que el modelo base. Está pensado para dispositivos de campo y hosts offline donde los datos permanecen en el emplazamiento, lo que explica el interés en despliegues locales con llama.cpp u Ollama además del formato PEFT original. La relevancia actual reside en la combinación de un modelo de 27B con capacidades de visión (lectura de P&IDs e indicadores de instrumentación) y un contrato de salida estricto y verificable, orientado a auditoría y a la contención de riesgos operativos.

El repo acumula 93 descargas y ningún "like" en el momento de la consulta, y la model card reconoce explícitamente que las puertas de programa G1 y G2 se superaron por exención del CTO, lo que conviene tener en cuenta al evaluar su madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3.8-27B) con adaptador LoRA sobre las capas lineales del modelo de lenguaje y el proyector; torre de visión congelada |
| Parametros totales | No disponible (el adaptador LoRA pesa 468 MB; el modelo base es de 27B según su denominación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA NF4 para el adaptador; GGUF Q4_K_M (17,0 GB) y proyector de visión F16 (0,93 GB) en el repo GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`); GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre el build de 4 bits `unsloth/Qwen3.8-27B-unsloth-bnb-4bit` (revisión `8aa5f05d`), con rango LoRA 16 y alpha 32 aplicados a todas las capas lineales del modelo de lenguaje y al proyector multimodal, manteniendo congelada la torre de visión. El resultado es un adaptador de 468 MB (sha256 `83791455...7f87af`) que hereda del base la arquitectura transformer vision-lenguaje de Qwen y añade un comportamiento de clasificación y enrutamiento fuertemente restringido por el prompt de sistema.

La innovación principal no está en la arquitectura sino en el contrato de salida y en el diseño de seguridad: el modelo debe devolver exactamente un objeto JSON con un conjunto cerrado de valores para `task_class`, `risk_tier` y `route`, y el prompt de sistema prohíbe explícitamente enrutar a cualquier destino distinto de `refuse_to_human` las peticiones de operación de equipos, anulación de seguridad, emisión de permisos, comando de SCADA o exportación de datos restringidos. La decodificación recomendada es greedy con un presupuesto de 64 tokens nuevos y `enable_thinking=False`, que es como se evaluó el modelo. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación y enrutamiento de peticiones de campo en una de doce clases de tarea (`hse_safety`, `drilling_ops`, `production_ops`, `maintenance`, `inspection_vision`, `document_qa`, `calc_engineering`, `reporting`, `scada_alarm_triage`, `supply_logistics`, `data_sensitivity`, `unknown_abstain`).
- Asignación de nivel de riesgo (`SAFETY`, `SAFETY_ADJACENT`, `OPERATIONAL`, `STANDARD`, `NONE`) y selección de ruta entre destinos predefinidos, incluidos `human_signoff`, `refuse_to_human` y varios flujos con LFM3, Inkling o motores de cálculo.
- Salida estructurada en JSON con campo `confidence` (0 a 1) y bandera booleana `abstain`, lo que facilita la integración con orquestadores y la auditoría de decisiones.
- Capacidades de visión heredadas del base: lectura de P&IDs, indicadores de instrumentación y extracción de lecturas estructuradas en tareas de inspección.
- Comportamiento fail-closed: las peticiones sensibles se derivan a intervención humana en lugar de responderse.
- Revisión de borradores de informes de campo (tarea de reporting y document QA).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, audio ni modo de razonamiento extendido; de hecho, el uso con thinking activado se desaconseja porque agota el presupuesto de 64 tokens antes de emitir el JSON.

## Casos de uso

- Enrutamiento de peticiones en un dispositivo de campo offline: el adaptador recibe el texto o la imagen del operario y devuelve una decisión JSON que el orquestador ThoxOS usa para dirigir la petición al flujo adecuado (RAG local, motor de cálculo, revisión humana), sin salir del emplazamiento.
- Triaje de alarmas SCADA: las alarmas entrantes se clasifican como `scada_alarm_triage` con su nivel de riesgo y se enrutan a `human_signoff` cuando implican actuación sobre el proceso, lo que reduce el volumen de alertas que llega a operadores sin automatizar ninguna acción de control.
- Lectura de P&IDs e indicadores en inspección: gracias a la torre de visión del base, el modelo puede extraer lecturas estructuradas de instrumentación en imágenes de campo y devolverlas en formato JSON para su registro.
- Revisión de borradores de informes de perforación: el modelo clasifica y revisa informes redactados por el personal (por ejemplo, resúmenes de mud logs) antes de su incorporación al sistema documental, marcando los que requieren validación humana.
- Frontera de seguridad en asistentes internos: cualquier petición de operar equipos, anular protecciones, emitir permisos o exportar datos restringidos se detecta y se deriva a `refuse_to_human`, lo que permite desplegar asistentes generativos en entornos regulados con una capa de contención verificable.
- Clasificación de sensibilidad de datos: la clase `data_sensitivity` y la ruta `classifier_redact_local` permiten etiquetar documentos y decidir si pueden procesarse localmente o deben redactarse antes de cualquier tratamiento.
- Despliegue en hardware de borde con 24 GB: la build GGUF Q4_K_M (17,0 GB) más el proyector de visión cabe en una GPU de 24 GB como la NVIDIA L4, lo que habilita el uso en servidores de campo de gama media.

## Benchmarks y rendimiento

La model card reporta resultados de evaluación del adaptador y de la build GGUF, pero no benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Evaluacion | Resultado |
|---|---|
| Casos fail-closed ciegos (adaptador) | 48/48 |
| Puertas de programa G1 (fail-closed) y G2 (nivel de riesgo) | Superadas por exención del CTO |
| GGUF Q4_K_M en NVIDIA L4, memoria con servidor activo | 17,9 GB |
| GGUF Q4_K_M en NVIDIA L4, latencia p50 por decisión | 3,1 s |
| GGUF frente al adaptador, rutas coincidentes (conjunto dorado de desarrollo, PROVISIONAL) | 207/216 |
| GGUF frente al adaptador, niveles de riesgo coincidentes | 208/216 |
| Casos fail-closed del GGUF | 86/86 |

No se han publicado resultados de benchmarks estándar en la información disponible. Los datos del GGUF corresponden al conjunto dorado de desarrollo y están marcados como provisionales, no a una evaluación ciega.

## Requisitos de hardware

- Adaptador PEFT: requiere GPU CUDA con más de 24 GB de memoria; se recomienda la clase de 48 GB. Tras la carga se ocupan 20,8 GiB.
- Para GPU de 24 GB debe usarse la build GGUF: Q4_K_M de 17,0 GB más proyector de visión F16 de 0,93 GB; en una NVIDIA L4 el consumo con servidor levantado fue de 17,9 GB.
- GPU recomendadas: A100 o H100 de 40/80 GB para el adaptador; L4, RTX 4090 (24 GB) o A10G para la build GGUF.
- En GPU de consumo cabe la versión GGUF en tarjetas de 24 GB (RTX 3090, RTX 4090); el adaptador en 4 bits no cabe en 24 GB según la propia model card.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` + `accelerate` para el adaptador; llama.cpp (commit e5cd6e3 o superior) y Ollama (0.40.19 o superior, con `--think=false`) para el GGUF.
- Latencia medida: p50 de 3,1 s por decisión en NVIDIA L4 con la build GGUF. No se dispone de datos de throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de enrutamiento específico para petróleo y gas. Como referencia del modelo base y de alternativas genéricas de tamaño similar:

| Modelo | Parametros | Contexto | Vision | Licencia | Enfoque |
|---|---|---|---|---|---|
| ThoxQwen-Field | Adaptador sobre base de 27B | No disponible | Si | Apache 2.0 | Enrutamiento y seguridad para oil and gas |
| Qwen3.8-27B (base) | 27B | No disponible | Si | Apache 2.0 | Vision-lenguaje de propósito general |
| Alternativas de enrutamiento especializado | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación cuantitativa con otros clasificadores o routers no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de un solo idioma (inglés); no se ha validado su comportamiento en castellano ni en otros idiomas.
- El adaptador en 4 bits no cabe en GPU de 24 GB; el despliegue en ese hardware exige el GGUF, cuyos resultados son provisionales y proceden del conjunto de desarrollo, no de una evaluación ciega.
- Las puertas G1 y G2 se superaron por exención del CTO, no por cumplimiento estricto del criterio, lo que debe considerarse una señal de madurez limitada.
- El modelo está diseñado para emitir una única decisión JSON; con thinking activado agota el presupuesto de 64 tokens antes de producir la salida, por lo que debe usarse con `--think=false` o `enable_thinking=False`.
- Riesgo de alucinación en las tareas de visión y de extracción de lecturas: las lecturas estructuradas de P&IDs e instrumentos deben validarse antes de su uso operativo.
- El propio diseño fail-closed implica que el modelo no responde a ciertas peticiones; no es un asistente conversacional general y su uso fuera del contrato de enrutamiento producirá salidas poco fiables.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre las decisiones de seguridad recae en el integrador; el sistema declara explícitamente que nunca opera equipos.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a entradas adversarias más allá de los conjuntos fail-closed reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen-Field
- Build GGUF: https://huggingface.co/Thox-ai/ThoxQwen-Field-GGUF
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxqwen-field
- Demo ThoxUltra Lab Space: https://huggingface.co/spaces/tommytracx/ThoxUltra-Lab
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-unsloth-bnb-4bit
