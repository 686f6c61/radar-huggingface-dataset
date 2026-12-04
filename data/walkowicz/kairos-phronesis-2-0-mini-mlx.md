# Walkowicz/kairos-phronesis-2.0-mini-mlx

## Resumen

Kairos Phronesis 2.0 Mini es un ajuste fino (finetune) del modelo LiquidAI/d1-2B, un transformer multimodal de 1,92 mil millones de parametros con ventana de contexto de 128K, especializado en toma de decisiones y calibracion. Lo desarrolla el usuario Walkowicz y se distribuye en formato nativo para Apple Silicon mediante la libreria MLX, con variantes en bf16, 8 bits y 5 bits. El modelo hereda la arquitectura "Liquid D1" del modelo base y anade un entrenamiento especifico orientado a decisiones con abstención activa (active abstention).

La propuesta del modelo es tratar la decision como una tarea de primera clase: en lugar de generar texto libre, el ajuste emplea logits de ranura (slot_logits) mediante SFT, seguido de RL con GRPO y verificacion (RLVR), y una fase de calibracion. Esto lo orienta a escenarios donde el modelo debe elegir entre opciones, declarar incertidumbre o abstenerse cuando la evidencia es insuficiente, en lugar de producir una respuesta plausible pero arriesgada. Es bilingue ingles y portugues de Brasil, con una division declarada de 50/50 y cero filtracion entre idiomas.

Su relevancia practica es doble: por un lado, ofrece un modelo pequeno (1,92B) ejecutable en equipos Apple Silicon de 8 GB en adelante gracias a la cuantizacion de 5 bits (1,32 GB de pesos); por otro, incluye la torre de vision y el proyector multimodal empaquetados en linea (308 tensores), sin necesidad de un archivo mmproj separado en MLX. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda LiquidAI/d1-2B, familia "Liquid D1") |
| Parametros totales | 1,92B (1.92B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | bf16, 8 bits y 5 bits, cuantizacion afin con tamano de grupo g=64 |
| Idiomas soportados | Ingles (en), portugues de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en subcarpetas MLX (bf16/, 8bit/, 5bit/); existe edicion GGUF/CUDA en otro repositorio |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-2B, un transformer multimodal de 1,92B parametros con contexto de 128K y entrada image-text-to-text. Sobre esa base, el autor aplica un ajuste fino supervisado con logits de ranura (slot_logits SFT), es decir, un entrenamiento orientado a producir puntuaciones sobre opciones de decision en lugar de texto generativo abierto. A continuacion se aplica aprendizaje por refuerzo con GRPO y verificacion (RLVR), y una fase final de calibracion que busca alinear la confianza declarada con la precision real, incluyendo la capacidad de abstenerse.

El entrenamiento declara un reparto bilingue del 50,0% en ingles y 50,0% en portugues de Brasil con "cero filtracion" entre idiomas. La exportacion a MLX se realiza en tres precisiones con verificacion de paridad de dequantizacion: coseno medio de 0,9996 en 8 bits y 0,9983 en 5 bits (g=64). Todos los tensores de vision y del proyector (308) se incluyen en linea en el repositorio, de modo que no hace falta un archivo mmproj aparte para MLX.

## Capacidades

- Generacion de texto y razonamiento orientado a decision, con salida estructurada sobre opciones.
- Entrada multimodal image-text-to-text: procesa imagenes junto con texto gracias a la torre de vision incluida.
- Abstención activa (active abstention): puede declarar que no dispone de evidencia suficiente en lugar de forzar una respuesta.
- Calibracion de confianza: la fase de calibracion busca que la certeza declarada refleje la probabilidad real de acierto.
- Bilingue ingles y portugues de Brasil, con entrenamiento equilibrado entre ambos idiomas.
- Modo de decision tipo "system-one": respuestas rapidas sobre decisiones acotadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales adicionales (audio, thinking mode): no disponible.

## Casos de uso

- Triaje de decisiones en atencion al cliente: el modelo evalua la consulta y elige entre categorias de resolucion o escala a un humano cuando la confianza es baja, apoyandose en la abstención activa y en la calibracion.
- Clasificacion de imagenes con decision asociada: al ser image-text-to-text, puede recibir una captura o foto y decidir entre opciones (por ejemplo, aprobar o rechazar una incidencia) con contexto de hasta 128K tokens.
- Moderacion bilingue en portugues de Brasil e ingles: su reparto 50/50 permite aplicar el mismo modelo a comunidades mixtas sin depender de traduccion intermedia.
- Asistente de decision en dispositivos Apple: con la variante de 5 bits (1,32 GB de pesos) se puede ejecutar localmente en un Mac de 8 GB de memoria unificada, util para entornos con requisitos de privacidad.
- Evaluacion de riesgo con abstención: en flujos donde una respuesta erronea tiene coste alto, el modelo puede devolver "no concluyente" en lugar de una decision forzada.
- Prototipado rapido de sistemas de decision: la edicion GGUF/CUDA y la MLX permiten comparar comportamiento en GPU y en Apple Silicon con el mismo ajuste.
- Investigacion en calibracion y RLVR: sirve como referencia reproducible de un pipeline SFT + GRPO + calibracion sobre una base de 1,92B.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes:

| Benchmark | Kairos Phronesis 2.0 Mini | Base (LiquidAI/d1-2B) |
|---|---|---|
| Sonda publica DI, 14 tareas | 71,41 | 71,73 |
| Sonda publica DI, 5 tareas | 61,68 | no disponible |
| Sonda publica DI, tareas no vistas | 59,31 | no disponible |
| Hanno DecisionBench | 76,92% (23.900) | no disponible |
| Hanno DecisionBench, macro 43 tareas | 70,16% (congelado 68,91%) | no disponible |
| Gauntlet 2.0 (80 casos) | 97,50% | 75,00% |
| Gauntlet 2.0, gemelos | 7/7 | no disponible |
| Gauntlet 2.0, abstención | 14/14 | no disponible |
| Paridad MLX, coseno dequant 8 bits | 0,9996 | no aplica |
| Paridad MLX, coseno dequant 5 bits | 0,9983 | no aplica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. En la sonda publica de 14 tareas el ajuste queda ligeramente por debajo de la base (71,41 frente a 71,73), mientras que en Gauntlet 2.0 la mejora es sustancial (97,50% frente a 75,00%).

## Requisitos de hardware

- VRAM/memoria para inferencia: variante de 5 bits con 1.319,52 MB (1.319.520.582 bytes) de pesos; 8 bits y bf16 ocupan mas, aunque la model card no detalla sus tamanos exactos (el repositorio completo ocupa 7,2 GB).
- Apple Silicon recomendado: 8 GB a 16 GB o mas de memoria unificada para la variante de 5 bits; 16 GB o mas para 8 bits y bf16.
- GPU dedicadas: no aplica a esta edicion MLX; para CUDA existe la edicion GGUF en Walkowicz/kairos-phronesis-2.0-mini.
- Cabe en GPU de consumo: si, en el ecosistema Apple Silicon; para NVIDIA/AMD se debe usar la edicion GGUF/CUDA.
- Opciones de despliegue: libreria mlx (mlx-lm) en macOS; la edicion GGUF permite llama.cpp, Ollama y otros runners compatibles.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Mini (MLX) | 1,92B | 128K | image-text-to-text | Apache 2.0 | safetensors MLX (bf16, 8b, 5b) |
| LiquidAI/d1-2B (base) | 1,92B | 128K | image-text-to-text | no disponible en la informacion | safetensors |
| Edicion GGUF/CUDA de Kairos Phronesis 2.0 Mini | 1,92B | 128K | image-text-to-text | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de decision de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste no supera a la base en la sonda publica DI de 14 tareas (71,41 frente a 71,73); la mejora se concentra en Gauntlet 2.0 y en DecisionBench.
- Los benchmarks son propios del autor (Decision Index, Hanno DecisionBench, Gauntlet 2.0) y no son estandar de la comunidad; deben interpretarse con cautela.
- Solo cubre ingles y portugues de Brasil; el rendimiento en castellano u otros idiomas no esta documentado.
- Es un modelo de decision de 1,92B: no es adecuado para generacion de codigo complejo, matematicas avanzadas ni razonamiento largo de proposito general.
- La abstención activa puede producir falsos "no concluyente" en dominios alejados de los datos de entrenamiento.
- Riesgo de alucinacion inherente a la base generativa; la calibracion mitiga pero no elimina el problema.
- La edicion MLX solo se ejecuta en Apple Silicon; en otras plataformas hay que recurrir a la edicion GGUF.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base LiquidAI/d1-2B antes de desplegar en produccion.
- No hay datos publicados de sesgos, latencia ni throughput en produccion.

## Enlaces

- Modelo en Hugging Face (MLX): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini-mlx
- Edicion GGUF/CUDA: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini
- Auditoria de benchmarks (BENCHMARK.md): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini-mlx/blob/main/BENCHMARK.md
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Subcarpeta 5 bits: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini-mlx/tree/main/5bit
