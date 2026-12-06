# ParadiseYu/TFRT-Qwen3-8B-Math-a0.35

## Resumen

TFRT-Qwen3-8B-Math-a0.35 es un ajuste fino de Qwen3-8B publicado por el usuario ParadiseYu en Hugging Face. El modelo aplica una tecnica que el autor denomina TFRT (transferencia de capacidad sin entrenamiento, "training-free" con "delta-compile") para trasladar a Qwen3-8B la capacidad matematica adquirida mediante RL por Qwen3-4B (checkpoint paso 500), sin reentrenar los pesos del modelo base. El parametro alpha = 0,35 controla la magnitud de la actualizacion de pesos compilada (gradW) que se aplica sobre el modelo original.

El modelo forma parte de un barrido de valores alpha (0,1 / 0,2 / 0,25 / 0,3 / 0,35 / 0,4 / 0,5) generado a partir de una unica actualizacion de pesos compartida, calculada el 2026-12-05 a partir de rollouts (rollouts_B.jsonl). Todos los checkpoints del barrido difieren unicamente en el valor de alpha. El checkpoint alpha = 0,2 se genero con un calculo de gradW anterior y no es directamente comparable con el resto.

La relevancia de este modelo es metodologica: propone una via para transferir capacidades adquiridas por RL entre modelos de distinto tamano sin coste de entrenamiento adicional sobre el modelo destino. El protocolo de evaluacion declarado es en modo no-thinking, con temperatura 1, top-p 1, max_tokens 39936 y promedio sobre 32 muestras (avg@32) en AIME24, AIME25, HMMT25 Feb y HMMT25 Nov.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), derivada de Qwen/Qwen3-8B |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible; pesos publicados en safetensors (sin GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-8B. La intervencion consiste en una actualizacion de pesos compilada (gradW) calculada a partir de rollouts (rollouts_B.jsonl) y aplicada con un factor de escala alpha = 0,35. La capacidad matematica transferida proviene de un proceso de RL sobre Qwen3-4B (checkpoint paso 500). No se ha realizado un entrenamiento supervisado ni RLHF/DPO adicional sobre el modelo destino segun la model card; el autor describe el proceso como "training-free" con "delta-compile".

La innovacion tecnica destacable es el propio mecanismo TFRT: derivar una direccion de actualizacion de pesos a partir de un modelo fuente mas pequeno entrenado con RL y aplicarla escalada sobre un modelo mayor. El barrido de alpha permite estudiar la sensibilidad de la transferencia a la magnitud del delta aplicado. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de RL del modelo fuente.

## Capacidades

- Generacion de texto y conversacion, heredadas de Qwen3-8B.
- Razonamiento matematico reforzado mediante la transferencia de capacidad del modelo fuente entrenado con RL.
- Modo no-thinking declarado en el protocolo de evaluacion; el modelo base Qwen3 soporta modos con y sin razonamiento explicito (etiquetas think), aunque la model card no detalla el comportamiento del checkpoint en modo thinking.
- Soporte de tool calling y function calling: no confirmado especificamente para este checkpoint (heredado potencialmente de Qwen3-8B).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.

## Casos de uso

- Evaluacion de tecnicas de transferencia de capacidad: el checkpoint sirve como punto de comparacion dentro del barrido de alpha para estudiar como escala la transferencia de RL entre modelos de 4B y 8B.
- Razonamiento matematico en entornos de investigacion: adecuado para experimentos sobre problemas de competicion (AIME, HMMT) en modo no-thinking con muestreo amplio.
- Generacion de soluciones matematicas con verificación posterior: el modelo puede producir cadenas de solucion que se validen con un comprobador simbolico o un modelo verificador, dado su enfoque en matemáticas.
- Baseline en pipelines de evaluacion de modelos: util como referencia intermedia en estudios que comparen ajustes por RL frente a transferencia sin entrenamiento.
- Prototipado de asistentes de resolucion de problemas cuantitativos: para tareas de algebra, teoria de numeros o combinatoria donde se requiera exploracion de multiples muestras.
- Investigacion sobre robustez de pesos compilados: permite analizar el efecto de distintos valores de alpha sobre el comportamiento del modelo base en tareas fuera de matemáticas.

## Benchmarks y rendimiento

La model card define el protocolo de evaluacion (no-thinking, T = 1, top-p 1, max_tokens 39936, avg@32 en AIME24, AIME25, HMMT25 Feb y HMMT25 Nov), pero no incluye los resultados numericos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para contextos largos.
- Cuantizacion a 8 bits: alrededor de 8-9 GB de pesos; a 4 bits: alrededor de 4-5 GB, aunque no se distribuyen pesos cuantizados en el repo y habria que generarlos.
- GPU recomendadas: A100 (40/80 GB), H100, L40S para produccion; RTX 4090 (24 GB) viable en BF16 con contextos moderados o en cuantizacion para contextos largos.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 con gestion cuidadosa de la cache KV, y en GPUs de 16 GB mediante cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta tgi en el repo), vLLM; llama.cpp/Ollama requeririan conversion a GGUF, no incluida.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFRT-Qwen3-8B-Math-a0.35 | 8,19B | no disponible | Transferencia RL sin entrenamiento sobre Qwen3-8B | no disponible | Hugging Face (repo del autor) |
| Qwen/Qwen3-8B | 8,19B | no disponible en esta ficha | Modelo base generalista con modos thinking/no-thinking | no disponible en esta ficha | Hugging Face (oficial) |
| Qwen3-4B math RL (paso 500) | ~4B | no disponible | RL sobre matematicas, modelo fuente de la transferencia | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- La licencia no esta indicada en la informacion disponible; no debe asumirse uso comercial permitido sin verificar la licencia del modelo base Qwen3-8B y la del propio checkpoint.
- El checkpoint alpha = 0,35 pertenece a un barrido generado a partir de una unica actualizacion gradW; los resultados pueden no generalizar a otras ejecuciones de la tecnica.
- El checkpoint alpha = 0,2 del mismo autor proviene de un calculo de gradW anterior, por lo que las comparaciones dentro del barrido deben hacerse con cautela.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente acentuado en dominios distintos de las matematicas al haberse aplicado un delta de pesos orientado a razonamiento matematico.
- No hay informacion sobre sesgos, cobertura idiomatica ni comportamiento en modo thinking para este checkpoint concreto.
- El protocolo de evaluacion con max_tokens 39936 y avg@32 implica un coste computacional elevado para reproducir los resultados.
- No se distribuyen pesos cuantizados; el despliegue en hardware limitado requiere conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParadiseYu/TFRT-Qwen3-8B-Math-a0.35
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint alpha = 0,2 del mismo autor: https://huggingface.co/ParadiseYu/TFRT-Qwen3-8B-Math
- Paper, blog o repositorio de la tecnica TFRT: no disponible en la informacion proporcionada
