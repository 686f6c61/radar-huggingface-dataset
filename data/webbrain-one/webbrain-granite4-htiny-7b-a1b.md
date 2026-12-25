# webbrain-one/webbrain-granite4-htiny-7b-a1b

## Resumen

WebBrain-Granite-4.0-H-Tiny (7B-A1B, 64 expertos) es un ajuste fino de IBM Granite 4.0 H-Tiny orientado a automatizacion de navegador y tool calling, publicado por WebBrain en su version v4. Hereda la arquitectura hibrida del modelo base (36 capas Mamba-2, 4 capas de atencion y mezcla de expertos) con 6.939.037.248 parametros totales y aproximadamente 1.000 millones activos por token, lo que permite inferencia rapida en hardware de consumo. Se distribuye como pesos fusionados en BF16 (safetensors) bajo licencia Apache-2.0.

El modelo resuelve el problema del grounding de referencias opacas (`ref_id` de 13 digitos) en arboles de accesibilidad DOM largos, un cuello de botella tipico de los agentes de navegador que operan sobre paginas complejas. Aunque el entrenamiento solo cubre hasta 10.240 tokens, generaliza sin ejemplos adicionales a contextos de 32K y 64K con una tasa de identificadores alucinados del 0,0 % segun la model card. Ademas, conserva el rendimiento de function calling general (BFCL v4) mientras mejora la seleccion de herramientas especificas de WebBrain.

Su relevancia actual radica en que demuestra que un modelo de menos de 7B parametros totales y 1B activos puede igualar o superar en tareas de agente web a modelos de mayor tamano (Qwen3.5-4B, WebBrain-LingLoop-2 de 8B-A1.3B) con una latencia de primer token de alrededor de 1 segundo y un consumo de VRAM inferior a 6 GB en cuantizacion Q4_K_M con contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida GraniteMoEHybrid: 36 capas Mamba-2 + 4 capas de atencion + MoE con 64 expertos |
| Parametros totales | 6.939.037.248 (7B) |
| Parametros activos | Aproximadamente 1B (A1B) |
| Longitud de contexto | Hasta 64K en evaluacion; entrenado con secuencias de hasta 10.240 tokens |
| Tipos de cuantizacion | BF16 (pesos fusionados), GGUF (Q4_K_M y otras variantes en el repo GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-h-tiny` y mantiene su arquitectura hibrida: 36 capas Mamba-2 combinadas con 4 capas de atencion completa y una capa MoE de 64 expertos con aproximadamente 1B de parametros activos por token. Esta combinacion reduce el coste de atencion en contextos largos y permite ejecutar el modelo en `llama.cpp` y `transformers` sin mecanismos de bucle recurrente adicional.

El ajuste v4 se realizo sobre 2.834 ejemplos de entrenamiento y 83 de validacion, todos con longitud menor o igual a 10.240 tokens. El dataset combina 434 turnos reales multi-turno de WebBrain con `ref_id` (acciones `click_ax`, `set_field`, `type_ax`, etc.), 1.150 turnos de agente WebBrain con distribucion natural (incluidos menus completos de 46-50 herramientas en el 35 % de los casos), 500 trazas sinteticas de grounding Long-DOM (mitad con `<untrusted_page_content>` limpio y mitad con `<tool_response>` en JSON escapado) y 750 trazas de function calling general (250 de llamada unica, 250 de llamadas paralelas de 2 a 4 herramientas y 250 de abstencion por irrelevancia o argumento faltante). La model card declara separacion estricta respecto a `bfcl_v4_single_400`, los shards de validacion de `webbrain-compass-v3`, `long_dom_eval` y `sft-test.jsonl`, sin solapamiento de `splitGroupHash` ni de prompts. No se menciona el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno orientada a agentes.
- Tool calling y function calling general, con soporte de llamadas paralelas de 2 a 4 herramientas y abstencion ante argumentos faltantes o peticiones irrelevantes.
- Grounding de referencias opacas `ref_id` de 13 digitos en arboles de accesibilidad DOM largos, con generalizacion cero-shot hasta 64K tokens.
- Seleccion de herramientas especificas del entorno WebBrain (menus de 46-50 herramientas, acciones `click_ax`, `set_field`, `type_ax`, `get_accessibility_tree`, `navigate`, `clarify`, `done`).
- Razonamiento multi-paso dentro de episodios de agente web.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos de vision, audio ni etiquetas think.

## Casos de uso

- Automatizacion de navegador con agentes web: el modelo selecciona la herramienta correcta entre menus de hasta 50 acciones y resuelve `ref_id` opacos sobre arboles de accesibilidad de hasta 64K tokens, lo que permite operar paginas complejas sin reentrenamiento por sitio.
- Rellenado de formularios y clics guiados por accesibilidad: las acciones `click_ax`, `set_field` y `type_ax` con grounding de `ref_id` cubren el flujo tipico de interaccion con formularios y controles web.
- Asistentes de atencion al cliente con function calling: el modelo mantiene llamadas paralelas de 2 a 4 herramientas y se abstiene cuando faltan argumentos, lo que reduce ejecuciones erroneas en integraciones con APIs internas.
- Orquestacion de pipelines de agentes en produccion: con 1B de parametros activos y unos 969 ms de TTFA en Q4_K_M sobre RTX 5090, es adecuado para bucles de agente con muchas iteraciones donde la latencia acumulada importa.
- Extraccion de informacion estructurada desde DOM: el entrenamiento con `<untrusted_page_content>` y `<tool_response>` en JSON escapado permite procesar contenido de pagina no confiable y devolver llamadas estructuradas.
- Despliegue en estaciones de trabajo con GPU de consumo: el modelo cabe en 8 GB de VRAM con contexto de 32K en Q4_K_M (5,35 GB), lo que habilita agentes web locales sin infraestructura cloud.
- Evaluacion de politicas de abstencion: las 250 trazas de abstencion del dataset permiten usar el modelo como referencia para decidir cuando no invocar una herramienta.

## Benchmarks y rendimiento

| Modelo | Formato / tamano | BFCL v4 (400) | Long-DOM QF (2K-32K) | Long-DOM DF (2K-32K) | 64K Long-DOM QF | Real WebBrain ToolAcc (177) | Real WebBrain Ref (34) | TTFA real WB |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| WebBrain-Granite-4.0-H-Tiny (64e, v4) | Q4_K_M · 4,23 GB | 72,00 % | 94,4 % (32K: 88,9 %) | 66,7 % | 83,3 % (3,87 s) | 47,46 % | 20,6 % | 969 ms |
| WebBrain-Granite-4.0-H-Tiny-REAP50 (32e, v4) | Q4_K_M · 2,39 GB | 66,50 % | 95,8 % (32K: 94,4 %) | 79,2 % | 77,8 % (4,12 s) | 40,11 % | 14,7 % | 1.016 ms |
| IBM Granite 4.0 H-Tiny Base (64e) | Q4_K_M · 4,23 GB | 72,75 % | 50,0 % (32K: 44,4 %) | 20,8 % | 22,2 % (3,85 s) | 31,07 % | 8,8 % | 1.058 ms |
| AMD Granite 4.0 H-Tiny REAP-50 (math-calib, 32e) | Q4_K_M · 2,39 GB | 58,50 % | 29,2 % (32K: 22,2 %) | 12,5 % | — | — | — | — |
| WebBrain-REAP-50 `sum` (zero-shot, sin SFT, 32e) | Q4_K_M · 2,39 GB | 66,50 % | 50,0 % (32K: 44,4 %) | — | — | — | — | — |
| Qwen3.5-4B (no-thinking, referencia) | Q4_K_M · 2,62 GB | 75,50 % | 98,6 % (32K: 94,4 %) | 77,8 % | 61,1 %* (6,93 s) | 39,55 % | 44,1 % | 1.985 ms |
| WebBrain-LingLoop-2 (8B-A1.3B, referencia) | Q4_K_M · 4,85 GB | 70,00 % | 65,3 % (32K: 33,3 %) | 66,7 % | — | 28,81 % | 26,5 % | 3.936 ms |

Los datos proceden de la model card y se obtuvieron con `llama.cpp` b13361 sobre RTX 5090 CUDA. Segun la misma fuente, el tokenizador de Granite codifica un AXTree de 172K caracteres en 63,5K tokens frente a los 87,1K de Qwen3.5-4B (+37,3 %), lo que da un TTFA aproximado de 3,9 s frente a 6,93 s en el caso de 64K. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 14 GB solo para pesos, mas KV cache y activaciones; el repositorio ocupa 13,9 GB.
- VRAM en Q4_K_M (64 expertos, 4,23 GB): aproximadamente 5,35 GB con contexto de 32K, segun la model card.
- VRAM en Q4_K_M REAP-50 (32 expertos, 2,39 GB): cabe en GPUs de 8 GB de VRAM con contexto de 32K.
- GPU recomendadas: RTX 5090 para las cifras publicadas (15,6K-17,0K tok/s de prefill a 32K-64K); cualquier GPU consumer de 8 GB o mas en Q4_K_M; A100 y H100 no tienen datos publicados en la informacion disponible.
- Opciones de despliegue: `llama.cpp` (b13361 usado en las evaluaciones), `transformers` con `AutoModelForCausalLM` en BF16, y variantes GGUF publicadas en `webbrain-one/webbrain-granite4-htiny-7b-a1b-gguf`. No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: TTFA de 969 ms en WebBrain real (64e) y 1.016 ms en REAP-50; prefill de 147-175 tok/s en el modelo REAP-50 Q4_K_M con 32K sobre RTX 5090; prefill de 15,6K-17,0K tok/s a 32K-64K en CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v4 | Long-DOM QF 32K | WebBrain ToolAcc | Licencia |
|---|---|---:|---:|---:|---:|---|
| WebBrain-Granite-4.0-H-Tiny (64e, v4) | 7B-A1B | 64K | 72,00 % | 88,9 % | 47,46 % | Apache-2.0 |
| IBM Granite 4.0 H-Tiny Base | 7B-A1B | 64K | 72,75 % | 44,4 % | 31,07 % | Apache-2.0 |
| Qwen3.5-4B (no-thinking) | 4B | 64K | 75,50 % | 94,4 % | 39,55 % | No disponible |
| WebBrain-LingLoop-2 | 8B-A1.3B | No disponible | 70,00 % | 33,3 % | 28,81 % | No disponible |

Frente al modelo base, el ajuste incrementa el grounding Long-DOM de 44,4 % a 88,9 % en 32K y la precision de `ref_id` real de 8,8 % a 20,6 %, con una mejora de 16,4 puntos en la seleccion de herramientas WebBrain reales. Frente a Qwen3.5-4B, este ultimo mantiene ventaja en BFCL v4 (75,50 % frente a 72,00 %) y en `ref_id` real (44,1 % frente a 20,6 %), pero el modelo de WebBrain es mas rapido en TTFA (969 ms frente a 1.985 ms) y mejor en la seleccion de herramientas WebBrain (47,46 % frente a 39,55 %).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un ajuste sobre Granite 4.0 H-Tiny hereda los sesgos del modelo base, que no se documentan.
- Riesgo de alucinacion: la model card reporta un 0,0 % de identificadores `ref_id` alucinados en la evaluacion Long-DOM, pero no hay datos sobre alucinacion de texto libre ni de argumentos de herramientas fuera del conjunto de evaluacion.
- Limitaciones de contexto: el entrenamiento solo cubre hasta 10.240 tokens; el rendimiento a 32K y 64K es extrapolacion cero-shot y desciende con la longitud (94,4 % en 2K-32K frente a 83,3 % en 64K).
- Limitaciones de idioma: los idiomas soportados no estan documentados; el dataset de ajuste es en ingles segun los ejemplos de la model card.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia; no se documentan restricciones adicionales.
- Caveats de produccion: el modelo esta especializado en WebBrain y en grounding DOM; fuera de ese dominio conviene validar el function calling general, aunque BFCL v4 se mantiene en 72 %. Los benchmarks publicados provienen del propio autor y no hay evaluaciones independientes. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-7b-a1b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- Adaptador LoRA (r=32): https://huggingface.co/webbrain-one/webbrain-granite4-htiny-7b-a1b-lora
- Cuantizaciones GGUF: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-7b-a1b-gguf
- Variante REAP-50 (32 expertos): https://huggingface.co/webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b
- Adaptador LoRA de la variante REAP-50: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b-lora
- GGUF de la variante REAP-50: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b-gguf
