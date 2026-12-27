# openamer-max/openamer-max-vl-9b

## Resumen

OpenAmer-Max-VL-9B es un ajuste fino (fine-tune) del modelo Qwen3-VL-8B-Instruct, desarrollado por Amer Sacirovic bajo el paraguas de OpenAmer (Suiza). Se trata de un modelo instructivo multimodal que combina una torre de lenguaje de 8,19 B de parametros con un proyector de vision `clip` de 576 M, sumando un total de 8.767.123.696 parametros (categoria "9B"). Su ventana de contexto nativa es de 262.144 tokens (256 K), configurada mediante `max_position_embeddings` con mrope interleaved.

El ajuste se realizo con QLoRA (NF4, r=16, alpha=32) unicamente sobre la torre de lenguaje, entrenando 43.646.976 parametros (0,917 % del total) durante 3 epocas con tasa de aprendizaje 1e-4 y scheduler coseno. El dataset de entrenamiento es pequeno y muy especifico: 1.020 pares procedentes de sesiones reales del sistema OpenAmer, memoria episodica, episodios de largo plazo y problemas resueltos. El modelo se distribuye en formato GGUF (Q4_K_M) y con un adaptador LoRA, pensado para ejecucion local en Ollama o llama.cpp.

Su relevancia actual radica en que demuestra la viabilidad de personalizar un VLM de la familia Qwen3-VL con un presupuesto de datos minimo (1.020 pares) y sin tocar la torre de vision, manteniendo el proyector `mmproj` original valido. Es un caso de estudio de fine-tuning local y despliegue en hardware de consumo, con la caveat importante de que la licencia declarada (Apache-2.0 heredada) no aparece registrada como metadato en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje Qwen3-VL + proyector de vision `clip`) |
| Parametros totales | 8.767.123.696 (8,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256 K, mrope interleaved) |
| Tipos de cuantizacion | Q4_K_M (GGUF); Q8_0 disponible para el proyector `mmproj`; adaptador LoRA en precision original |
| Idiomas soportados | no disponibles en metadatos HF; la model card muestra pruebas en aleman y datos de sesiones en ingles |
| Licencia | Apache-2.0 declarada en la model card (heredada de Qwen3-VL-8B-Instruct); no registrada en metadatos de Hugging Face |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M), mmproj GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-8B-Instruct: una torre de lenguaje de 8,19 B de parametros con 36 capas, 8 cabezas de atencion (dimension 128 por cabeza) y un proyector de vision `clip` de 576 M de parametros. El entrenamiento se realizo con QLoRA en cuantizacion NF4 (r=16, alpha=32, 3 epocas, lr 1e-4 con decaimiento coseno), afectando unicamente a la torre de lenguaje con 43.646.976 parametros entrenables. Esto implica que las "columnas de vision" del modelo base permanecen intactas y el `mmproj` distribuido se mantiene compatible.

El dataset de entrenamiento consta de 1.020 pares limpios (desde 1.099 brutos) extraidos de 5 fuentes: 468 turnos reales usuario/asistente de sesiones vivas de OpenAmer (`state.db`), 145 sesiones del "cerebro" agentico, 370 episodios de memoria episodica (logs, hechos, correcciones, predicciones), 57 turnos de chat episodico de largo plazo y 59 pares de problemas resueltos (sintomas a solucion verificada). Se aplico un proceso de higiene estricto con `agent.redact.redact_sensitive_text` y una depuracion adicional que elimina credenciales (`thk_*`, `ghp_*`, `sk-*`, `hf_*`, `AIza*`, `xox*`, JWT, PINs y tokens opacos), descartando cualquier muestra que mencione credenciales y limitando los episodios de world model a 5 muestras por respuesta distinta para evitar sesgo de plantilla.

No se documenta uso de RLHF o DPO. La model card no detalla la composicion lingueistica del dataset original de Qwen3-VL, pero los datos de ajuste incluyen sesiones en tiempo real. La innovacion tecnica destacable es la honestidad sobre memoria: la propia model card calcula que el KV cache en f16 consume 147.456 bytes por token (2 x 8 cabezas x 128 dim x 2 bytes x 36 capas), por lo que 256.144 tokens exigen 38,7 GB de KV cache en f16 (o ~19 GB en q8_0), lo que hace inviable el contexto completo en GPUs de consumo.

## Capacidades

- Generacion de texto y conversacion multi-turno instructiva.
- Comprension de imagenes (vision) mediante el proyector `clip` de 576 M.
- Razonamiento y resolucion de problemas (el entrenamiento incluye pares de sintoma a solucion verificada).
- Capacidad de agente conversacional y memoria episodica (entrenado sobre sesiones y episodios de memoria).
- Soporte de tool calling / function calling (verificado con `ollama show`: capabilities `tools / completion / vision`).
- Modo de completado (`completion`) y modo chat.
- Capacidades multilingues limitadas y no documentadas; hay evidencias de prueba en aleman.
- Pensamiento de largo plazo y correccion de errores (categorias de memoria: log, fact, correction, prediction).

## Casos de uso

- Asistente local de escritorio con vision: el modelo puede leer capturas de pantalla y responder sobre el contenido (la model card verifica una prueba sobre un screenshot de escritorio con identificacion correcta de pagina, encabezado y nombre). Adecuado para entornos de privacidad donde los datos no deben salir de la maquina.
- Atencion al cliente automatizada con memoria de episodios: el ajuste sobre memoria episodica y sesiones reales permite gestionar conversaciones multi-turno que recuerdan correcciones previas del usuario.
- Sistemas de diagnostico tecnico: los 59 pares de "sintomas a solucion verificada" lo orientan a tareas de troubleshooting guiado en soporte tecnico.
- Agente de escritorio con tool calling: integrado en Ollama con la capacidad `tools` verificada, puede llamar a funciones locales (ficheros, terminal, APIs) dentro de un flujo agentico.
- Analisis de documentos e imagenes en local: al soportar entrada multimodal (texto + imagen) y ejecutarse en GGUF, encaja en pipelines de extraccion de datos de capturas o PDF renderizados sin conexion.
- Chatbot personal con identidad personalizada: el modelo fue ajustado para responder consultas de identidad ("Wer bist du?") y puede personalizarse con la misma receta QLoRA sobre datos propios con 1.020 pares.
- Investigacion sobre fine-tuning eficiente: sirve como referencia reproducible de QLoRA sobre Qwen3-VL para quienes quieren adaptar un VLM con presupuesto minimo de datos y sin retocar la vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta verificaciones cualitativas ("Verified") sobre una captura de escritorio y una respuesta de identidad en aleman, sin cifras comparativas de MMLU, HumanEval, GSM8K ni benchmarks multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion GGUF Q4_K_M y contexto): con `num_ctx 16384` el KV cache en f16 es de 2,4 GB, que sumado a los ~5,03 GB del GGUF de texto y ~752 MB del `mmproj` se acerca a los 8 GB.
- Con `num_ctx 32768` el KV cache sube a 4,8 GB; el total supera los 10 GB.
- Con `num_ctx 262144` el KV cache en f16 consume 38,7 GB; en q8_0, ~19 GB. La model card recomienda maquinas con RAM grande para el contexto completo y usar `Modelfile.256k`.
- GPU de consumo: la model card cita una RTX 5060 Laptop (8 GB) como referente, donde cabe con `num_ctx 16384`.
- GPU profesionales: no hay recomendaciones especificas, pero A100/H100 (40-80 GB) permiten explorar contextos mas largos o KV cache en mayor precision.
- Despliegue: Ollama (`Modelfile` y `Modelfile.256k` incluidos), llama.cpp (soporta GGUF + mmproj), y哽咽huggingface endpoints compatibles segun tags.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OpenAmer-Max-VL-9B | 8,77 B | 256 K | Apache-2.0 (declarada) | Fine-tune QLoRA de Qwen3-VL-8B-Instruct; GGUF disponible |
| Qwen3-VL-8B-Instruct (base) | ~8,2 B | 256 K | Apache-2.0 | Modelo base oficial; mas datos de entrenamiento general y telecomunicacion |
| Qwen2.5-VL-7B-Instruct | ~7 B | 128 K | Apache-2.0 | Generacion anterior de la familia |
| Llama 3.2 Vision 11B | 11 B | 128 K | Llama License | Licencia restrictiva para uso comercial alto |

El ajuste OpenAmer añade datos personalizados y memoria episodica sobre el base, pero no reporta mejoras cuantitativas en benchmarks frente a Qwen3-VL-8B-Instruct.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno (1.020 pares) y fuertemente sesgado hacia el entorno OpenAmer; puede sobreajustar a patrones de memoria episodica y plantillas.
- Riesgo de alucinacion elevada en tareas fuera de distribucion: no hay benchmarks que cuantifiquen la calidad general.
- Los episodios de world model se limitaron a 5 muestras por respuesta distinta, pero persisten posibles sesgos de plantilla o respuestas repetitivas en ese dominio.
- Capacidades multilingues no documentadas; el modelo esta entrenado principalmente con datos de sesiones en ingles y aleman (la model card muestra una respuesta de identidad en aleman).
- Contexto: aunque se declaran 256 K, en hardware de consumo queda limitado a ~16 K; usar 256 K exige ~39 GB de KV cache en f16.
- Licencia: la model card declara Apache-2.0 heredada, pero Hugging Face no tiene la licencia registrada como metadato, lo que puede generar incertidumbre legal en entornos corporativos.
- No se documenta despliegue con vLLM ni TGI; el flujo verificado es Ollama/llama.cpp.
- La higienizacion de datos elimina muestras con credenciales, lo que puede sesgar negativamente el manejo de contenidos sensibles.
- No hay informacion sobre evaluaciones de seguridad, red teaming ni alineacion adicional (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/openamer-max/openamer-max-vl-9b
- Modelo base: Qwen3-VL-8B-Instruct (no se proporciona URL directa en la informacion disponible)
- Ficheros incluidos: `OpenAmer-Max-VL-9B-Q4_K_M.gguf` (5,03 GB), `mmproj-Qwen3VL-8B-Instruct-Q8_0.gguf` (752 MB), `adapter/` (175 MB), `Modelfile`, `Modelfile.256k`, `train_meta.json`
- Paper o blog: no disponible
- Repositorio: no disponible
- Demos: no disponibles
