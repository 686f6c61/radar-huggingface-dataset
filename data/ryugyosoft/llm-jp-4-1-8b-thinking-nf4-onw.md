# ryugyosoft/llm-jp-4.1-8b-thinking-nf4-onw

## Resumen

`ryugyosoft/llm-jp-4.1-8b-thinking-nf4-onw` es una conversion cuantizada del modelo de razonamiento `llm-jp/llm-jp-4.1-8b-thinking`, desarrollado por LLM-jp (Instituto Nacional de Informatica de Japon, NII). Se trata de un transformer de tipo Llama de 8.000 millones de parametros, entrenado desde cero con foco en japones e ingles, que emite razonamiento interno en formato harmony antes de responder y soporta uso de herramientas (tool calling).

La particularidad de esta version es que esta empaquetada para el motor **onw** ("Ore no NPU ga konna ni ugoku wake nai", un runtime de inferencia sobre NPU de Intel). Los pesos se almacenan en NF4 por canal (NormalFloat4, 16 niveles alineados con una distribucion normal, una escala por fila) para la mayoria de proyecciones, con INT8 por canal en `q/k/v_proj` y `down_proj`, lo que reduce el error frente a la version INT4 del mismo autor e incrementa la velocidad en la NPU.

Es relevante porque permite ejecutar un 8B de razonamiento en japones sobre hardware consumer con NPU Intel (Lunar Lake y posteriores), sin GPU dedicada, con velocidades medidas de ~14-15 tok/s en generacion y ~170 tok/s de preprocesado de prompt en Panther Lake. Ademas incluye un modelo borrador EAGLE-3 para decodificacion especulativa que eleva el rendimiento a 20-27 tok/s sin alterar las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, 32 capas, con modo de razonamiento (formato harmony) |
| Parametros totales | ~8.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el autor cita pruebas con prompts de hasta 4.800 tokens en tareas de resumen) |
| Tipos de cuantizacion | NF4 por canal (o_proj, gate_proj, up_proj), INT8 por canal (q/k/v_proj, down_proj, capa de salida), INT4 para embeddings; el borrador EAGLE-3 va en NF4 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafo estatico para onw (segmentos `seg*.bin`, `seg*_S2.xml` y `seg*_S4.xml`, y artefactos `eagle3.*`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `llm-jp/llm-jp-4.1-8b-thinking` es un transformer de arquitectura tipo Llama con 32 capas y ~8B de parametros, entrenado por LLM-jp desde cero principalmente sobre japones e ingles. En esta version para onw las 32 capas se agrupan en 4 segmentos de 8 capas mas un segmento de salida, y se compilan como grafos estaticos de dos variantes: 2 tokens (usado para generacion en Lunar Lake y posteriores) y 64 tokens (para preprocesado de prompt). El modelo razona en el espacio de tokens (modo "thinking") siguiendo el formato harmony antes de dar una respuesta final y admite llamadas a herramientas estructuradas.

El autor no ha realizado entrenamiento adicional: los pesos son una re-cuantizacion del modelo original. En una revision posterior (2026-12-26) los pesos de 4 bits se regeneraron con **GPTQ**, usando textos de calibracion para compensar el error de redondeo en columnas posteriores. El repositorio incorpora ademas el modelo borrador EAGLE-3 (`llm-jp/llm-jp-4.1-8b-thinking-eagle3`, ~490M parametros, 1 capa de atencion) convertido para onw; predice los 3 siguientes tokens a partir de las capas 2, 16 y 29 del modelo principal, y el modelo principal verifica esos 4 tokens de una vez en un grafo `S4`. El autor afirma que la verificacion sin fusion produce respuestas identicas bit a bit a la generacion sin especulacion.

## Capacidades

- Generacion de texto conversacional en japones e ingles con pipeline `text-generation`.
- Razonamiento explicito en "modo thinking": el modelo produce cadenas de razonamiento en formato harmony antes de responder.
- Uso de herramientas y function calling (etiquetas `tool-use` y `agent`).
- Flujos de agente con multiples pasos (multi-step reasoning).
- Resumen y analisis de documentos largos de hasta varios miles de tokens (se han medido pruebas con 1.600 y 4.800 tokens).
- Generacion de codigo y respuestas tecnicas (los tests citan generacion de codigo con velocidades superiores a las de texto general).
- Decodificacion especulativa opcional con EAGLE-3 (activa por defecto en NPU 3720/4000/5010 en onw 3.10.0+, desactivable con `ONW_EAGLE=0`).
- Ejecucion sobre NPU de Intel (Lunar Lake / NPU 4000 y Panther Lake / NPU 5010); no funciona en Meteor Lake ni Arrow Lake (NPU 3720), para las cuales existe la version INT4.

## Casos de uso

- **Asistente local en japones en portatiles con NPU**: un desarrollador o equipo que trabaja en japones puede desplegar un asistente con razonamiento y tool calling sobre un portatil con Lunar Lake o Panther Lake, sin GPU dedicada, con un consumo de ~12 W y ~1,2 J por token medidos en Panther Lake.
- **Agentes de automatizacion con herramientas**: el modelo soporta function calling y razonamiento en varios pasos, por lo que puede orquestar consultas a APIs, bases de datos o scripts en un pipeline local con latencia aceptable (20-27 tok/s con EAGLE-3 en Panther Lake).
- **Resumen y extraccion sobre documentos extensos**: en tareas de resumen de 1.600 y 4.800 tokens mantiene 16,8 y 12,65 tok/s en Panther Lake con EAGLE-3, lo que lo hace util para procesamiento de documentacion tecnica sin salir del equipo.
- **Generacion de codigo asistida en el IDE**: en modo codigo/thinking alcanza 24-27 tok/s con EAGLE-3 en Panther Lake, suficiente para integracion con extensiones de edicion con autocompletado y explicaciones razonadas.
- **Prototipado competitivo en codigo**: la cuantizacion NF4+INT8 conserva un 94,0% de coincidencia en el token mas probable frente al bf16 original (tras GPTQ) y un KL medio de 0,014, lo que permite evaluar modelos de razonamiento localmente antes de migrar a hardware mayor.
- **Entornos con restricciones de privacidad y energia**: al ejecutarse 100% en el equipo con la NPU y pesos por defecto en un unico proceso (~11 GB de memoria privada), encaja en escenarios donde no se puede enviar texto a la nube (documentos internos, investigacion, sanidad).
- **Investigacion sobre decodificacion especulativa**: el repositorio sirve como caso practico reproducible de integracion EAGLE-3 en un runtime NPU, con grafos `S4`, comparativas de velocidad y metricas de fidelidad frente a bf16.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coincidencia de token mas probable (top-1) frente a bf16, 400 puntos, tras GPTQ | 94,0% |
| KL medio frente a bf16 tras GPTQ | 0,014 |
| KL mediana frente a bf16 tras GPTQ | 0,0025 |
| Coincidencia top-1 (version anterior, redondeo simple) | 90,8% |
| KL medio (version anterior) | 0,049 |
| Coincidencia top-1 frente a INT4 usual, 512 tokens, teacher forcing | 90,2% (90,2%) vs 83,4% (INT4) |
| KL medio vs INT4 usual | 0,053 vs 0,132 |

Rendimiento medido en Panther Lake (Core Ultra X7 358H, NPU 5010, 64 GB) con onw 2.1.0:

| Escenario | Valor |
|---|---|
| Velocidad de generacion (NF4, sin EAGLE) | ~9,7-10,0 tok/s |
| Velocidad de generacion con EAGLE-3, texto JA/EN | ~20,0-21,9 tok/s |
| Velocidad de generacion con EAGLE-3, codigo/thinking | ~24,0-26,8 tok/s |
| Preprocesado de prompt (~900 tokens) | ~170 tok/s |
| Preprocesado de prompt (~3.600 tokens) | ~87 tok/s |
| Resumen de 1.600 / 4.800 tokens con EAGLE-3 | 16,8 / 12,65 tok/s |
| Memoria privada / pico de working set | ~11,0 / 11,6 GB |
| Energia por token | ~1,2 J (media 12 W) |
| Compilacion inicial / carga en cache | ~10 min / ~15 s (cache ~9,2 GB) |
| Descarga del repositorio | 6,4 GB (la version INT4 era 4,9 GB) |

Rendimiento en Lunar Lake (NPU 4000, 16 GB) con onw 3.10.0:

| Escenario | Valor |
|---|---|
| Generacion sin EAGLE, JA/EN | ~13,6-14,6 tok/s |
| Generacion con EAGLE-3, JA/EN | 18,2-19,5 tok/s |
| Generacion con EAGLE-3, codigo/thinking | 23,2-25,5 tok/s |
| Resumen 1.600 / 4.800 tokens | 10,5 / 8,4 (sin EAGLE) y 16,6 / 10,7 (con EAGLE) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son comparativas de cuantizacion frente al modelo base y mediciones de latencia, no evaluaciones de calidad de tarea.

## Requisitos de hardware

- **NPU obligatoria**: Lunar Lake (Core Ultra serie 2, NPU 4000) o posterior. NF4 solo se computa en NPU 4 y superiores; Meteor Lake y Arrow Lake (NPU 3720) no lo soportan y deben usar la version INT4 `ryugyosoft/llm-jp-4.1-8b-thinking-onw`.
- **Memoria**: se han medido ~11 GB de memoria privada y ~11,6 GB de pico de working set en Panther Lake con 64 GB; en Lunar Lake se reporta un aumento de ~0,2 GB de memoria compartida de la NPU al activar EAGLE-3.
- **GPU recomendadas**: no se ha probado en GPU; el runtime onw esta orientado a NPU de Intel. No se dispone de datos para A100, H100, RTX 4090 ni GPUs consumer.
- **Cabe en consumer**: si, en portatiles Intel Core Ultra serie 2 (Lunar Lake, 16 GB) y Panther Lake, sin GPU discreta.
- **Opciones de despliegue**: onw 2.1.0 o superior (ventana grafica o `onw serve <carpeta>`), con `hf download ryugyosoft/llm-jp-4.1-8b-thinking-nf4-onw`. No esta disponible en vLLM, llama.cpp, Ollama ni TGI.
- **Compilacion/carga**: primera carga ~10 minutos de preparacion para NPU; las siguientes ~15 segundos con cache de ~9,2 GB. Con EAGLE-3 la primera carga sube a ~130 s en Panther Lake.
- **Latencia/throughput**: ver tabla de benchmarks; en modo `ONW_FUSED=1` el autor reporta ~11,7 tok/s sin EAGLE y 24-31 tok/s con EAGLE fusionado en Panther Lake, a costa de un cache ~6-7 veces mayor y de que las respuestas pueden diferir ocasionalmente del modo no fusionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---|---|---|---|---|
| `ryugyosoft/llm-jp-4.1-8b-thinking-nf4-onw` | ~8B | no disponible | onw (NPU Intel Lunar Lake+/Panther Lake), NF4+INT8 | Apache 2.0 | Incluye EAGLE-3; ~11 GB memoria; 20-27 tok/s en Panther Lake |
| `ryugyosoft/llm-jp-4.1-8b-thinking-onw` (INT4) | ~8B | no disponible | onw (incluye NPU 3720), INT4 grupo 128 | Apache 2.0 | 4,9 GB; menor fidelidad (top-1 83,4% vs 90,2%) y ~9,7-10 tok/s |
| `llm-jp/llm-jp-4.1-8b-thinking` (base bf16) | ~8B | no disponible | safetensors, orientado a GPU | Apache 2.0 | Referencia de calidad; requiere hardware GPU y no es ejecutable en NPU con onw |
| `llm-jp/llm-jp-4.1-8b-thinking-eagle3` | ~498M | no disponible | borrador EAGLE-3, Apache 2.0 | Apache 2.0 | Solo decodificacion especulativa; dependiente del modelo principal |

No se tienen datos publicados de modelos comparables en otras familias de 8B con soporte NPU Intel en la informacion disponible.

## Limitaciones y advertencias

- **Compatibilidad estricta**: solo funciona en NPU 4 o superior (Lunar Lake, Panther Lake). No arranca en Meteor Lake ni Arrow Lake (NPU 3720); para esos equipos hay que usar la version INT4.
- **No entrenado, re-cuantizado**: el autor no ha realizado fine-tuning; cualquier sesgo, error factual o limitacion del modelo base `llm-jp/llm-jp-4.1-8b-thinking` se hereda, agravado por la cuantizacion a 4 bits.
- **Riesgo de alucinacion**: como todo LLM de 8B, puede inventar hechos, APIs o citas, especialmente en contextos largos o en tareas de uso de herramientas criticas.
- **Idiomas**: el modelo esta entrenado principalmente para japones e ingles; el rendimiento en castellano u otros idiomas no esta documentado y debe considerarse no fiable.
- **Contexto**: el autor no publica la longitud maxima de contexto oficial; las pruebas citadas llegan a 4.800 tokens. No asumir 32k o 128k sin verificacion.
- **Diferencias por modo de especulacion**: con `ONW_EAGLE_FUSED=1` las respuestas pueden diferir ocasionalmente de las producidas sin fusion, y la memoria de cache crece significativamente. En produccion conviene mantenerse en el modo por defecto si se requiere reproducibilidad bit a bit.
- **Dependencia del runtime**: el modelo requiere onw 2.1.0+ y la integracion EAGLE-3 onw 3.10.0+. No existe ruta a vLLM, llama.cpp ni Ollama, lo que limita la portabilidad.
- **Licencia**: Apache 2.0, compatible con uso comercial, siempre que se respeten las atribuciones a LLM-jp (modelo base y borrador EAGLE-3) y al autor de la conversion.
- **Primera ejecucion lenta**: la compilacion para NPU supone ~10 minutos la primera vez y ~9,2 GB de cache en disco, a tener en cuenta en despliegues en produccion o en equipos con espacio reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/llm-jp-4.1-8b-thinking-nf4-onw
- Version INT4 para Meteor Lake / Arrow Lake: https://huggingface.co/ryugyosoft/llm-jp-4.1-8b-thinking-onw
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Borrador EAGLE-3 de LLM-jp: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking-eagle3
- Runtime onw: https://huggingface.co/ryugyosoft/onw
- Documentacion tecnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
