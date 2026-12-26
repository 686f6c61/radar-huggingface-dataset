# tablinum/Moon-Beam-3-35B-A3B-GGUF

## Resumen

Moon-Beam 3 35B-A3B GGUF es una cuantización en formato GGUF del modelo MoE expedient-ai/CTRL-35B-A3B, publicada por el usuario tablinum. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, diseñado para cargas de trabajo de contexto largo y gestión de memoria conversacional.

El modelo destaca por su ventana de contexto nativa de 1M tokens, ampliable hasta 10M mediante escalado YaRN (factor ×10). Su pipeline lo habilita para entrada de imagen y texto, y los ficheros GGUF están optimizados para llama.cpp y para el runtime terrabeam, que añade una capa de "session ledger" —un índice de turnos de conversación— que mejora de forma sustancial las tareas de recuperación de memoria a largo plazo sin ampliar la ventana de contexto.

Su relevancia actual radica en la combinación de un modelo MoE eficiente (solo ~3B parámetros activos), multimodalidad, ventanas de contexto extremadamente largas y cuantizaciones de muy baja precisión (hasta IQ1_S) que permiten ejecutarlo en GPUs de consumo de 12 GB. El modelo base está bajo licencia Apache 2.0 y los ficheros cuantizados mantienen esa misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, multimodal (image-text-to-text); el modelo base se deriva de Qwen según la model card |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B según la nomenclatura del modelo (35B-A3B) |
| Parametros activos | ~3B (indicado en el nombre 35B-A3B) |
| Longitud de contexto | 1M tokens nativa; hasta 10M con escalado YaRN ×10 |
| Tipos de cuantizacion | GGUF con cuantizaciones IQ1_S (LB-IQ1_S), entre otras; imatrix; cache KV cuantizada (tbq4_0, tbq2_0) y tipos estándar f16, q8_0, q4_0 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de expedient-ai/CTRL-35B-A3B, un modelo de arquitectura MoE con 35B parámetros totales y aproximadamente 3B activos por token. La model card referencia a Qwen en los consejos de muestreo, lo que sugiere que el modelo base se construye sobre una familia Qwen, aunque no se detalla la arquitectura interna de forma específica. La pipeline declarada es image-text-to-text, lo que confirma capacidad de procesamiento visual además de texto.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card sí documenta innovaciones en el plano de la inferencia y la gestión de contexto: soporte de decodificación con atención Flash (`-fa on`), cuantización del KV-cache (tipos tbq4_0 y tbq2_0 propios del fork de llama.cpp), escalado YaRN para extender el contexto hasta 10M tokens, y el "session ledger" de terrabeam que indexa turnos de conversación. Según los datos publicados, el ledger eleva el rendimiento en LongMemEval-S de 93/500 a 272/500 preguntas correctas con la misma ventana de 32K.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (thinking) activable; etiquetas think en el chat template.
- Procesamiento de entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento multi-step y tareas de ingeniería con thinking activado.
- Capacidad de contexto muy largo: ventana nativa de 1M tokens y hasta 10M con YaRN.
- Gestión de memoria conversacional a largo plazo mediante session ledger (conjunto con terrabeam).
- Recuperación de información en conversaciones históricas (LongMemEval-S, Staircase, WorkBench).
- Muestreo configurable: temperature 1.0, top-p 0.95, top-k 20 con thinking activado; con thinking desactivado se recomiendan los parámetros de Qwen.
- Compatibilidad con API estilo OpenAI servida por terrabeam y llama-server.
- Soporte de herramientas no disponible explícitamente; no se documenta tool calling ni function calling.

## Casos de uso

- Atención al cliente con memoria de conversaciones previas: el session ledger de terrabeam indexa cada turno y recupera pasajes relevantes, permitiendo gestionar historiales largos sin cargar toda la conversación en la ventana de 32K; los datos publicados muestran 272/500 en LongMemEval-S frente a 93/500 sin ledger.
- Análisis de documentos extensos: con ventana nativa de 1M tokens y extensión a 10M vía YaRN, el modelo puede procesar libros técnicos, expedientes legales o repositorios completos de código en una sola pasada.
- Asistentes sobre repositorios de código: la combinación de contexto largo y la ventana de 1M tokens permite incluir múltiples ficheros y documentación en el prompt; la cuantización IQ1_S hace viable ejecutarlo en hardware modesto.
- Procesamiento de imágenes con texto asociado: la pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados junto con preguntas textuales.
- Tareas de ingeniería y razonamiento con thinking: la model card indica que GPQA Diamond, AA-LCR y tareas de ingeniería se evaluaron con thinking activado, lo que apunta a uso en dominios técnicos donde el razonamiento encadenado aporta valor.
- Despliegue en estaciones de trabajo con GPU de consumo: el fichero IQ1_S cabe en una GPU de 12 GB, lo que permite ejecutar el modelo localmente con llama.cpp o terrabeam para prototipado, análisis de documentos y tareas de memoria conversacional sin infraestructura de servidor.
- Evaluación de memoria a largo plazo en investigación: los datasets Staircase y WorkBench junto con LongMemEval-S permiten reproducir los experimentos de memoria y medir el efecto del ledger y de la ventana de contexto.

## Benchmarks y rendimiento

Datos publicados en la model card (ventana de 32K, con y sin session ledger de terrabeam):

| Tarea | Sin ledger | Con ledger | Notas |
|---|---|---|---|
| LongMemEval-S (500 preguntas) | 18,6 % (93/500) | 54,4 % (272/500) | thinking off; ventana 32K |
| Staircase hasta 256K (60 tareas) | 45,0 % | 86,7 % | thinking off |
| WorkBench hasta 256K (432 tareas) | 73,1 % | 87,0 % | thinking off |
| LongMemEval-S con historial completo | 378/500 | — | ventana 32K, historial cargado completo |

La model card indica además que GPQA Diamond, AA-LCR y tareas de ingeniería se ejecutaron con thinking activado, pero no se proporcionan cifras concretas de esos benchmarks en la información disponible. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el fichero más pequeño (LB-IQ1_S) cabe en una GPU de 12 GB; para contexto de 1M tokens con cache cuantizada (tbq4_0) y cache e índice en memoria de sistema se necesita `LLAMA_KV_HOST=1 LLAMA_QSA_IDX_HOST=1` y un servidor con RAM suficiente para alojar cache e índice.
- Para 10M tokens con cache de 2 bits (tbq2_0) y YaRN ×10, la cache y el índice se alojan en memoria de sistema, lo que exige una cantidad elevada de RAM.
- GPU recomendadas: no especificadas; el modelo se ha probado en GPU de 12 GB. Para cuantizaciones mayores del repo (hasta 145,1 GB en total) se requeriría hardware de mayor capacidad, no detallado.
- En Windows, la build de llama.cpp usada por el autor solo funciona en CPU; para usar GPU NVIDIA debe ejecutarse en WSL 2 (con el límite de memoria de WSL ajustado, ya que por defecto toma la mitad de la RAM del sistema).
- Opciones de despliegue: terrabeam (runtime propio que sirve API tipo OpenAI en `http://127.0.0.1:8080/v1`), llama.cpp con la build `ttkv-b2` (y también stock llama.cpp con cache f16, q8_0 o q4_0). Ollama y vLLM no están mencionados en la información disponible.
- Latencia y throughput: no disponibles. La primera ejecución descarga además una librería de referencia de 6,6 GB para preguntas factuales (se puede omitir con `--no-engram`).
- Muestreo recomendado: temperature 1.0, top-p 0.95, top-k 20 con thinking activado; con thinking desactivado, temperature 0.7, top-p 0.8, top-k 20 y presence penalty 1.5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Moon-Beam 3 35B-A3B GGUF | 56,4B totales / ~3B activos | 1M nativo, 10M con YaRN | apache-2.0 | Hugging Face (GGUF) | Multimodal image-text-to-text; ledger de memoria con terrabeam |
| expedient-ai/CTRL-35B-A3B | 56,4B totales / ~3B activos | no disponible | no disponible | Hugging Face | Modelo base del que se cuantiza |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | Sin datos de modelos comparables en la información proporcionada |

No se dispone de datos de benchmarks de modelos comparables en la información disponible.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés (en); su rendimiento en castellano u otros idiomas no está documentado.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se proporcionan métricas de calibración ni evaluación de factualidad; la primera ejecución descarga una librería de 6,6 GB para preguntas factuales, lo que sugiere que el modelo se apoya en recuperación externa para este tipo de tareas.
- Contexto: aunque la ventana nativa es de 1M tokens, las pruebas de memoria se realizaron con ventana de 32K; la extensión a 10M depende de YaRN ×10 y de la build específica `ttkv-b2` de llama.cpp.
- Thinking: si se deja el modo de pensamiento activado, un `max_tokens` pequeño puede cortar dentro del razonamiento y devolver una respuesta vacía.
- Compatibilidad: el uso de cuantizaciones KV tbq4_0/tbq2_0 y del session ledger requiere la build `ttkv-b2` de llama.cpp o terrabeam; en llama.cpp estándar la cache se limita a f16, q8_0 y q4_0.
- Windows: la build de llama.cpp usada solo ejecuta en CPU; para GPU NVIDIA es necesario WSL 2, con posible limitación de memoria.
- Licencia: Apache 2.0 en el modelo cuantizado; no se han documentado restricciones adicionales de uso comercial.
- Otros: no se dispone de información sobre tool calling, function calling ni soporte de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF
- Descarga de GGUFs: https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF/tree/main
- Paper: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Dataset LongMemEval-S: https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Documentación de harnesses de terrabeam: https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/harnesses.md
- Release terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/0.7.5
- Build llama.cpp ttkv-b2: https://github.com/chadstthomas-svg/llama.cpp/releases/tag/ttkv-b2
- Modelo base: https://huggingface.co/expedient-ai/CTRL-35B-A3B
- Instalación de WSL 2: https://learn.microsoft.com/windows/wsl/install
- Configuración de límites de WSL: https://learn.microsoft.com/windows/wsl/wsl-config
