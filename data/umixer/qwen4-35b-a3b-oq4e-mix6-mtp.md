# umixer/Qwen4-35B-A3B-oQ4e-mix6-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mix6-mtp es una compilacion cuantizada de precisión mixta del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y visión de tipo Mixture-of-Experts con 35B de parametros totales y 3B activos. La ha publicado el usuario umixer combinando, mediante copia de bytes sin recuantizacion, dos packs oficiales de la comunidad MLX (oQ4e-mtp y oQ6e-mtp), ambos derivados del modelo base de Qwen. El resultado es un checkpoint que mantiene los expertos enrutados de las capas intermedias (6 a 33) en 4 bits, mientras que los expertos de los bordes, el backbone de atención, el codificador de visión, el cabezal MTP y la tabla n-gram de 20.48B de parametros se conservan en 6 u 8 bits.

El modelo resuelve el compromiso entre huella de memoria y calidad en hardware Apple Silicon: ocupa 43.08 GB en disco y, con la opción SSD N-gram Offload de oMLX, deja unos 23.74 GB residentes en memoria, con velocidades de decodificacion de 94 a 158 tok/s y un TTFT de 0.17 s medidos en un M5 Max de 128 GB. Es relevante ahora porque permite ejecutar un MoE multimodal de 35B con contexto de 984k tokens en un unico equipo de sobremesa de Apple, algo que los packs uniformes de 6 bits no logran con la misma holgura de memoria.

La arquitectura combina atención con Gated DeltaNet, hyper-connections y un cabezal de prediccion multi-token (MTP), y hereda las capacidades image-text-to-text del modelo base. La licencia es Apache 2.0, aunque el autor advierte que requiere Trust Remote Code por el tokenizador y el renderizador de chat incluidos en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con Gated DeltaNet, hyper-connections y cabezal MTP (qwen4_moe) |
| Parametros totales | 56.823.261.843 (incluye tabla n-gram de 20.48B) |
| Parametros activos | 3B (modelo base 35B-A3B) |
| Longitud de contexto | 984k (modelo base) |
| Tipos de cuantizacion | Mixta: 4 bits/g64 (expertos enrutados capas 6-33), 6 bits/g64 (bordes y backbone), 8 bits (esqueleto), 6 bits/g32 (n-gram); media efectiva 6.065 bits/peso en el checkpoint completo y 5.377 en el backbone de lenguaje |
| Idiomas soportados | No disponible (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, 3.260 claves), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts multimodal de 35B parametros totales con 3B activos por token, orientado a tareas image-text-to-text. Incorpora atención con Gated DeltaNet (una variante de atención lineal con estado recurrente), hyper-connections entre bloques y un cabezal MTP (multi-token prediction) que permite decodificacion especulativa y acelera la generacion. Incluye ademas una tabla de embeddings n-gram de 20.48B de parametros en la capa 2, que actua como memoria asociativa de secuencias.

Esta compilacion concreta no reentrena ni recuantiza: ensambla byte a byte 3.260 tensores procedentes de dos packs oficiales de mlx-community, verificados con SHA-256 contra sus fuentes. Los 252 tensores de los expertos enrutados de las capas 6 a 33 (tríos switch_mlp) provienen del pack oQ4e-mtp; los 3.008 restantes (atención, Gated DeltaNet, hyper-connections, experto compartido, embeddings, lm_head, codificador de visión, cabezal MTP y tabla n-gram) vienen del pack oQ6e-mtp. El 2026-12-08 se resincronizo in situ el cabezal MTP tras una actualizacion oficial de Qwen (commit e45bb952), mediante transplante de rango sin recuantizacion y doble verificacion SHA-256. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multietapa, heredados del modelo base Qwen4.
- Comprension de imagenes y texto (pipeline image-text-to-text): descripcion, VQA y extraccion de informacion de documentos visuales.
- Generacion de codigo y matematicas, con soporte de razonamiento encadenado.
- Decodificacion especulativa mediante el cabezal MTP, que acelera la generacion.
- Memoria asociativa n-gram de 20.48B de parametros para recuperacion de secuencias largas.
- Capacidades multilingues heredadas del modelo base (lista exacta no disponible).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking con etiquetas think: no confirmado en la informacion disponible.
- Salida opcional en chino tradicional (zh-TW) mediante el archivo generation_config-zh.json incluido, que aplica una lista de 27.663 tokens suprimidos.

## Casos de uso

- Analisis de documentos largos con imagenes: gracias al contexto de 984k tokens, el modelo puede procesar contratos, informes o manuales completos junto con sus figuras y tablas en una sola pasada, sin trocear el contenido.
- Asistencia sobre capturas y diagramas tecnicos: el pipeline image-text-to-text permite extraer texto de esquemas, leer graficos y responder preguntas sobre ellos, util en soporte tecnico y documentacion.
- Generacion de codigo en local: con 3B parametros activos y decodificacion de 94 a 158 tok/s en M5 Max, es viable como asistente de programacion en el propio portatil sin enviar codigo a la nube.
- Prototipado de agentes multimodales: el cabezal MTP y la ventana de contexto larga facilitan bucles de razonamiento con historial extenso y observaciones visuales, aunque el soporte de tool calling debe validarse.
- Investigacion en eficiencia de inferencia: sirve como banco de pruebas para estudiar el impacto de la cuantizacion mixta por capas (4 bits en expertos intermedios, 6 bits en bordes) sobre la calidad.
- Despliegue en estaciones de trabajo Apple Silicon: equipos con M5 Max de 128 GB pueden ejecutar el modelo con SSD N-gram Offload y mantener 23.74 GB residentes, dejando margen para el KV cache y otras aplicaciones.
- Localizacion al chino tradicional: con el generation_config-zh.json, el modelo restringe la salida a caracteres zh-TW, util para productos dirigidos a Taiwan o Hong Kong.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que la calidad no se ha medido de forma independiente y que la estimacion es de ingenieria, basada en la estructura de la receta.

| Metrica | Valor |
|---|---|
| Tamano del paquete | 43.080 GB / 40.12 GiB (10 shards, 3.260 claves) |
| Bits medios efectivos | 6.065 (checkpoint completo), 5.377 (backbone de lenguaje) |
| Diferencia frente a oQ6e uniforme | −5.637 GB |
| Diferencia frente a oQ4e uniforme | +7.86 GB |
| Memoria residente con SSD N-gram Offload | 23.74 GB observados (M5 Max 128 GB) |
| Memoria estimada con tabla n-gram en RAM | 42.13 GB |
| Velocidad de decodificacion | 94-158 tok/s (M5 Max, oMLX 0.8.5) |
| TTFT | 0.17 s |
| Verificacion en carga en frio | 139 tok/s, sin corrupcion |

## Requisitos de hardware

- VRAM/RAM estimada: 42.13 GB con la tabla n-gram en memoria; 23.74 GB con SSD N-gram Offload activado. El KV cache y los buffers de ejecucion se suman a estas cifras.
- Hardware de referencia: Apple M5 Max con 128 GB de memoria unificada, que es donde el autor ha medido los datos anteriores.
- GPU NVIDIA: no disponible; el modelo esta empaquetado para MLX y no se ha validado en CUDA.
- GPU de consumo: no aplica en el ecosistema Apple; en NVIDIA no hay informacion sobre si cabria en una RTX 4090 (24 GB) ni en una RTX 5090.
- Opciones de despliegue: exclusivamente oMLX 0.8.5 o superior (runtime oQ), con soporte qwen4_moe y Trust Remote Code activado.
- Latencia y throughput: TTFT de 0.17 s y 94-158 tok/s de decodificacion en M5 Max; no hay datos para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| umixer/Qwen4-35B-A3B-oQ4e-mix6-mtp | 56.8B totales / 3B activos | 984k | Mixta 4/6/8 bits, 43.08 GB | Apache 2.0 | MLX, requiere oMLX |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B / 3B activos | 984k | 4 bits uniforme | Apache 2.0 | MLX |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 35B / 3B activos | 984k | 6 bits uniforme | Apache 2.0 | MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | 984k | Sin cuantizar (bf16/fp16) | Apache 2.0 | Hugging Face, MLX y otros |

La ventaja de esta compilacion frente a oQ6e uniforme es una reduccion de 5.637 GB en disco manteniendo el backbone en 6 bits; frente a oQ4e uniforme, gana 7.86 GB de precision en bordes, backbone y tabla n-gram a cambio de mayor tamano. No hay datos de calidad comparada entre los tres packs.

## Limitaciones y advertencias

- La calidad no se ha medido de forma independiente: la afirmacion de "calidad oQ6e o superior en la pila de atencion" es una estimacion de ingenieria, no un resultado de benchmarks.
- Requiere Trust Remote Code: el tokenizador y el renderizador de chat ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se audita.
- Dependencia exclusiva de oMLX 0.8.5 o superior: no funciona con llama.cpp, vLLM, TGI ni Ollama.
- Solo validado en Apple Silicon (M5 Max); no hay datos de comportamiento en otros chips Apple ni en GPU NVIDIA.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado de forma especifica en esta compilacion.
- Sesgos conocidos del modelo base: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; la lista exacta de lenguas del modelo base no se detalla.
- El archivo generation_config-zh.json suprime 27.663 tokens para forzar chino tradicional; usarlo altera el comportamiento por defecto y puede degradar otros idiomas.
- El KV cache y los buffers de ejecucion no estan incluidos en las cifras de memoria residente, por lo que el consumo real en produccion sera mayor.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los packs de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/umixer/Qwen4-35B-A3B-oQ4e-mix6-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de origen oQ4e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Pack de origen oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Cuantizador y runtime oQ/oMLX: https://github.com/jundot/omlx
- Fuente de la tecnica de supresion zh-TW: https://huggingface.co/KaedeTai/Qwen3.8-Flash-Next-Uncensored-oQ4e-mtp-zhTW
- README en chino tradicional: README_zh.md (incluido en el repositorio)
