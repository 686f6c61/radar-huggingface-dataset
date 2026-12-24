# webbrain-one/webbrain-granite4-htiny-7b-a1b-lora

## Resumen
WebBrain-Granite-4.0-H-Tiny (7B-A1B, 64 expertos) es un adaptador LoRA que especializa el modelo base IBM Granite 4.0 H-Tiny en automatización de navegador y llamada a herramientas (tool calling). Lo desarrolla webbrain-one y se publica en Hugging Face como adaptador PEFT de rango 32, pensado para aplicarse directamente sobre `ibm-granite/granite-4.0-h-tiny`.

El modelo base utiliza una arquitectura híbrida de 36 capas Mamba-2, 4 capas de atención y mezcla de expertos (MoE), con aproximadamente 7.000 millones de parámetros totales y 1.000 millones activos. El adaptador se entrena específicamente para tareas de agente web: selección de herramientas, localización de identificadores `ref_id` en árboles de accesibilidad de documentos largos (long-DOM) y razonamiento multi-paso en episodios reales de WebBrain.

Su relevancia radica en que mantiene un buen rendimiento en grounding sobre documentos muy largos (hasta 64K tokens) sin bucle recurrente, lo que permite inferencia rápida en GPU de consumo (cabe en 8 GB con cuantización Q4_K_M del modelo fusionado equivalente) y despliegue directo con llama.cpp o transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 36 capas Mamba-2 + 4 capas de atención + MoE (64 expertos), adaptador LoRA sobre Granite 4.0 H-Tiny |
| Parametros totales | Aproximadamente 7.000 millones (modelo base); 23.681.024 parámetros entrenables en el adaptador LoRA |
| Parametros activos | Aproximadamente 1.000 millones (A1B) |
| Longitud de contexto | Hasta 64K tokens evaluados; entrenamiento hasta 10.240 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en la variante fusionada (4,23 GB el modelo completo; 2,39 GB la variante REAP-50); el adaptador LoRA se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (adapter_model.safetensors) para el adaptador; GGUF y safetensors en variantes fusionadas |

## Arquitectura y entrenamiento
El adaptador se aplica sobre IBM Granite 4.0 H-Tiny, un modelo híbrido que combina capas Mamba-2 (state space model) con capas de atención y una mezcla de expertos de 64 expertos. La configuración LoRA usa r=32, alpha=64 y dropout=0,05, con módulos objetivo `self_attn.{q,k,v,o}_proj`, `mamba.{in,out}_proj` y `shared_mlp.{input,output}_linear`, lo que suma 23.681.024 parámetros entrenables.

El entrenamiento v4 emplea un dataset de 2.834 ejemplos de entrenamiento y 83 de validación, con secuencias de hasta 10.240 tokens: 434 turnos reales multi-turno con `ref_id` (click_ax, set_field, type_ax), 1.150 turnos de agente WebBrain con menús de 46 a 50 herramientas en el 35% de los casos, 500 trazas sintéticas de grounding Long-DOM (mitad contenido limpio, mitad JSON escapado) y 750 trazas de function calling general equilibradas (250 de llamada única, 250 de llamadas paralelas y 250 de abstención por irrelevancia o falta de argumentos). La pérdida es cross-entropy solo sobre el asistente, con 1 época y learning rate 8,5e-5 con decaimiento coseno. El conjunto de datos se declara estrictamente disjunto de los conjuntos de evaluación (bfcl_v4_single_400, validación de webbrain-compass-v3, long_dom_eval y sft-test.jsonl) para evitar fuga de datos.

## Capacidades
- Generación de texto y razonamiento conversacional multi-turno en el contexto de tareas de agente web.
- Tool calling y function calling: selección de herramientas, invocación única y llamadas paralelas de 2 a 4 herramientas.
- Gestión de menús extensos de herramientas (46-50 herramientas por paso).
- Grounding de `ref_id` en árboles de accesibilidad de documentos largos (long-DOM), con generalización zero-shot hasta 32K y 64K tokens.
- Abstención ante llamadas irrelevantes o con argumentos faltantes.
- Razonamiento de agente multi-paso (navegación, clarificación, finalización de tareas).
- Capacidades de agente en navegador: `get_accessibility_tree`, `click_ax`, `set_field`, `type_ax`, `done`, `navigate`, `clarify`.
- Formato de entrada etiquetado (`<untrusted_page_content>`, `<tool_response>` JSON escapado) según los datos de entrenamiento.
- No se ha documentado explícitamente soporte de visión, audio ni un modo de pensamiento (thinking) separado.

## Casos de uso
- Automatización de navegador en producción: el modelo elige entre menús de hasta 50 herramientas y gestiona episodios multi-turno con observaciones de árbol de accesibilidad, lo que permite construir agentes web que ejecutan tareas de rellenado de formularios o navegación guiada con baja latencia (~1 s de TTFA en RTX 5090).
- Grounding de referencias en páginas complejas: localizar identificadores `ref_id` de 13 dígitos dentro de árboles de accesibilidad de hasta 64K tokens con una tasa declarada del 0,0% de identificadores alucinados, útil para agentes que deben seleccionar elementos concretos en interfaces densas.
- Orquestación de herramientas en asistentes de empresa: las 750 trazas de function calling general permiten que el modelo decida entre llamada única, llamadas paralelas de 2 a 4 herramientas o abstención cuando falta información.
- Despliegue en estaciones de trabajo con GPU de consumo: con la variante cuantizada Q4_K_M (2,39 GB en REAP-50), el modelo cabe en 8 GB de VRAM con 32K de contexto (5,35 GB), lo que lo hace viable en equipos locales para tareas de agente web.
- Evaluación y prototipado de agentes de navegador: al publicarse como adaptador LoRA PEFT derango 32, se puede aplicar y retirar sobre Granite 4.0 H-Tiny sin recomprimir el modelo base, lo que facilita experimentos comparativos.
- Procesamiento de documentos largos de accesibilidad en pipelines de datos: las trazas sintéticas de Long-DOM con contenido limpio y JSON escapado lo hacen adecuado para extraer y relacionar información de árboles AXTree extensos.
- Asistentes conversacionales con clarificación: la capacidad de `clarify` y de abstención permite aplicaciones donde el modelo debe preguntar antes de actuar en lugar de inventar parámetros.

## Benchmarks y rendimiento

| Modelo | Formato / tamano | BFCL v4 (400) | Long-DOM QF (2K-32K) | Long-DOM DF (2K-32K) | 64K Long-DOM QF | Real WebBrain ToolAcc (177) | Real WebBrain Ref (34) | Real WB TTFA |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| WebBrain-Granite-4.0-H-Tiny (64e, v4) | Q4_K_M · 4,23 GB | 72,00% | 94,4% (32K: 88,9%) | 66,7% | 83,3% (3,87 s) | 47,46% | 20,6% | 969 ms |
| WebBrain-Granite-4.0-H-Tiny-REAP50 (32e, v4) | Q4_K_M · 2,39 GB | 66,50% | 95,8% (32K: 94,4%) | 79,2% | 77,8% (4,12 s) | 40,11% | 14,7% | 1.016 ms |
| IBM Granite 4.0 H-Tiny Base (64e) | Q4_K_M · 4,23 GB | 72,75% | 50,0% (32K: 44,4%) | 20,8% | 22,2% (3,85 s) | 31,07% | 8,8% | 1.058 ms |
| AMD Granite 4.0 H-Tiny REAP-50 (math-calib, 32e) | Q4_K_M · 2,39 GB | 58,50% | 29,2% (32K: 22,2%) | 12,5% | No disponible | No disponible | No disponible | No disponible |
| WebBrain-REAP-50 sum (zero-shot, 32e) | Q4_K_M · 2,39 GB | 66,50% | 50,0% (32K: 44,4%) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Qwen3.5-4B (no-thinking, referencia) | Q4_K_M · 2,62 GB | 75,50% | 98,6% (32K: 94,4%) | 77,8% | 61,1% (6,93 s) | 39,55% | 44,1% | 1.985 ms |
| WebBrain-LingLoop-2 (8B-A1.3B, referencia) | Q4_K_M · 4,85 GB | 70,00% | 65,3% (32K: 33,3%) | 66,7% | No disponible | 28,81% | 26,5% | 3.936 ms |

Todas las evaluaciones se realizaron con particiones estrictamente sin fuga sobre RTX 5090 CUDA con llama.cpp b13361. En documentos de 64K (172.000 caracteres), el tokenizador de Granite codifica el mismo AXTree en 63,5K tokens frente a 87,1K de Qwen3.5-4B (+37,3%), lo que da un TTFA 1,8 veces más rápido (~3,9 s frente a 6,93 s). La nota "*" del 61,1% de Qwen3.5-4B a 64K indica tiempo agotado (time out) a 16K.

## Requisitos de hardware
- VRAM estimada: el adaptador LoRA pesa aproximadamente 0,1 GB (repo de 0,1 GB). El modelo fusionado cuantizado en Q4_K_M ocupa 4,23 GB (64 expertos) o 2,39 GB (REAP-50); con 32K de contexto la variante REAP-50 usa 5,35 GB de VRAM.
- GPU recomendadas: RTX 5090 (evaluaciones oficiales, con 15,6K-17,0K tok/s de prefill a 32K-64K), H100, A100 para despliegue a escala o contexto máximo.
- GPU de consumo: cabe en 8 GB de VRAM con la variante Q4_K_M de REAP-50 a 32K de contexto; la variante de 64 expertos en Q4_K_M (4,23 GB) requiere al menos 6-8 GB para 32K.
- Opciones de despliegue: `llama.cpp` (versión b13361 usada en las evaluaciones), `transformers` con PEFT (aplicando el adaptador sobre `ibm-granite/granite-4.0-h-tiny`), y las variantes GGUF publicadas para llama.cpp/Ollama-compatibles.
- Rendimiento declarado: prefill de 15,6K-17,0K tok/s en RTX 5090 CUDA a 32K-64K; TTFA real de ~969 ms en la variante de 64 expertos y ~1.016 ms en REAP-50, frente a 1.985 ms de Qwen3.5-4B y 3.936 ms de WebBrain-LingLoop-2. No se declara throughput de decodificación.

## Comparativa con modelos similares

| Modelo | Parametros  | Contexto | BFCL v4 | Long-DOM QF 32K | ToolAcc real | Ref real | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---:|---:|---|---|
| WebBrain-Granite-4.0-H-Tiny (64e, v4) | ~7B totales / 1B activos | 64K | 72,00% | 88,9% | 47,46% | 20,6% | Apache-2.0 | Hugging Face (base, LoRA, GGUF) |
| IBM Granite 4.0 H-Tiny Base | ~7B totales / 1B activos | No disponible | 72,75% | 44,4% | 31,07% | 8,8% | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (no-thinking) | 4B | 32K+ (64K con time out) | 75,50% | 94,4% | 39,55% | 44,1% | No disponible en la fuente | Hugging Face |
| WebBrain-LingLoop-2 | 8B totales / 1,3B activos | No disponible | 70,00% | 33,3% | 28,81% | 26,5% | No disponible | Hugging Face |

La especialización mejora claramente el grounding Long-DOM y el tool calling real respecto al Granite base, aunque Qwen3.5-4B mantiene ventaja en BFCL v4 (75,50% frente a 72,00%) y en recuperación de `ref_id` real (44,1% frente a 20,6%). A cambio, WebBrain-Granite es más rápido en TTFA real (969 ms frente a 1.985 ms) y no incurre en time out a 64K.

## Limitaciones y advertencias
- El adaptador se ha entrenado solo hasta 10.240 tokens; el rendimiento a 32K y 64K se logra por generalización zero-shot y puede degradarse en dominios distintos a los datos de entrenamiento.
- Los idiomas soportados no están documentados; la especialización se ha entrenado con prompts en inglés (etiquetas `<untrusted_page_content>`, `<tool_response>`) y el comportamiento multilingüe es desconocido.
- El adaptador debe aplicarse sobre la versión exacta `ibm-granite/granite-4.0-h-tiny`; combinarlo con otras versiones puede romper la alineación de módulos LoRA.
- Las cifras de benchmarks provienen del propio autor y se midieron en un único entorno (RTX 5090, llama.cpp b13361); no hay validación independiente.
- El modelo hereda los sesgos y el riesgo de alucinación del modelo base de IBM; aunque el autor declara 0,0% de identificadores `ref_id` alucinados en su evaluación, no hay evidencia independiente de ese dato.
- La licencia Apache-2.0 permite uso comercial, pero el autor no detalla restricciones adicionales sobre los datos de entrenamiento ni sobre el uso de las variantes REAP-50 (poda de expertos) que modifican el modelo base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta y se creó el 2026-12-24, por lo que el soporte de la comunidad y la documentación adicional son mínimos.
- No se documenta soporte de visión, audio, ni un modo de razonamiento (thinking) explícito; las aplicaciones que requieran esas capacidades deben usar otro modelo.

## Enlaces
- Hugging Face (adaptador LoRA): https://huggingface.co/webbrain-one/webbrain-granite4-htiny-7b-a1b-lora
- Modelo base IBM Granite 4.0 H-Tiny: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- Variante BF16 fusionada: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-7b-a1b
- Variante GGUF: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-7b-a1b-gguf
- Variante REAP-50 BF16: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b
- Variante REAP-50 LoRA: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b-lora
- Variante REAP-50 GGUF: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b-gguf
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
