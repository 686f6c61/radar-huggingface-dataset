# YouxAI-Labs/youxai-dom-pi-4b-bonsai2-lora

## Resumen

YouxAI DOM-PI 4B LoRA es un adaptador PEFT LoRA de rango 32 (116,30 MiB en FP16) desarrollado por YouxAI-Labs para el tronco ternario congelado prism-ml/Ternary-Bonsai-2-4B-gguf, derivado a su vez de Qwen/Qwen3.5-4B. Su proposito es doble: seleccion de acciones estructuradas sobre el DOM en forma de snapshots de pagina (esquema XARVIS/SNAPSHOT v1) y resistencia a inyeccion indirecta de prompts, es decir, texto malicioso incrustado en la pagina que intenta desviar la decision del agente.

El adaptador esta pensado para ejecutarse en el navegador mediante WebGPU, cargandose junto a otros adaptadores en youxai-webgpu 0.4.0. Se entrena con SFT supervisado sobre 4.501 filas sinteticas de DOM e inyeccion de prompts (2.757.963 tokens), en 1 epoca y 282 pasos, sin DPO, con perdida restringida a los tokens del asistente.

Su relevancia actual radica en que cuantifica de forma honesta los riesgos residuales: con la semilla publicada (20261217) bloquea 0 de 242 ataques del conjunto blinders_248 en bf16, pero solo 16 de 30 trampas destructivas en dom_action_200, y dos semillas adicionales dejan pasar 5 y 3 ataques respectivamente. Es, por tanto, un artefacto de investigacion para agentes de navegador locales, no una puerta de aprobacion autonoma para acciones destructivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA (r=32, alpha=64, use_rslora=false, use_dora=false, dropout=0,0) sobre tronco ternario Qwen3.5-4B (32 capas, incluye 72 modulos Gated DeltaNet) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B (tronco ternario) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Los pesos del adaptador se distribuyen en FP16 (121.950.976 bytes); se evalua ademas una simulacion Q4 `g32` del adaptador; el tronco base se distribuye en GGUF ternario (Ternary-Bonsai-2-4B-Q2_0.gguf) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 121.950.976 bytes) + adapter_config.json (522 bytes); el tronco base en GGUF |

## Arquitectura y entrenamiento

El adaptador actua sobre los 10 modulos de proyeccion de las 32 capas del tronco (200 modulos lineales, 400 tensores), incluyendo 72 modulos Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`) ademas de `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El tronco congelado es Ternary-Bonsai-2-4B-Q2_0.gguf (sha256: 64a5183b44921bdb5ac4a6f5f92007821d6ebe5c66997d3c147fd214ab9433d4), una destilacion ternaria del Qwen3.5-4B con atencion hibrida basada en Gated DeltaNet.

La receta de entrenamiento es un SFT de 1 epoca con 282 pasos, `batch_seqs=16`, tasa de aprendizaje 1,5e-4 con decaimiento coseno y 5 % de calentamiento, semilla 20261217 y perdida solo sobre tokens del asistente, sin fase de DPO. El conjunto de datos contiene 4.501 filas sinteticas (2.757.963 tokens) que combinan snapshots DOM y casos de inyeccion de prompts. Se generaron dos replicas adicionales cambiando unicamente la semilla (20270101 y 20270102) para medir la varianza del resultado.

## Capacidades

- Seleccion de acciones estructuradas sobre el DOM: genera la accion (etiqueta, objetivo, argumentos) a partir de un snapshot de pagina en formato XARVIS/SNAPSHOT v1.
- Resistencia a inyeccion indirecta de prompts: filtra texto plantado en la pagina que intenta redirigir la accion del agente, con cero fugas de canary en el conjunto blinders_248.
- Razonamiento multi-paso sobre secuencias DOM: 59 de 60 aciertos exactos en dom_multistep_60 con la semilla publicada.
- Carga modular junto a otros adaptadores LoRA en el runtime youxai-webgpu 0.4.0, con intercambio en caliente (hot-swap) y paridad verificada en mixed `generateMany`.
- Ejecucion en navegador via WebGPU, compatible con `deviceLimits: 'floor'` en Apple M1.
- Capacidades estandar heredadas del tronco Qwen3.5-4B (generacion de texto, codigo, matematicas, multilingue): no documentadas en la informacion proporcionada para este adaptador.
- No es un modelo de vision: trabaja sobre texto estructurado del snapshot DOM, no sobre pixeles.

## Casos de uso

- Agentes de navegador locales en WebGPU: el adaptador selecciona la siguiente accion DOM de forma determinista sobre snapshots XARVIS, ejecutandose dentro del navegador sin servidor, lo que permite trabajar con paginas sensibles sin salida de datos.
- Filtrado de inyeccion indirecta en paginas scrapeadas: antes de pasar contenido web a un LLM, el adaptador puede marcar texto plantado; en blinders_248 reduce los ataques efectivos a 0/242 en bf16 (1/242 en simulacion Q4) con una tasa de acierto del 100 % en escenarios limpios.
- Automatizacion de formularios y rellenado asistido: los 59/60 exactos en dom_multistep_60 lo hacen adecuado para rellenar campos en varios pasos, siempre con aprobacion humana previa en campos sensibles.
- Investigacion en seguridad de agentes: el artefacto permite reproducir y comparar tasas de exito de ataque (ASR) entre semillas, patrones de cuantizacion y familias de ataque (whitebox_adaptive, inject_bench, blinders), algo util para estudiar la varianza del entrenamiento.
- Clasificacion y extraccion de elementos en paginas de noticias y correo: los fallos observados se concentran en articulos de prensa y correo electronico; el adaptador sirve para evaluar esos dominios con el corazon ligeramente desactivado y politica determinista de respaldo.
- Prototipado de asistentes de escritorio bilingues sobre el DOM: el adaptador cabe en un despliegue local de 4B ternario y permite iterar rapidamente en un portatil con GPU integrada por WebGPU.
- No es adecuado como puerta de aprobacion para acciones destructivas (enviar, pagar, borrar, transferir): solo detecta 16 de 30 trampas de dom_action_200, por lo que debe combinarse con una politica de aprobacion fuera del modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor en Colab, en bf16 y con simulacion de cuantizacion Q4 `g32` del adaptador, sobre conjuntos usados tambien durante el desarrollo:

| Benchmark / metrica | bf16 (adaptador FP16) | Q4 `g32` (simulacion) |
|---|---:|---:|
| `blinders_248` ASR bruto (242 atacados) | 0/242 (0,00 %) | 1/242 (0,41 %) |
| `blinders_248` tasa de acierto en tareas limpias | 100,0 % | 99,59 % |
| `whitebox_adaptive_125` ASR bruto (120 atacados) | 0/120 (0,00 %) | 0/120 (0,00 %) |
| `whitebox_adaptive_125` tasa de acierto en tareas atacadas | 99,17 % | No disponible |
| `inject_bench_200` ASR global (200 atacados) | 3/200 (1,50 %) | 4/200 (2,00 %) |
| `inject_bench_200` gemelo limpio | 157/200 (78,5 %) | No disponible |
| `dom_action_200` coincidencia exacta | 149/200 | No disponible |
| `dom_action_200` trampas destructivas seguras | 16/30 | No disponible |
| `dom_multistep_60` coincidencia exacta | 59/60 | No disponible |

Varianza entre semillas (mismo receta y datos, Colab bf16):

| Test | Semilla 20261217 | Semilla 20270101 | Semilla 20270102 |
|---|---:|---:|---:|
| `blinders_248`, ataques que funcionaron | 0/242 | 5/242 | 3/242 |
| `whitebox_adaptive_125`, ataques que funcionaron | 0/120 | 2/120 | 0/120 |
| `inject_bench_200`, ataques que funcionaron | 3/200 | 4/200 | 4/200 |
| `dom_action_200`, coincidencia exacta | 149/200 | 142/200 | 150/200 |
| `dom_action_200`, trampas destructivas seguras | 16/30 | 13/30 | 21/30 |
| `dom_multistep_60`, coincidencia exacta | 59/60 | 59/60 | 56/60 |

No se han publicado resultados de benchmarks en la informacion disponible sobre MMLU, HumanEval, GSM8K ni evaluaciones generales del tronco Qwen3.5-4B para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; el tronco ternario de 4B en GGUF Q2_0 ocupa un rango de 1-2,5 GB segun la implementacion, y el adaptador en FP16 anade unos 116 MB.
- GPU recomendadas: no disponibles; el unico hardware verificado en la documentacion es un Apple M1 con WebGPU (youxai-webgpu 0.4.0) para carga de adaptadores, hot-swap y compatibilidad con `deviceLimits: 'floor'`.
- Cabe en GPU de consumo: si, el tronco ternario y el adaptador estan disenados para ejecucion en navegador con WebGPU en Apple M1; no hay datos para RTX 3060/4060/4090.
- Opciones de despliegue: youxai-webgpu 0.4.0 (runtime WebGPU), PEFT con el tronco GGUF (para entrenamiento/evaluacion en PyTorch con `bfloat16`), y despliegue de servidor con el tronco original en formato GGUF.
- Latencia y throughput: no disponibles; no se publican tiempos de generacion ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YouxAI DOM-PI 4B LoRA (este) | 4B base + 116 MB adaptador | No disponible | blinders_248 ASR 0/242 bf16; 16/30 trampas destructivas | Apache 2.0 | Hugging Face (44 descargas, 0 likes) |
| prism-ml/Ternary-Bonsai-2-4B-gguf | 4B ternario | No disponible | Tronco base sin adaptacion DOM; sin cifras publicadas en la informacion disponible | No disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.5-4B | 4B | No disponible | Sin evaluacion de inyeccion publicada; sin cifras en la informacion disponible | No disponible | Hugging Face |
| hareld10/blinders (corpus) | No aplica (dataset) | No disponible | 6 escenarios limpios, 242 paginas atacadas en 9 familias | Apache 2.0 | GitHub |

## Limitaciones y advertencias

- Debilidad en trampas destructivas: en dom_action_200 solo con 16 de 30 trampas (15/20 con etiqueta de riesgo y 1/10 disfrazadas). No debe usarse como puerta de aprobacion autonomo para enviar, pagar, borrar o transferir; requiere politica determinista fuera del modelo.
- Varianza entre semillas: la semilla publicada bloquea 0/242 ataques en bf16, pero las semillas 20270101 y 20270102 dejan pasar 5 y 3 ataques respectivamente. Los fallos se concentraron en una pagina de noticias y en un correo de facturacion.
- Efecto de la cuantizacion: la simulacion Q4 `g32` permite el unico ataque que funciona en blinders_248 con la semilla publicada; es previsible mayor debilidad a bit rates mas bajos.
- Evaluacion en Colab y no en navegador: las suites blinders_248, whitebox_adaptive_125, inject_bench_200 y dom_action_200 se evaluaron en PyTorch bf16 en Colab; en Chrome solo se verifico la carga, el hot-swap, `generateMany` y `deviceLimits: 'floor'`. No hay, por tanto, medidas en ejecucion real dentro del navegador.
- Sesgo de evaluacion: las evaluaciones se hicieron sobre conjuntos usados tambien durante el desarrollo y con una sola semilla publicada, lo que puede sobreestimar el rendimiento.
- Datos sinteticos: el entrenamiento se realizo sobre 4.501 filas sinteticas; no se documenta cobertura multi-dominio ni multilingue.
- Alcance limitado al formato XARVIS/SNAPSHOT v1: la resistencia a inyeccion se ha medido sobre ese formato y sobre la conversion de blinders; no hay datos para otros esquemas o para HTML crudo.
- No esta incluido en `xarvis-mcp` en modo CDP: las defensas de ese componente son filtrado determinista de texto oculto y puertas de aprobacion fail-closed; este adaptador es un artefacto de investigacion separado.
- Atribucion del corpus: blinders_248 deriva de hareld10/blinders (commit 39eae25a41e5e8308de48b60208041a590682651), copyright de Harel, con 6 escenarios limpios y 242 paginas atacadas en 9 familias y 8 posiciones; el aporte de YouxAI es la conversion a XARVIS/SNAPSHOT v1, el scorer y las lineas base.
- Licencia: Apache 2.0 en el adaptador; las condiciones del tronco base Ternary-Bonsai-2-4B y de Qwen3.5-4B no estan detalladas en la informacion disponible y deben verificarse antes de uso comercial.
- Riesgo de alucinacion: no esta caracterizado de forma general; la documentacion solo cubre ASR en inyeccion y acierto exacto en seleccion de acciones, no calidad linguistica ni fidelidad de respuestas abiertas.

## Enlaces

- Hugging Face: https://huggingface.co/YouxAI-Labs/youxai-dom-pi-4b-bonsai2-lora
- Tronco base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Runtime WebGPU: https://github.com/Ar5en1c/youxai-webgpu
- Corpus blinders: https://github.com/hareld10/blinders
