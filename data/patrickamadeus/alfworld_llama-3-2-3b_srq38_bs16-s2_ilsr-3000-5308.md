# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.3000.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.3000.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus en el marco de su proyecto imagined-experience. El modelo esta especializado en tareas de agente sobre ALFWorld, un benchmark de tareas domesticas basado en TextWorld que exige razonamiento multi-paso, navegacion entre habitaciones, manipulacion de objetos y cumplimiento de objetivos en lenguaje natural.

El checkpoint publicado corresponde al paso 3.000 de una programacion de 5.308 pasos, es decir, aproximadamente 1,13 epocas sobre 42.457 filas de entrenamiento. La receta combina 21.335 filas expertas liberadas del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.122 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas con el modelo base.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de investigacion reproducible sobre aprendizaje por experiencia imaginada en agentes; por otro, sirve como referencia practica de que rendimiento cabe esperar de un Llama-3.2-3B ajustado exclusivamente para ALFWorld (80,5% de exito en el split seen con 128 episodios). No es un modelo de proposito general: es un artefacto de investigacion con un dominio de aplicacion muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; el modelo base soporta 128K) |
| Tipos de cuantizacion | no disponible en el repo (pesos en safetensors sin cuantizar); compatible con cuantizacion posterior a 8 y 4 bits via herramientas estandar |
| Idiomas soportados | no disponibles de forma explicita; hereda el perfil multilingue del modelo base, con entrenamiento funcional en ingles (ALFWorld) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB, incluye `resume/` con configuracion, hashes de dataset y commit git) |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar, y se somete a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. La configuracion concreta es: learning rate 1e-5, scheduler cosine con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 2. El batch efectivo es de 16 filas por paso, donde cada paso equivale a una actualizacion del optimizador.

El dataset de la etapa ILSR combina dos fuentes mezcladas y barajadas: 21.335 filas expertas del split alfworld/expert_sft.jsonl del dataset osunlp/early-experience, y 21.122 filas de reflexion escritas por Qwen3.8-27B-FP8 a partir de las alternativas generadas por el propio modelo base y sus resultados reales, filtradas posteriormente con el modelo base (decisiones D-108 y D-122 del proyecto). El checkpoint publicado es una instantanea a mitad de programa: paso 3.000 de 5.308, lo que corresponde a 1,13 epocas sobre las 42.457 filas totales. El estado del optimizador no se publica; solo los pesos y el directorio `resume/` con la configuracion exacta, hashes de dataset y commit git para reproducibilidad.

## Capacidades

- Razonamiento multi-paso orientado a agentes: planificacion de secuencias de acciones sobre el entorno ALFWorld (buscar, coger, calentar, limpiar, colocar objetos).
- Navegacion y exploracion de entornos TextWorld con observaciones en lenguaje natural.
- Generacion de acciones validas en el espacio de acciones de ALFWorld, condicionada al historial de observaciones.
- Aprendizaje por experiencia: incorpora reflexiones sobre alternativas y resultados reales en el entrenamiento, lo que favorece la correccion de trayectorias fallidas.
- Generacion de texto general y conversacion: capacidades heredadas del modelo base Llama-3.2-3B-Instruct, aunque degradadas por la especializacion.
- Soporte multilingue: no documentado para este ajuste; el entrenamiento es funcionalmente en ingles.
- Tool calling / function calling: no documentado en este checkpoint; el modelo base lo soporta, pero el ajuste no lo preserva de forma garantizada.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en aprendizaje por refuerzo y agentes: el checkpoint sirve como punto de comparacion reproducible (paso 3.000 de 5.308) para estudiar el efecto del aprendizaje por experiencia imaginada frente a SFT puro sobre datos expertos.
- Evaluacion de agentes en ALFWorld: permite reproducir el resultado de 80,5% de exito con 128 episodios del split seen, semillas 1000+, 50 pasos y temperatura 0,4, y comparar contra el modelo base o contra otros checkpoints de la misma programacion.
- Generacion de datos sinteticos de trayectorias: el modelo puede producir rollouts de acciones sobre ALFWorld que alimenten pipelines de filtrado y destilacion, dado su dominio del formato de observacion-accion del benchmark.
- Estudio de generalizacion en entornos TextWorld: util para medir hasta que punto un ajuste de 3B especializado transfiere a variantes de tareas domesticas con vocabulario y layouts distintos.
- Baseline ligero para despliegues de agentes en entornos simulados: con 3,6B parametros cabe en una unica GPU consumer, lo que facilita iteracion rapida en laboratorio sin infraestructura dedicada.
- Analisis de reflexion y auto-correccion: las filas de reflexion del entrenamiento permiten estudiar si el modelo internaliza heuristicas de recuperacion ante fallos, comparando trayectorias con y sin reflexion en el prompt.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (seen split) | Tasa de exito | 80,5 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en update 3.000 de 5.308 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica entre 8 y 10 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion 8 bits: en torno a 4 GB de pesos, con un total practico de 5-6 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4_K_M): en torno a 2,2-2,5 GB de pesos, con un total practico de 3-4 GB.
- GPU recomendadas: A100 40/80 GB o H100 para evaluacion por lotes a gran escala; RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti para inferencia interactiva.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16, y en tarjetas con 4-6 GB usando cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM y TGI para servicio con throughput alto; llama.cpp y Ollama para cuantizacion GGUF en local; transformers con accelerate para scripts de evaluacion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa de la clase de modelo, un 3B denso en una RTX 4090 suele generar decenas de tokens por segundo en bf16, pero no se ha medido para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.3000.5308 | 3,6B | 4.096 (entrenamiento) | ALFWorld, agente | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | Proposito general | llama3.2 | Hugging Face |
| Qwen3.8-27B-FP8 (generador de reflexiones) | 27B (no confirmado) | no disponible | Generacion de texto | no disponible | no disponible |
| Checkpoints intermedios de la misma programacion (pasos < 3.000) | 3,6B | 4.096 | ALFWorld | llama3.2 | Repositorio del autor, no listados |

La comparacion directa con otros ajustes de ALFWorld no esta disponible en la informacion proporcionada. El modelo base Llama-3.2-3B-Instruct es el punto de referencia natural para medir la ganancia del ajuste, pero su tasa de exito en ALFWorld no se documenta en esta ficha.

## Limitaciones y advertencias

- Dominio extremadamente acotado: el modelo esta ajustado para ALFWorld y no debe usarse como asistente general; sus capacidades conversacionales y de codigo pueden haberse degradado respecto al modelo base.
- Checkpoint intermedio: los pesos corresponden al paso 3.000 de 5.308, no al final de la programacion; el rendimiento final puede diferir y el autor no publica el checkpoint final en este repo.
- Riesgo de alucinacion en acciones: puede emitir acciones no validas o inventar objetos y ubicaciones en entornos distintos a ALFWorld; requiere validacion del entorno en produccion.
- Sesgos: no documentados por el autor; se heredan los sesgos del modelo base y los del corpus de reflexion generado por Qwen3.8-27B-FP8, sin auditoria publica.
- Idiomas: el entrenamiento es funcionalmente en ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente para tareas de agente.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial (clausula de 700 millones de usuarios mensuales), obligacion de atribucion "Built with Llama" y requisitos de nombrado; revisar el texto completo antes de cualquier despliegue comercial.
- Reproducibilidad parcial: se publican configuracion, hashes y commit, pero no el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde este punto.
- Sin datos de benchmarks fuera de ALFWorld ni evaluaciones de seguridad, toxicidad o robustez.
- Trazabilidad limitada: 29 descargas y 0 likes en el momento de la consulta; no hay validacion independiente del resultado de 80,5%.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.3000.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (benchmark): no disponible en la informacion proporcionada
- Paper de ALFWorld: no disponible en la informacion proporcionada
