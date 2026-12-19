# nex-agi/Nex-IC

## Resumen

Nex-IC es un modelo multimodal de tipo agente desarrollado por Nex-AGI, especializado en la industria de semiconductores. Se construye como un fine-tuning del modelo base DeepSeek-V4.1-Flash-1017 y esta disenado para operar simuladores de circuitos y herramientas EDA en flujos de trabajo de largo horizonte, cubriendo diseno analogico, diseno y verificacion digital, diseno fisico, litografia computacional (OPC) y test de chips.

El modelo parte de un backbone de 748.979.953.264 parametros (segun metadatos del Hub) con pesos en safetensors y cuantizacion fp8, y soporta una longitud de contexto de 256K tokens (262.144). Su relevancia actual radica en que demuestra mejoras sustanciales sobre el modelo base en benchmarks especificos del dominio: pasa de 77.3 a 90.0 en Analog Design Bench y de 25.9 a 53.7 en AnalogPortBench, igualando las puntuaciones reportadas por el autor para GPT-6.1 Sol y Claude Opus 5.5 en este ultimo.

La licencia es MIT, los idiomas soportados son ingles y chino, y el pipeline declarado es image-text-to-text, lo que indica capacidad de entrada de imagen ademas de texto. El despliegue de referencia se ha probado con vLLM 0.33.0 en un nodo de 8 GPU H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1017; el nombre de arquitectura en tags es deepseek_v41) |
| Parametros totales | 748.979.953.264 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | fp8 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna en la documentacion disponible. El modelo se presenta como un fine-tuning del checkpoint DeepSeek-V4.1-Flash-1017 (relacion `finetune` declarada en metadatos) y el tokenizador y parser de razonamiento empleados en despliegue son del tipo `deepseek_v41`. Los tags del Hub incluyen `deepseek_v41` como identificador de arquitectura, pero no se especifican detalles como tipo de atencion, uso de MoE, numero de capas o dimensiones ocultas.

En cuanto al entrenamiento, la model card no documenta el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Si se menciona el uso de un modo de razonamiento (thinking mode) activado por defecto, con un parametro `reasoning_effort` que acepta los valores `low`, `high`, `max` o un entero de 1 a 100 (valor por defecto `high`; las evaluaciones se realizaron con `max`). El despliegue en vLLM emplea una configuracion `engram-config` que mantiene las tablas de embedding Engram en memoria de host y comparte una copia entre los 8 rangos de data-parallel, lo que sugiere la presencia de componentes Engram en la arquitectura, aunque no se detalla su funcionamiento.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con niveles de esfuerzo configurables (`low`, `high`, `max` o entero 1-100).
- Diseno de circuitos analogicos: el modelo obtiene 90.0 en Analog Design Bench y 53.7 en AnalogPortBench.
- Diseno y verificacion digital: 93.5 en HWE-Bench v1.1 y 88.1 en CVDP Verified.
- Diseno fisico: 92.7 en PostEDA-Bench y 96.7 en PDAgent-Bench QA.
- Soporte de tool calling / function calling: el despliegue en vLLM activa `--enable-auto-tool-choice` con parser `deepseek_v41`.
- Operacion como agente en flujos de largo horizonte: los benchmarks se evaluaron con hasta 200 turnos y ventanas de 256K tokens.
- Capacidad multimodal de entrada: pipeline `image-text-to-text` (entrada de imagen y texto).
- Soporte multilingue limitado a ingles y chino.
- Integracion con simuladores de circuitos y herramientas EDA (por ejemplo, ngspice-47 con PDK SKY130 en las evaluaciones de AnalogPortBench).

## Casos de uso

- Diseno de circuitos analogicos asistido por agente: el modelo puede iterar sobre esquematicos y parametros, invocar un simulador como ngspice y refinar el diseno hasta cumplir especificaciones, aprovechando su puntuacion de 53.7 en AnalogPortBench (equiparable a GPT-6.1 Sol y Claude Opus 5.5 segun el autor) y su capacidad de tool calling.
- Generacion y verificacion de RTL: en pipelines de diseno digital, el modelo puede producir codigo Verilog/SystemVerilog y ejecutar pruebas de verificacion, con 88.1 en CVDP Verified y 93.5 en HWE-Bench v1.1 como referencia de rendimiento en tareas de este tipo.
- Automatizacion de flujos de diseno fisico: con 92.7 en PostEDA-Bench y 96.7 en PDAgent-Bench QA, el modelo es adecuado para tareas de place-and-route, analisis de temporizacion y respuesta a preguntas sobre herramientas EDA en conversaciones de hasta 200 turnos.
- Litografia computacional (OPC): el modelo esta declarado para tareas de correccion optica de proximidad, donde puede orquestar herramientas de simulacion y analizar resultados en ventanas de contexto de 256K tokens.
- Test de chips y analisis de fallos: como agente multimodal (image-text-to-text), puede procesar imagenes de obleas o diagramas junto con texto para diagnosticar defectos y proponer ajustes en los procedimientos de test.
- Asistente de documentacion tecnica de EDA: con soporte de ingles y chino y contexto de 256K, puede responder consultas sobre manuales de herramientas, PDKs y flujos de diseno en conversaciones multi-turno largas.
- Integracion en pipelines de CI/CD para verificacion de diseno: mediante tool calling y el parser `deepseek_v41` en vLLM, el modelo puede invocarse desde un orquestador para ejecutar comprobaciones automaticas sobre cambios en RTL o netlists.

## Benchmarks y rendimiento

| Dominio | Benchmark | Nex-IC | Nex-IC-Flash | Qwen3.8-Flash-Next | GLM-5.3 | DeepSeek-V4.1-Flash-1017 | Kimi-K3.1-Pro | GPT-6.1 Sol | Claude Opus 5.5 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Analog IC | Analog Design Bench | 90.0 | 81.3 | 36.0 | 32.7 | 77.3 | 88.0 | 90.0 | 97.3 |
| Analog IC | AnalogPortBench | 53.7 | 35.2 | 18.5 | 18.5 | 25.9 | 50.0 | 53.7 | 53.7 |
| Digital IC | CVDP Verified | 88.1 | 85.4 | 82.8 | 83.3 | 86.9 | 87.4 | 89.3 | no disponible |
| Digital IC | HWE-Bench v1.1 | 93.5 | 90.2 | 89.5 | 90.4 | 92.6 | 92.6 | 97.1 | 99.0 |
| Physical design | PostEDA-Bench | 92.7 | 92.8 | 71.0 | no disponible (text-only) | 86.8 | 91.7 | 89.7 | no disponible |
| Physical design | PDAgent-Bench QA | 96.7 | 93.8 | 89.5 | no disponible (text-only) | 93.7 | 95.9 | 96.8 | no disponible |

Notas de evaluacion segun la model card: Analog Design Bench se evalua con Codex harness, limite de 4 horas por intento, 32K tokens de salida por peticion y 200K de contexto, temperatura 1.0 y top_p 0.95. AnalogPortBench mide la tasa de aprobados sobre 54 problemas simulados con ngspice-47 y PDK SKY130; las puntuaciones de GPT-6.1 Sol y Claude Opus 5.5 provienen del paper original con esfuerzo de razonamiento medio. CVDP Verified procede de los benchmarks RTL abiertos de ChipAgents. HWE-Bench v1.1 usa Codex harness con limite de 2 horas, 256K de contexto y 128K de salida. PostEDA-Bench admite hasta 200 turnos, 96K de salida y 256K de contexto. PDAgent-Bench QA es un subconjunto abierto de 133 preguntas evaluado por gpt-6.1-sol.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 748.979.953.264 parametros en fp8, el peso del modelo ocupa aproximadamente 749 GB, por lo que la inferencia requiere multiples GPU de alta capacidad de memoria.
- GPU recomendadas: el despliegue de referencia se ha probado en un nodo con 8 GPU H200 con vLLM 0.33.0, usando tensor-parallel 1, data-parallel 8 y expert-parallel activado.
- Cabe en GPU de consumo: no, dado el tamano del modelo (repo de 757.7 GB).
- Opciones de despliegue: vLLM 0.33.0 con el parche `vllm_patch/sitecustomize.py` incluido en el repositorio, y variables de entorno especificas (`VLLM_USE_BREAKABLE_CUDAGRAPH=0`, `VLLM_DISABLED_KERNELS=HummingFP8ScaledMMLinearKernel,MarlinFP8ScaledMMLinearKernel`, `VLLM_ENGINE_READY_TIMEOUT_S=7200`, `VLLM_EXECUTE_MODEL_TIMEOUT_SECONDS=900`, `NCCL_CUMEM_HOST_ENABLE=0`). La configuracion `--engram-config '{"cpu_offload": true, "dp_shared_memory": true}'` mantiene las tablas Engram en memoria de host compartida entre los 8 rangos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Analog Design Bench | AnalogPortBench | HWE-Bench v1.1 | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---:|---|---|
| Nex-IC | 748.979.953.264 | 256K | 90.0 | 53.7 | 93.5 | MIT | Hugging Face, ModelScope |
| DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | 77.3 | 25.9 | 92.6 | no disponible | Hugging Face |
| Nex-IC-Flash | no disponible | no disponible | 81.3 | 35.2 | 90.2 | no disponible | Hugging Face |
| GPT-6.1 Sol | no disponible | no disponible | 90.0 | 53.7 | 97.1 | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | 97.3 | 53.7 | 99.0 | propietaria | API |

La comparativa se centra en modelos evaluados en los mismos benchmarks de semiconductores. Nex-IC supera a su modelo base en todas las categorias reportadas y se situa al nivel de GPT-6.1 Sol en Analog Design Bench y AnalogPortBench, aunque por debajo en HWE-Bench v1.1 (93.5 frente a 97.1) y en Analog Design Bench frente a Claude Opus 5.5 (90.0 frente a 97.3). Frente a modelos de codigo generalistas como Qwen3.8-Flash-Next o GLM-5.3, las diferencias en tareas de diseno analogico son amplias (90.0 frente a 36.0 y 32.7 en Analog Design Bench).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como modelo de lenguaje aplicado a dominios tecnicos de alta precision (diseno de circuitos, verificacion), las salidas deben validarse con simuladores y herramientas EDA reales antes de su uso en produccion.
- Limitaciones de contexto o idioma: el soporte multilingue se limita a ingles y chino; no se declara soporte para castellano ni otros idiomas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion habitual de incluir el aviso de copyright y la licencia.
- Caveats para produccion: el despliegue requiere 8 GPU H200 y un parche especifico de vLLM (`vllm_patch/`), ademas de variables de entorno concretas; el modelo usa thinking mode por defecto, lo que incrementa el consumo de tokens de salida si no se ajusta `reasoning_effort`. El tamano del repositorio (757.7 GB) implica requisitos de almacenamiento y transferencia considerables. No se dispone de informacion sobre el dataset de entrenamiento ni sobre el proceso de alineacion, lo que dificulta evaluar riesgos de contaminacion en benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/nex-agi/Nex-IC
- GitHub: https://github.com/sii-nex/Nex-IC
- ModelScope: https://modelscope.cn/models/nex-agi/Nex-IC
- Web oficial: https://nex-agi.com/
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Nex-IC-Flash: https://huggingface.co/nex-agi/Nex-IC-Flash
- Benchmarks RTL abiertos de ChipAgents: https://chipagents.ai/research/open-rtl-benchmarks
