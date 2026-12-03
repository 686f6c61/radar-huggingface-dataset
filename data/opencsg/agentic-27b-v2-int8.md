# opencsg/Agentic-27B-V2-INT8

## Resumen

Agentic-27B-V2-INT8 es la versión cuantizada a 8 bits (W8A8) del modelo Agentic-27B-V2 de OpenCSG, un modelo multimodal de tipo image-text-to-text especializado en flujos agénticos: uso de herramientas, function calling y razonamiento multi-paso. OpenCSG (开放传神) es una iniciativa china fundada en 2023 que mantiene la plataforma CSGHub, un equivalente privado de Hugging Face para empresas, y que publica modelos propios bajo su propia licencia.

El modelo parte de una arquitectura de la familia Qwen (los tags indican `qwen3_5` y `qwen3.8`, y la configuración de vLLM usa parsers de razonamiento y tool calling de Qwen 3), con 27.781.427.984 parámetros totales en formato denso y una ventana de contexto que el autor declara operable hasta 262.144 tokens. Esta variante INT8 aplica SmoothQuant más GPTQ para reducir el peso de 62 GB (BF16) a 31,3 GB, con una tasa de coincidencia top-1 del 96,5 % respecto al modelo original.

La relevancia de esta ficha está en el enfoque: el autor argumenta que los modelos agénticos leen datos privados devueltos por herramientas (ficheros, correo, bases de datos, repositorios) y por tanto deben desplegarse en local o en la intranet, lo que exige que quepan en GPUs de 16–48 GB. La serie completa incluye 14 repositorios y 21 builds para NVIDIA, Ascend, Apple Silicon y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), familia Qwen (tags `qwen3_5` / `qwen3.8`); detalles internos no disponibles |
| Parametros totales | 27.781.427.984 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | hasta 262.144 tokens segun el autor; 32K / 128K documentados en el ejemplo de despliegue |
| Tipos de cuantizacion | INT8 W8A8 (SmoothQuant + GPTQ); la serie completa incluye FP8, NVFP4, W4A16, W4AFP8, EXL3 (3.0 y 2.5 bpw) y GGUF (Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | OpenCSG Model and Dataset License (license: other); requiere autorizacion comercial aparte |
| Formato de pesos | safetensors con compressed-tensors (8-bit) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer denso de 27,8 mil millones de parametros con capacidad de entrada de imagen y texto, construido sobre la familia Qwen (los tags del repositorio citan `qwen3_5` y `qwen3.8`). El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta imagenes junto con texto, y la configuracion de vLLM incluida en la model card emplea el parser de razonamiento `qwen3` y el parser de tool calls `qwen3_xml`, lo que confirma herencia directa del formato de herramientas de Qwen 3.

No se han publicado en la informacion proporcionada datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento. La innovacion tecnica documentada se refiere al proceso de cuantizacion y a la inferencia: la version INT8 usa SmoothQuant + GPTQ (W8A8) para preservar la precision top-1 en un 96,5 % respecto a BF16, y el despliegue recomendado activa decodificacion especulativa mediante MTP (multi-token prediction) con 3 tokens especulativos (`--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`), lo que reduce la latencia en generacion autoregresiva.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas agénticas.
- Uso de herramientas y function calling nativo, con parser XML compatible con Qwen 3 (`qwen3_xml`).
- Modo de razonamiento explicito mediante etiquetas think, procesado por el reasoning parser de vLLM.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Ejecucion de tareas largas con muchas llamadas a herramientas: el autor cita ~40 llamadas y ~400.000 tokens leidos por tarea en AutomationBench, y ~35.000 tokens generados por tarea en SWE-bench Pro.
- Capacidades de codigo y edicion de repositorios, evidenciadas por la evaluacion en SWE-bench Pro.
- Multilingue limitado a chino e ingles.
- Compatibilidad con servidores OpenAI-compatible (vLLM, llama.cpp, LM Studio, Ollama) y con vLLM-Ascend para hardware Ascend.

## Casos de uso

- Agentes de automatizacion de oficina sobre datos locales: el modelo puede encadenar decenas de llamadas a herramientas sobre ficheros, correo o bases de datos internas sin que los datos salgan de la maquina, gracias a que la version INT8 ocupa 31,3 GB y cabe en una GPU de 48 GB con contexto de 32K.
- Asistente de ingenieria de software en produccion: con capacidad de edicion sobre repositorios y evaluacion en SWE-bench Pro, puede integrarse en pipelines de CI/CD para proponer parches, ejecutar tests mediante tool calling y corregir errores en varios pasos.
- Automatizacion de flujos RPA con LLM: su soporte de function calling con parser XML permite conectar el modelo a APIs internas y orquestar tareas administrativas repetitivas con verificacion intermedia.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, sirve para extraer datos de capturas, formularios escaneados o diagramas y encadenar la extraccion con consultas a sistemas internos.
- Despliegue en hardware no NVIDIA: la serie incluye builds para Ascend 910B/910C, Apple Silicon M1-M5 y CPU via llama.cpp, lo que permite prototipar en un Mac o desplegar en infraestructura china sin GPUs NVIDIA.
- Evaluacion y benchmarking de agentes: el modelo es un candidato util para medir degradacion por cuantizacion en tareas agénticas, ya que el autor publica tasas de coincidencia top-1 por cada build (96,5 % en INT8, 99,3 % en Q8_0, 97,5 % en FP8).
- Servicio de atencion al cliente con contexto largo: con hasta 262.144 tokens de ventana puede mantener historiales extensos y consultar documentacion interna mediante herramientas, aunque el idioma queda restringido a chino e ingles.

## Benchmarks y rendimiento

La model card menciona evaluaciones en AutomationBench y SWE-bench Pro, pero no publica cifras numericas de rendimiento en la informacion proporcionada. Lo que si se documenta son metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 INT8 vs BF16 | 96,5 % |
| Coincidencia top-1 FP8 vs BF16 | 97,5 % |
| Coincidencia top-1 Q8_0 vs BF16 | 99,3 % |
| W4A16 vs BF16 en AutomationBench y SWE-bench Pro | aproximadamente equivalente (sin cifras) |
| Coincidencia top-1 EXL3-3.0bpw | 95,9 % |
| Coincidencia top-1 GGUF Q4_K_M | 97,3 % |

No se han publicado resultados numericos de MMLU, HumanEval, GSM8K ni de los benchmarks agénticos citados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para esta version INT8: 37 GB con contexto de 32K y 44 GB con contexto de 128K, segun el autor.
- Peso en disco: 31,3 GB.
- GPUs recomendadas: NVIDIA Ampere o superior (A100, A10, A800, L40, RTX 30/40); el autor indica que 8 bits caben en una unica tarjeta de 48 GB para 32K de contexto.
- Cabe en GPU de consumo: si, en RTX 3090/4090 de 24 GB no entra esta version INT8, pero si las variantes GGUF Q4_K_M (19,1 GB estimados) o EXL3-3.0bpw (15,6 GB estimados); el build mas pequeno (IQ2_M) ocupa 10,8 GB.
- Opciones de despliegue: vLLM (recomendado para INT8, FP8, NVFP4, W4A16 y W4AFP8), llama.cpp/Ollama/LM Studio para GGUF, ExLlamaV3/TabbyAPI para EXL3, vLLM-Ascend para Ascend 910B/910C.
- Aceleracion: decodificacion especulativa MTP con 3 tokens especulativos en vLLM; en llama.cpp se usa `--jinja -ngl 99` y el proyector multimodal `mmproj-Agentic-27B-V2-F16.gguf`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| OpenCSG Agentic-27B-V2-INT8 | 27,8 B denso | hasta 262.144 | OpenCSG Model and Dataset License | vLLM, Ascend, GGUF | Foco agéntico y multimodal; 21 builds de cuantizacion |
| Qwen3 (variantes de ~27-32B) | no disponible | no disponible | Apache 2.0 en la mayoria de variantes | vLLM, llama.cpp, Ollama | El modelo de OpenCSG hereda parsers y formato de herramientas de Qwen 3; comparacion directa de rendimiento no disponible |
| Modelos agénticos abiertos de ~30B (p. ej. familias tipo Devstral o similares) | no disponible | no disponible | variable | vLLM, llama.cpp | No se dispone de datos verificables en la informacion proporcionada para establecer una comparacion numerica |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Idiomas: solo chino e ingles declarados; el rendimiento en castellano no esta garantizado ni evaluado.
- Licencia: OpenCSG Model and Dataset License, no es una licencia open source estandar; el uso comercial requiere solicitud expresa a OpenCSG (contacto indicado en la model card).
- Cuantizacion: la version INT8 pierde un 3,5 % de coincidencia top-1 respecto a BF16; en tareas agénticas de decenas de pasos ese error se acumula (el autor ilustra que un 99,5 % por paso deja solo un 60,6 % de exito en 100 pasos).
- Alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de robustez; el riesgo en tool calling incluye invocar herramientas inexistentes o pasar parametros incorrectos.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la informacion disponible.
- Contexto: aunque el autor declara 262.144 tokens, la VRAM necesaria crece con el contexto (44 GB a 128K en INT8); contextos muy largos pueden degradar la calidad.
- Madurez: el repositorio tiene 68 descargas y 0 likes en el momento de la consulta, y fue creado el 30 de noviembre de 2026; es un lanzamiento muy reciente con poca validacion externa.
- Dependencia de vLLM: el despliegue INT8 recomendado requiere `--trust-remote-code` y parsers especificos de Qwen 3, lo que limita la portabilidad a otros motores de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/opencsg/Agentic-27B-V2-INT8
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos de OpenCSG: https://huggingface.co/opencsg
- Licencia (texto completo): https://huggingface.co/opencsg/Agentic-27B-V2-INT8/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Coleccion en Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Coleccion en ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Coleccion en OpenCSG: https://opencsg.com/collections/599
- Plataforma OpenCSG: https://opencsg.com/
- Organizacion en GitHub: https://github.com/OpenCSGs
- Contacto para licencia comercial: lorraineg@opencsg.com
- Paper de referencia citado en los tags: arXiv:2609.04098 (no verificado en la busqueda web)
