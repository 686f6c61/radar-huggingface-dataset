# patrickamadeus/alfworld_Llama-3.2-3B_IWM_bs16_WM.1334.1334_IL.1334.1334

## Resumen

alfworld_Llama-3.2-3B_IWM_bs16_WM.1334.1334_IL.1334.1334 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para resolver tareas de agente en el entorno ALFWorld (TextWorld, tareas del hogar). El modelo aplica la metodologia "Early Experience" del paper homonimo: primero entrena un modelo de mundo implicito (implicit world modeling, IWM) que predice la observacion resultante de acciones alternativas recogidas mediante rewind, y despues hace imitacion de las trayectorias expertas.

La relevancia del modelo es acotada pero clara: es una reproduccion abierta y verificable de un resultado experimental concreto (la fila de Llama-3.2-3B en la Tabla 4 del paper Early Experience), con el dataset osunlp/early-experience publicado sin modificaciones. No es un modelo de proposito general, sino un agente especializado en navegacion de entornos textuales con acciones discretas.

Arquitectura transformer decoder-only heredada de Llama 3.2 3B, con 3.212.749.824 parametros y contexto de entrenamiento de 4.096 tokens. El nombre del repositorio codifica el pipeline de entrenamiento completo: dos etapas secuenciales (WM e IL), batch efectivo de 16 filas y 1.334 pasos de optimizador por etapa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (el modelo base es multilingue; el ajuste fino es en ingles sobre ALFWorld) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct y se ajusta completamente (no LoRA) con LlamaFactory SFT. El entrenamiento se divide en dos etapas secuenciales. La primera (WM, world modeling) entrena al modelo para predecir la observacion siguiente dado un estado y una accion, usando 192.008 filas de modelo de mundo liberadas por el dataset osunlp/early-experience; con batch 16 y 1.334 pasos se cubre aproximadamente 0,11 epocas sobre ese conjunto. La segunda etapa (IL, imitation learning) inicializa desde los pesos de la primera y entrena sobre 21.335 filas expertas, cubriendo 1,00 epoca completa en otros 1.334 pasos.

Los hiperparametros son: learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. La innovacion tecnica no esta en la arquitectura (que es Llama 3.2 estandar) sino en el procedimiento de datos: el modelo de mundo implicito aprende las consecuencias reales de acciones alternativas recogidas con rewind antes de la imitacion, lo que segun el paper mejora la tasa de exito frente a imitacion pura.

## Capacidades

- Generacion de texto y razonamiento de tipo agente en entornos textuales con acciones discretas.
- Prediccion de transiciones de estado: dado un estado y una accion, estima la observacion siguiente (capacidad adquirida en la etapa WM).
- Navegacion de tareas del hogar en ALFWorld: localizar objetos, manipularlos y completar instrucciones en lenguaje natural.
- Razonamiento multi-paso con planificacion implicita a lo largo de episodios de hasta 50 pasos.
- Seguimiento de instrucciones en ingles y formato de interaccion propio del benchmark.
- No se documenta soporte de tool calling ni function calling generico.
- No se documenta modo thinking explicito ni capacidades de vision o audio.
- Capacidades multilingues: no verificadas para este ajuste fino; el modelo base es multilingue pero el entrenamiento es en ingles.

## Casos de uso

- Investigacion en agentes LLM: reproduccion controlada del resultado de Llama-3.2-3B con world modeling implicito en ALFWorld, util para comparar metodologias de entrenamiento de agentes.
- Evaluacion de tecnicas de world modeling: el checkpoint intermedio de la etapa WM permite estudiar por separado la prediccion de transiciones y su efecto en la politica final.
- Baseline para experimentos de imitation learning: con 21.335 filas expertas y 1.334 pasos, sirve como referencia de bajo coste para comparar nuevos esquemas de datos.
- Agentes en entornos simulados de texto: integrable en bucles de interaccion tipo TextWorld donde el estado se representa como texto y las acciones son comandos discretos.
- Estudio de generalizacion: las splits valid_seen y valid_unseen permiten medir la transferencia a habitaciones y objetos no vistos durante el entrenamiento.
- Docencia y prototipado: al ser un modelo de 3B, se puede ejecutar en hardware modesto para demostraciones de agentes basados en LLM sin infraestructura grande.

## Benchmarks y rendimiento

Tasa de exito (%) en ALFWorld, 3 episodios por partida, temperatura 0,4, top_p 1,0, 50 pasos, media sobre partidas con IC del 95%:

| Split | Media de 3 muestras | Primera muestra |
|---|---|---|
| valid_seen (140 partidas) | 73,3 (67,1-79,0) | 73,6 (66,4-80,7) |
| valid_unseen (134 partidas) | 64,4 (58,2-70,6) | 64,2 (56,0-72,4) |

Referencia del paper (Early Experience, Tabla 4, Llama-3.2-3B, ALFWorld): imitacion 78,1; implicit world modeling 83,6; self-reflection 85,9. Los resultados de este checkpoint quedan por debajo de las cifras del paper para la misma configuracion.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 6,5-7 GB solo para pesos, mas overhead de activaciones y cache KV (con 4.096 tokens de contexto, varios GB adicionales segun batch).
- En cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, aproximadamente 2-2,5 GB (aunque no se publican variantes GGUF oficiales).
- GPU recomendadas: A100 o H100 para evaluacion por lotes a maxima longitud; RTX 4090, RTX 3090 o RTX 4080 para inferencia interactiva en precision completa.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas de 6 GB con cuantizacion, siempre que se conviertan los pesos.
- Opciones de despliegue: transformers con safetensors, vLLM o TGI para servir; llama.cpp u Ollama requeririan conversion previa a GGUF, no publicada por el autor.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Llama-3.2-3B IWM) | 3,21B | 4.096 | 73,3 valid_seen / 64,4 valid_unseen | llama3.2 | Hugging Face, safetensors |
| Llama-3.2-3B-Instruct (base) | 3,21B | 128K (modelo base) | no disponible para este ajuste | llama3.2 | Hugging Face |
| Resultado del paper (misma config, IWM) | 3,21B | 4.096 | 83,6 | no disponible | no disponible |
| Resultado del paper (imitacion) | 3,21B | 4.096 | 78,1 | no disponible | no disponible |

No se dispone de comparaciones con otros checkpoints de ALFWorld de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para ALFWorld; su rendimiento fuera de ese formato de interaccion no esta documentado y probablemente sea pobre.
- Brecha frente al paper: la tasa de exito reportada (73,3 / 64,4) queda por debajo de las cifras del paper para la misma configuracion (83,6 con IWM), lo que sugiere diferencias en datos, evaluacion o hiperparametros.
- Cobertura de datos limitada: la etapa WM solo cubre 0,11 epocas sobre 192.008 filas, por lo que el modelo de mundo puede estar infraentrenado.
- Riesgo de alucinacion: como todo LLM, puede generar observaciones o acciones inexistentes en el entorno; en un agente esto se traduce en pasos fallidos.
- Idioma: el ajuste fino se realiza en ingles sobre ALFWorld; el comportamiento en castellano no esta verificado.
- Contexto corto: 4.096 tokens de entrenamiento limitan episodios largos con historiales extensos.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, con obligaciones de atribucion y restricciones de la politica de uso aceptable.
- Sin datos de sesgo publicados; al derivar de Llama 3.2 hereda los sesgos del modelo base.
- Repositorio con muy poca traccion (37 descargas, 0 likes) y sin pipeline declarado; no hay garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWM_bs16_WM.1334.1334_IL.1334.1334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset utilizado: https://huggingface.co/datasets/osunlp/early-experience
- Paper Early Experience (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
- Repositorio de LlamaFactory (herramienta de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
