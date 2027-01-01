# SLM-Records/MihaiPopa-1__CinnabarLM-4M-Base

## Resumen
CinnabarLM-4M-Base es un modelo de lenguaje diminuto de 4,2 millones de parametros publicado por el usuario SLM-Records (MihaiPopa-1) en Hugging Face. Se trata de un modelo base de tipo Llama, entrenado desde cero sobre el snapshot CC-MAIN-2025-26 del corpus FineWeb de Hugging Face en una unica GPU T4 de Google Colab durante aproximadamente 36,25 minutos. El peso total del repositorio es de unos 16 MB, lo que lo situa en la categoria de tiny LLM experimental.

El modelo existe como ejercicio demostrativo de entrenamiento minimo: el autor cita otros proyectos similares de la misma nicho como MicroLM-1M, Spark 4 5M y Tenete 8M, y presenta esta version como una revision estable respecto a un "Preview" previo que generaba texto incoherente. Esta orientado a experimentacion educativa y a servir de linea base para comparativas de modelos sub-10M.

Su relevancia radica precisamente en sus limitaciones: al ser un modelo base no afinado para instrucciones, entrenado solo en ingles y con una ventana de contexto nominal de 2048 tokens (que el propio autor califica de "maybe"), no es apto para produccion. Resulta util para estudiar dinamicas de preentrenamiento a pequena escala, validar pipelines de tokenizacion Llama 3 con vocabulario reducido y como caso extremo en estudios de scaling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (decoder-only) con RMSNorm y RoPE |
| Parametros totales | 4.229.568 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max_position_embeddings); el autor indica "maybe 2048" |
| Tipos de cuantizacion | No disponible (solo safetensors en fp16/bf16; no hay conversiones GGUF publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Hiperparametros de arquitectura reportados por el autor: `hidden_size` 192, `intermediate_size` 512, `num_hidden_layers` 6, `num_attention_heads` 6, `rms_norm_eps` 1e-5, `initializer_range` 0.02, `rope_theta` 10000.0, `use_cache` True, `tie_word_embeddings` False. Tokenizador derivado de Llama 3 (BPE con Tiktoken) reducido a un vocabulario de 4096 tokens.

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only de inspiracion Llama, con normalizacion RMSNorm, embeddings rotatorios (RoPE) y sin ataduras entre embeddings de entrada y de salida. La configuracion es muy compacta: 6 capas, anchura de 192 dimensiones y 6 cabezas de atencion, con un bloque MLP de 512 unidades. El tokenizador parte del de Llama 3 (BPE basado en Tiktoken) pero con un vocabulario truncado a 4096 entradas, lo que reduce drasticamente el tamano de la matriz de embeddings y del proyecto de salida.

El entrenamiento se realizo sobre 80 millones de tokens del snapshot CC-MAIN-2025-26 del dataset FineWeb. Configuracion reportada: 10.000 pasos maximos, batch de 8 por dispositivo con 4 pasos de acumulacion (batch efectivo de 32), learning rate 6e-4 con scheduler coseno, warmup de 500 pasos, weight decay 0.01 y precision fp16. No se indica uso de RLHF, DPO u otro tipo de alineamiento posterior: se trata exclusivamente de un preentrenamiento de lenguaje. La fecha de corte de conocimiento declarada es junio de 2025.

## Capacidades
- Generacion de texto autoregresiva y completado de texto libre (continuacion de prefijos).
- Aprendizaje de correlaciones locales y sintacticas del ingles dentro de un dominio muy acotado por el tamano del modelo.
- No soporta instrucciones ni formato conversacional: es un modelo base, no instruido.
- Sin soporte de tool calling, function calling ni razonamiento en varios pasos.
- Sin capacidad de agente ni planificacion de tareas.
- Monolingue: solo ingles.
- Sin vision, audio ni multilingue. Sin modo de razonamiento explicito.
- El contexto practico esta limitado a 2048 tokens nominales; con 80M de tokens de entrenamiento, la ventana efectiva es probablemente mucho menor en la practica.

## Casos de uso
- Educacion y docencia: sirve para explicar de principio a fin como se entrena un transformer desde cero, inspeccionando pesos y configuracion con solo 16 MB de checkpoints.
- Validacion de pipelines de tokenizacion: permite probar la integracion de un tokenizador tipo Llama 3 con vocabulario de 4096 tokens en codigo de inferencia y de entrenamiento sin coste de GPU.
- Linea base en estudios de scaling: util como punto de referencia minimo en experimentos que comparan perdida de validacion frente a numero de parametros y tokens.
- Pruebas de frameworks y herramientas: banco de pruebas ligero para verificar compatibilidad de carga de safetensors, configuraciones de transformers o conversores de formato sin requerir VRAM.
- Prototipado de interfaces de generacion: permite probar UIs o demos de streaming de texto con un modelo que carga instantaneamente en CPU.
- Investigacion de comportamiento a baja escala: estudio de sesgos emergentes, colapso de repeticion y degradation de coherencia en function del contexto y del vocabulario.
- Ejercicio de ajuste fino: base para practicas de fine-tuning extremadamente economicas en dominios sinteticos o juguetes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente afirma que la version estable "no genera gibberish ni ensaladas de palabras", pero no reporta perplejidad, MMLU, HumanEval, GSM8K ni ningun otro metrica numerica.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 0,1 GB en fp32 (4,2 M de parametros); carga completa en CPU en cuestion de milisegundos.
- GPU recomendadas: innecesaria. Cualquier consumer GPU (RTX 3060, RTX 4090, incluso GPUs integradas) es sobrada. El propio entrenamiento se completo en una T4 de Colab.
- Cabe en cualquier consumer GPU y en la practica en CPU y dispositivos moviles.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `AutoTokenizer`; cualquier runtime que admita safetensors. No hay conversion GGUF publicada, aunque el modelo se puede convertir manualmente para llama.cpp. Opciones tipo vLLM o TGI son tecnicamente viables pero desproporcionadas para este tamano.
- Latencia y throughput estimados: no disponibles. Dados 4,2 M de parametros, el rendimiento en CPU seria del orden de miles de tokens por segundo en hardware moderno, pero no ha sido medido ni publicado.

## Comparativa con modelos similares
Las alternativas citadas por el propio autor, todas dentro del nicho de tiny LLM, son las siguientes. Los datos no reportados se marcan como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Estado / disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| CinnabarLM-4M-Base | 4,2 M | 2048 | Apache 2.0 | Publicado en HF, sin descargas | No disponible |
| MicroLM-1M (CromIA) | ~1 M | No disponible | No disponible | Publicado en HF | No disponible |
| Spark 4 5M Base (LH-Tech-AI) | ~5 M | No disponible | No disponible | Publicado en HF | No disponible |
| Tenete 8M (Harley-ml) | ~8 M | No disponible | No disponible | Publicado en HF | No disponible |

Todos comparten la misma naturaleza experimental y la ausencia de datos de benchmarks publicados; la comparacion relevante es de escala y de disponibilidad, no de rendimiento.

## Limitaciones y advertencias
- Modelo base sin instrucion: no responde a preguntas ni sigue instrucciones; solo completa texto.
- Monolingue (ingles) y entrenado sobre 80 M de tokens de FineWeb, con lo que el conocimiento factual y el vocabulario cubiertos son minimos.
- Riesgo alto de alucinacion y de generacion repetitiva o incoherente, incluso si el autor indica que la version estable ya no produce texto "basura".
- Ventana de contexto de 2048 tokens declarada con ambiguedad ("maybe"), nunca verificada en detalle; el rendimiento real decae mucho antes del limite nominal.
- Vocabulario de 4096 tokens: cualquier texto fuera del dominio de entrenamiento (codigo, idiomas distintos del ingles, terminologia tecnica) se tokeniza de forma ineficiente.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es funcionalmente util para tareas productivas.
- El repositorio tiene 0 descargas y 0 likes: no hay comunidad de usuarios, no hay informes de errores ni garantias de mantenimiento.
- No hay cuantizaciones GGUF ni formatos alternativos publicados, ni resultados de evaluacion reproducibles.
- No incluye consideraciones de seguridad, filtros ni moderacion.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/MihaiPopa-1__CinnabarLM-4M-Base
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- MicroLM-1M (modelo similar citado): https://huggingface.co/CromIA/MicroLM-1M
- Spark 4 5M Base (modelo similar citado): https://huggingface.co/LH-Tech-AI/Spark-5M-Base-v4
- Tenete 8M (modelo similar citado): https://huggingface.co/Harley-ml/Tenete-8M
