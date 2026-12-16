# nex-agi/Nex-IC

## Resumen

Nex-IC es un modelo multimodal de tipo agente desarrollado por Nex-AGI y construido sobre DeepSeek-V4.1-Flash-1017, orientado especificamente a la industria de semiconductores. Su proposito es operar simuladores de circuitos y herramientas EDA en flujos de trabajo de horizonte largo, cubriendo diseno analogico, diseno y verificacion digital, diseno fisico, litografia computacional (OPC) y test de chips. Con 748.979.953.264 parametros totales y una ventana de contexto maxima de 262.144 tokens (256K), el modelo combina entrada de imagen y texto con generacion de texto, lo que lo habilita para tareas donde hay que interpretar esquemas, diagramas de layout o capturas de herramientas.

Su relevancia inmediata radica en que mejora de forma sustancial al modelo base en los benchmarks especificos del dominio: sube de 77,3 a 90,0 en Analog Design Bench y de 25,9 a 53,7 en AnalogPortBench, mientras mantiene mejoras mas modestas pero consistentes en diseno digital (93,5 en HWE-Bench v1.1 y 88,1 en CVDP Verified) y diseno fisico (92,7 en PostEDA-Bench y 96,7 en PDAgent-Bench QA). Se distribuye bajo licencia MIT, con pesos en safetensors y cuantizacion fp8, e incluye un modo de razonamiento configurable mediante `reasoning_effort`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de DeepSeek-V4.1-Flash-1017 (arquitectura `deepseek_v41` en transformers); detalles internos de capas no disponibles |
| Parametros totales | 748.979.953.264 (aproximadamente 749B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | fp8 (etiqueta en el Hub); no se detallan otras variantes |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 757,7 GB |
| Pipeline | image-text-to-text |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |

## Arquitectura y entrenamiento

Nex-IC se presenta como un modelo multimodal agentico construido sobre DeepSeek-V4.1-Flash-1017, con pipeline `image-text-to-text`, lo que implica capacidad de procesar imagenes junto con texto y generar texto. La model card no detalla la arquitectura interna (tipo de atencion, numero de capas, configuracion de mezcla de expertos, etc.), por lo que no es posible confirmar si se trata de un transformer denso o de una variante con expertos. La configuracion de despliegue en vLLM incluye `--enable-expert-parallel` y un parametro `--engram-config` con `cpu_offload` y `dp_shared_memory`, lo que sugiere la presencia de tablas de embeddings Engram que se mantienen en memoria host y se comparten entre los rangos de paralelismo de datos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card si documenta un modo de razonamiento ("thinking mode") activado por defecto, con un parametro `reasoning_effort` que acepta `low`, `high`, `max` o un entero de 1 a 100, siendo `high` el valor por defecto y `max` el usado en las evaluaciones publicadas. Tambien se menciona un parche de vLLM (`vllm_patch/sitecustomize.py`) necesario para el despliegue, y la desactivacion de ciertos kernels FP8 (`HummingFP8ScaledMMLinearKernel`, `MarlinFP8ScaledMMLinearKernel`), lo que indica una integracion especifica con la pila de vLLM 0.33.0.

## Capacidades

- Generacion de texto y razonamiento en modo thinking con nivel de esfuerzo configurable (`low`, `high`, `max` o entero 1-100).
- Procesamiento de entrada multimodal imagen-texto (pipeline `image-text-to-text`), util para interpretar esquemas, diagramas y capturas de herramientas EDA.
- Diseno de circuitos analogicos: el modelo puntua 90,0 en Analog Design Bench y 53,7 en AnalogPortBench, con simulacion mediante ngspice-47 y PDK SKY130.
- Diseno y verificacion digital: 93,5 en HWE-Bench v1.1 y 88,1 en CVDP Verified.
- Diseno fisico: 92,7 en PostEDA-Bench y 96,7 en PDAgent-Bench QA.
- Soporte de tool calling y function calling, segun la configuracion de vLLM (`--enable-auto-tool-choice`, `--tool-call-parser deepseek_v41`).
- Operacion agentica multi-turno y de horizonte largo: los benchmarks se evaluaron con hasta 200 turnos y ventanas de 256K tokens.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan capacidades de audio ni de generacion de imagen.

## Casos de uso

- Diseno de circuitos analogicos asistido: el modelo puede generar y ajustar topologias de circuitos analogicos, ejecutar simulaciones con ngspice y el PDK SKY130, e iterar sobre los resultados. Su puntuacion de 53,7 en AnalogPortBench, frente a 25,9 del modelo base, lo hace adecuado para flujos donde hay que portar o adaptar disenos entre tecnologias.
- Verificacion RTL y diseno digital: con 88,1 en CVDP Verified y 93,5 en HWE-Bench v1.1, puede integrarse en pipelines de generacion y comprobacion de codigo Verilog/SystemVerilog, ejecutando tareas de hasta 2 horas con 256K de contexto y 128K de tokens de salida.
- Flujos de diseno fisico (place and route): con 92,7 en PostEDA-Bench y 96,7 en PDAgent-Bench QA, el modelo es capaz de encadenar hasta 200 turnos de interaccion con herramientas EDA, lo que encaja en tareas de planificacion y ajuste de layout.
- Litografia computacional (OPC): el modelo esta disenado para operar herramientas de correccion optica de proximidad, donde la capacidad de contexto largo (256K tokens) permite mantener el estado de la sesion y los parametros de la receta a lo largo de muchas iteraciones.
- Test de chips y analisis de fallos: la combinacion de entrada de imagen y texto permite interpretar capturas de equipos de test, diagramas de fallo y registros, y proponer secuencias de diagnostico.
- Asistente agentico para ingenieros de EDA: con tool calling habilitado y modo thinking, puede actuar como intermediario entre el ingeniero y las herramientas de simulacion, traduciendo peticiones en lenguaje natural a comandos y scripts.
- Generacion de documentacion tecnica y especificaciones: a partir de esquemas y diagramas de imagen, el modelo puede producir descripciones tecnicas en ingles o chino, aprovechando su soporte bilingue.

## Benchmarks y rendimiento

| Dominio | Benchmark | Nex-IC | Nex-IC-Flash | Qwen3.8-Flash-Next | GLM-5.3 | DeepSeek-V4.1-Flash-1017 (base) | Kimi-K3.1-Pro | GPT-6.1 Sol | Claude Opus 5.5 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Analog IC | Analog Design Bench | 90,0 | 81,3 | 36,0 | 32,7 | 77,3 | 88,0 | 90,0 | 97,3 |
| Analog IC | AnalogPortBench | 53,7 | 35,2 | 18,5 | 18,5 | 25,9 | 50,0 | 53,7 | 53,7 |
| Digital IC | CVDP Verified | 88,1 | 85,4 | 82,8 | 83,3 | 86,9 | 87,4 | 89,3 | no disponible |
| Digital IC | HWE-Bench v1.1 | 93,5 | 90,2 | 89,5 | 90,4 | 92,6 | 92,6 | 97,1 | 99,0 |
| Physical design | PostEDA-Bench | 92,7 | 92,8 | 71,0 | no aplica (solo texto) | 86,8 | 91,7 | 89,7 | no disponible |
| Physical design | PDAgent-Bench QA | 96,7 | 93,8 | 89,5 | no aplica (solo texto) | 93,7 | 95,9 | 96,8 | no disponible |

Condiciones de evaluacion segun la model card: Analog Design Bench con harness Codex, limite de 4 horas por intento, 32K tokens de salida por peticion, 200K de contexto, temperatura 1,0, top_p 0,95 y `reasoning_effort` en `max` (`xhigh` para modelos Qwen). AnalogPortBench como tasa de acierto sobre 54 problemas con ngspice-47 y PDK SKY130. CVDP Verified con harness Codex. HWE-Bench v1.1 con harness Codex, limite de 2 horas, 256K de contexto y 128K tokens de salida. PostEDA-Bench con hasta 200 turnos, 96K tokens de salida y 256K de contexto. PDAgent-Bench QA sobre un subconjunto curado de 133 preguntas, juzgado por gpt-6.1-sol.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Con aproximadamente 749B de parametros y pesos en fp8, el modelo requiere del orden de varios cientos de GB de memoria agregada; el repositorio ocupa 757,7 GB.
- Configuracion de referencia documentada: un nodo con 8 GPU H200 y vLLM 0.33.0, con `--data-parallel-size 8`, `--tensor-parallel-size 1` y `--enable-expert-parallel`.
- Uso de memoria host: la configuracion `--engram-config '{"cpu_offload": true, "dp_shared_memory": true}'` mantiene las tablas de embeddings Engram en memoria de host y comparte una copia entre los 8 rangos de paralelismo de datos.
- No cabe en GPU de consumo: por el volumen de parametros y el repositorio de 757,7 GB, no es viable en tarjetas como RTX 4090 ni similares.
- Opciones de despliegue: vLLM 0.33.0 con el parche `vllm_patch/sitecustomize.py` anadido a `PYTHONPATH`; requiere `--trust-remote-code`, `--tokenizer-mode deepseek_v41`, `--reasoning-parser deepseek_v41` y `--tool-call-parser deepseek_v41`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Variables de entorno recomendadas en el despliegue: `VLLM_USE_BREAKABLE_CUDAGRAPH=0`, `VLLM_DISABLED_KERNELS=HummingFP8ScaledMMLinearKernel,MarlinFP8ScaledMMLinearKernel`, `VLLM_ENGINE_READY_TIMEOUT_S=7200`, `VLLM_EXECUTE_MODEL_TIMEOUT_SECONDS=900` y `NCCL_CUMEM_HOST_ENABLE=0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Analog Design Bench | HWE-Bench v1.1 | PostEDA-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Nex-IC | 749B (total) | 256K | 90,0 | 93,5 | 92,7 | MIT | Hugging Face, ModelScope |
| Nex-IC-Flash | no disponible | no disponible | 81,3 | 90,2 | 92,8 | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 77,3 | 92,6 | 86,8 | no disponible | Hugging Face |
| Qwen3.8-Flash-Next | no disponible | no disponible | 36,0 | 89,5 | 71,0 | no disponible | no disponible |
| GLM-5.3 | no disponible | no disponible | 32,7 | 90,4 | no aplica (solo texto) | no disponible | no disponible |
| Kimi-K3.1-Pro | no disponible | no disponible | 88,0 | 92,6 | 91,7 | no disponible | no disponible |
| GPT-6.1 Sol | no disponible | no disponible | 90,0 | 97,1 | 89,7 | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | 97,3 | 99,0 | no disponible | propietaria | API |

Nex-IC iguala a GPT-6.1 Sol en Analog Design Bench (90,0) y en AnalogPortBench (53,7), y supera a Kimi-K3.1-Pro en Analog Design Bench (90,0 frente a 88,0) y PostEDA-Bench (92,7 frente a 91,7). Queda por debajo de Claude Opus 5.5 en Analog Design Bench (97,3) y HWE-Bench v1.1 (99,0), y de GPT-6.1 Sol en HWE-Bench v1.1 (97,1).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado sobre un modelo base de proposito general y afinado para semiconductores, cabe esperar sesgos heredados del modelo base, pero no hay datos concretos.
- Riesgo de alucinacion: no se cuantifica. En tareas de diseno de circuitos y EDA, la generacion de parametros o comandos incorrectos puede tener consecuencias costosas, por lo que se recomienda validacion con simuladores reales (ngspice, herramientas EDA) antes de aplicar resultados.
- Limitaciones de idioma: solo ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Contexto: la ventana maxima es de 262.144 tokens, pero el coste de atencion y memoria crece con la longitud; las evaluaciones usan entre 200K y 256K de contexto con hasta 200 turnos.
- Restricciones de licencia: MIT, lo que permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base DeepSeek-V4.1-Flash-1017 tiene su propia licencia que conviene revisar antes de uso comercial.
- Dependencia de infraestructura: el despliegue documentado exige vLLM 0.33.0 con un parche propio y 8 GPU H200; no hay soporte documentado para llama.cpp, Ollama o TGI.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio del modelo.
- Los benchmarks de diseno fisico no incluyen a GLM-5.3 por ser un modelo solo texto, lo que limita la comparabilidad en ese dominio.
- El modelo esta etiquetado como `base_model:quantized` respecto a DeepSeek-V4.1-Flash-1017, lo que indica que los pesos derivan de una version cuantizada del modelo base; no se detalla el impacto de esa cuantizacion en la calidad.
- No se dispone de informacion sobre el proceso de entrenamiento (datos, RLHF/DPO), lo que dificulta evaluar riesgos de contaminacion de benchmarks o de generalizacion fuera del dominio de semiconductores.

## Enlaces

- Hugging Face: https://huggingface.co/nex-agi/Nex-IC
- GitHub: https://github.com/sii-nex/Nex-IC
- ModelScope: https://modelscope.cn/models/nex-agi/Nex-IC
- Web de Nex-AGI: https://nex-agi.com/
- Modelo base DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Nex-IC-Flash: https://huggingface.co/nex-agi/Nex-IC-Flash
- Benchmarks abiertos de RTL de ChipAgents (CVDP Verified): https://chipagents.ai/research/open-rtl-benchmarks
