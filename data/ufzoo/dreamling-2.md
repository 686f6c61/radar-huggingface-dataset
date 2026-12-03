# ufzoo/dreamling-2

## Resumen

Dreamling 2 es un modelo de lenguaje de tipo GPT entrenado desde cero por el desarrollador independiente ufzoo. Con 75,5 millones de parámetros totales (54,5 millones sin contar los embeddings), se posiciona en la categoría de modelos pequeños orientados a experimentación y despliegue en hardware modesto. El modelo se distribuye en formato safetensors con el layout de Llama para Hugging Face, además de dos cuantizaciones GGUF (F16 y Q8_0) compatibles con llama.cpp.

La relevancia de este modelo reside en su naturaleza "from scratch": ha sido entrenado íntegramente sobre 1.540 millones de tokens con un corpus documentado (Wikipedia, literatura de dominio público, código y cuentos sintéticos) y un coste de cómputo declarado de unas 574 minutos en una única GPU AMD Radeon RX 7900 XTX. Esto lo convierte en un caso de estudio útil para quienes quieran entender el ciclo completo de entrenamiento de un transformer pequeño, más que en una alternativa de producción a modelos comerciales.

No obstante, conviene subrayar que se trata de un modelo base sin ajuste por instrucciones, sin RLHF y sin alineamiento de seguridad. La model card reconoce explícitamente que los hechos, la aritmética, el razonamiento, el código y la recuperación en contexto largo no son fiables. Su ventana de contexto es de 4.096 tokens y su vocabulario BPE de 32.768 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (layout Llama en HF) |
| Parametros totales | 75.504.000 (54.532.480 sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | bf16 (safetensors), GGUF F16, GGUF Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, layout Llama), GGUF (F16, Q8_0) |

Especificaciones arquitectonicas adicionales:

| Parametro | Valor |
|---|---|
| Capas | 11 |
| Dimension del modelo (width) | 640 |
| Cabezas de atencion | 10 (dimension por cabeza 64) |
| Feed-forward | SwiGLU, hidden 1.728 |
| Normalizacion | RMSNorm |
| Posiciones | RoPE, theta 10.000 |
| Embeddings | atados (tied) |
| Vocabulario | 32.768 BPE |

## Arquitectura y entrenamiento

Dreamling 2 es un transformer decoder-only convencional con 11 capas, anchura de 640 y 10 cabezas de atencion de 64 dimensiones cada una. Emplea SwiGLU en la capa feed-forward con hidden de 1.728, RMSNorm para normalizacion, RoPE con theta 10.000 para codificacion posicional y embeddings atados entre entrada y salida. No incorpora innovaciones como atencion lineal, mezcla de expertos ni decodificacion especulativa; es una implementacion clasica y minimalista.

El entrenamiento se realizo sobre 1.540 millones de tokens con la siguiente composicion: 375,5 millones de Wikipedia, 600,2 millones de literatura de dominio publico, 364,3 millones de codigo y 200 millones de cuentos sinteticos. El schedule consta de 23.499 pasos con un batch efectivo de 65.536 tokens por paso (batch 4 x 4096 de longitud x 4 de acumulacion). Se uso el optimizador Lion con estado en bf16 y pesos en bf16. La perdida de validacion reportada es 2,9507, equivalente a una perplejidad de 19,12. El entrenamiento completo requirio aproximadamente 574 minutos en una sola AMD Radeon RX 7900 XTX. No se menciona uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto en ingles: continuaciones de texto coherentes a corto plazo, segun la propia model card ("fluent English and short continuations").
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene formatos conversacionales estructurados.
- Razonamiento y matematicas: capacidad muy limitada; la model card advierte que la aritmetica y el razonamiento no son fiables.
- Generacion de codigo: el corpus incluye 364,3 millones de tokens de codigo, pero el autor califica la capacidad de codigo como no fiable.
- Recuperacion en contexto largo: limitada incluso dentro de la ventana de 4.096 tokens.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Experimentacion educativa con entrenamiento desde cero: el modelo sirve como referencia reproducible para estudiar el pipeline completo (tokenizacion, schedule, optimizador Lion, evaluacion de perdida) en una sola GPU de consumo.
- Prototipado de pipelines de inferencia con llama.cpp: los GGUF F16 y Q8_0 permiten validar integraciones con llama-cli y comparar el comportamiento entre cuantizaciones en un modelo de menos de 100 millones de parametros.
- Generacion de continuaciones literarias cortas: dado su entrenamiento con 600,2 millones de tokens de literatura de dominio publico, puede producir continuaciones de estilo narrativo breve, siempre con revision humana.
- Benchmark de infraestructura y herramientas: por su tamano reducido, es util para medir latencia y throughput de frameworks (llama.cpp, vLLM si se adapta, servidores de inferencia) antes de escalar a modelos mayores.
- Fine-tuning de bajo coste como punto de partida: al ser un modelo base pequeno con licencia MIT, puede servir de inicializacion para tareas especificas de dominio en ingles con recursos limitados.
- Demostraciones de inferencia en hardware de consumo: con 75,5 millones de parametros, cabe holgadamente en GPUs de gama baja y en CPU, lo que facilita talleres, docencia y pruebas offline.
- Investigacion sobre sesgos y alineamiento en modelos pequenos: al no estar safety-tuned, permite estudiar el comportamiento de un modelo sin alineamiento en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion reportado por el autor es la perdida de validacion de 2,9507 (perplejidad 19,12) sobre el corpus de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 0,15 GB para los pesos (75,5 millones de parametros x 2 bytes); en GGUF Q8_0, alrededor de 0,08 GB. El repositorio completo ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo fue entrenado en una AMD Radeon RX 7900 XTX, aunque para inferencia no requiere ese hardware.
- GPU de consumo: cabe en practicamente cualquier GPU de consumo de los ultimos diez anos (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp y llama-cli para los GGUF; cualquier implementacion compatible con Llama para el safetensors (transformers, entre otras). No se menciona soporte especifico de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Dreamling 2 | 75,5 M | 4.096 | MIT | en | HF (safetensors, GGUF) |
| GPT-2 small | 124 M | 1.024 | MIT | en | HF, multiples frameworks |
| Pythia-70M | 70 M | 2.048 | Apache 2.0 | en | HF, EleutherAI |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | en | HF |

La comparativa se limita a parametros, contexto, licencia y disponibilidad, ya que no hay benchmarks publicados de Dreamling 2 que permitan contrastar rendimiento. Frente a GPT-2 small y Pythia-70M, Dreamling 2 ofrece una ventana de contexto mayor (4.096 frente a 1.024 y 2.048 respectivamente) con un numero de parametros intermedio. SmolLM-135M, aunque mas grande, esta ajustado por instrucciones y dispone de datos de evaluacion publicos, lo que lo hace mas adecuado para uso practico.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones, sin RLHF y sin safety tuning: no debe usarse como asistente conversacional sin un ajuste previo.
- Fiabilidad limitada en hechos, aritmetica, razonamiento, codigo y recuperacion en contexto largo, segun reconoce el propio autor.
- Riesgo elevado de alucinacion: al ser un modelo pequeno y con entrenamiento limitado, las afirmaciones factuales no son verificables por el modelo.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Ventana de contexto de 4.096 tokens, insuficiente para tareas de documentos largos.
- Corpus de entrenamiento con licencias upstream propias: aunque los pesos son MIT, los datos subyacentes conservan sus licencias originales, lo que puede afectar a usos derivados.
- Sin datos de benchmarks publicos: no es posible evaluar su rendimiento frente a alternativas con cifras objetivas.
- No incluye codigo en el repositorio: solo pesos, tokenizer y config, lo que exige montar el pipeline de inferencia por cuenta propia.
- Fecha de creacion del repositorio posterior a la fecha actual del conocimiento: la informacion procede exclusivamente de la model card y los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/ufzoo/dreamling-2
