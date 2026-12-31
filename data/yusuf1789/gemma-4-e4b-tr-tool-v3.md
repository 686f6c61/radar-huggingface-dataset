# yusuf1789/gemma-4-E4B-tr-tool-v3

## Resumen
`yusuf1789/gemma-4-E4B-tr-tool-v3` es un ajuste fino de tipo «refinement» en turco de `google/gemma-4-E4B-it`, orientado a invocacion de herramientas (tool calling / function calling) e instrucciones. Lo desarrolla el usuario yusuf1789 y se distribuye en pesos BF16 fusionados (repo de 16,4 GB) bajo la licencia Gemma. El problema que aborda es concreto: los modelos base pequeños pierden precision al seleccionar herramientas y al seguir formatos JSON estrictos en turco, lo que limita su uso como agentes.

El entrenamiento se apoya en DPO regularizado por KL combinado con mezcla lineal de dos adaptadores LoRA en espacio de pesos, sin un ajuste supervisado masivo adicional. El resultado se presenta como una mejora sobre el modelo base en conocimiento turco, seguido de instrucciones y seleccion multiple de herramientas, manteniendo capacidad en ingles.

Es relevante ahora porque propone un metodo reproducible (los dos adaptadores quedan archivados en `adapters/`) para adaptar un modelo de tipo «E4B» a un nicho idiomatico y de agentes sin degradar capacidades generales, con ventana de contexto nativa de 128K tokens y cuantizaciones GGUF publicadas por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (modelo base: google/gemma-4-E4B-it); detalles internos no disponibles |
| Parametros totales | No disponibles (el nombre de familia indica «E4B»; el recuento no esta verificado en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M (en el repo GGUF); BF16 en el repo principal |
| Idiomas soportados | Turco (tr) y ingles (en) |
| Licencia | Gemma License (`gemma`) |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-4-E4B-it` y se refina mediante DPO regularizado por KL (`beta=0.1`) con dos adaptadores LoRA de rango 16 que despues se fusionan linealmente en BF16. El primer adaptador (`adapters/lora_dpo_en`) se entrena con DPO puro (`lr=1e-5`, 250 pasos) sobre 4.000 pares de preferencia de `nvidia/When2Call` (`train_pref`), con el objetivo de calibrar cuando invocar una herramienta, cuando pedir parametros que faltan y cuando abstenerse. El segundo (`adapters/lora_v3_dpo`) es un DPO hibrido ingles+turco (`lr=1.5e-5`, 320 pasos) que combina 3.000 pares de `When2Call` (50% turco, 50% ingles en system prompts de herramientas) con pares curados en turco sobre llamadas JSON exactas, refusal por parametros incompletos, defensa frente a inyeccion de prompt mediante `<tool_response>` y razonamiento natural en turco.

La fusion final es una mezcla en espacio de pesos: `Base + 0.55 × lora_dpo_en + 0.45 × lora_v3_dpo`. El autor afirma que este esquema consigue «zero catastrophic forgetting», es decir, que la mezcla de adaptadores evita degradar el conocimiento general del modelo base. No se reporta numero de tokens de preentrenamiento ni composicion del corpus del modelo base en la informacion disponible; tampoco se describe ninguna innovacion adicional como atencion lineal o decodificacion especulativa.

## Capacidades
- Generacion de texto conversacional en turco e ingles con ventana de 128K tokens.
- Tool calling / function calling con salida encuadrada en JSON: `tool_call` con `name` y `arguments` (el autor menciona explicitamente las etiquetas `tool_call` y `tool_response`).
- Seleccion multiple de herramientas y abstencion cuando la herramienta es irrelevante (evaluado en BFCL v3 `live_simple`, `live_multiple` e `irrelevance`).
- Seguimiento de instrucciones estrictas, incluidas restricciones de formato, evaluado con IFEval en sus dos modos (`Prompt` e `Inst`).
- Generacion de codigo en Python, evaluada con HumanEval y HumanEval+.
- Razonamiento en turco con «thinking mode» natural segun los pares de preferencia curados (el autor cita trazas de razonamiento extensas en modelos de comparacion, no en este).
- Capacidades multilingues limitadas a turco e ingles segun la model card.
- Modo agente basico: defensa frente a inyeccion de prompt dentro de respuestas de herramienta.

## Casos de uso
- Asistentes de atencion al cliente en turco con herramientas: el modelo puede emitir llamadas JSON a APIs de pedidos, citas o devoluciones y abstenerse cuando faltan parametros, gracias al entrenamiento con preferencias de «refusal por parametros incompletos».
- Orquestacion de agentes con multiples herramientas: en pipelines donde el agente debe elegir entre servicios similares (buscar, crear, consultar), el porcentaje de BFCL `live_multiple` (83,00%) indica capacidad para resolver solapamientos de esquema.
- Integracion en productos con contexto largo: se pueden pasar documentos o historiales de hasta 128K tokens como base de herramientas o de instrucciones; util para SOPs largos en un system prompt.
- Generacion y revision de codigo en entornos turcos: HumanEval 84,8% permite usar el modelo como asistente de completude y de correccion de funciones aisladas en equipos que trabajan en turco.
- Motores de busqueda o automatizacion con RAG y herramientas: el modelo combina seguimiento de instrucciones (IFEval 84,29% en modo Inst) con llamada a herramientas, lo que encaja en flujos de consulta-documento-respuesta con validacion de citas.
- Defensa de prompt injection en agentes: al haber sido entrenado especificamente frente a `<tool_response>` inyectado, sirve para agentes que leen contenido devuelto por herramientas no confiables (paginas web, correos).
- Clasificacion y enrutado de intenciones en backends turcos: con salida JSON forzada via tool calling, el modelo actua como enrutador de chatbot hacia intents y sistemas descendentes.

## Benchmarks y rendimiento

Evaluacion del autor con `llama.cpp` en NVIDIA A100, `Q8_0`, `temperature=0.0`:

| Benchmark | TR-Tool v3 | Gemma 4 E4B-it (base) | Qwen3.5-4B (non-thinking) | Nemotron-3-Nano-4B |
|---|---:|---:|---:|---:|
| Global-MMLU (tr, 300) | 75,33% | 72,67% | 55,33% | 44,67% |
| BFCL v3 `live_simple` (100) | 79,00% | 79,00% | 64,00% | no disponible |
| BFCL v3 `live_multiple` (100) | 83,00% | 81,00% | 80,00% | no disponible |
| BFCL v3 `irrelevance` (100) | 91,00% | 93,00% | 93,00% | no disponible |
| BFCL v3 promedio (300) | 84,33% | 84,33% | 79,00% | no disponible |
| IFEval Prompt Strict (541) | 78,74% | 77,63% | 80,59% | 72,09% |
| IFEval Inst Strict (834) | 84,29% | 83,57% | 86,09% | 71,82% |
| HumanEval (164) | 84,8% | 84,1% | 87,8% | 91,5% |
| HumanEval+ (164) | 80,5% | 82,3% | 84,1% | 86,6% |
| Suite turca de tool calling (10) | 10/10 | 5/10 | no disponible | no disponible |

Notas del autor: Nemotron-3-Nano-4B emite su formato XML nativo (`<function=...>`) y no el JSON `tool_call` que usa el parser BFCL, por lo que se marca como no evaluado. Qwen3.5-4B se ejecuto con `enable_thinking: false` para evitar truncamentos.

## Requisitos de hardware
- El repo BF16 ocupa 16,4 GB, por lo que una carga completa en BF16 exige del orden de 16-17 GB de VRAM; no se especifica el tamanio exacto en parametros.
- Para inferencia cuantizada en GGUF existen Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo GGUF; no se publican tamanios de archivo concretos, por lo que no se puede estimar VRAM por cuantizacion con datos del autor.
- GPU recomendadas para el modelo base y BF16: A100 u H100 (el autor cita A100 para sus evaluaciones); en consumer, GPUs con 24 GB o mas (RTX 3090, RTX 4090) son el rango natural para versiones cuantizadas. No hay medicion publicada para consumer.
- Cabe en consumer GPU en formato cuantizado (Q4_K_M es la opcion tipica), siempre que se acepte una ventana de contexto reducida; no hay datos de consumo medidos.
- Opciones de despliegue: transformers (ejemplo de codigo incluido), llama.cpp (usado por el autor con servidor propio) y, a partir de los GGUF, Ollama o LM Studio; vLLM y TGI no aparecen mencionados en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo indica A100 como hardware de evaluacion con `temperature=0.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 prom. | IFEval Inst | HumanEval | Licencia |
|---|---|---:|---:|---:|---:|---|
| TR-Tool v3 | no disponible (familia «E4B») | 128K | 84,33% | 84,29% | 84,8% | Gemma |
| Gemma 4 E4B-it | no disponible | no disponible | 84,33% | 83,57% | 84,1% | Gemma |
| Qwen3.5-4B (non-thinking) | ~4B | no disponible | 79,00% | 86,09% | 87,8% | no disponible |
| Nemotron-3-Nano-4B | ~4B | no disponible | no disponible | 71,82% | 91,5% | no disponible |

En tool calling en turco, TR-Tool v3 dobla al base en la suite propia (10/10 frente a 5/10). En cambio, pierde 1,8 puntos en HumanEval+ frente al base (80,5% frente a 82,3%) y 2 puntos en BFCL `irrelevance` (91% frente a 93%), lo que el propio autor deja en la tabla.

## Limitaciones y advertencias
- Las cifras de benchmark son autoevaluadas por el autor, sin replicacion independiente; los tamaños de las muestras de BFCL (100 por tarea) son pequenos.
- La mejora en `irrelevance` de BFCL es negativa (91% frente a 93% del base): mayor tendencia a invocar una herramienta cuando no toca.
- HumanEval+ baja 1,8 puntos respecto al base: no es una mejora uniforme en codigo.
- El modelo cubre solo turco e ingles; no hay soporte declarado para otros idiomas, y la calidad fuera de esos dos idiomas no esta evaluada.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de factibilidad ni de calibracion en la informacion disponible.
- Sesgos: no se documentan analisis de sesgo en la model card.
- Licencia Gemma: impone condiciones de uso de Google, con requisitos de redistribucion y uso aceptable. No es una licencia permisiva libre de restricciones; hay que revisar los terminos antes de uso comercial.
- No hay informe de descargas ni likes (0 en ambos campos), lo que indica ausencia de validacion por la comunidad.
- Los pesos se distribuyen como mezcla fusionada de DPO; no hay versiones separadas de los adaptadores para experimentar con pesos distintos a 0,55/0,45.
- La defensa frente a inyeccion de prompt en `<tool_response>` se presenta como propiedad entrenada, no como garantia; conviene mantener validacion externa de las llamadas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-tool-v3
- Cuantizaciones GGUF: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-tool-v3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de preferencias usado: `nvidia/When2Call`
- Repositorios de evaluacion citados: `evalplus`, `google/IFEval`, `CohereLabs/Global-MMLU`, BFCL v3
