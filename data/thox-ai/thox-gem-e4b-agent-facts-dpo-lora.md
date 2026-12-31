# Thox-ai/thox-gem-e4b-agent-facts-dpo-lora

## Resumen

`thox-gem-e4b-agent-facts-dpo-lora` es un adaptador LoRA (PEFT) desarrollado por Thox-ai sobre el modelo base `google/gemma-4-E4B-it` de Google. El adaptador se ha afinado mediante DPO (Direct Preference Optimization) para mejorar la precisión factual del modelo en tareas de agente, concretamente en respuestas sobre productos y datos de la empresa (suite "product" y "company" de los gates internos de THOX).

Se trata de un adaptador de rango r=16 con α=32, almacenado en formato safetensors y pensado para cargarse con la librería `peft` sobre el modelo base. El repositorio pesa aproximadamente 0,3 GB, lo que corresponde al tamaño esperado de un adaptador LoRA y no al modelo completo.

El aspecto más relevante para evaluar el modelo es su estado declarado: la propia model card lo etiqueta como `not-for-release` y como "internal only", con veredicto FAIL en ambos gates de factualidad medidos (media 1,545 sobre umbral 3,0 en el gate de producto y 0,481 sobre 3,0 en el de empresa). Un aviso añadido el 2026-12-23 aclara que el repositorio es público en Hugging Face aunque el texto original lo describa como privado, y que las limitaciones de uso y la licencia siguen aplicando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 E4B; rango r=16, α=32 |
| Parametros totales | No disponible (depende del modelo base `google/gemma-4-E4B-it`); adaptador ~0,3 GB en disco |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma (licencia del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y α=32 entrenado sobre el modelo instructivo `google/gemma-4-E4B-it`. Al ser un adaptador PEFT, no define una arquitectura propia: hereda la del modelo base (familia Gemma 4, variante E4B en su versión instruct) y añade matrices de bajo rango en las capas seleccionadas. El entrenamiento se ha realizado mediante DPO (Direct Preference Optimization), una técnica de optimización de preferencias que ajusta la política del modelo para favorecer respuestas preferidas frente a respuestas rechazadas.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset de preferencias ni el proceso de anotación. La única información medida disponible son los resultados de dos gates de factualidad internos de THOX, que evalúan la tendencia del modelo a fabricar respuestas en preguntas sobre productos y sobre datos de la empresa. En ambos casos no se registraron respuestas fabricadas (0 prompts con respuesta fabricada), pero las puntuaciones medias quedaron muy por debajo del umbral de 3,0 establecido por la compañía.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Ajuste específico para respuestas factuales sobre productos y datos de empresa de THOX mediante DPO.
- Hereda las capacidades del modelo base `google/gemma-4-E4B-it` (instruct), si bien la model card no las enumera.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el adaptador está orientado a tareas de agente ("agent-facts"), pero no se documentan capacidades concretas de planificación.
- Capacidades multilingües: limitadas al inglés según la metadata del repositorio.
- Modo de razonamiento explícito ("thinking"): no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Respuestas factuales sobre catálogo de productos: el adaptador se entrenó para la suite "product" de THOX y puede integrarse en un asistente interno que responda preguntas sobre especificaciones y disponibilidad de productos, aunque los resultados de los gates obligan a validar cada respuesta antes de exponerla al usuario.
- Atención interna sobre datos de la empresa: la suite "company" apunta a preguntas sobre información corporativa (políticas, procesos, estructura); el adaptador puede servir como base para un asistente interno, siempre con revisión humana dado el veredicto FAIL del gate.
- Evaluación comparativa de técnicas DPO: para investigadores que quieran reproducir el pipeline de DPO sobre Gemma 4 E4B o estudiar por qué un adaptador con 0 respuestas fabricadas obtiene puntuaciones medias bajas en factualidad.
- Punto de partida para afinar con más datos: el adaptador puede usarse como inicialización en nuevos ciclos de DPO o RLHF con datasets de preferencias más amplios y con anotación verificada.
- Pruebas de regresión de factualidad en pipelines de agente: los ficheros `thox_factuality_gate.json` y `thox_gate_company.json` incluidos en el repositorio sirven como conjunto de evaluación reproducible para medir la deriva de futuros adaptadores.
- Investigación sobre gates de factualidad: el repositorio documenta un esquema de evaluación con umbrales y veredictos que puede reutilizarse para diseñar evaluaciones de alucinación en dominios empresariales.

## Benchmarks y rendimiento

Resultados de los gates de factualidad internos de THOX (medidos y copiados en la model card):

| Fichero de gate | Suite | Prompts | Puntuacion media | Umbral | Prompts con respuesta fabricada | Veredicto |
|---|---|---:|---:|---:|---:|---|
| `thox_factuality_gate.json` | product | 12 | 1,545 | 3,0 | 0 | FAIL |
| `thox_gate_company.json` | company | 13 | 0,481 | 3,0 | 0 | FAIL |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el adaptador: el adaptador pesa ~0,3 GB en safetensors. La VRAM real de inferencia depende por completo del modelo base `google/gemma-4-E4B-it`; no se dispone de cifras específicas en la información proporcionada.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible (depende de si el modelo base E4B se ejecuta en cuantización de 4 u 8 bits).
- Opciones de despliegue: carga documentada con `peft` y `transformers` (`AutoModelForCausalLM.from_pretrained` + `PeftModel.from_pretrained`). Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no están documentados para el adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| `Thox-ai/thox-gem-e4b-agent-facts-dpo-lora` | LoRA r16 sobre Gemma 4 E4B it | No disponible (solo adaptador, ~0,3 GB) | No disponible | Gemma | Publico en HF; estado `not-for-release` | Gates propios: 1,545/product (FAIL) y 0,481/company (FAIL) |
| `google/gemma-4-E4B-it` | Modelo instructor original | No disponible | No disponible | Gemma | Publico en HF | No disponible en la informacion |
| Adaptadores DPO sobre otros instructivos | LoRA + DPO | No disponible | No disponible | Variable | Variable | No disponible |

No hay datos suficientes en la información proporcionada para construir una comparativa rigurosa con alternativas concretas. Los dos modelos comparables directos son el propio modelo base y otros adaptadores DPO sobre modelos instruct de tamaño similar, sin datos de rendimiento públicos recogidos aquí.

## Limitaciones y advertencias

- Estado declarado `not-for-release`: la model card indica explícitamente que el adaptador es de uso interno, que falla el gate de datos de empresa de THOX y que no debe publicarse ni promocionarse. Aunque el repositorio es público desde el 2026-12-23, esas restricciones de uso siguen vigentes.
- Rendimiento factual insuficiente según los propios gates: puntuación media de 1,545 en product y 0,481 en company frente a un umbral de 3,0, con veredicto FAIL en ambos.
- Riesgo de alucinación: aunque no se registraron respuestas fabricadas en los 25 prompts evaluados, las puntuaciones bajas sugieren respuestas incompletas o incorrectas en el dominio objetivo. La muestra es pequeña (12 y 13 prompts) y no permite conclusiones generales.
- Idioma: solo inglés; no se ha validado el comportamiento en castellano ni en otros idiomas.
- Licencia: hereda la licencia Gemma del modelo base, con sus condiciones de uso (incluidas restricciones de uso prohibido y requisitos de atribución). Debe revisarse antes de cualquier uso comercial.
- Dependencia del modelo base: el adaptador no funciona sin `google/gemma-4-E4B-it`; los requisitos de hardware y licencia del base son aplicables.
- Metadatos incompletos: no se documentan el dataset de entrenamiento, hiperparámetros, versión concreta del base o procedimiento de anotación de preferencias, lo que dificulta reproducir el ajuste.
- Uso en producción: no recomendado como sistema autónomo; cualquier integración debería ir acompañada de verificación externa y de un conjunto de evaluación ampliado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/thox-gem-e4b-agent-facts-dpo-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Documentación de THOX: https://thox.ai/docs
- Ficheros de evaluación en el repo: `thox_factuality_gate.json`, `thox_gate_company.json`
