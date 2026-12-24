# webbrain-one/webbrain-granite4-htiny-7b-a1b-gguf

## Resumen
WebBrain-Granite-4.0-H-Tiny es un ajuste especializado para automatizacion de navegador y tool calling sobre IBM Granite 4.0 H-Tiny, desarrollado por WebBrain en su release v4. Parte de una arquitectura hibrida de 36 capas Mamba-2, 4 capas de atencion y capas MoE con 64 expertos, con 6.939.037.248 parametros totales y aproximadamente 1.000 millones activos (formato 7B-A1B).

El modelo resuelve un problema concreto: la seleccion y anclaje fiable de referencias opacas (`ref_id`) en arboles de accesibilidad DOM muy largos, manteniendo al mismo tiempo function calling generico. Frente al modelo base de IBM, mejora el rendimiento en Long-DOM, en la seleccion real de herramientas WebBrain y reduce el tiempo hasta el primer token.

Su relevancia actual es practica: se distribuye en GGUF para `llama.cpp`, ejecuta inferencia de una sola pasada sin bucle recurrente y cabe en GPU de consumo de 8 GB en cuantizacion Q4_K_M. Incluye ademas una variante REAP-50 de 32 expertos, mas pequena, para entornos con menos VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 36 capas Mamba-2 + 4 capas de atencion + MoE (GraniteMoeHybrid) |
| Parametros totales | 6.939.037.248 |
| Parametros activos | Aproximadamente 1.000 millones (7B-A1B) |
| Longitud de contexto | Entrenado hasta 10.240 tokens; evaluado con generalizacion zero-shot hasta 32K y 64K |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`); existen variantes BF16 merged y LoRA r=32 del mismo autor |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura GraniteMoeHybrid de IBM: 36 capas Mamba-2 combinadas con 4 capas de atencion y capas MoE con 64 expertos, lo que da lugar a un modelo de 6.939.037.248 parametros totales con solo aproximadamente 1.000 millones activos por token. El tokenizador de Granite codifica un mismo AXTree de 172K caracteres en 63.5K tokens, frente a los 87.1K tokens de Qwen3.5-4B (+37.3%).

El ajuste v4 se realizo con un dataset de 2.834 ejemplos de entrenamiento y 83 de validacion, todos con longitud menor o igual a 10.240 tokens: 434 turnos reales WebBrain con `ref_id` (click_ax, set_field, type_ax, etc.) con inclusion garantizada del turno de observacion que contiene el `ref_id` de referencia; 1.150 turnos reales de agente WebBrain con menus de 46 a 50 herramientas en el 35% de los casos; 500 trazas sinteticas Long-DOM estrictamente disjuntas, mitad con contenido no confiable y mitad con JSON escapado; y 750 trazas de function calling generico no BFCL (250 de llamada unica, 250 de llamadas paralelas de 2 a 4 herramientas y 250 de abstenccion por irrelevancia o argumento faltante). La model card declara cero fuga de datos respecto a `bfcl_v4_single_400`, `webbrain-compass-v3`, `long_dom_eval` y `sft-test.jsonl`. No se menciona RLHF ni DPO.

## Capacidades
- Generacion de texto conversacional con soporte multi-turno.
- Tool calling y function calling, incluido el mantenimiento de menus de 46 a 50 herramientas.
- Llamadas paralelas de 2 a 4 herramientas en una misma respuesta y abstenccion ante peticiones irrelevantes o argumentos faltantes.
- Automatizacion de navegador: `get_accessibility_tree`, `navigate`, `click_ax`, `set_field`, `type_ax`, `done` y `clarify`.
- Anclaje de `ref_id` opacos de 13 digitos en DOM largos, con 0.0% de IDs alucinados segun la model card.
- Generalizacion zero-shot a contextos de 32K y 64K pese a entrenar solo hasta 10K tokens.
- Multilingue: no disponible.
- Modo de razonamiento (etiquetas think), vision o audio: no disponibles.
- Inferencia sin bucle recurrente, compatible de forma nativa con `llama.cpp` y `transformers`.

## Casos de uso
- Agente de navegador autonomo: el modelo selecciona herramientas WebBrain y ejecuta acciones sobre la accesibilidad del DOM con grounded `ref_id`; su ventana de 64K tokenizados permite trabajar sobre paginas de gran tamano sin truncar el arbol.
- Atencion al cliente con herramientas: gestiona conversaciones multi-turno y function calling generico, con abstenccion explicita cuando falta un argumento o la peticion no es relevante.
- Extraccion y rellenado de formularios largos: identifica campos en arboles de accesibilidad extensos y genera llamadas `set_field` o `type_ax` sobre el `ref_id` correcto, reduciendo clics erroneos.
- Automatizacion QA de aplicaciones web: ejecuta flujos multi-paso (navegar, leer arbol, clicar, verificar) dentro de un pipeline de pruebas con baja latencia (TTFA de aproximadamente 1 segundo en RTX 5090).
- Asistente local en escritorio con GPU de 8 GB: en Q4_K_M cabe en 5.35 GB de VRAM con 32K de contexto, util para automatizacion personal sin conexion ni coste de API.
- Enrutado de peticiones a APIs: compone llamadas paralelas de 2 a 4 funciones a partir de una peticion en lenguaje natural, integrable en backends con las cuatro cuantizaciones GGUF disponibles.
- Investigacion en grounding de DOM: sirve de linea base reproducible para evaluar recuperacion de `ref_id` hasta 64K con particiones sin fuga.

## Benchmarks y rendimiento

| Modelo | Formato / Tamano | BFCL v4 (400) | Long-DOM QF (2K-32K) | Long-DOM DF (2K-32K) | 64K Long-DOM QF | Real WebBrain ToolAcc (177) | Real WB Ref (34) | Real WB TTFA |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| WebBrain-Granite-4.0-H-Tiny (64e, v4) | Q4_K_M, 4.23 GB | 72.00% | 94.4% (32K: 88.9%) | 66.7% | 83.3% (3.87 s) | 47.46% | 20.6% | 969 ms |
| WebBrain-Granite-4.0-H-Tiny-REAP50 (32e, v4) | Q4_K_M, 2.39 GB | 66.50% | 95.8% (32K: 94.4%) | 79.2% | 77.8% (4.12 s) | 40.11% | 14.7% | 1.016 ms |
| IBM Granite 4.0 H-Tiny Base (64e) | Q4_K_M, 4.23 GB | 72.75% | 50.0% (32K: 44.4%) | 20.8% | 22.2% (3.85 s) | 31.07% | 8.8% | 1.058 ms |
| AMD Granite 4.0 H-Tiny REAP-50 (math-calib, 32e) | Q4_K_M, 2.39 GB | 58.50% | 29.2% (32K: 22.2%) | 12.5% | no disponible | no disponible | no disponible | no disponible |
| Qwen3.5-4B (no-thinking, referencia) | Q4_K_M, 2.62 GB | 75.50% | 98.6% (32K: 94.4%) | 77.8% | 61.1% (a 64K, 6.93 s) | 39.55% | 44.1% | 1.985 ms |
| WebBrain-LingLoop-2 (8B-A1.3B, referencia) | Q4_K_M, 4.85 GB | 70.00% | 65.3% (32K: 33.3%) | 66.7% | no disponible | 28.81% | 26.5% | 3.936 ms |

Evaluaciones realizadas con particiones estrictamente sin fuga en RTX 5090 CUDA con `llama.cpp` b13361. La model card reporta 15.6K-17.0K tok/s de prefill a 32K-64K y 147-175 tok/s tambien descritos como prefill para REAP-50 Q4_K_M en GPU de 8 GB.

## Requisitos de hardware
- VRAM para Q4_K_M: 4.23 GB de pesos; 5.35 GB de VRAM con 32K de contexto segun la model card (2.39 GB de pesos para REAP-50 Q4_K_M).
- Q5_K_M: 4.95 GB; Q6_K: 5.71 GB; Q8_0: 7.39 GB de pesos.
- Cabe en GPU de consumo de 8 GB; probado en RTX 5090 CUDA, ejecuciones de referencia de 1K-2K ms de TTFA frente a 1.985 ms de Qwen3.5-4B y 3.936 ms de LingLoop-2.
- Recomendadas: RTX 5090, RTX 4090 o cualquier GPU con 8 GB o mas en Q4_K_M; H100 y A100 son compatibles pero no se han publicado mediciones especificas.
- Despliegue: `llama.cpp` (`llama-server`) y `transformers`; no se documentan despliegues en vLLM ni TGI para los GGUF.
- Problema conocido en AMD Polaris (GCN 4.0, RX 480-580, WX 5100) en Windows Vulkan: usar `-ot ssm_a=CPU -ot ssm_conv1d=CPU -ot ssm_dt=CPU -ot ssm_d=CPU`; mantiene 90-100 tok/s de prefill y 5.35 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v4 | Long-DOM QF 32K | ToolAcc real WebBrain | Licencia |
|---|---|---:|---:|---:|---:|---|
| WebBrain-Granite-4.0-H-Tiny (64e, v4) | 7B-A1B | 64K (evaluado) | 72.00% | 88.9% | 47.46% | Apache-2.0 |
| WebBrain-Granite-4.0-H-Tiny-REAP50 (32e) | 3.9B-A1B | 64K (evaluado) | 66.50% | 94.4% | 40.11% | Apache-2.0 |
| IBM Granite 4.0 H-Tiny Base | 7B-A1B | 32K (evaluado) | 72.75% | 44.4% | 31.07% | Apache-2.0 |
| Qwen3.5-4B | 4B | 64K (evaluado) | 75.50% | 94.4% | 39.55% | No disponible en la informacion proporcionada |
| WebBrain-LingLoop-2 | 8B-A1.3B | 32K (evaluado) | 70.00% | 33.3% | 28.81% | No disponible en la informacion proporcionada |

## Limitaciones y advertencias
- El modelo esta especializado en agentes de navegador y tool calling; no es una referencia para tareas generales abiertas.
- Entrenado solo hasta 10.240 tokens: el comportamiento a 32K y 64K es zero-shot y puede degradarse con distribuciones de DOM distintas de las evaluadas.
- La tasa de acierto de `ref_id` en episodios reales es 20.6% (34 de referencia), frente a 44.1% de Qwen3.5-4B; si el anclaje exacto es critico, WebBrain no lidera.
- No se proporcionan datos de idiomas soportados ni evaluaciones multilingues.
- Riesgo de alucinacion y sesgos: no disponible; solo se reporta 0.0% de IDs alucinados en el benchmark propio.
- En AMD Polaris con Vulkan aparece un race condition en el shader `ssm_scan` que provoca salida repetitiva; requiere el fallback de tensores SSM a CPU.
- En Q4_K_M puede ocupar 5.35 GB de VRAM con 32K, dejando poco margen en GPUs de 8 GB si se anaden capas de proceso.
- Licencia Apache-2.0: permite uso comercial, pero los pesos derivan de Granite 4.0 H-Tiny (Apache-2.0).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-7b-a1b-gguf
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- Variante 64 expertos BF16: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-7b-a1b
- Adapter LoRA r=32: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-7b-a1b-lora
- GGUF 64 expertos: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-7b-a1b-gguf
- Variante REAP-50 BF16: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b
- Adapter LoRA REAP-50: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b-lora
- La model card referencia un repositorio GGUF REAP-50 cuyo enlace aparece truncado; no disponible completo.
