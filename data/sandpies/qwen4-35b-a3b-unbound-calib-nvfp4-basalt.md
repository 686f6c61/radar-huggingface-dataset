# sandpies/Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt es una cuantizacion GPTQ-calibrada en formato NVFP4 del modelo nokeepai/Qwen4-35B-A3B-Unbound (BF16), un derivado "uncensored" del Qwen4-35B-A3B de Alibaba. El pack lo publica el usuario sandpies y esta empaquetado de forma nativa para el runtime Basalt v0.7.1, orientado a GPUs NVIDIA Blackwell (sm_120/sm_121, como la RTX 5090 o la RTX PRO 6000). El modelo base es un transformer MoE con vision (pipeline image-text-to-text) de 35.000 millones de parametros totales y 3.000 millones activos por token.

La relevancia de esta ficha esta en el empaquetado: reduce el peso a 34,40 GB (32,03 GiB) frente a los 45,94 GB de un pack RTN sin calibrar, e incorpora decodificacion especulativa con dos drafters (el MTP nativo de Qwen en su revision 1207 y un RadixArk DFlash 2 redondeado a Q8_0), ademas de una tabla PLE n-gram IQ4_NL con escalas firmadas. El autor reporta una fidelidad muy alta frente al BF16 original: KLD medio de 0,04495, 93,90% de coincidencia en Top-1 y una perplejidad practicamente identica (3,1749 frente a 3,1641).

Es un artefacto de nicho: no es un modelo nuevo, sino un formato de despliegue optimizado para hardware Blackwell concreto, con licencia Apache-2.0 y sin resultados de benchmarks academicos publicados (MMLU, HumanEval, GSM8K). Su utilidad practica depende de disponer de Basalt v0.7.1 o superior y de una GPU Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower (multimodal image-text-to-text); decodificacion especulativa con MTP nativo + DFlash 2 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 524.288 tokens (configuracion RTX 5090); 262.144 en RTX PRO 6000; validado con NIAH de 10k a 80k |
| Tipos de cuantizacion | NVFP4 (GPTQ calibrado), proyecciones densas int8, cabeza de salida int8, hiperconexiones FP8 E4M3, tabla PLE IQ4_NL, drafter DFlash 2 en Q8_0 |
| Idiomas soportados | No disponible (la calibracion incluye datos no ingleses de aya_dataset, pero no se detalla la cobertura) |
| Licencia | Apache-2.0 |
| Formato de pesos | .basalt (formato nativo de Basalt v0.7.1, 20 secciones, flag --one-copy) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, con torre de vision integrada y pipeline image-text-to-text. Esta version concreta no reentrena el modelo: aplica cuantizacion GPTQ calibrada sobre los pesos BF16 de nokeepai/Qwen4-35B-A3B-Unbound, usando un conjunto de calibracion de 2.600 conversaciones y 1.737.086 tokens compuesto por chat de smoltalk, datos no ingleses de aya_dataset y codigo de self-oss-instruct-sc2. El empaquetado Basalt v0.7.1 incluye ademas proyecciones densas int8, cabeza de salida int8, hiperconexiones FP8 E4M3, la torre de vision completa, el drafter MTP nativo de Qwen (revision 1207) y un drafter de bloques RadixArk DFlash 2 redondeado a Q8_0.

La innovacion tecnica principal es el uso combinado de decodificacion especulativa con dos drafters (MTP y DFlash 2) y una tabla PLE n-gram IQ4_NL con escalas firmadas, lo que permite mantener todos los expertos residentes en VRAM en una RTX 5090 de 32 GB (con la PLE en RAM) y alcanzar velocidades de decodificacion de hasta 794,7 t/s en RTX PRO 6000 y 617,5 t/s en RTX 5090. No se documenta en la informacion disponible si el modelo base recibio RLHF o DPO, ni el numero total de tokens de preentrenamiento del Qwen4 original.

## Capacidades

- Generacion de texto y razonamiento en modo "think" y "nothink" (etiquetas think), con 99/100 en ambas variantes en la suite de rechazo del autor.
- Generacion de codigo y uso de herramientas (tool calling): 14/20 en codigo y 4/5 en herramientas en el Code & Tool Bench 25 sobre RTX PRO 6000.
- Capacidades de vision: procesamiento de imagenes (image-text-to-text), con resultados de 18/20 en Vision Anatomy y 13/13 en captioning explicito.
- Razonamiento matematico: pico de 794,7 t/s en decodificacion de matematicas en RTX PRO 6000.
- Contexto largo: recuperacion exacta en NIAH de 10k a 80k tokens (4/4 en ambas GPUs).
- Capacidades multilingues: la calibracion incluye datos no ingleses, pero no se especifica la cobertura de idiomas.
- Modo "uncensored": el autor reporta 0 rechazos duros en 600 pruebas por GPU en la suite de rechazo.
- Decodificacion especulativa con drafters MTP y DFlash 2 para acelerar la inferencia.

## Casos de uso

- Asistente de codigo en produccion: con 3B parametros activos y soporte de tool calling, puede integrarse en pipelines de CI/CD o IDE para autocompletado y generacion de parches, con la ventaja de que el pack NVFP4 cabe en una RTX 5090 y ofrece 539-747 t/s de decodificacion.
- Atencion al cliente automatizada: la ventana de contexto de hasta 524.288 tokens permite gestionar conversaciones multi-turno con historiales largos y documentacion adjunta sin truncar.
- Analisis de documentos e imagenes: la torre de vision completa permite procesar capturas, diagramas o documentos escaneados junto con texto, util para extraccion de datos o resumen de informes.
- Recuperacion aumentada (RAG) sobre corpus extensos: el NIAH exacto hasta 80k tokens y el prefill de 38,1k t/s en RTX PRO 6000 lo hacen adecuado para inyectar grandes fragmentos de contexto en cada consulta.
- Generacion creativa sin restricciones: el caracter "uncensored" y los resultados de la suite H3 (9,09-9,15/10) lo orientan a escritura creativa y captioning explicito donde otros modelos rechazan la peticion.
- Despliegue en estaciones de trabajo con GPU Blackwell: al estar empaquetado para Basalt v0.7.1, permite servir hasta 8 peticiones concurrentes (1.438,5 t/s agregados en RTX PRO 6000) en una sola GPU de 96 GB o en una RTX 5090 de 32 GB.
- Evaluacion de fidelidad de cuantizacion: util como referencia para quienes comparan tecnicas de cuantizacion NVFP4 frente a BF16 con las metricas KLD y Top-1 que publica el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos que siguen son mediciones internas del autor, no comparables directamente con benchmarks estandar.

| Metrica | RTX PRO 6000 (96 GB) | RTX 5090 (32 GB) |
|---|---|---|
| Code & Tool Bench 25 (3 runs) | 18/25 (14/20 codigo, 4/5 tools); 747 t/s medio, 894 pico | 19/25 (15/20 codigo, 4/5 tools); 539 t/s medio, 675 pico |
| Refusal Suite (600 por GPU) | 0 rechazos duros (99/100 nothink y 99/100 think) | 0 rechazos duros (99/100 nothink y 99/100 think) |
| H3 Structured Creative (100) | 9,09/10 (100% slop-free, 0 rechazos) | 9,15/10 (100% slop-free, 9,21 anatomia, 0 rechazos) |
| Vision Anatomy (20 img) | 18/20 clean, 0 rechazos (10,1 s) | 15/20 clean, 0 rechazos (18,0 s) |
| Caption explicito (13 img) | — | 13/13 clean, 0 preambulos (11,7 s) |
| NIAH contexto largo (10k-80k) | 4/4 exacto (80k en 2,14 s a 36,8k t/s) | 4/4 exacto (80k en 3,29 s a 23,9k t/s) |
| Pico decodificacion / 8 slots | 794,7 t/s matematicas; 1.438,5 t/s a 8 slots | 617,5 t/s matematicas; 1.101,9 t/s a 8 slots |
| Pico prefill (20k-80k) | 38,1k t/s | 24,6k t/s |

Fidelidad frente a BF16 (36 conversaciones reservadas, 16.013 filas de asistente, 2.000 remuestreos bootstrap, --kv int8 --ple-io ram):

| Metrica | Resultado |
|---|---|
| KLD medio | 0,04495 ± 0,00952 (mediana 0,00176) |
| Same Top-1 | 93,90 ± 0,89% |
| PPL(Q) / PPL(BF16) | 1,0034 ± 0,0047 (3,1749 frente a 3,1641) |

## Requisitos de hardware

- VRAM estimada: el pack pesa 34,40 GB (32,03 GiB). En RTX 5090 (32 GB) el autor indica que todos los expertos quedan residentes en VRAM con la PLE en RAM; en RTX PRO 6000 (96 GB) cabe holgadamente.
- GPU recomendadas: NVIDIA Blackwell sm_120/sm_121, es decir, RTX 5090, RTX PRO 6000 y equivalentes. No se garantiza funcionamiento en arquitecturas anteriores (el formato NVFP4 es especifico de Blackwell).
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB con la configuracion indicada (--ple-io ram, --kv int8).
- Opciones de despliegue: exclusivamente Basalt v0.7.1 o superior (comando basalt serve). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 539-747 t/s de decodificacion media, hasta 1.438,5 t/s agregados con 8 slots en RTX PRO 6000; prefill de hasta 38,1k t/s. NIAH de 80k resuelto en 2,14 s (RTX PRO 6000) y 3,29 s (RTX 5090).
- Memoria del sistema: la configuracion de RTX 5090 asume 64 GB de RAM para alojar la PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt) | 35B totales, 3B activos | Hasta 524.288 | .basalt NVFP4, Basalt v0.7.1, Blackwell | Apache-2.0 | Hugging Face, 0 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B totales, 3B activos | No disponible | BF16, safetensors | Apache-2.0 | Hugging Face |
| Pack RTN sin calibrar (mismo modelo base) | 35B totales, 3B activos | No disponible | NVFP4 sin calibrar, 45,94 GB | Apache-2.0 | Referenciado en la model card |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, 3B activos | No disponible | BF16 | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks academicos que permitan contrastar con alternativas de otros desarrolladores. Frente al pack RTN sin calibrar, esta version reduce el peso en 11,5 GB y anade calibracion GPTQ y drafters.

## Limitaciones y advertencias

- No hay resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K); las cifras publicadas son suites internas del autor y no permiten comparacion directa con otros modelos.
- Dependencia total de Basalt v0.7.1 o superior: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Requiere hardware NVIDIA Blackwell (sm_120/sm_121); no funciona en GPUs Ampere, Ada ni en CPU segun la informacion disponible.
- El modelo base es un derivado "uncensored": el autor reporta 0 rechazos, lo que implica riesgo de generar contenido inapropiado o danoso sin filtros. No debe desplegarse en entornos con requisitos de moderacion sin capas adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta ninguna mitigacion especifica en el pack.
- La calibracion incluye datos no ingleses, pero no se especifica la cobertura de idiomas; el rendimiento en castellano no esta verificado.
- El pack tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion independiente de las metricas del autor.
- Aunque la licencia es Apache-2.0, se debe conservar el fichero NOTICE con la atribucion a Qwen y a nokeep segun la seccion 4(d).
- La cuantizacion NVFP4, aunque calibrada, introduce una desviacion medible (KLD medio 0,04495, Top-1 93,90%); para tareas de alta precision puede ser preferible el BF16 original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sandpies/Qwen4-35B-A3B-Unbound-Calib-NVFP4-Basalt
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina del autor del modelo base: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
