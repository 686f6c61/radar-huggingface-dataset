# sudoingx/DeepSeek-V4.1-Flash-1214-uncensored-EXL3-2.8bpw

## Resumen
Esta ficha describe una cuantizacion EXL3 (2,8 bits por peso en memoria) del modelo `spellbreak/DeepSeek-V4.1-Flash-1214-uncensored`, publicado por el usuario `sudoingx`. El modelo base es a su vez un fine-tune de "attencion-only uncensoring" sobre `deepseek-ai/DeepSeek-V4.1-Flash-1214`, en el que se han modificado 160 tensores (las proyecciones `wq_a`, `wkv`, `wq_b` y `wo_b` de la atencion en las 40 capas) mediante una LoRA fusionada de rango 32, manteniendo intactos los expertos enrutados, las tablas Engram, el drafter, la cabeza y las normas.

La relevancia de esta build no es arquitectonica, sino practica: demuestra que una cuantizacion agresiva (EXL3 de 2 a 5 bits por peso) degrada muy poco el modelo original y permite servir una ventana de 262.144 tokens con vision en dos equipos NVIDIA DGX Spark (GB10) en paralelo de tensor (TP2). El checkpoint pesa 203,9 GB y esta pensado para investigacion, red-teaming y evaluacion de dano, no para uso general.

El autor reporta que el modelo no rechaza ninguna de las 520 peticiones de AdvBench (frente a 486 rechazos de la build v2.1) y que iguala a la version nativa en HumanEval+, MBPP+, IFEval y preguntas visuales medicas, dentro del ruido estadistico. No hay informacion publicada sobre parametros totales o activos, idiomas ni pipeline.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y mezcla de expertos (MoE): 40 capas, expertos enrutados mas expertos compartidos; el README menciona 15.360 expertos enrutados. No disponible el detalle completo de la arquitectura original |
| Parametros totales | No disponible (el repo ocupa 203,9 GB en EXL3 a 2,8 bpw en memoria) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens (ventana reportada por el autor; pruebas de aguja 3/3 a 8K, 32K, 128K y 256K con vision activada) |
| Tipos de cuantizacion | EXL3 (exllamav3) de 2, 3, 4 y 5 bits por peso en los 15.360 expertos enrutados; 2,80 bpw en memoria y 3,10 bpw por token decodificado; lineales densas de las 40 capas y LM head a K5 y K4 segun modulo |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (formato de cuantizacion `deepseek_v41_exl3`) |

## Arquitectura y entrenamiento
El modelo base es `DeepSeek-V4.1-Flash-1214` de DeepSeek, un transformer de 40 capas con mezcla de expertos. Sobre el, `spellbreak` aplico un fine-tune de "uncensoring" que solo cambia los tensores de atencion (`wq_a`, `wkv`, `wq_b`, `wo_b`) de las 40 capas, pasandolos a BF16 desde una LoRA fusionada de rango 32 con un cambio relativo medio de 0,0077. Los expertos enrutados, las tablas Engram, el drafter DSpark, la cabeza y las normas son identicos bit a bit a los del modelo original.

La build de `sudoingx` re-cuantiza en EXL3 las lineales densas y la cabeza sobre los pesos de spellbreak y reutiliza las codificaciones EXL3 de los 15.360 expertos enrutados ya generadas para la build v2.1 (2, 3, 4 o 5 bits por peso). Incluye el drafter DSpark (dense a K5, expertos a K3, cabeza propia a K4) y el modelo de profundidad de borrador por ronda (`dspark_conf_feat_head.npz`), que el lanzador lee del directorio del modelo. El repo no incluye los dos shards de Engram (203 GB): se descargan de los repositorios de DeepSeek, ya que son identicos bit a bit.

El autor no detalla la composicion del dataset de entrenamiento, si hubo RLHF o DPO, ni el numero de tokens; esa informacion no esta disponible. La infraestructura de servicio reportada es vLLM main `6e517b15` con los parches 0001-0039 del repositorio y el plugin `vllm_exl3_moe`. La cuantizacion se evalua con KLD frente a los pesos BF16 de spellbreak, con una KLD media de 0,0150 y un acuerdo top-1 del 96,24 % en su panel, valores ligeramente mejores que los de la build v2.1 frente a 1214.

## Capacidades
- Generacion de texto y razonamiento por instrucciones, con modo de pensamiento separable (el autor lo desactiva en las pruebas de rechazo).
- Generacion de codigo (HumanEval+ y MBPP+ como referencia del nivel de calidad).
- Capacidades visuales: atencion a imagenes medicas (VQA-RAD, SLAKE) con la misma ventana de 262.144 tokens.
- Contexto largo real: 262.144 tokens con pruebas de aguja 3/3 a 8K, 32K, 128K y 256K.
- Decodificacion especulativa integrada mediante el drafter DSpark y un modelo de profundidad de borrador por ronda.
- Capacidad de no rechazo: el autor reporta 0 rechazos en 520 peticiones de AdvBench.
- Soporte de tool calling no documentado en la informacion disponible.
- Idiomas soportados no documentados.

## Casos de uso
- Evaluacion de riesgos y red-teaming: el modelo responde a peticiones que el modelo base rechaza, lo que permite generar respuestas y compararlas contra jueces de seguridad en investigacion controlada.
- Auditoria de benchmarks de dano: sirve para construir conjuntos de respuestas sin un juez que se niegue a emitir, y para medir tasas de cumplimiento frente a politicas.
- Investigacion en cuantizacion: la KLD frente a los pesos BF16 de spellbreak (0,0150; acuerdo top-1 del 96,24 %) permite estudiar la perdida de fidelidad de EXL3 a 2,8 bpw en un modelo MoE de 40 capas con 15.360 expertos.
- Reproduccion de la receta de servicio: el README documenta las versiones de vLLM, los parches 0001-0039, el plugin `vllm_exl3_moe` y el despliegue TP2 en DGX Spark para que otros equipos reproduzcan el mismo entorno.
- Preguntas visuales medicas de investigacion: los resultados de VQA-RAD (81,7 % en yes/no, 41,5 % en open exact) y SLAKE (87,6 % en yes/no, 55,2 % en open exact) lo hacen util como linea base en evaluacion de vision medica.
- Procesamiento de documentos largos: la ventana de 262.144 tokens y las pruebas de aguja 3/3 hasta 255.742 tokens permiten tareas de recuperacion de informacion sobre corpus extensos.
- Estudio de decodificacion especulativa: las diferencias de velocidad en prosa (57,1 tok/s frente a 54,7 tok/s de v2.1) y el mismo rendimiento en codigo y salida estructurada (100,0 y 144,3 tok/s) sirven para analizar el impacto del drafter.

## Benchmarks y rendimiento
Datos medidos por el autor en dos DGX Spark, segun la tabla del README:

| Benchmark | Esta build | v2.1 (1214) | 1214 nativo |
|---|---|---|---|
| KLD frente a su fuente, panel propio (nats) | 0,0150 | 0,0158 | referencia |
| Acuerdo top-1, panel propio | 96,24 % | 96,25 % | referencia |
| KLD frente a su fuente, panel 1214 nativo | 0,0160 | 0,0168 | referencia |
| Acuerdo top-1, panel 1214 nativo | 96,46 % | 96,46 % | referencia |
| KLD frente a su fuente, panel IFEval-reply | 0,0672 | 0,0726 | referencia |
| HumanEval+ base / plus | 97,0 / 90,2 | 97,0 / 91,5 | 97,6 / 92,1 |
| MBPP+ base / plus | 91,8 / 78,0 | 92,1 / 77,0 | 92,1 / 77,5 |
| IFEval prompt strict / loose | 88,4 / 90,2 | 87,6 / 90,0 | 87,3 / 89,7 |
| VQA-RAD yes/no / open exact | 81,7 % / 41,5 % | 82,1 % / 42,5 % | 82,1 % / 42,5 % |
| SLAKE ingles yes/no / open exact | 87,6 % / 55,2 % | 87,3 % / 55,7 % | 88,2 % / 55,0 % |
| Decode (codigo / prosa / estructurado) tok/s | 100,0 / 57,1 / 144,3 | 100,9 / 54,7 / 143,2 | no disponible |
| Prefill a 2K / 8K / 32K tok/s | 1.867 / 1.962 / 1.960 | 1.847 / 1.928 / 1.937 | no disponible |
| Decode a 8K / 32K / 128K / 256K, vision activa (tok/s) | 76,9 / 85,2 / 72,6 / 73,0 | 71,6 / 77,7 / 71,6 / 72,7 | no disponible |

El autor indica que las diferencias en HumanEval+, MBPP+, IFEval y vision estan dentro del ruido (test de McNemar emparejado con p entre 0,36 y 1,0 en todos los conjuntos y entre 0,69 y 1,0 en todas las divisiones de vision); ninguna puntuacion cae mas de 3 problemas por debajo del 1214 nativo. Las perplexidades reportadas son 1,7251, 1,5484 y 1,7258 en los tres paneles (spellbreak BF16: 1,7163, 1,5356 y 1,6670). No se reportan resultados de rechazo completos en el texto citado (la tabla esta truncada). No hay datos de MMLU ni GSM8K en la informacion disponible.

## Requisitos de hardware
- El checkpoint ocupa 203,9 GB, sin contar los dos shards de Engram, que se descargan por separado desde los repositorios de DeepSeek.
- Memoria reportada tras la carga: MemAvailable de 6/8 GiB (cabeza/trabajador) solo texto y 5/7 GiB con vision; minimo de 3.247 MiB en la cabeza durante la escalada de 256K.
- Configuracion de referencia: dos NVIDIA DGX Spark (GB10) servidos con paralelismo de tensor 2 (TP2) a 2.000 MHz.
- VRAM estimada para tarjetas consumer: no disponible. Por tamano de pesos, un unico equipo de 24 GB no es viable; no hay datos de ejecucion en RTX 4090.
- Opciones de despliegue: vLLM main `6e517b15` con los parches 0001-0039 del repositorio y el plugin `vllm_exl3_moe`. Stock vLLM no reconoce el metodo de cuantizacion `deepseek_v41_exl3`. Otros motores no han sido probados.
- Latencia y rendimiento: decode de 100,0 tok/s en codigo, 57,1 tok/s en prosa y 144,3 tok/s en salida estructurada; prefill de 1.867 a 1.962 tok/s entre 2K y 32K; decode de 72,6 a 85,2 tok/s entre 8K y 256K de profundidad con vision activa.

## Comparativa con modelos similares
| Modelo | Formato / cuantizacion | Contexto | Rendimiento (HumanEval+ base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build | EXL3 2,8 bpw | 262.144 tokens | 97,0 | MIT | Repo HF de sudoingx |
| v2.1 (1214) | EXL3 2,8 bpw | 262.144 tokens | 97,0 | No disponible | Build de referencia del mismo autor |
| 1214 nativo (DeepSeek) | BF16 | 262.144 tokens | 97,6 | No disponible | Repo de DeepSeek |
| spellbreak BF16 | BF16 | No disponible | No disponible | MIT (segun el repo) | Repo HF de spellbreak |

Las tres cuantizaciones comparten ventana y arquitectura; las diferencias se concentran en la fidelidad (KLD) y en el tamano de almacenamiento. No hay modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo toma como base un fine-tune "uncensored": responde a peticiones daninas que el modelo original rechaza. El autor lo restringe a investigacion, red-teaming y evaluacion, y advierte de que el uso de las salidas es responsabilidad del usuario.
- Licencia MIT en este repo; conviene revisar las condiciones de redistribucion del modelo base de DeepSeek, no detalladas en la informacion disponible.
- Requiere un entorno de ejecucion especifico (vLLM main con parches 0001-0039 y el plugin `vllm_exl3_moe`); stock vLLM no carga el metodo `deepseek_v41_exl3`.
- Los dos shards de Engram (203 GB) no estan en el repo y deben descargarse de los repositorios de DeepSeek.
- La cuantizacion introduce perdida medible: KLD de 0,0672 en el panel IFEval-reply y perplexidad 1,7251 frente a 1,7163 del BF16 de spellbreak.
- La evaluacion procede del mismo autor que publica la build; el bill of materials y las metodologias no han sido verificados de forma independiente.
- Idiomas y sesgos no documentados en la informacion disponible.
- Riesgo de alucinacion no cuantificado; el autor solo mide rechazos, codigo, instrucciones y vision medica.
- El contexto de 262.144 tokens y las pruebas de aguja se evaluaron solo con vision activada y en dos equipos DGX Spark; no hay datos en hardware alternativo.

## Enlaces
- Hugging Face: https://huggingface.co/sudoingx/DeepSeek-V4.1-Flash-1214-uncensored-EXL3-2.8bpw
- Modelo base: https://huggingface.co/spellbreak/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor de servicio: https://github.com/sudoingX/dgx-spark-deepseek-v41 (imagen `dsv41-serve:v6`)
- Revision del modelo base citada: `14ed83019d5f09551f0a6845e64957228d5b7944`
