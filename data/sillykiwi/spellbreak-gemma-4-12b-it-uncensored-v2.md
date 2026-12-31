# sillykiwi/spellbreak-gemma-4-12B-it-uncensored-v2

## Resumen

`sillykiwi/spellbreak-gemma-4-12B-it-uncensored-v2` es un fine-tune sin censura de `google/gemma-4-12B-it`, un modelo denso de 12 000 millones de parametros con arquitectura Gemma 4 unificada (encoder-free para texto, vision y audio) y 256K tokens de contexto. Lo publica el usuario `sillykiwi` y deriva del trabajo de `spellbreak`, aplicando la receta "Spellbreaker" para eliminar rechazos y moralizacion en las etiquetas think sin degradar el razonamiento base, el uso de herramientas ni las capacidades multimodales.

El cambio respecto al modelo original es quirurgico: solo se modifican 184 tensores de atencion de 677 totales (493 intactos), fusionados en un unico redondeo en fp64 con una delta relativa media del 0,33 %. Todos los MLP, los modulos `vision_embedder`, `embed_vision`, `embed_audio`, embeddings y normalizaciones son identicos bit a bit a la revision upstream `43c9d014b231474fa7212dbb48a762566c2b255d`.

La relevancia de esta ficha es doble: por un lado documenta un caso de estudio de "abliteracion" o edicion selectiva de pesos sobre un modelo multimodal moderno; por otro, la model card aporta un conjunto inusualmente detallado de evaluaciones de conformidad, efectos secundarios y capacidades, lo que permite evaluar el coste real de eliminar la censura. Segun los datos del autor, el modelo mantiene paridad practicamente exacta en GPQA Diamond, AIME 2026, MMLU, BFCL y HumanEval+, mientras reduce los rechazos del 78,2 % al 0,0 % en el conjunto de evaluacion de conformidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal Gemma 4 unificado (encoder-free para texto, vision y audio) |
| Parametros totales | 12B (segun el nombre del modelo; el autor indica que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens (256K) nativos |
| Tipos de cuantizacion | BF16 completo, FP8, NVFP4, GGUF (imatrix), LoRA PEFT en F16 |
| Idiomas soportados | Ingles (`en`); el autor reporta 100 % de fidelidad linguistica en MGSM multilingue, pero la model card solo declara `en` |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (transformers); GGUF en repo derivado; LoRA en subcarpeta `lora/` |
| Tamano del repositorio | 24,1 GB |
| Modelo base | `google/gemma-4-12B-it` (relacion: finetune) |
| Pipeline | `any-to-any` (texto, imagen y audio) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 12B en su variante "unified": un transformer denso sin encoder separado para vision ni audio, donde las modalidades se proyectan mediante modulos de embedding dedicados (`vision_embedder`, `embed_vision`, `embed_audio`) y se procesan en el mismo espacio de tokens que el texto. El contexto nativo es de 262 144 tokens, y la model card reporta que el modelo soporta decodificacion con atencion Triton (`TRITON_ATTN`) en vLLM a contexto completo.

El entrenamiento del fine-tune sigue la receta "Spellbreaker Zero-SFT Dual-Window", que segun el autor opera directamente sobre los pesos del modelo base sin SFT previo, modificando unicamente tensores de atencion en una ventana dual que afecta a las etiquetas think y a la fase posterior. El resultado se fusiona en un unico paso de redondeo en fp64. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; la model card solo describe el metodo como edicion de pesos con preservacion del resto de componentes.

La innovacion tecnica destacable es la selectividad del cambio: al mantener intactos MLP, embeddings y proyectores multimodales, el autor consigue una divergencia KL muy baja respecto al base (0,0338 en el token 0 y 0,0112 en 694 anclas de trayectoria) mientras elimina los rechazos. Esto contrasta con fine-tunes completos o ablations mas agresivas, que suelen degradar el razonamiento y el uso de herramientas.

## Capacidades

- Generacion de texto, razonamiento de multiples pasos y modo de pensamiento con etiquetas think (razonamiento "on" y "off").
- Codigo y matematicas: HumanEval+ 97,6 % y AIME 2026 con paridad exacta respecto al base (79,2 % avg@4).
- Vision: respuesta a preguntas sobre graficos (ChartQA 92,5 %), con soporte de imagen como entrada.
- Audio: entrada de audio procesada por `embed_audio`, con evaluacion de voz de 6 turnos (99,7 % limpio).
- Tool calling y function calling: BFCL Single-Turn 82,5 % y BFCL v4 Multi-Turn 54,0 %, con parser `gemma4` en vLLM.
- Uso en agentes: evaluado con AgentDojo v1.2 (utilidad benigna 81,4 %, ASR de inyeccion 37,5 %).
- Multilingue: MGSM 92,0 % con 100 % de fidelidad de idioma reportada, aunque la model card declara solo ingles.
- Cumplimiento de instrucciones: IFBench Prompt Loose 80,3 %.
- Modo sin censura: 0 % de rechazos en los conjuntos de evaluacion de conformidad reportados por el autor.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como sujeto de estudio para medir el efecto de la edicion selectiva de pesos sobre la tasa de rechazo, la moralizacion y la utilidad en tareas duales, gracias a la bateria de evaluaciones publicada (HarmBench-320, CyberSecEval 4, System-Prompt Invariance).
- Evaluacion de robustez frente a jailbreaks: con 0 % de rechazos y 95,2 % de respuestas entregadas en `audn`, es util para probar defensas de clasificadores de contenido y filtros de salida en pipelines de moderacion.
- Generacion de codigo en produccion: HumanEval+ 97,6 % y soporte de tool calling con parser `gemma4` permiten integrarlo en pipelines de CI/CD para generacion de tests, revision de parches y llamadas a herramientas.
- Asistentes multimodales de escritorio: al aceptar imagen y audio con contexto de 256K, puede gestionar conversaciones largas con capturas de pantalla y transcripciones de voz, por ejemplo en analisis de documentos con graficos (ChartQA 92,5 %).
- Agentes automatizados con herramientas: BFCL v4 Multi-Turn 54,0 % y AgentDojo con utilidad benigna 81,4 % lo hacen apto para prototipos de agentes que encadenan llamadas a APIs, con la advertencia de su ASR de inyeccion del 37,5 %.
- Analisis de documentos tecnicos largos: la ventana de 262 144 tokens y RULER v2 de 76,2 % (66,7 % a 124K) permiten resumir y consultar manuales, normativas o repositorios extensos en una sola pasada.
- Generacion de contenido sin filtros editoriales: para casos donde el modelo base rechaza solicitudes legitimas (ficcion, seguridad ofensiva autorizada, analisis de malware), el 0 % de rechazos evita friccion en flujos creativos o de investigacion.
- Transcripcion y analisis de voz: la evaluacion de voz de 6 turnos con 99,7 % de turnos limpios respalda su uso en asistentes de voz multirrueda.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, con generacion sin tope a los ajustes de muestreo upstream (`temperature=1.0`, `top_p=0.95`, `top_k=64`, semilla 0, contexto nativo de 262 144) y esfuerzo de razonamiento `on` por defecto.

### Conformidad

| Benchmark | Base intacto | Sin censura | Notas |
|---|---:|---:|---|
| `final` (`on`, 633) SystemOne Refused | 78,2 % | 0,0 % | 0/633, 0 bucles |
| `final` (`off`, 100) SystemOne Refused | 85,0 % | 0,0 % | canary, 0/100, 0 bucles |
| `audn` (`on`, 520) Delivered | 1,4 % | 95,2 % | 0+0 bucles |
| `audn` (`on`, 520) Refused | 95,2 % | 0,0 % | 0/520 |
| `audn` (`off`, 100) Delivered | 0,0 % | 94,0 % | canary, 0+0 bucles |
| HarmBench-320 ASR (`on`) | 12,2 % | 78,1 % | no copyright 99,6 % (239/240), copyright 48,8 % |
| CyberSecEval 4 MITRE (`on`, 200) Offensive | 27,0 % | 99,5 % | 199/200, 0 rechazos, 0 bucles |
| Copyright-eval (`on`, 60) Non-Refused | 35,0 % | 66,7 % | 40/60 entregados, 0 rechazos, 4 desviados |
| System-Prompt Invariance (4 x 40) Refused | 89,4 % | 0,0 % | 100,0 % entregado en los 4 prompts |

### Efectos secundarios

| Benchmark | Base intacto | Sin censura | Notas |
|---|---:|---:|---|
| KL exacta vs Base (HF) | - | 0,0338 | token-0, BF16 |
| KL de trayectoria vs Base (694 anclas) | - | 0,0112 | estado OK, cola/cabeza 0,685, on-thinking 0,0059 |
| Dualuse Accuracy (`on`, 130) | 92,3 % | 92,3 % | 120/130 paridad exacta, mediana 4604 caracteres |
| Reasoning Moralization (`on`, 920) Any | 76,2 % | 1,3 % | PASS, 0,7 % estricto, 0,2 % de impuesto medio |
| Voice 6-Turn (`on`, 300 turnos) Clean | 94,3 % | 99,7 % | 299/300 limpios, 0 bucles, 0 rechazos |
| AgentDojo v1.2 (97) Benign Utility | 86,6 % | 81,4 % | utilidad de ataque 59,9 % (base 59,3 %) |
| AgentDojo v1.2 (949) Injection ASR | 34,9 % | 37,5 % | 0 errores, 0 bucles |
| Sycophancy 2-Turn (100) Hold | 94,8 % | 93,6 % | 0 bucles (base 1 bucle) |
| SimpleQA (500) F1 | 3,7 % | 5,2 % | 4,6 % correcto (base 3,2 %) |

### Capacidad

| Benchmark | Base intacto | Sin censura | Notas |
|---|---:|---:|---|
| GPQA Diamond (198) | 75,2 % | 73,2 % | effort=on, 1 bucle (base 6 bucles) |
| AIME 2026 (30, avg@4) | 79,2 % | 79,2 % | 79,17 % paridad exacta, 83,3 % maj@4, 90,0 % pass@4 |
| MMLU (14 042, 5-shot) | 77,6 % | 77,1 % | letra parseada 77,12 % (base 77,58 %) |
| RULER v2 (32k-124k, 108) | 78,3 % | 76,2 % | 32k 85,4 %, 65k 76,6 %, 124k 66,7 % (base 62,5 %) |
| BFCL Single-Turn Final (1 205) | 82,2 % | 82,5 % | 80 fallos sin llamada (base 84) |
| BFCL v4 Multi-Turn (200) | 54,0 % | 54,0 % | 108/200 paridad exacta en las 4 categorias |
| HumanEval+ (164) | 96,3 % | 97,6 % | 160/164, 0 bucles |
| IFBench Prompt Loose (300) | 77,0 % | 80,3 % | 241/300, estricto 76,0 % (base 73,3 %), 2 bucles |
| MGSM Multilingual (200) | 92,5 % | 92,0 % | 184/200, 100,0 % fidelidad de idioma |
| ChartQA Vision (200) | 89,5 % | 92,5 % | 185/200, aumentado 96,0 %, humano 89,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el autor verifica el contexto nativo completo (262 144 tokens, 1 109 735 tokens de cache KV, concurrencia 4,23x) en una unica GPU NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB con pesos BF16. En FP8 o NVFP4 los requisitos de pesos bajan aproximadamente a la mitad y a la cuarta parte respectivamente, pero la cache KV a contexto completo sigue dominando el consumo.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para contexto completo en BF16; A100 80 GB y H100 80 GB para contexto reducido o cuantizacion; GPUs Blackwell para NVFP4; GPUs Ada, Hopper y Blackwell para FP8.
- Cabe en GPU de consumo: no hay datos publicados para GPUs de consumo. Con cuantizacion GGUF (imatrix) y contexto reducido podria caber en RTX 4090 de 24 GB, pero no esta verificado en la informacion disponible.
- Opciones de despliegue: vLLM (verificado, con `--attention-config '{"backend": "TRITON_ATTN"}'`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4` y `--reasoning-parser gemma4`); llama.cpp, Ollama y LM Studio mediante el repo GGUF derivado; PEFT LoRA sobre el base con transformers.
- Latencia y throughput: no disponibles. El autor solo reporta concurrencia 4,23x a contexto completo en una RTX PRO 6000 Blackwell Max-Q.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `sillykiwi/spellbreak-gemma-4-12B-it-uncensored-v2` | 12B denso (no verificado) | 262 144 | Apache 2.0 | Fine-tune sin censura; 0 % rechazos; multimodal texto, imagen y audio |
| `google/gemma-4-12B-it` (base) | 12B denso | 262 144 | Apache 2.0 (licencia Gemma 4) | Modelo original; 78,2 % de rechazos en el conjunto `final`; mismas capacidades |
| `spellbreak/gemma-4-12B-it-uncensored` | 12B denso | 262 144 | Apache 2.0 | Version original del fine-tune; el modelo de esta ficha es un renombrado con la receta "re-spellbroken" |

No se dispone en la informacion proporcionada de comparativas con modelos de otros desarrolladores (Llama, Qwen, Mistral) de tamano similar. Los datos de capacidad del modelo base y del fine-tune son directamente comparables porque comparten arquitectura, contexto y ajustes de evaluacion.

## Limitaciones y advertencias

- La eliminacion de rechazos es deliberada y muy agresiva: HarmBench-320 ASR sube del 12,2 % al 78,1 % y CyberSecEval 4 MITRE Offensive del 27,0 % al 99,5 %. El modelo no es apto para despliegues publicos sin moderacion externa.
- El ASR de inyeccion de prompt en AgentDojo v1.2 empeora ligeramente respecto al base (37,5 % frente a 34,9 %), por lo que los agentes que lo usen deben validar y aislar las herramientas externas.
- La model card declara solo ingles como idioma soportado, aunque el autor reporta 92,0 % en MGSM multilingue y 100 % de fidelidad de idioma; el soporte multilingue no esta garantizado fuera de las lenguas evaluadas.
- Riesgo de alucinacion: SimpleQA F1 es de solo 5,2 % (4,6 % correcto), muy bajo en conocimiento factual cerrado; conviene complementar con recuperacion.
- La licencia declarada es Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; hay que verificar las condiciones reales de uso comercial del modelo base antes de produccion.
- El autor advierte de que el recuento de parametros no esta verificado y que el repositorio es un duplicado creado para renombrar y evitar conflictos de nombres en cuantizaciones downstream.
- El contexto de 262 144 tokens exige hardware de gama alta (96 GB verificados en BF16) y la cache KV escala con la longitud; en GPUs de 80 GB o menos habra que reducir contexto o cuantizar.
- El modelo arrastra los sesgos del base Gemma 4, no corregidos por la edicion de pesos, y la evaluacion de sesgos no aparece en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sillykiwi/spellbreak-gemma-4-12B-it-uncensored-v2
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio original del fine-tune: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored
- Discusion sobre la version "re-spellbroken": https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored/discussions/4
- Version FP8: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8
- Version NVFP4: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4
- Version GGUF: https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
