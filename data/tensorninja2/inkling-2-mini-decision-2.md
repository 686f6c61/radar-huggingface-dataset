# tensorninja2/inkling-2-mini-decision-2

## Resumen

inkling-2-mini-decision-2 es un adaptador LoRA sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario tensorninja2. No es un modelo generativo al uso: se trata de un cabezal de decisión (pointer head) que devuelve una probabilidad calibrada para cada opción de una pregunta tipada sobre un estado dado, sin generar texto. Resuelve el problema de clasificación y enrutamiento binario o multietiqueta con calibración fiable (ECE bajo) en lugar de depender de la generación libre del modelo base.

El adaptador se distribuye en formato `.ninfer` propietario de 23,7 MB, pensado para el runtime NInfer-4090 sobre GPU RTX 4090, y no es cargable por PEFT, Transformers ni llama.cpp. Sobre el panel primario de evaluación (hard-v1 y devtools-v1, 1.855 preguntas), mejora en 14,1 puntos porcentuales la precisión de su predecesor inkling-2-mini-decision-1, con un ECE de 0,052 en hard-v1.

Es relevante ahora porque demuestra una vía de bajo coste (un LoRA de rango 16) para convertir un modelo base en un clasificador calibrado con cabezal de atención tipo pointer, apto para decisiones deterministas en pipelines de agentes donde se necesita probabilidad explícita en lugar de texto generado. La licencia es Apache 2.0 y el modelo base es Inkling-2-Mini de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Inkling-2-Mini con pointer head de atención (query/key de 256 dimensiones sobre hidden state de 2304) |
| Parametros totales | No disponible (el adaptador ocupa 23.764.668 bytes; el modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 32.768 tokens en el servidor NInfer (`--max-context 32768`) |
| Tipos de cuantizacion | No disponible (KV cache en BF16; el artefacto base NInfer no especifica cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (fichero `inkling-2-mini-decision-2.lora.ninfer`); no compatible con safetensors, GGUF ni PEFT |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre las proyecciones de query, query de posición relativa, output gate, attention sink, key, value y salida de atención del modelo base Inkling-2-Mini. Sobre el hidden state tras la normalización final (ancho 2.304) se monta un pointer head con proyecciones query y key de 256 dimensiones que produce una probabilidad por opción, con temperatura ajustada de 1,701 (intervalo de confianza del 90 %: 1,55 a 1,87). No hay generación de texto en la inferencia.

El entrenamiento continuó desde los pesos LoRA de atención y el pointer head de decision-1, usando 26.539 registros que combinan los splits de entrenamiento documents-v1, hard-v1 y devtools-v1 de la ronda 18 de kev más 10.000 registros de replay de decision-v7. La calibración se ajustó con 648 preguntas reservadas de ocho fuentes públicas del split transfer-r3 y las filas MMLU-Pro de transfer-v9. No se documenta el número de tokens del modelo base ni la composición completa del dataset original de Inkling-2-Mini.

## Capacidades

- Clasificación tipada: responde preguntas de tipo predicado (por ejemplo, "¿es esto sobre facturación?") devolviendo una probabilidad por opción.
- Calibración de confianza: ECE de 0,019 a 0,052 según panel, con temperatura ajustada; útil para umbrales de decisión.
- Decisiones sin generación: no produce texto, solo probabilidades, lo que reduce latencia y alucinación en el canal de salida.
- Integración con API compatible con OpenAI Decisions (`client.decisions.create`) y con TypeSafe System One (`POST /typesafe/v1/systemone`).
- Soporte de estados largos: hasta 32.768 tokens de contexto en el servidor NInfer.
- Multi-pregunta sobre un mismo estado cacheado: seis preguntas sobre un estado de 8K tokens en 70 ms.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo thinking; es exclusivamente un cabezal de decisión.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar si un mensaje entrante es de facturación, técnico o reclamación, usando la probabilidad devuelta para derivar a un humano cuando la confianza es baja (por ejemplo, por debajo de 0,9).
- Moderación y filtrado previo: decidir si un texto cumple una política concreta antes de pasarlo a un modelo generativo, reduciendo coste y latencia en el pipeline.
- Extracción de intención en agentes: etiquetar el estado de una conversación multi-turno (hasta 32K tokens) con predicados tipados antes de elegir la siguiente acción del agente.
- Validación de formularios y documentos: comprobar si un documento contiene una cláusula o campo determinado, con probabilidad calibrada para auditoría.
- Clasificación de correos y mensajes en bandejas: decidir prioridad o categoría con umbrales ajustables gracias a la temperatura fija y al ECE bajo.
- Control de calidad en pipelines de datos: etiquetar muestras de un dataset con preguntas tipadas y usar la probabilidad para descartar casos ambiguos.
- Decisión determinista en producción: sustituir llamadas a un LLM generativo por un pointer head de 23 MB cuando solo se necesita una probabilidad, con coste de inferencia igual al de decision-1.

## Benchmarks y rendimiento

Paneles de desarrollo (evaluación del 2026-11-23, RTX 4090, KV en BF16, cada adaptador con su temperatura):

| Panel | Preguntas | Accuracy | Brier | NLL | ECE | Ganancia sobre parent (pp) | Inkling menos Qwen (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|
| decision-v7 | 1.264 | 0,854 | 0,208 | 0,388 | 0,019 | +0,3 [−1,0, +1,6] | −2,6 [−4,0, −1,3] |
| hard-v1 | 1.083 | 0,803 | 0,273 | 0,495 | 0,052 | +15,3 [+12,4, +18,3] | −5,9 |
| devtools-v1 | 772 | 0,768 | 0,307 | 0,511 | 0,036 | +12,4 [+9,6, +15,2] | −8,2 |
| documents-v1 | 920 | 0,891 | 0,145 | 0,266 | 0,020 | +6,4 [+4,1, +8,7] | −2,0 [−3,9, −0,1] |
| transfer-v4 short states | 576 | 0,865 | 0,203 | 0,338 | 0,029 | +1,7 [−0,5, +4,2] | −2,1 [−4,0, 0,0] |
| breadth-v1 | 2.475 | 0,779 | 0,306 | 0,553 | 0,019 | +0,4 [−0,8, +1,7] | −4,2 [−5,5, −2,8] |

Tests bloqueados (una sola lectura tras congelar el adaptador):

| Split | Adaptador | Preguntas | Accuracy | Brier | NLL | ECE |
|---|---|---:|---:|---:|---:|---:|
| decision-v7 | decision-2 | 1.200 | 0,843 | 0,211 | 0,387 | 0,021 |
| decision-v7 | decision-1 | 1.200 | 0,837 | no disponible | no disponible | 0,013 |
| breadth-v1 | decision-2 | 2.489 | 0,763 | 0,316 | 0,556 | 0,025 |

Latencia: seis preguntas sobre un estado de 8K tokens cacheado en 70 ms (Inkling) frente a 101 ms (Qwen); una pregunta sobre estado frío de 8K tokens en 2,09 s (Inkling) frente a 3,78 s (Qwen, y 1,41 s tras pasar Qwen a activaciones INT8 el 2026-12-06).

## Requisitos de hardware

- GPU: RTX 4090 (el runtime se llama NInfer-4090 y el build de referencia es `build-sm89`).
- VRAM estimada: no disponible; el adaptador pesa 23,7 MB, pero el modelo base Inkling-2-Mini debe residir en GPU junto con la KV cache en BF16.
- Contexto máximo configurable: 32.768 tokens (`--max-context 32768`).
- Despliegue: servidor `ninfer-serve` con `--kv-dtype bf16 --lora-dir lora/inkling-2-mini --lora-slots 2`; solo se aceptan adaptadores Inkling en `lora/inkling-2-mini/`.
- No compatible con vLLM, llama.cpp, Ollama ni TGI, al no poder cargar el formato `.ninfer`.
- Latencia medida: 70 ms para seis preguntas sobre estado cacheado de 8K tokens; 2,09 s para una pregunta sobre estado frío de 8K tokens.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Accuracy (hard-v1) | Licencia | Formato |
|---|---|---|---|---|---|---|
| inkling-2-mini-decision-2 | Inkling-2-Mini | No disponible (adaptador 23,7 MB) | 32K | 0,803 | Apache 2.0 | `.ninfer` |
| inkling-2-mini-decision-1 | Inkling-2-Mini | No disponible | 32K | ~0,650 (implícito por +15,3 pp) | Apache 2.0 | `.ninfer` |
| qwen3.8-27b-decision-2 | Qwen 3.8 27B | 27B | No disponible | ~0,862 (por −5,9 pp) | No disponible | `.ninfer` |

El adaptador Qwen supera a Inkling en precisión en todos los paneles (entre 2,0 y 8,2 pp), pero Inkling es más rápido: 70 ms frente a 101 ms en estado cacheado y 2,09 s frente a 1,41 s en estado frío tras la optimización INT8 de Qwen. No se dispone de comparación con otros cabezales de decisión de la misma categoría.

## Limitaciones y advertencias

- En estados cortos, el 3,1 % de las respuestas fueron erróneas con confianza de al menos 0,9, frente al 1,9 % de decision-1; el límite permitido era +1 pp y el intervalo superior (+3,0 pp) lo supera.
- En el test bloqueado breadth-v1, la precisión cae 1,3 pp respecto a decision-1, por encima del límite del guard de amplitud; debe considerarse no mejor que decision-1 en conocimiento general.
- El adaptador se publicó pese a un fallo bajo las reglas de la ronda 27 de kev y el guard de amplitud.
- Solo funciona con el runtime NInfer-4090 y el artefacto Inkling-2-Mini-NInfer; PEFT, Transformers y GGUF no pueden cargarlo.
- El servidor rechaza adaptadores de otro modelo base; no es portable a otros backbones.
- No genera texto: no sirve para tareas generativas, tool calling, agentes multi-paso ni razonamiento libre.
- No hay información sobre idiomas soportados ni sobre sesgos del modelo base Inkling-2-Mini.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial depende también de la licencia del modelo base, que no se detalla en la información disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/tensorninja2/inkling-2-mini-decision-2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador predecesor: https://huggingface.co/tensorninja2/inkling-2-mini-decision-1
- Artefacto NInfer de Inkling-2-Mini: https://huggingface.co/tensorninja2/Inkling-2-Mini-NInfer
- Comparativa Qwen: https://huggingface.co/tensorninja2/qwen3.8-27b-decision-2
- Repositorio NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Documentación de serving y System One: https://github.com/tensorninja/ninfer-4090/blob/tensorninja/docs/serving.md#system-one-decisions
- Repositorio kev: https://github.com/jaredpalmer/kev
