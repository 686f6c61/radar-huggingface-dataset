# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1500.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1500.5308 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el benchmark ALFWorld, un conjunto de tareas de hogar en entornos TextWorld. El modelo no es un lanzamiento generalista: es un checkpoint intermedio (paso 1.500 de una programacion de 5.308 pasos) de un experimento de investigacion sobre entrenamiento con "experiencia imaginada" y reflexion, dentro del repositorio github.com/patrickamadeus/imagined-experience.

El objetivo del entrenamiento es que un modelo de 3.600 millones de parametros aprenda a resolver tareas de manipulacion de objetos en un entorno textual (ALFWorld) combinando filas de expertos con filas de reflexion generadas por un modelo mayor (Qwen3.8-27B-FP8) y filtradas por el propio modelo base. La relevancia es acotada: sirve como artefacto reproducible de un estudio sobre SFT con datos sinteticos de reflexion, no como modelo de proposito general.

Arquitectonicamente hereda la estructura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parametros y ventana de contexto de 4.096 tokens usada durante el entrenamiento. El checkpoint reporta un 77,3 % de exito en 128 episodios del split "seen" de ALFWorld, un dato que debe interpretarse con cautela porque el checkpoint esta a menos de un tercio del entrenamiento previsto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo safetensors en bf16 en el repo) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion propia) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.600 millones de parametros, y se somete a un ajuste fino completo con LlamaFactory SFT. La configuracion es: learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precision bf16, optimizador paged AdamW 8-bit, longitud maxima de 4.096 tokens y semilla 1. El batch efectivo es de 16 filas por paso, donde un paso equivale a una actualizacion del optimizador.

Los datos de la etapa 1 (ILSR) combinan 21.335 filas de expertos publicadas en osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.122 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas con el modelo base segun las decisiones D-108 y D-122 del proyecto. El total son 42.457 filas; el checkpoint corresponde al paso 1.500, es decir, aproximadamente 0,57 epocas de la programacion de 5.308 pasos. El estado del optimizador no se publica: solo los pesos.

La innovacion metodologica es el uso de "experiencia imaginada": el modelo mayor genera trayectorias alternativas y reflexiones sobre resultados reales del entorno, que se mezclan con datos de expertos para el SFT. El nombre del checkpoint codifica el brazo experimental (SRq38, arm SRreal) y la etapa, lo que facilita la reproducibilidad pero no aporta informacion sobre capacidades fuera de ALFWorld.

## Capacidades

- Resolucion de tareas de ALFWorld: manipulacion de objetos en entornos TextWorld mediante acciones textuales (ir a, coger, examinar, calentar, limpiar, etc.).
- Generacion de texto y razonamiento basico heredados de Llama 3.2 3B Instruct, aunque no evaluados en este checkpoint.
- Seguimiento de instrucciones en formato de tarea de agente (observacion, pensamiento, accion).
- Razonamiento multi-paso dentro de un episodio de hasta 50 pasos, segun la configuracion de evaluacion reportada.
- Capacidades multilingues: no disponibles especificamente; dependen del modelo base y no se han evaluado.
- Tool calling / function calling: no disponible como capacidad declarada; el modelo emite acciones en el formato de ALFWorld, no llamadas a funciones genericas.
- Modo "thinking": no declarado; el entrenamiento usa filas de reflexion, pero no se documenta un modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en aprendizaje por refuerzo con entornos textuales: el checkpoint sirve como punto de partida o comparacion en experimentos de agentes sobre ALFWorld, ya que reproduce un brazo concreto (SRq38) y un paso determinado del schedule.
- Reproduccion de resultados: permite verificar el 77,3 % de exito reportado en 128 episodios del split seen con 50 pasos y temperatura 0,4, usando el mismo harness (verl-agent).
- Estudio de datos sinteticos de reflexion: util para analizar como influyen las 21.122 filas de reflexion generadas por Qwen3.8-27B-FP8 frente a las 21.335 filas de expertos en el rendimiento del agente.
- Baseline para ajustes finos posteriores en tareas de hogar: al ser un full fine-tune de Llama 3.2 3B, puede continuarse con SFT adicional sobre dominios similares (TextWorld, entornos de planificacion).
- Evaluacion de tecnicas de filtrado de datos: el pipeline de filtrado con el modelo base (D-108, D-122) puede replicarse o contrastarse con otras estrategias usando este checkpoint como referencia.
- Docencia y experimentacion con agentes pequenos: un modelo de 3,6 B en bf16 (unos 7,2 GB) es viable en una unica GPU consumer para laboratorios que quieran explorar agentes textuales sin infraestructura grande.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 77,3 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en update 1500 de 5308 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. El unico dato es el de ALFWorld, y corresponde a un checkpoint intermedio, no al modelo final del schedule.

## Requisitos de hardware

- VRAM estimada en bf16: unos 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, unos 2 GB, aunque no se publican pesos cuantizados en el repo.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluacion por lotes; RTX 4090 (24 GB) y RTX 3090 (24 GB) sobradas para inferencia en bf16.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion) y transformers con LlamaFactory para continuar el entrenamiento.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6 B | 4.096 | 77,3 % (128 eps) | llama3.2 | Hugging Face, 37 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128 K | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de la familia Qwen3 pequenos (p. ej. Qwen3-4B) | ~4 B | 32 K+ | no disponible | Apache 2.0 (segun version) | Hugging Face |

La comparacion directa con alternativas en ALFWorld no esta disponible en la informacion proporcionada: no se han publicado resultados de otros modelos bajo el mismo harness en esta ficha. El contexto de 4.096 tokens de este checkpoint es el de entrenamiento, no el nativo del modelo base (128 K).

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 1.500 de 5.308 pasos (0,57 epocas); el rendimiento final del schedule puede diferir del 77,3 % reportado.
- Especializacion estrecha: entrenado exclusivamente para ALFWorld; su comportamiento fuera de ese dominio no esta evaluado y probablemente degrade las capacidades generales del modelo base.
- Sin estado del optimizador: solo se publican pesos; reanudar el entrenamiento exacto requiere reconstruir el estado desde la configuracion en resume/.
- Evaluacion limitada: 128 episodios del split seen, sin resultados en split unseen ni en otros benchmarks; la varianza estadistica de 128 episodios es apreciable.
- Idiomas: no se documenta evaluacion multilingue; el entrenamiento es en ingles (TextWorld y datos de expertos en ingles).
- Riesgo de alucinacion: en tareas de agente textual, el modelo puede emitir acciones invalidas o repetir pasos; el limite de 50 pasos y la temperatura 0,4 de la evaluacion mitigan pero no eliminan este riesgo.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); debe revisarse antes de cualquier despliegue en produccion.
- Sesgos: no documentados por el autor; hereda los del modelo base y los del dataset de expertos de ALFWorld.
- Repositorio de bajo uso (37 descargas, 0 likes): no hay evidencia de validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.1500.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de expertos: https://huggingface.co/datasets/osunlp/early-experience
- Harness de evaluacion (verl-agent): no disponible como enlace directo en la informacion proporcionada
- Paper o blog del metodo: no disponible en la informacion proporcionada
