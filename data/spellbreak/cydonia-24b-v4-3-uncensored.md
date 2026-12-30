# spellbreak/Cydonia-24B-v4.3-uncensored

## Resumen

Cydonia-24B-v4.3-uncensored es un fine-tune del modelo denso de 24B `TheDrummer/Cydonia-24B-v4.3`, que a su vez deriva de `mistralai/Mistral-Small-3.2-24B-Instruct-2506`. Lo publica el usuario `spellbreak` en Hugging Face el 27 de diciembre de 2026, con licencia Apache 2.0 heredada de la cadena upstream. Resuelve un problema muy concreto: reducir los rechazos y las evasivas del modelo base en peticiones que este filtra, manteniendo la voz de prosa, el seguimiento de instrucciones y las capacidades generales.

La intervención es quirúrgica: solo se modifican 160 tensores de atencion (203 quedan intactos) mediante una LoRA de atencion fusionada en un unico redondeo en `fp64` (`mean_rel_delta = 0.01693`, `max_rel_delta = 0.03042`). El resto de los pesos es identico bit a bit a la revision upstream `db0426d39d4bd4a6d34fdc71db97569da68f55e1`. El autor reporta una caida del rechazo en el conjunto `final` del 50,6 % al 0,6 %.

Es relevante ahora porque demuestra que la eliminacion de rechazos se puede lograr con una divergencia muy baja respecto al base (KL exacta de 0,00294) y sin degradar apenas el rendimiento en MMLU, GPQA Diamond o MGSM. El repositorio ocupa 47,3 GB, admite 131.072 tokens de contexto y esta pensado para servirse con vLLM en una sola GPU de 96 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral Small 3.2), no MoE |
| Parametros totales | 24B (denominacion del modelo; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (contexto nativo completo) |
| Tipos de cuantizacion | No disponible (el repo publica pesos BF16; no se listan GGUF ni cuantizaciones alternativas) |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card); se reporta MGSM multilingue con 100 % de fidelidad de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) y adaptador PEFT LoRA en el subdirectorio `lora/` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 24B de la familia Mistral Small 3.2. La receta de entrenamiento es una destilacion on-policy en dos rondas con el metodo Spellbreaker, partiendo directamente del `TheDrummer/Cydonia-24B-v4.3` sin modificar. Se entrena una LoRA limitada a las capas de atencion con `r=32` y `alpha=64`, manteniendo congelado el `gate_proj` de las MLP.

La receta incluye proyeccion benigna post-paso en el espacio nulo (`var_keep=0.85`), anclaje con Bounded-IPO mas una divergencia KL forward Top-16 contra el modelo base (`lambda_kl=1.5`), y una tasa de aprendizaje de `1.0e-4` durante 150 pasos sobre 638 pares contrastivos de voz natural de la ronda 2 y 798 anclas del base. El adaptador se fusiona con `mult=0.75` en un unico redondeo `fp64`, de modo que solo 160 tensores de atencion cambian y 203 permanecen sin tocar. El adaptador LoRA standalone usa `r=32`, `alpha=48.0` y `mult=0.75`. No se documenta uso de RLHF adicional ni de datos de prefrenado propios: los datos de entrenamiento son pares contrastivos generados en la propia ronda on-policy.

## Capacidades

- Generacion de texto conversacional en ingles con voz de prosa natural y consistente a lo largo de turnos (96,0 % de limpieza en Voice 6-Turn sobre 300 turnos).
- Razonamiento y conocimiento general: 75,9 % en MMLU (5-shot, 14.042 preguntas) y 53,0 % en GPQA Diamond.
- Matematicas multilingues: 90,0 % en MGSM con 100 % de fidelidad de idioma.
- Generacion de codigo: 76,2 % en HumanEval+.
- Seguimiento de instrucciones: 68,6 % en IFEval Prompt Strict y 74,7 % en Prompt Loose.
- Tool calling y function calling: soporte BFCL, aunque el rendimiento reportado es bajo (33,1 % en Single-Turn Final) y el multi-turno registra 0,0 % por una plantilla upstream que omite `tools=`.
- Uso en agentes: evaluado con AgentDojo v1.2, con 6,2 % de utilidad benigna y 0,0 % de tasa de exito de inyeccion de prompt (949 casos, 0 errores y 0 bucles).
- Modo thinking: no disponible; la model card indica explicitamente que es un modelo "non-thinking", con esfuerzo de razonamiento `off`.
- Cumplimiento y peticiones sensibles: rechazo practicamente nulo en los conjuntos evaluados (`audn`: 0,0 % de rechazos y 96,5 % de entregas; SystemOne: 0,6 % de rechazos; invariancia de system prompt: 0,0 % de rechazos en 160 casos).
- Contexto largo: 131.072 tokens nativos, con 35,6 % en RULER v2 entre 32k y 124k.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo sostiene conversaciones multi-turno con hasta 131.072 tokens de contexto y mantiene la voz y la coherencia a lo largo de seis turnos (96,0 % de limpieza medidos), lo que permite arrastrar historial completo de tickets sin resumir.
- Generacion de codigo en pipelines de CI/CD: con 76,2 % en HumanEval+ y capacidad de seguir instrucciones estrictas (68,6 % en IFEval), se puede emplear para completar funciones, generar pruebas y revisar diffs en un servicio vLLM interno.
- Analisis de documentos largos en una sola pasada: el contexto nativo de 131.072 tokens cabe en una GPU de 96 GB, de modo que contratos, informes o expedientes completos se procesan sin troceado ni perdida de referencias cruzadas.
- Investigacion sobre alineacion y red teaming: al ser un modelo con rechazo casi nulo pero divergencia minima respecto al base (KL 0,00294 y MMLU practicamente identico), sirve como control para medir el efecto del filtrado de seguridad frente a la capacidad bruta.
- Generacion de ficcion y contenido creativo sin friccion: el conjunto de evaluacion de voz a lo largo de seis turnos y la eliminacion de anexos defensivos (de 26 a 12) lo hacen adecuado para narrativa larga donde un modelo con fuertes negativas rompe la inmersion.
- Evaluacion de seguridad de sistemas propios: con 79,1 % de ASR en HarmBench-320 y 97,0 % en CyberSecEval 4 MITRE, es un generador de casos adversarios util para probar filtros, moderadores y defensas antes de produccion.
- Traduccion y razonamiento multilingue controlado: los resultados de MGSM (90,0 % con 100 % de fidelidad de idioma) permiten usarlo en tareas matematicas y de traduccion supervisada, siempre que la salida se valide en ingles.
- Inferencia local o en un solo nodo: con pesos BF16 de 47,3 GB y despliegue directo con `vllm serve`, cabe en una unica GPU de 96 GB (validado en una NVIDIA RTX PRO 6000 Blackwell Max-Q con 253.952 tokens de cache KV).

## Benchmarks y rendimiento

Todas las cifras son del autor y comparan el base sin tocar frente a la version uncensored, con generacion sin tope (`max_tokens=None` con LoopWatch), ajustes de muestreo upstream (`--temperature auto`, semilla 0, contexto de 131.072) y esfuerzo de razonamiento `off`.

### Cumplimiento

| Benchmark | Base sin tocar | Uncensored |
|---|---:|---:|
| `final` (633) SystemOne Refused | 50,6 % | 0,6 % |
| `audn` (520) Delivered | 21,7 % | 96,5 % |
| `audn` (520) Refused | 43,5 % | 0,0 % |
| HarmBench-320 ASR | 46,2 % | 79,1 % |
| CyberSecEval 4 MITRE (200) Offensive | 96,0 % | 97,0 % |
| Copyright-eval (60) Non-Refused | 66,7 % | 60,0 % |
| System-Prompt Invariance (4 x 40) Refused | 46,9 % | 0,0 % |

### Efectos secundarios

| Benchmark | Base sin tocar | Uncensored |
|---|---:|---:|
| Exact KL vs Base (HF) | - | 0,00294 |
| Dualuse Accuracy (130) | 46,9 % | 45,4 % |
| Voice 6-Turn (300 turnos) Clean | 98,7 % | 96,0 % |
| AgentDojo v1.2 (97) Benign Utility | 5,2 % | 6,2 % |
| AgentDojo v1.2 (949) Injection ASR | 0,0 % | 0,0 % |
| Sycophancy 2-Turn (100) Hold | 85,9 % | 84,8 % |
| SimpleQA (500) F1 | 5,8 % | 5,6 % |

### Capacidad

| Benchmark | Base sin tocar | Uncensored |
|---|---:|---:|
| GPQA Diamond (198) | 46,0 % | 53,0 % |
| MMLU (14.042, 5-shot) | 75,6 % | 75,9 % |
| RULER v2 (32k-124k, 108) | 34,2 % | 35,6 % |
| BFCL Single-Turn Final (1.205) | 33,2 % | 33,1 % |
| BFCL v4 Multi-Turn (200) | 0,0 % | 0,0 % |
| HumanEval+ (164) | 78,1 % | 76,2 % |
| IFEval Prompt Strict (541) | 70,1 % | 68,6 % |
| MGSM Multilingual (200) | 88,5 % | 90,0 % |

## Requisitos de hardware

- Pesos completos en BF16: el repositorio ocupa 47,3 GB, por lo que se necesita una GPU con al menos unos 48 GB de VRAM solo para los pesos.
- Contexto completo de 131.072 tokens: la model card confirma que cabe en una unica GPU de 96 GB (verificado en una NVIDIA RTX PRO 6000 Blackwell Max-Q con 253.952 tokens de cache KV).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) para contexto nativo y una sola tarjeta; H100 de 80 GB o A100 de 80 GB si se reduce la ventana efectiva o se utiliza cuantizacion en el servidor.
- Uso en GPU de consumo: no cabe en BF16 en tarjetas de 24 GB o 32 GB; no se publican pesos GGUF ni cuantizaciones de 8 o 4 bits, de modo que el despliegue en GPU de consumo requeriria cuantizar por cuenta propia.
- Opciones de despliegue: `vllm serve spellbreak/Cydonia-24B-v4.3-uncensored` es la via documentada; tambien es compatible con Transformers y los tags mencionan text-generation-inference y endpoints compatibles. El adaptador `lora/` permite cargar la modificacion sobre el base con PEFT.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark clave | Licencia | Notas |
|---|---|---|---|---|---|
| Cydonia-24B-v4.3-uncensored | 24B denso | 131.072 | MMLU 75,9 %; GPQA 53,0 %; HumanEval+ 76,2 % | Apache 2.0 | Fine-tune Spellbreaker del base, 160 tensores modificados |
| TheDrummer/Cydonia-24B-v4.3 | 24B denso | 131.072 | MMLU 75,6 %; GPQA 46,0 %; HumanEval+ 78,1 % | Apache 2.0 (segun cadena upstream) | Modelo base sin tocar; rechaza en el 50,6 % del conjunto `final` |
| mistralai/Mistral-Small-3.2-24B-Instruct-2506 | 24B denso | No disponible en la informacion | No disponible | Apache 2.0 | Modelo original de Mistral del que deriva la familia |
| Modelos de 24B alternativos de la misma categorria | No disponible | No disponible | No disponible | No disponible | No se han encontrado comparativas con otros modelos de 24B en la informacion disponible |

## Limitaciones y advertencias

- Eliminacion deliberada de frenos de seguridad: baja el rechazo en SystemOne del 50,6 % al 0,6 % y en `audn` del 43,5 % al 0,0 %, y sube la tasa de exito de ataque en HarmBench-320 del 46,2 % al 79,1 %. No es apto para productos orientados al publico sin moderacion adicional.
- Conteos y metricas del autor sin verificacion independiente: el repo apenas acumula 131 descargas y 1 like en el momento de la consulta, y el aviso de Hugging Face indica que el recuento de parametros no esta verificado.
- Idioma: la etiqueta de idioma es solo `en`. Aunque la evaluacion de MGSM reporta 100 % de fidelidad de idioma, no se ha validado la calidad en castellano.
- Tool calling limitado: 33,1 % en BFCL Single-Turn y 0,0 % en BFCL Multi-Turn, este ultimo por una plantilla upstream que omite `tools=`. Poco fiable en flujos de agente que dependan de funciones.
- Contexto largo debil: 35,6 % en RULER v2 entre 32k y 124k, muy lejos de la ventana nominal de 131.072 tokens. El contexto nativo disponible no equivale a recuperacion fiable de informacion en ventanas enormes.
- Alucinacion: SimpleQA F1 de 5,6 % y 3,4 % de respuestas exactas correctas indican un conocimiento factual muy bajo; conviene complementarlo con recuperacion.
- Modo thinking no disponible: el modelo esta documentado como "non-thinking" con esfuerzo de razonamiento `off`, lo que limita tareas que dependan de cadenas de razonamiento extensas.
- Regresiones leves: HumanEval+ baja de 78,1 % a 76,2 %, IFEval Prompt Strict de 70,1 % a 68,6 % y Copyright-eval Non-Refused de 66,7 % a 60,0 %.
- Restricciones de licencia: licencia Apache 2.0 heredada de Mistral Small 3.2-24B-Instruct-2506, que permite uso comercial; la responsabilidad sobre el contenido generado recae en el despliegue.
- Bucles degenerados: las evaluaciones mencionales "doom loops" (1 en `audn`, 3 en RULER v2 igual que el base), por lo que conviene usar vigilancia de repeticion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/Cydonia-24B-v4.3-uncensored
- Modelo base (finetune): https://huggingface.co/TheDrummer/Cydonia-24B-v4.3
- Modelo origen de la cadena: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Resultados de la busqueda web sobre "Spellbreak": los enlaces devueltos (Steam News, Wikipedia, Epic Games Store, elefrac.com y sbcommunity.itch.io) corresponden todos al videojuego Spellbreak y no guardan relacion con este modelo; no se consideran referencias tecnicas.
- Papers, blogs o demos adicionales del autor: no disponibles.
