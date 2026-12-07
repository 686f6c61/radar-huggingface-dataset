# Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-V2-CodingAgent-GGUF

## Resumen

Inkling-2-Mini-Abliterated-ShortThink-V2.1-CodingAgent-GGUF es una distribucion cuantizada en formato GGUF de un ajuste fino del modelo base thinkingmachines/Inkling-2-Mini, un MoE de 26.070.385.152 parametros (26,4B) con 128 expertos enrutados y una arquitectura de bucle en el tronco medio (24 capas fisicas con 3 pasadas de bucle = 48 pasadas logicas). Lo publica Private-AI-US sobre una base abliterada (eliminacion quirurgica de la direccion de rechazo) y anade dos adaptadores LoRA compuestos mediante SimPO on-policy: uno de razonamiento corto (ShortThink) y otro orientado a agentes de codigo con tool calling verificado.

El modelo resuelve un problema concreto: ofrecer un agente de codigo sin censura, con razonamiento breve y disciplina estricta de herramientas (write_file, edit_file, read_file, grep_search, list_files) en lugar de recurrir a comandos de shell, manteniendo la velocidad de decodificacion especulativa del modelo original. La relevancia actual radica en que combina un MoE grande con cuantizaciones agresivas (IQ3_S de 11,43 GB e IQ2_S de 8,98 GB) que caben en GPU de consumo de 16 GB e incluso de 10-12 GB, con licencia Apache-2.0.

El contexto maximo no se especifica en la informacion disponible. El repo ocupa 77,1 GB e incluye pesos GGUF, un draft model DSpark/MTP para decodificacion especulativa y un proyector de vision BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle en tronco medio (24 capas fisicas, 3x looping = 48 pasadas logicas), 128 expertos enrutados |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO IQ3_S (3,50 bpw), GSQ-RCO IQ2_S (2,75 bpw), UD-Q4_K_XL (expertos NVFP4 nativos + atencion Q8_0), draft Q8_0, proyector vision BF16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con imatrix calibrada |

## Arquitectura y entrenamiento

El modelo base es un MoE con 128 expertos enrutados que concentran el 93% de los parametros, sobre un tronco de 24 capas fisicas con tres pasadas de bucle en el tramo medio, lo que equivale a 48 pasadas logicas. El ajuste de Private-AI-US parte de una base abliterada (Inkling-2-Mini-Abliterated) y aplica una composicion de dos LoRA SimPO on-policy sin modificar ningun bit de los expertos enrutados: W_V2.1 = W_Abliterated + 2,0 * dW_ShortThink-SimPO + 2,5 * dW_CodingAgent-SimPO.

El proceso consta de cuatro pasos. Primero, una abliteracion por proyeccion ortogonalizada de rango 1 sobre 18 matrices de salida de atencion (layers.{4..21}.attn.wo_ud), con tasa de rechazo 0/6 en EN+ZH y KL de primer token de 0,055. Segundo, un LoRA ShortThink SimPO on-policy (beta=2,0, gamma=0,5, sft_weight=0,1) sobre 288 proyecciones de atencion y compuertas de mensaje del bucle (17,0M parametros, 0,0644%). Tercero, un LoRA CodingAgent SimPO con recompensa verificable, entrenado con 193 pares generados on-policy por el propio modelo (89 pares de tool calling, 24 pares de tests unitarios en sandbox y 80 pares ancla de ShortThink), sin texto de profesor externo. Cuarto, una cuantizacion mixta GSQ-RCO con imatrix recalibrada sobre el modelo FP16 V2.1 (120 tensores de atencion, 64 secuencias, 21.580 tokens), que preserva los expertos MoE optimizados por ISTA-DASLab para H200 y almacena sin perdida los 144 controladores de bucle (F32) y 24 sesgos posicionales relativos (BF16). La deriva media de pesos L2 en las 288 matrices densas es del 0,317%.

## Capacidades

- Generacion de texto conversacional multilingue (ingles, chino y otros).
- Razonamiento breve con modo ShortThink (etiquetas think), optimizado para cadenas de pensamiento concisas.
- Generacion de codigo y edicion de ficheros con disciplina de herramientas dedicadas.
- Tool calling y function calling, con esquemas estandar y estilo Claude-Code.
- Comportamiento de agente multi-turno: secuencias read -> edit, recuperacion de errores (pytest, SyntaxError, desajuste de objetivo) y restriccion negativa.
- Ejecucion y validacion de tests unitarios de Python en sandbox (Pass@1 de 15/15 en la suite del autor).
- Capacidades de vision mediante el proyector mmproj BF16 incluido.
- Decodificacion especulativa con los draft models DSpark/DFlash2 (65-78 tok/s en Tesla P100 16 GB).
- Modelo abliterado: sin rechazos en las 6 pruebas EN+ZH del autor.

## Casos de uso

- Agente de codigo autonomo en IDE o CLI: el modelo edita ficheros con write_file/edit_file/read_file en lugar de invocar sed o cat, lo que encaja en pipelines tipo Claude Code con esquemas de herramientas estandarizados.
- Reparacion automatica de tests en CI/CD: dado un fallo de pytest, el modelo lee el traceback, localiza el fichero, aplica el parche y vuelve a ejecutar, aprovechando su entrenamiento en recuperacion de errores.
- Asistente de refactorizacion multi-fichero: la busqueda con grep_search y list_files permite localizar simbolos y aplicar cambios coherentes en varios ficheros en una sola sesion.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante IQ3_S (11,43 GB) cabe en una RTX 4080 de 16 GB y permite inferencia local sin conexion, util para entornos con requisitos de privacidad.
- Generacion de codigo en produccion con tool calling: integrable via llama.cpp u Ollama en servicios que necesiten function calling fiable sin depender de APIs externas.
- Analisis de capturas o diagramas tecnicos: con el proyector de vision BF16 se pueden pasar imagenes de interfaces o esquemas junto a la consulta de codigo.
- Prototipado rapido en entornos con VRAM limitada: la variante IQ2_S (8,98 GB) permite ejecutar el modelo en GPU de 10-12 GB dejando espacio para cache KV.
- Evaluacion de seguridad y red teaming: al ser un modelo abliterado, sirve para estudiar comportamientos sin rechazo en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados por el autor en su suite de 59 prompts (evaluacion propia, no comparable directamente con benchmarks academicos):

| Metrica | Resultado |
|---|---|
| Coding-Agent tool calling | 18/20 (90,0%) |
| Sandboxed Python Pass@1 | 15/15 (100,0%) |
| Deriva media de pesos L2 (288 matrices densas) | 0,317% |
| Tasa de rechazo EN+ZH (abliteracion) | 0/6 |
| KL de primer token tras abliteracion | 0,055 |
| Velocidad especulativa (Tesla P100 16 GB) | 65-78 tok/s |
| Velocidad corta contexto (AMD MI50, gfx906) | ~85-90 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~10,50 GB para IQ3_S (el tensor token_embd.weight de 0,93 GB se mantiene en RAM del sistema), ~8,05 GB para IQ2_S, ~17,6 GB para UD-Q4_K_XL, ~0,4 GB adicionales para el draft DSpark Q8_0 y ~0,64 GB para el proyector de vision.
- GPU recomendadas: RTX 4080 16 GB o Tesla P100 16 GB para IQ3_S; AMD MI50 32 GB o GPU de 24 GB+ para UD-Q4_K_XL; GPU de 10-12 GB para IQ2_S.
- Cabe en GPU de consumo: si, en RTX 4080, RTX 4090 (para UD-Q4_K_XL) y tarjetas de 10-16 GB con las cuantizaciones bajas.
- Opciones de despliegue: llama.cpp upstream (b12611+ para IQ3_S/IQ2_S, b12720+ para el draft con -md), Ollama, LM Studio, builds maya-ik2 o inkling2 con NVFP4 para UD-Q4_K_XL, y strata-poly/strata-vision.
- Latencia y throughput: 65-78 tok/s con decodificacion especulativa en Tesla P100 16 GB; ~85-90 tok/s en contexto corto sobre AMD MI50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Abliterated-ShortThink-V2.1-CodingAgent (este) | 26,4B (MoE, 128 expertos) | no disponible | Apache-2.0 | GGUF en HF | Abliterado, SimPO on-policy, tool calling verificado |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B (MoE, 128 expertos) | no disponible | no disponible | HF | Modelo original con rechazos y sin ajuste de agente |
| Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-GGUF (V1) | 26,4B (MoE) | no disponible | Apache-2.0 | GGUF en HF | Solo ShortThink, sin adaptador CodingAgent |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,4B (MoE) | no disponible | Apache-2.0 | GGUF en HF | Cuantizacion GSQ-RCO sin abliteracion ni SimPO |

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de la direccion de rechazo puede degradar la utilidad en tareas que requieran negativas de seguridad y aumenta el riesgo de contenido inapropiado; no apto para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tool calling con esquemas no vistos; el autor solo valida 89 pares de entrenamiento.
- Idiomas: soporte declarado para ingles y chino; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada; las cuantizaciones bajas (IQ2_S) reducen el presupuesto de cache KV disponible.
- La evaluacion es propia del autor (59 prompts) y no ha sido replicada de forma independiente; no hay benchmarks academicos publicados.
- La cuantizacion UD-Q4_K_XL requiere builds especificos (maya-ik2/inkling2) y no funciona en llama.cpp upstream estandar.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de uso comercial.
- El ajuste se apoya en LoRA de bajo rango (0,0644% de parametros); cambios de comportamiento fuera de la distribucion de entrenamiento pueden ser menos estables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-V2.1-CodingAgent-GGUF
- Version V1 (ShortThink): https://huggingface.co/Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones GSQ-RCO de referencia: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Sitio del autor: https://private-ai.us
- Paper citado (arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper citado (arxiv:2605.00649): https://arxiv.org/abs/2605.00649
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
