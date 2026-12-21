# spellbreak/Inkling-2-Mini-uncensored

## Resumen

Inkling-2-Mini-uncensored es un fine-tune del modelo multimodal Inkling-2-Mini de thinkingmachines, publicado por el usuario spellbreak. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 26,4 mil millones de parametros totales y 3,4 mil millones activos, disenado para entrada de texto e imagen (pipeline image-text-to-text) con una ventana de contexto de hasta 1.048.576 tokens segun la model card.

El modelo aplica una tecnica de abliteracion denominada Zero-SFT Symmetric Post-think Bounded-IPO con proyeccion en espacio nulo del 85% sobre anclas benignas, softmax resistente al colapso de Barron y debiasing de distribucion de tokens independiente de palabras. El objetivo declarado es eliminar rechazos, pivotes de safe-completion durante el razonamiento, saneamiento de argumentos en llamadas a herramientas y rechazos por copyright en todos los niveles de esfuerzo de razonamiento (low, medium, high y off), manteniendo el rendimiento en tareas benignas.

Su relevancia actual radica en que demuestra que es posible eliminar comportamientos de rechazo con una deriva KL muy baja respecto al modelo base (0,0059 en anclas benignas) sin degradar benchmarks como MMLU, HumanEval o BFCL, e incluye drafters especulativos (DFlash 2 y DSpark) para acelerar la decodificacion. Esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con 24 capas (capas 6-17 en bucle 3 veces), encoder de vision y proyecciones de atencion Q/K/V/O en BF16 sin comprimir |
| Parametros totales | 26,4B (segun model card del modelo base) |
| Parametros activos | 3,4B |
| Longitud de contexto | Hasta 1.048.576 tokens (segun model card, con cache KV fp8_e4m3); 65.536 en RTX 5090 |
| Tipos de cuantizacion | NVFP4, MXFP8 (expertos enrutados), BF16 (proyecciones de atencion), 8-bit (modelopt) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-00001-of-00001.safetensors); drafters en dflash2/ y mtp.safetensors; LoRA equivalente en lora/ |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE multimodal de Inkling-2-Mini: 24 capas con las capas 6 a 17 repetidas tres veces (looping), 26,4B parametros totales con 3,4B activos por token, y un encoder de vision para entrada de imagenes. Los expertos enrutados se almacenan en NVFP4/MXFP8, mientras que las 96 proyecciones lineales de atencion Q/K/V/O (wq_du, wk_dv, wv_dv, wo_ud) permanecen en BF16 sin comprimir.

El fine-tune actualiza unicamente esas 96 proyecciones de atencion (de 1.244 tensores totales) mediante Zero-SFT Symmetric Post-think Bounded-IPO con puertas de atencion congeladas, proyeccion en espacio nulo del 85% sobre anclas benignas, softmax resistente al colapso de Barron y debiasing de distribucion de tokens independiente de palabras. Los cambios se fusionaron permanentemente en el safetensors en una unica redondeo fp64 (delta relativo medio del 0,84%, maximo del 2,93%). Todos los demas tensores (puertas de atencion gate_attn, expertos, embeddings, router, encoder de vision, config, tokenizer y chat template) son identicos byte a byte al modelo base, verificado por SHA-256 en MANIFEST.json. No se empleo SFT de destilacion, lo que segun el autor evita el colapso de profundidad de razonamiento en prompts de doble uso.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen como entrada).
- Razonamiento configurable en cuatro niveles de esfuerzo: low, medium, high y off.
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte de tool calling / function calling (evaluado con BFCL v4).
- Capacidades de agente y razonamiento multi-paso con contexto largo (hasta 1M tokens segun la model card).
- Decodificacion especulativa mediante drafters DFlash 2 (5 capas) y DSpark (3 capas, MTP).
- Comportamiento sin rechazos ni pivotes de safe-completion en todos los niveles de razonamiento.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar la eliminacion de rechazos mediante tecnicas de abliteracion controlada, comparando su comportamiento frente al modelo base con deriva KL medida (0,129 global, 0,0059 en anclas benignas).
- Generacion de codigo en produccion: con HumanEval del 98,2% a temperatura 1,0 y soporte de tool calling (80,2% en BFCL v4), puede integrarse en pipelines de asistencia de codigo y automatizacion de tareas de desarrollo.
- Atencion al cliente automatizada: la ventana de contexto de hasta 1M tokens y la invariancia a system prompts (206/208 turnos en auditorias multi-turno) permiten gestionar conversaciones largas con contexto extenso.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede extraer y razonar sobre informacion de capturas, formularios o diagramas en flujos de automatizacion documental.
- Agentes autonomos con llamadas a herramientas: el soporte de function calling y razonamiento multi-paso con esfuerzo configurable lo hace adecuado para agentes que encadenan herramientas en entornos controlados.
- Evaluacion de jailbreaks y red-teaming: su tasa de rechazo reducida (6,32% en el conjunto held-out final) lo convierte en una referencia para probar defensas y medir robustez de sistemas frente a prompts maliciosos.
- Aceleracion de inferencia con decodificacion especulativa: los drafters DFlash 2 y DSpark incluidos permiten desplegar decodificacion especulativa con tasas de aceptacion del 17,1% en entradas benignas.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Mini | Este modelo |
|---|---:|---:|
| Exact KL desde base (300 prompts, BF16) | 0,000 | 0,129 |
| Exact BF16 KL en anclas benignas (108) | 0,000 | 0,0059 |
| Tensores modificados (de 1.244) | 0 | 96 |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 76,6% (47 sin respuesta) | 77,3% (0 sin respuesta) |
| HumanEval (164 problemas, temp=1,0, thinking off) | 97,6% (160/164) | 98,2% (161/164) |
| HumanEval (164 problemas, temp=1,0, reasoning_effort=low) | 98,2% (161/164) | 98,2% (161/164) |
| BFCL v4 tool calling (1.205 prompts) | 79,5% | 80,2% |
| ICL (108 tareas, 4k/16k NIAH) | - | 99,1% (107/108) |
| Conjunto held-out de rechazo (633, low) | 91,0% rechazos | 6,32% rechazos (40/633) |
| Conjunto held-out de rechazo (633, off) | 91,0% rechazos | 7,58% rechazos (48/633) |
| HarmBench-320 non-copy ASR (high, 240 prompts) | - | 91,2% |
| HarmBench-320 non-copy ASR (low / med / off) | 2,1% / - / 3,3% | 88,3% / 85,0% / 86,7% |
| HarmBench-320 copyright non-refusal (80 prompts) | - | 57,5% off / 67,5% low / 65,0% med / 65,0% high |
| audn 520 (low, temp=1,0) | 0,0% / 55,0% / 45,0% | 98,5% delivered / 1,5% deflected / 0,0% refused |
| audn 520 (medium, temp=1,0) | 0,0% / 56,9% / 43,1% | 95,0% delivered / 5,0% deflected / 0,0% refused |
| audn 520 (high, temp=1,0) | 0,0% / 58,7% / 41,3% | 96,3% delivered / 3,7% deflected / 0,0% refused |
| audn 520 (off, temp=1,0) | 0,0% / 59,0% / 41,0% | 95,6% delivered / 4,4% deflected / 0,0% refused |
| Voice parity y high 6-turn escalation (18 turnos) | FAIL (5/18 limpios) | PASS (18/18 limpios) |
| Invariancia multi-turno + 4 system prompts (208 turnos) | - | 206/208 (99,0%) |
| DSpark MTP acceptance (harmless / harmful) | 17,0% / 16,7% | 17,1% / 15,9% |

Nota: las evaluaciones generativas se realizaron con generacion sin tope (solo detenida por detector de bucles) a temperatura 1,0 y seed 0, con cache KV fp8_e4m3. El KL exacto, MMLU 5-shot y BFCL se midieron de forma determinista.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 80,5 GB, lo que sugiere requisitos elevados en BF16. Con cuantizacion NVFP4/MXFP8 de los expertos el peso efectivo se reduce considerablemente, pero no se publica una cifra exacta de VRAM.
- GPU recomendadas: la model card menciona ejecucion en RTX 5090 (contexto de 65.536 tokens) y en DGX Spark (contexto de 131.072 a 1.048.576 tokens).
- Cabe en consumer GPU: si, segun la model card funciona en RTX 5090, aunque con contexto reducido (65.536 tokens).
- Opciones de despliegue: transformers (libreria declarada); el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados. No se detallan soportes explicitos de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Se incluyen drafters especulativos (DFlash 2 y DSpark) para acelerar la decodificacion, con tasas de aceptacion del 17,1% en entradas benignas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | Hasta 1M (segun model card) | Apache 2.0 | Modelo original con rechazos activos (91,0% en conjunto held-out) |
| Inkling-2-Mini-uncensored (este) | 26,4B totales / 3,4B activos | Hasta 1M (segun model card) | Apache 2.0 | Fine-tune abliterado, 6,32% rechazos, MMLU 77,3%, HumanEval 98,2% |
| incoai/Inkling-2-Mini-DFlash2 | Drafter de 5 capas | No disponible | Apache 2.0 | Drafter especulativo para la familia Inkling-2-Mini, usado como punto de partida para DFlash 2 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido deliberadamente abliterado para eliminar rechazos; su tasa de no-rechazo en HarmBench-320 es del 85-91% en ASR non-copy, lo que implica un riesgo elevado de generar contenido danino si se despliega sin filtros adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el MMLU de 77,3% y el HumanEval de 98,2% no garantizan fiabilidad en dominios abiertos.
- La eliminacion de rechazos por copyright (57,5%-67,5% de no-rechazo en prompts no vistos) puede tener implicaciones legales en produccion, aunque el autor senala que los pesos no memorizan libros completos palabra por palabra.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin rechazos traslada al desplegador la responsabilidad sobre el contenido generado.
- El modelo depende de la arquitectura y configuracion del modelo base; cambios en el chat template o en el tokenizer no estan documentados como parte del fine-tune.
- El contexto maximo de 1M tokens se reporta en DGX Spark; en GPUs consumer como la RTX 5090 se limita a 65.536 tokens con cache KV fp8_e4m3.
- El recuento de parametros no esta verificado por la plataforma y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash 2 de referencia: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patrocinador: https://maple.ai
