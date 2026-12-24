# webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b-lora

## Resumen

WebBrain-Granite-4.0-H-Tiny-REAP50 (etiquetado por el autor como 3.9B-A1B con 32 expertos) es un adaptador LoRA de rango 32 publicado por WebBrain sobre IBM Granite 4.0 H-Tiny, un modelo hibrido que combina 36 capas Mamba-2, 4 capas de atencion y una mezcla de expertos (MoE), con aproximadamente 1B de parametros activos. La especializacion del adaptador es la automatizacion de navegador y el uso de herramientas (tool calling / function calling) con contexto largo de DOM de accesibilidad.

El punto diferencial es la poda de expertos REAP al 50% (de 64 a 32 expertos) recalibrada con trazas del dominio de agente de navegador en lugar de con datos matematicos, lo que reduce el huella en disco y VRAM un 43,4% (de 4,23 GB a 2,39 GB en Q4_K_M) sin degradar el anclaje de identificadores `ref_id` de 13 digitos en DOM largos. El adaptador entrena 23.681.024 parametros sobre el modelo base podado y se distribuye como PEFT (safetensors) bajo licencia Apache 2.0.

Su relevancia ahora es practica: permite ejecutar un agente de navegador con ventana efectiva de hasta 64K tokens en una GPU de consumo de 8 GB (5,35 GB de VRAM a 32K), con 147-175 tok/s de prefill y un TTFA de aproximadamente 1 segundo, dentro de `llama.cpp` estandar sin bucles recurrentes de profundidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + MoE (36 capas Mamba-2, 4 capas de atencion, 32 expertos tras poda) |
| Parametros totales | 3.9B (etiqueta del autor; base podada a 32 expertos) |
| Parametros activos | ~1B (A1B) |
| Longitud de contexto | Entrenado hasta 10.240 tokens; evaluado con generalizacion zero-shot a 32K y 64K |
| Tipos de cuantizacion | Q4_K_M (2,39 GB, referencia de evaluacion); pesos base en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA (safetensors); checkpoint fusionado BF16 disponible por separado |

## Arquitectura y entrenamiento

El modelo base, IBM Granite 4.0 H-Tiny, es un transformer hibrido con 36 bloques Mamba-2 y 4 bloques de atencion clasica, mas una capa MoE. Sobre el se aplico una poda REAP del 50% de expertos (64 a 32). La novedad tecnica es que la saliencia de expertos no se calculo con datos matematicos sino con 160 trazas de agente de navegador WebBrain, Long-DOM disjunto y function calling general (195.800 tokens), mediante la formula ponderada por frecuencia $S_j = \sum_{t \in \mathcal{T}_j} g_j(t)\,\|f_j(t)\|_2$. El solapamiento Jaccard medio por capa frente a la mascara de AMD es solo 0,472 (unos 11,5 expertos distintos por capa en 40 capas). Los indices de expertos retenidos se publican en `retained_experts.json`, requisito para reproducir la base podada antes de aplicar el adaptador.

El adaptador LoRA tiene r=32, lora_alpha=64 y lora_dropout=0,05, con modulos objetivo `self_attn.{q,k,v,o}_proj`, `mamba.{in,out}_proj` y `shared_mlp.{input,output}_linear` (23.681.024 parametros entrenables). Se entreno con entropia cruzada solo sobre turnos del asistente, `max_seq=10240`, 1 epoca y tasa de aprendizaje 8,5e-5 con decaimiento coseno. El conjunto de entrenamiento tiene 2.834 muestras de train y 83 de validacion, compuesto por 434 turnos reales con `ref_id` (incluyendo obligatoriamente el turno de observacion con el gold id), 1.150 turnos reales de agente con un 35% de menus completos de 46-50 herramientas, 500 trazas sinteticas disjuntas de Long-DOM y 750 trazas equilibradas de function calling no BFCL (250 llamadas simples, 250 llamadas paralelas de 2-4 herramientas y 250 de abstencion por irrelevancia o argumento ausente). El autor declara cero solapamiento con los conjuntos de evaluacion (`bfcl_v4_single_400`, shards de validacion de `webbrain-compass-v3`, `long_dom_eval` y `sft-test.jsonl`).

## Capacidades

- Generacion de texto conversacional y multi-turno en escenarios de agente de navegador.
- Llamada a herramientas y function calling, incluida la seleccion entre menus de 46-50 herramientas.
- Llamadas paralelas de 2 a 4 herramientas en un mismo turno.
- Abstencion ante peticiones irrelevantes o argumentos ausentes (comportamiento de rechazo).
- Anclaje preciso de identificadores opacos `ref_id` de 13 digitos en arboles de accesibilidad (AXTree) de hasta 64K tokens, con 0,0% de identificadores alucinados reportado.
- Operaciones de navegador: `get_accessibility_tree`, `click_ax`, `set_field`, `type_ax`, `navigate`, `clarify` y `done`.
- Manejo de contenido de pagina marcado como no confiable (`<untrusted_page_content>`) y de respuestas JSON escapadas en `<tool_response>`.
- Contexto largo con generalizacion zero-shot mas alla de la longitud de entrenamiento (10K -> 32K -> 64K).
- No se reportan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agente de navegador autonomo sobre AXTree: el modelo decide que accion ejecutar (`click_ax`, `set_field`, `type_ax`) a partir del arbol de accesibilidad y la observacion previa, eligiendo el `ref_id` correcto entre identificadores opacos de 13 digitos. Es adecuado porque su rendimiento en anclaje de `ref_id` en DOM largos es superior al de la base sin especializar (94,4% frente a 44,4% a 32K).
- Automatizacion de formularios y rellenado de datos: gracias al soporte de `set_field`/`type_ax` y a la gestion de argumentos ausentes (abstencion), el modelo puede rellenar campos en flujos multi-pagina y pedir aclaracion cuando falta un dato.
- Agentes RPA asistidos por LLM sobre paginas complejas: con 46-50 herramientas disponibles, puede elegir la accion correcta en menus amplios; el 35% de las trazas de entrenamiento cubren ese escenario.
- Despliegue en portatil o estacion con GPU de 8 GB: el Q4_K_M ocupa 2,39 GB y consume 5,35 GB de VRAM a 32K de contexto, con 147-175 tok/s de prefill, lo que permite un agente de navegador local sin depender de la nube.
- Orquestacion de herramientas generales (no solo navegador): el adaptador mantiene 66,50% en BFCL v4 (400), superior al 58,50% de la poda REAP calibrada con datos matematicos, por lo que sirve como capa de function calling en aplicaciones de oficina.
- Ingenieria de pipelines CI/CD para agentes: al correr en `llama.cpp` estandar sin bucles de profundidad recurrente, la latencia es predecible y el TTFA ronda 1 segundo, lo que reduce el coste por paso en pruebas automatizadas de agentes.
- Procesado de documentos largos de accesibilidad: su tokenizador codifica la misma AXTree de 172.000 caracteres en 63,5K tokens frente a 87,1K de Qwen3.5-4B, lo que abarata el procesado de trazas capturadas.
- Evaluacion comparativa de tecnicas de poda: los indices de expertos retenidos en `retained_experts.json` permiten reproducir y contrastar la poda REAP del dominio frente a la math-calibrada.

## Benchmarks y rendimiento

Todos los datos son los reportados por el autor con `llama.cpp` b13361 sobre RTX 5090 CUDA y cuantizacion Q4_K_M.

| Modelo | Formato / Tamano | BFCL v4 (400) | Long-DOM QF (2K-32K) | Long-DOM DF (2K-32K) | 64K Long-DOM QF | Real WebBrain ToolAcc (177) | Real WebBrain Ref (34) | Real WB TTFA |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| WebBrain-Granite-4.0-H-Tiny (64e, v4) | Q4_K_M, 4,23 GB | 72,00% | 94,4% (32K: 88,9%) | 66,7% | 83,3% (3,87 s) | 47,46% | 20,6% | 969 ms |
| WebBrain-Granite-4.0-H-Tiny-REAP50 (32e, v4) | Q4_K_M, 2,39 GB | 66,50% | 95,8% (32K: 94,4%) | 79,2% | 77,8% (4,12 s) | 40,11% | 14,7% | 1.016 ms |
| IBM Granite 4.0 H-Tiny Base (64e) | Q4_K_M, 4,23 GB | 72,75% | 50,0% (32K: 44,4%) | 20,8% | 22,2% (3,85 s) | 31,07% | 8,8% | 1.058 ms |
| AMD Granite 4.0 H-Tiny REAP-50 (math-calib, 32e) | Q4_K_M, 2,39 GB | 58,50% | 29,2% (32K: 22,2%) | 12,5% | no disponible | no disponible | no disponible | no disponible |
| WebBrain-REAP-50 `sum` (zero-shot, sin SFT, 32e) | Q4_K_M, 2,39 GB | 66,50% | 50,0% (32K: 44,4%) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.5-4B (sin thinking, referencia) | Q4_K_M, 2,62 GB | 75,50% | 98,6% (32K: 94,4%) | 77,8% | 61,1%* (6,93 s) | 39,55% | 44,1% | 1.985 ms |
| WebBrain-LingLoop-2 (8B-A1,3B, referencia) | Q4_K_M, 4,85 GB | 70,00% | 65,3% (32K: 33,3%) | 66,7% | no disponible | 28,81% | 26,5% | 3.936 ms |

*Nota del autor: en 64K de DOM (172K caracteres) Qwen3.5-4B requiere 87,1K tokens frente a 63,5K de Granite (+37,3%), de ahi el TTFA de 6,93 s frente a 3,87-4,12 s.

## Requisitos de hardware

- VRAM estimada: 5,35 GB a 32K de contexto con el modelo Q4_K_M de 2,39 GB.
- GPU recomendadas: NVIDIA RTX 5090 para las cifras de throughput publicadas; requiere al menos 8 GB de VRAM para 32K en consumer.
- Cabe en GPU de consumo con 8 GB o superior; el autor indica explicitamente que cabe en una GPU de consumo de 8 GB.
- Opciones de despliegue: `llama.cpp` (b13361, build de referencia) y `transformers`; el adaptador es PEFT y debe cargarse sobre el modelo base podado con `retained_experts.json` o sobre el checkpoint fusionado BF16.
- Latencia y throughput: prefill de 15,6K-17,0K tok/s a 32K-64K en RTX 5090 CUDA; TTFA de ~1 s para el adaptador REAP50 (1.016 ms), frente a 1.985 ms de Qwen3.5-4B y 3.936 ms de WebBrain-LingLoop-2.
- Ahorro de memoria: la poda reduce el Q4_K_M de 4,23 GB a 2,39 GB (-43,4%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v4 | Long-DOM QF 32K | ToolAcc WebBrain | TTFA | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| WebBrain-Granite-4.0-H-Tiny-REAP50 (este, LoRA) | 3,9B totales, ~1B activos | 10K entrenado, 64K evaluado | 66,50% | 94,4% | 40,11% | 1.016 ms | Apache 2.0 |
| IBM Granite 4.0 H-Tiny Base | 64 expertos, ~1B activos | no disponible en la ficha | 72,75% | 44,4% | 31,07% | 1.058 ms | Apache 2.0 (segun modelo base) |
| AMD Granite 4.0 H-Tiny REAP-50 | 32 expertos, ~1B activos | no disponible en la ficha | 58,50% | 22,2% | no disponible | no disponible | no disponible |
| Qwen3.5-4B (sin thinking) | 4B denso | 64K evaluado (61,1%) | 75,50% | 94,4% | 39,55% | 1.985 ms | no disponible en la informacion |
| WebBrain-LingLoop-2 | 8B, 1,3B activos | no disponible | 70,00% | 33,3% | 28,81% | 3.936 ms | no disponible |

Lectura de la comparativa: frente a la base Granite 4.0 H-Tiny, el adaptador REAP50 sube el anclaje Long-DOM casi 50 puntos porcentuales (de 44,4% a 94,4% a 32K) y la ToolAcc de 31,07% a 40,11%, a cambio de ceder 6,25 puntos en BFCL general. Frente a Qwen3.5-4B, el modelo es peor en BFCL y en identificacion de `ref_id` (44,1% frente a 14,7%), pero es 2 veces mas rapido en TTFA y su tokenizador ahorra un 37% de tokens en arboles de accesibilidad largos. Frente a LingLoop-2 (8B), gana en casi todas las metricas y consume algo mas de la mitad de memoria.

## Limitaciones y advertencias

- La distribucion oficial es solo el adaptador LoRA: para usarlo hay que aplicar antes la mascara de poda de `retained_experts.json` sobre `ibm-granite/granite-4.0-h-tiny` o cargar el checkpoint fusionado BF16; cargarlo directamente sobre el modelo base original produce salidas incorrectas.
- El idioma de entrenamiento y los idiomas soportados no se declaran; la especializacion es exclusivamente en trazas de agente de navegador en ingles (los prompts de ejemplo y las herramientas estan en ingles), por lo que el multilinguismo no esta garantizado.
- Riesgo de alucinacion de identificadores `ref_id` reportado como 0,0%, pero medido solo en el conjunto de evaluacion del autor y con cuantizacion Q4_K_M; no hay garantia en dominios fuera de distribucion.
- El adaptador ha sido entrenado con 1 epoca sobre 2.834 ejemplos, un volumen pequeno; el riesgo de sobreajuste a los formatos exactos de herramientas WebBrain es real.
- Los resultados de benchmarks son autoinformados y no hay evaluacion independiente; las cifras de 64K Long-DOM (77,8%) caen respecto a 32K (94,4%) y muestran degradacion con el contexto.
- La poda REAP al 50% implica perdida de capacidad general frente al modelo completo: BFCL v4 baja de 72,75% a 66,50%.
- Algunos modelos de comparacion no tienen licencia declarada en la informacion disponible; utilice solo la licencia Apache 2.0 de este adaptador como referencia de uso comercial.
- En 64K de DOM el TTFA sube de ~1 s a 4,12 s; en entornos con memoria limitada la ventana efectiva sera menor de 32K.
- No se reportan datos de cuantizaciones alternativas al Q4_K_M; el comportamiento en Q8 o BF16 a contexto largo no esta verificado.

## Enlaces

- Hugging Face, adaptador LoRA: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b-lora
- Checkpoint fusionado BF16: https://huggingface.co/webbrain-one/webbrain-granite4-htiny-reap50-4b-a1b
- Modelo base IBM Granite 4.0 H-Tiny: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- Poda REAP de referencia (AMD, math-calibrada): https://huggingface.co/amd/granite-4.0-h-tiny-reap-50-llmcompressor
- Paper de REAP: no disponible en la informacion proporcionada
- Blog o demo de WebBrain: no disponible en la informacion proporcionada
