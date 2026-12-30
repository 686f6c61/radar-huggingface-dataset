# rithy1331/aether-qwen3-8b-v5-lora

## Resumen

AETHER v5 es un adaptador LoRA de ajuste supervisado (SFT) publicado por rithy1331 bajo la marca Aether Interactive, montado sobre el modelo base Qwen/Qwen3-8B de Alibaba. El adaptador se centra en convertir el modelo base en un asistente conversacional con una persona consistente: respuestas breves y directas, analisis previo a la recomendacion, aviso explicito de riesgos y reconocimiento de desconocimiento. Sus areas declaradas de especializacion son desarrollo de software y videojuegos (incluido Unreal Engine 5), traduccion khmer-ingles y gestion de riesgo y dimensionamiento de posiciones en oro (XAU/USD).

El adaptador tiene aproximadamente 43,6 millones de parametros entrenables (fichero de 174,7 MB en float32) y se entreno con QLoRA de 4 bits en una unica NVIDIA T4 de 16 GB durante 2 epocas, 325 pasos, con un tamano de lote efectivo de 8 y una tasa de aprendizaje de 1e-4 con decaimiento coseno. El conjunto de datos combina 2.413 ejemplos de entrenamiento y 123 de validacion: datos propios curados de AETHER, mezclas generales de instruccion (Tulu 3 SFT mixture, UltraChat 200k), datos de programacion en Python (OpenCoder SFT stage 2, self-oss-instruct-sc2) y un 15,5 % de filas autogeneradas por la version anterior del modelo y filtradas por comprobaciones automaticas.

Es relevante ahora porque ilustra un caso tipico de personalizacion barata sobre un modelo abierto de 8.000 millones de parametros: un adaptador pequeno que no necesita reentrenar el modelo base completo y que puede fusionarse con Qwen3-8B en bfloat16 para inferencia estandar. El repositorio es reciente (creado el 30 de diciembre de 2026), tiene 0 descargas y 0 likes, por lo que su validacion externa es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre arquitectura Qwen3-8B (transformer decoder-only) |
| Parametros totales | Base de ~8.000 millones de parametros en Qwen/Qwen3-8B; adaptador de ~43,6 millones de parametros entrenables (fichero de 174,7 MB en float32) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la informacion del adaptador; el ejemplo con Unsloth usa max_seq_length=2048 |
| Tipos de cuantizacion | Adaptador en float32; el repositorio base de entrenamiento es una copia de 4 bits (unsloth/Qwen3-8B-unsloth-bnb-4bit). No se documentan cuantizaciones del adaptador fusionado |
| Idiomas soportados | Ingles (en) y khmer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | LoRA PEFT en safetensors, libreria peft |

Configuracion LoRA declarada: r = 16, alpha = 32, dropout = 0.05, aplicada a todas las proyecciones de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj).

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-8B, un transformer decoder-only, mediante LoRA en todas las matrices de proyeccion de atencion y del bloque MLP. El entrenamiento fue un SFT de 2 epocas y 325 pasos con lote efectivo de 8, tasa de aprendizaje 1e-4 con planificador coseno y QLoRA de 4 bits sobre una T4 de 16 GB. La mejor perdida de validacion registrada es 0,9676. El fichero adapter_config.json referencia unsloth/Qwen3-8B-unsloth-bnb-4bit como modelo base de entrenamiento, pero al compartir arquitectura y nombres de modulo el adaptador carga igualmente sobre Qwen/Qwen3-8B en precision completa; el autor recomienda desplegar con Qwen/Qwen3-8B en bfloat16.

Los datos de entrenamiento suman 2.413 ejemplos de entrenamiento y 123 de validacion, procedentes de cuatro fuentes: datos propios curados de AETHER (persona e identidad, programacion y arquitectura de software, desarrollo de videojuegos, khmer-ingles, riesgo XAU/USD), muestras de antropic/tulu-3-sft-mixture y HuggingFaceH4/ultrachat_200k para instruccion general, OpenCoder-LLM/opc-sft-stage2 y bigcode/self-oss-instruct-sc2-exec-filter-50k para codigo Python, y un 15,5 % de filas generadas por la version anterior de AETHER y conservadas solo si pasaban comprobaciones automaticas (compilacion y pruebas para codigo, calculadora verificada para lotes de oro, comprobaciones de identidad y formato; el khmer libre se excluyo de la generacion automatica). No se documenta RLHF ni DPO. El modelo se entreno y evalua en modo sin razonamiento: hay que pasar enable_thinking=False en la plantilla de chat, ya que no se ha ajustado para el modo con etiquetas think.

## Capacidades

- Generacion de texto conversacional multi-turno con una persona fija: respuestas concisas, analisis antes de recomendar, aviso de riesgos y reconocimiento de limites de conocimiento.
- Programacion general y asistencia de arquitectura de software, con soporte para lenguajes tratados en los datos de entrenamiento (especialmente Python).
- Desarrollo de videojuegos, con foco declarado en Unreal Engine 5.
- Traduccion y dialogo en khmer-ingles (la generacion en khmer libre no se refuerza con datos autogenerados).
- Calculo de riesgo y dimensionamiento de posiciones en oro (XAU/USD); el autor menciona calculadora verificada en la capa de ejecucion y en los datos.
- Instruccion general y conversacion abierta, heredadas de Qwen3-8B y reforzadas con Tulu 3 y UltraChat 200k.
- Capacidades de Qwen3-8B potencialmente heredadas pero no verificadas en este adaptador: tool calling, function calling, razonamiento multi-paso, modos agenticos y capacidades multilingues adicionales.
- No se documenta soporte de vision, audio, decodificacion especulativa ni attention lineal.

## Casos de uso

- Asistencia conversacional tecnica con persona definida: el adaptador fija una voz directa y concisa que analiza antes de recomendar, util para un bot de soporte interno que deba justificar sus recomendaciones y advertir de riesgos en cada respuesta.
- Generacion y revision de codigo Python: el entrenamiento incluye OpenCoder SFT stage 2 y self-oss-instruct-sc2, lo que permite usar el modelo como asistente de programacion en un flujo con system prompt propio y ventana de contexto de Qwen3-8B.
- Prototipado de contenido para videojuegos: con enfasis declarado en Unreal Engine 5, es adecuado para generar planes de diseno, scripts de logica de juego y recomendaciones de arquitectura de proyecto en fases tempranas.
- Traduccion y atencion en khmer para hablantes de ingles: el par khmer-ingles aparece en los datos curados y en la lista de idiomas declarada, lo que permite atender consultas bilingues en una unica interfaz.
- Analisis de riesgo en trading de oro: el autor indica que el modelo calcula tamanos de lote XAU/USD con calculadora verificada, lo que sirve para explicar reglas de gestion de posiciones; cualquier numero debe contrastarse fuera del modelo.
- Evaluacion de calidad de adaptadores LoRA en investigacion: el repositorio documenta configuracion (r=16, alpha=32, dropout=0.05), hiperparametros de entrenamiento y una suite interna de 38 prompts, lo que lo convierte en un caso de estudio reproducible de SFT de bajo coste con QLoRA en una T4.

## Benchmarks y rendimiento

| Categoria | Version anterior (v4) | v5 |
|---|---|---|
| Total (38 prompts, comprobaciones automaticas) | 31 / 38 | 34 / 38 |
| Unreal Engine 5 | parcial: dato truncado en el README | parcial: dato truncado en el README |

Los resultados proceden de una suite interna de 38 prompts con comprobaciones automaticas, ejecutada con la misma capa de ejecucion de AETHER (limitador de bucles, comprobaciones de calculadora de oro, guardas de identidad y ubicacion). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia con el adaptador fusionado en bfloat16 sobre Qwen3-8B: se estiman unos 16 GB de VRAM para pesos (8.000 millones de parametros a 2 bytes) mas memoria de activaciones y cache KV; requiere GPU de 24 GB o mas para margen comodo.
- Con cuantizacion de 4 bits del modelo base (por ejemplo, la copia unsloth de 4 bits usada en el entrenamiento), los pesos ocupan aproximadamente 4 a 5 GB, por lo que cabe en GPUs de consumo de 8 GB y 12 GB (RTX 3060, RTX 4070, RTX 4060 Ti de 16 GB).
- En precision completa (por ejemplo, bf16 sin cuantizar) puede ejecutarse en A100 (40/80 GB), H100 y GPUs consumer de 24 GB (RTX 3090, RTX 4090) con contextos moderados.
- El entrenamiento se realizo en una unica NVIDIA T4 de 16 GB con QLoRA de 4 bits, lo que confirma la viabilidad de ajuste en hardware consumer.
- Opciones de despliegue documentadas: Transformers + PEFT con merge_and_unload sobre Qwen/Qwen3-8B, y Unsloth (FastLanguageModel con load_in_4bit=True). vLLM, llama.cpp, Ollama o TGI no se documentan en la model card; para llama.cpp u Ollama seria necesario convertir a GGUF un adaptador fusionado, paso no cubierto por la documentacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AETHER v5 (este) | ~8.000 M base + ~43,6 M adaptador | No disponible (ejemplo con 2048) | 34/38 en suite interna de 38 prompts | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen3-8B (modelo base) | ~8.000 M | No disponible en esta ficha | No disponible en la informacion de AETHER | Apache 2.0 | Hugging Face |
| AETHER v4 (version anterior) | ~8.000 M base + adaptador | No disponible | 31/38 en la misma suite interna | No disponible | No disponible en la informacion facilitada |

No hay resultados publicados que permitan comparar AETHER v5 con modelos ajustados similares de otros autores; la unica comparacion disponible es con la version anterior y con el modelo base, y en ambos casos se trata de evaluacion interna del propio autor.

## Limitaciones y advertencias

- Validacion externa nula: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y los unicos resultados son de una suite interna de 38 prompts, por lo que no debe asumirse calidad demostrada fuera del autor.
- Modo de razonamiento no soportado: el modelo se entreno y evalua sin razonamiento; con el modo activado (etiquetas think de Qwen3) el comportamiento no esta caracterizado.
- Cobertura de idiomas limitada: solo se declaran ingles y khmer; cualquier otro idioma, incluido el castellano, no esta garantizado y puede degradar.
- Datos de entrenamiento sesgados hacia codigo Python y videojuegos, con especializacion de nicho (oro XAU/USD); el rendimiento en dominios generales depende en gran medida de Qwen3-8B y de las mezclas de instruccion.
- Un 15,5 % de las filas de entrenamiento son autogeneradas por la version anterior, lo que puede propagar errores no detectados por las comprobaciones automaticas.
- Riesgo de alucinacion: al ser un modelo de 8.000 millones de parametros ajustado con SFT, puede inventar APIs, cifras de mercado o sintaxis; la documentacion indica una capa de ejecucion con calculadora verificada para lotes de oro, lo que sugiere que no debe confiarse en los numeros sin verificacion externa.
- El adaptador se entreno sobre una copia de 4 bits y el autor recomienda desplegar con Qwen/Qwen3-8B en bfloat16; el comportamiento exacto con otras cuantizaciones o backends no esta documentado.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0, pero los datos incluyen ODC-BY (self-oss-instruct-sc2 y Tulu 3 SFT mixture) y MIT (OpenCoder SFT stage 2, UltraChat 200k), que exigen atribucion; debe conservarse la seccion de atribucion si se redistribuye.
- Limitacion de contexto: la ventana maxima efectiva no se documenta para el adaptador; el ejemplo de uso fija 2048 tokens, por debajo de lo que suele soportar Qwen3-8B.
- Caveat de produccion: la persona "Commander" y las guardas de identidad forman parte del ajuste; en aplicaciones donde no encaje el tono o el nombre, sera necesario reajustar o contrarrestar con el system prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rithy1331/aether-qwen3-8b-v5-lora
- Demo (Space): https://huggingface.co/spaces/rithy1331/aether
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Copia de 4 bits usada en entrenamiento: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Dataset allenai/tulu-3-sft-mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset OpenCoder-LLM/opc-sft-stage2: https://huggingface.co/datasets/OpenCoder-LLM/opc-sft-stage2
- Dataset bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Licencia ODC-BY v1.0: https://opendatacommons.org/licenses/by/1-0/
- Paper de Tulu 3 (atribucion): https://allenai.org/blog/tulu-3-technical
