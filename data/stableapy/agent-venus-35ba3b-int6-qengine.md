# Stableapy/Agent-Venus-35BA3B-INT6-QEngine

## Resumen

Agent Venus 35B A3B INT6 QEngine es una conversion comunitaria del modelo multimodal inclusionAI/Agent-Venus-35BA3B, realizada por el usuario Stableapy para el runtime QEngine. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 35B parametros totales y 3B activos, orientado a tareas de agente, uso de herramientas (tool calling) y procesamiento conjunto de texto e imagen (pipeline image-text-to-text). El modelo original esta desarrollado por inclusionAI y esta publicado bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una cuantizacion INT6 con GPTQ (grupos estaticos de 128, ordenacion por activaciones) empaquetada en el formato propietario de QEngine. El autor advierte explicitamente de que los loaders estandar (Transformers, vLLM, GGUF) no son compatibles con este layout. El repositorio ocupa 54,2 GB e incluye una tabla n-gram residente en host, por lo que el tamano en disco no predice directamente el uso de VRAM ni de RAM.

El modelo soporta contexto largo (hasta 196.608 tokens configurados en las pruebas del autor), capacidades de vision, function calling y modo thinking desactivable. Los datos de rendimiento publicados provienen de pruebas del propio autor en dos RTX 3090 de 24 GiB en tensor parallel, sin referencia BF16 ni test de equivalencia estadistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tag `qwen4_moe` |
| Parametros totales | 35B (segun nomenclatura del modelo base: 35BA3B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | Hasta 196.608 tokens (configurado en las pruebas del autor); techo por peticion de 786.432 tokens en el test de historiales largos |
| Tipos de cuantizacion | INT6 (GPTQ con ordenacion de activaciones y grupos estaticos de 128); existe tambien una variante KF4 del mismo autor |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de QEngine (no compatible con Transformers, vLLM ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Agent-Venus-35BA3B, un transformer MoE con 35B parametros totales y 3B activos por token, etiquetado con el identificador `qwen4_moe`, lo que sugiere una arquitectura derivada de la familia Qwen4. La model card de esta conversion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponderian a la model card del modelo original, que no se ha incluido en la informacion disponible.

La innovacion tecnica de esta ficha concreta es la cuantizacion: el autor aplico el conversor de QEngine r6.1 con el objetivo `qwen4:a-int6` en modo `quality`, usando GPTQ con ordenacion de activaciones y grupos estaticos de 128, con Hessians de media por capa proporcionados por la plantilla de bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine. El paquete incluye MTP (multi-token prediction) y decodificacion especulativa, y el runtime reporta en el arranque el contexto efectivo y el pool de KV compartido entre peticiones concurrentes. Existe tambien un archivo de prefijo (KV archive) configurable de 6 GiB en las pruebas principales y de 24 GiB en el test de historiales largos.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Function calling y tool use a traves de la API de chat de QEngine.
- Razonamiento multi-paso orientado a agentes.
- Modo thinking activable o desactivable mediante `enable_thinking` en el chat template.
- Soporte de contexto largo (hasta 196.608 tokens en la configuracion probada) con reutilizacion de prefijos entre peticiones.
- Decodificacion especulativa con MTP incluido en el paquete.
- Capacidad de generar codigo, salidas estructuradas y scripts (evaluado por el autor en JavaScript, salidas estructuradas, llamadas a herramientas en dos pasos, recuperacion en contexto largo, redaccion, vision, paginas web, animacion en canvas y scripts de Blender).

## Casos de uso

- Agentes con tool calling en produccion: el modelo soporta function calling nativo a traves de la API de chat de QEngine y ha sido evaluado especificamente en llamadas a herramientas en dos pasos, lo que lo hace adecuado para orquestacion de agentes que consultan APIs externas.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o documentos, con contexto de hasta 196.608 tokens para mantener el historial completo de la sesion.
- Procesamiento de documentos e imagenes en pipeline: el pipeline image-text-to-text permite extraer informacion de imagenes y combinarla con texto en un mismo flujo, util para clasificacion o resumen de contenido mixto.
- Automatizacion de tareas de desarrollo: el autor lo evaluo en generacion de JavaScript, salidas estructuradas y scripts de Blender, por lo que encaja en pipelines de generacion de codigo asistida con validacion de formato.
- Recuperacion en contexto largo: con 196.608 tokens configurados y reutilizacion de prefijos de 49.152 tokens en el test de historiales largos, es adecuado para tareas de retrieval sobre documentos extensos o bases de conocimiento.
- Despliegue en servidor con concurrencia: el pool de KV compartido y las mediciones del autor (hasta 32 streams concurrentes con 53,8 tok/s por stream en INT6 TP2) lo hacen viable para servir multiples clientes simultaneos en un nodo de dos GPU.
- Generacion de animaciones y contenido visual programatico: la evaluacion incluye animacion en canvas y scripts de Blender, lo que apunta a casos de generacion de codigo creativo verificable por render.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones propias de throughput en dos RTX 3090:

| Configuracion | Solo | 8 streams | 16 streams | 32 streams | 16 total | Prefill 32K |
|---|---:|---:|---:|---:|---:|---:|
| KF4 · 1 GPU | 218,8 | 106,0 | 70,8 | 43,5 | 985,8 | 8.102,1 |
| KF4 · TP2 | 281,2 | 144,3 | 101,0 | 56,3 | 1.401,4 | 11.649,8 |
| INT6 · TP2 | 258,4 | 134,6 | 95,6 | 53,8 | 1.337,8 | 11.166,8 |

Tasas en tokens/s. Las columnas Solo a 32 streams son medianas de decodificacion por stream; la columna 16 total incluye latencia de arranque por peticion. Prompts de unos 100 tokens, 384 tokens de salida en modo solo y 256 por stream en el resto. El prefill estima tokens de entrada divididos por tiempo hasta el primer contenido para un prompt de 32,7K tokens. Prompts en frances, temperatura cero, thinking desactivado.

El autor tambien publica una evaluacion propia en frances (una tentativa por tarea y ajuste) con puntuaciones de checks superados:

| Configuracion | High / 20 | Xhigh / 20 | Direct / 7 |
|---|---:|---:|---:|
| KF4 · 1 GPU | 11 | 15 | 4 |
| KF4 · TP2 | 12 | 13 | 4 |
| INT6 · TP2 | 11 | 15 | 6 |

En el test de historiales largos (16 historiales de unos 49K tokens, seis rondas, TP2), la mediana por stream fue de 87,5 tok/s para KF4 y 82,2 tok/s para INT6, con throughput de batch de 1.291 y 1.193 tok/s respectivamente. Estas cifras son de cargas sinteticas y el autor advierte de que no hay referencia BF16 ni test de equivalencia estadistica.

## Requisitos de hardware

- VRAM: el autor probo el modelo en dos RTX 3090 de 24 GiB en tensor parallel (TP2). Para una sola GPU de 24 GiB recomienda la variante KF4 del mismo autor, no esta INT6.
- GPU recomendadas: dos RTX 3090 (24 GiB cada una) en TP2 segun las pruebas publicadas. No se han publicado mediciones en A100, H100 ni otras GPU.
- RAM de sistema: el host de pruebas tenia 128 GB de RAM y el contenedor se limito a 72 GiB (52 GiB en la ejecucion previa de INT6). El autor advierte de que el tamano en disco (54,2 GB) incluye una tabla n-gram residente en host y no predice VRAM ni RAM.
- Despliegue: exclusivamente mediante el runtime QEngine (imagen Docker `ghcr.io/bpx03/qengine:2.6.1-vision`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Configuracion de referencia: `FLASH_PAR=tp`, `QE_DEVICES=0,1`, `QE_KV_ARCHIVE_GB=6`, `--max-ctx 196608`, `--vision 1`, `--shm-size=4g`, `--ulimit memlock=-1`.
- Latencia y throughput: 258,4 tok/s en modo solo y 53,8 tok/s por stream con 32 streams concurrentes en INT6 TP2; prefill de 11.166,8 tok/s para un prompt de 32,7K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-INT6-QEngine (este) | 35B totales / 3B activos | 196.608 tokens en pruebas | Apache 2.0 | QEngine propietario | Conversion comunitaria INT6 GPTQ |
| Agent-Venus-35BA3B (base, inclusionAI) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo original; no se han incluido sus benchmarks |
| Agent-Venus-35BA3B-KF4-QEngine (mismo autor) | 35B totales / 3B activos | no disponible | Apache 2.0 | QEngine propietario | Variante KF4 para una sola GPU de 24 GiB; 218,8 tok/s solo en 1 GPU |
| Qwen4-35B-A3B-INT6-DenseINT8-QEngine (bpx03) | 35B totales / 3B activos | no disponible | no disponible | QEngine propietario | Fuente de la plantilla y los Hessians de calibracion |

## Limitaciones y advertencias

- Compatibilidad restringida: el layout de pesos es especifico de QEngine; Transformers, vLLM y GGUF no pueden cargarlo. Esto limita la portabilidad y obliga a usar el runtime del autor.
- Sin benchmarks estandar: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares; las unicas metricas son evaluaciones propias del autor en frances, con una tentativa por tarea y sin referencia BF16 ni test de equivalencia estadistica.
- Evaluacion no concluyente: el autor advierte de que un render correcto no establece calidad visual y que una tarea de redaccion solo comprueba finalizacion; los limites de salida cuentan contra la puntuacion.
- Idiomas limitados: solo ingles y chino; las pruebas de rendimiento se hicieron con prompts en frances, pero el soporte oficial declarado no incluye frances ni castellano.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- Sesgos: no se ha publicado informacion sobre sesgos conocidos del modelo base ni de la cuantizacion.
- Contexto: el techo de 196.608 tokens es la configuracion probada, no necesariamente el maximo arquitectonico; el test de historiales largos uso un techo por peticion de 786.432 tokens que no se probo con un solo cliente.
- Consumo de memoria: el tamano en disco (54,2 GB) incluye una tabla n-gram en host y no predice VRAM ni RAM; el contenedor de pruebas requirio 72 GiB de limite de memoria.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; es una conversion comunitaria reciente (creada el 25 de diciembre de 2026) sin validacion externa.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base inclusionAI/Agent-Venus-35BA3B y de los assets de calibracion de bpx03, cuya licencia no se indica en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Stableapy/Agent-Venus-35BA3B-INT6-QEngine
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Revision del modelo base usada: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/tree/f24ab44072b4ab86b52c4c4ea2d2571aaf64b403
- Variante KF4 del mismo autor: https://huggingface.co/Stableapy/Agent-Venus-35BA3B-KF4-QEngine
- Registro de conversion: https://huggingface.co/Stableapy/Agent-Venus-35BA3B-INT6-QEngine/blob/main/qengine_convert.json
- Checksums: https://huggingface.co/Stableapy/Agent-Venus-35BA3B-INT6-QEngine/blob/main/SHA256SUMS
- Runtime QEngine: https://github.com/bpx03/QEngine
- Documentacion del conversor QEngine: https://github.com/bpx03/QEngine/blob/main/docs/convert.md
- Plantilla y assets de calibracion: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine/tree/6e1d71ef11d832367f8325766a0536d33957a800
